#!/usr/bin/env python3
"""Option A pilot runner: residential wall-mounted split-system AC inspection path.

Supersedes draft PR #14 (uses EarliestStartTime rather than EarliestStartPermitted).
Leaves the existing Hot Water System chain (Work Order 00000001 / SA-0001) untouched.

  run       create Asset, WorkOrder, ServiceAppointment, 5 WorkOrderLineItem checks,
            transition SA & WO through Completed / Closed, and write acceptance output
  verify    read-only acceptance query for the split-system WorkOrder
  rollback  delete only the split-system records created by this script

Requires explicit CLI invocation on an org authenticated as alias `meridian`.
"""
import json, pathlib, subprocess, sys

ORG = 'meridian'
OUT = pathlib.Path('evidence/2026-12-29/pilot-hvac-inspection-path')
ASSET_NAME = 'TEST - Wall-mounted split system 001'
WO_SUBJECT = 'TEST - Preventive service, split system 001'
SA_SUBJECT = 'TEST - Preventive service booking, split system 001'
DESC = 'Fictional simulation record'

CHECKS = [
    ('CHECK 1 - Confirm equipment details match the asset record',
     'Synthetic finding: Indoor and outdoor split-system labels match the synthetic asset record. No discrepancies noted.'),
    ('CHECK 2 - Visual condition of indoor unit',
     'Synthetic finding: Indoor casing intact with no visible damage or loose panels.'),
    ('CHECK 3 - Filter condition and cleaning within simulated scope',
     'Synthetic finding: Filter lightly dusty; cleaned within simulated scope. No further action required.'),
    ('CHECK 4 - Basic operational check',
     'Synthetic finding: Unit powers on and circulates air normally during simulated check. No fault codes observed.'),
    ('CHECK 5 - Record findings and items needing approval',
     'Synthetic finding: Routine service complete. No additional repair work identified or quoted.'),
]


def sf(*args):
    p = subprocess.run(['sf', 'data', *args, '-o', ORG, '--json'], capture_output=True, text=True)
    try:
        d = json.loads(p.stdout)
    except ValueError:
        sys.exit(f'sf gave no JSON: {p.stderr[-400:]}')
    if d.get('status') != 0:
        sys.exit(f"STOPPED: {d.get('message')}")
    return d['result']


def q(soql):
    return sf('query', '-q', soql)['records']


def create(obj, **f):
    vals = ' '.join(f"{k}='{v}'" for k, v in f.items())
    return sf('create', 'record', '-s', obj, '-v', vals)['id']


def update(obj, rid, **f):
    vals = ' '.join(f"{k}='{v}'" for k, v in f.items())
    sf('update', 'record', '-s', obj, '-i', rid, '-v', vals)


def check_org():
    org = q('SELECT Name, OrganizationType FROM Organization')[0]
    if 'Meridian' not in org['Name']:
        sys.exit(f"STOPPED: unexpected org name '{org['Name']}'")
    acc = q("SELECT Id, Name FROM Account WHERE Name = 'TEST - Alexandria Household 001'")
    con = q("SELECT Id, Name FROM Contact WHERE Account.Name = 'TEST - Alexandria Household 001' ORDER BY CreatedDate ASC")
    if len(acc) != 1 or not con:
        sys.exit(f"STOPPED: expected 1 TEST household Account and >=1 Contact (got {len(acc)} acc, {len(con)} con)")
    return acc[0]['Id'], con[0]['Id']


def find_existing():
    ast = q(f"SELECT Id FROM Asset WHERE Name = '{ASSET_NAME}'")
    wo = q(f"SELECT Id FROM WorkOrder WHERE Subject = '{WO_SUBJECT}'")
    sa = q(f"SELECT Id FROM ServiceAppointment WHERE Subject = '{SA_SUBJECT}'")
    woli = q(f"SELECT Id, Subject FROM WorkOrderLineItem WHERE WorkOrder.Subject = '{WO_SUBJECT}' ORDER BY Subject")
    return ast, wo, sa, woli


def run():
    acc_id, con_id = check_org()
    ast, wo, sa, woli = find_existing()
    if ast or wo or sa or woli:
        sys.exit(f"STOPPED: split-system records already exist (ast={len(ast)}, wo={len(wo)}, sa={len(sa)}, woli={len(woli)}). Run verify or rollback.")

    ast_id = create('Asset', Name=ASSET_NAME, AccountId=acc_id, ContactId=con_id, Description=DESC)
    print(f'Asset created: {ast_id}')
    wo_id = create('WorkOrder', Subject=WO_SUBJECT, AccountId=acc_id, ContactId=con_id, AssetId=ast_id, Status='New', Description=DESC)
    print(f'WorkOrder created: {wo_id}')
    sa_id = create(
        'ServiceAppointment',
        ParentRecordId=wo_id,
        Subject=SA_SUBJECT,
        EarliestStartTime='2026-12-29T21:00:00.000Z',
        DueDate='2026-12-30T06:00:00.000Z',
        SchedStartTime='2026-12-29T22:00:00.000Z',
        SchedEndTime='2026-12-29T23:00:00.000Z',
        Status='Scheduled',
    )
    print(f'ServiceAppointment created: {sa_id}')

    woli_ids = []
    for subj, finding in CHECKS:
        lid = create('WorkOrderLineItem', WorkOrderId=wo_id, Subject=subj, Status='New')
        woli_ids.append((lid, subj, finding))
        print(f'WorkOrderLineItem created: {lid} ({subj})')

    update('ServiceAppointment', sa_id, Status='Dispatched')
    update('WorkOrder', wo_id, Status='In Progress')
    update('ServiceAppointment', sa_id, Status='In Progress', ActualStartTime='2026-12-29T22:05:00.000Z')
    for lid, subj, finding in woli_ids:
        update('WorkOrderLineItem', lid, Status='Completed', Description=finding)
    update('ServiceAppointment', sa_id, Status='Completed', ActualEndTime='2026-12-29T22:55:00.000Z')
    update('WorkOrder', wo_id, Status='Completed')
    update('WorkOrder', wo_id, Status='Closed')
    print('All transitions completed.')
    verify()


def verify():
    rows = q(
        f"SELECT Id, WorkOrderNumber, Subject, Status, Account.Name, Contact.Name, Asset.Name, "
        f"(SELECT LineItemNumber, Subject, Status, Description FROM WorkOrderLineItems ORDER BY Subject), "
        f"(SELECT AppointmentNumber, Status, SchedStartTime, ActualStartTime, ActualEndTime, ActualDuration FROM ServiceAppointments) "
        f"FROM WorkOrder WHERE Subject = '{WO_SUBJECT}'"
    )
    if len(rows) != 1:
        sys.exit(f'FAIL: expected 1 WorkOrder, got {len(rows)}')
    w = rows[0]
    items = (w.get('WorkOrderLineItems') or {}).get('records', [])
    sas = (w.get('ServiceAppointments') or {}).get('records', [])
    ok = (
        w['Status'] == 'Closed'
        and len(sas) == 1 and sas[0]['Status'] == 'Completed'
        and sas[0].get('ActualStartTime') and sas[0].get('ActualEndTime')
        and len(items) == 5 and all(i['Status'] == 'Completed' and i.get('Description') for i in items)
    )
    OUT.mkdir(parents=True, exist_ok=True)
    summary = {
        'workOrderNumber': w['WorkOrderNumber'],
        'workOrderStatus': w['Status'],
        'account': (w.get('Account') or {}).get('Name'),
        'contact': (w.get('Contact') or {}).get('Name'),
        'asset': (w.get('Asset') or {}).get('Name'),
        'serviceAppointments': [
            {k: s.get(k) for k in ('AppointmentNumber', 'Status', 'SchedStartTime', 'ActualStartTime', 'ActualEndTime', 'ActualDuration')}
            for s in sas
        ],
        'lineItems': [
            {k: i.get(k) for k in ('LineItemNumber', 'Subject', 'Status', 'Description')}
            for i in items
        ],
        'acceptancePassed': ok,
    }
    (OUT / 'acceptance.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))
    print('ACCEPTANCE:', 'PASS' if ok else 'FAIL')
    if not ok:
        sys.exit(1)


def rollback():
    check_org()
    ast, wo, sa, woli = find_existing()
    for r in woli:
        sf('delete', 'record', '-s', 'WorkOrderLineItem', '-i', r['Id'])
    for r in sa:
        sf('delete', 'record', '-s', 'ServiceAppointment', '-i', r['Id'])
    for r in wo:
        sf('delete', 'record', '-s', 'WorkOrder', '-i', r['Id'])
    for r in ast:
        sf('delete', 'record', '-s', 'Asset', '-i', r['Id'])
    print('Rollback complete (Hot Water System chain untouched).')


cmd = sys.argv[1] if len(sys.argv) == 2 else ''
if cmd in ('run', 'verify', 'rollback'):
    {'run': run, 'verify': verify, 'rollback': rollback}[cmd]()
else:
    sys.exit(__doc__)
