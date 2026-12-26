# Pilot milestone 1: synthetic customer, asset, booking and completed inspection

**Status:** Proposed runbook, not executed. Prepared 9 December 2026 (Australia/Sydney).
**Target:** Meridian Field Services Developer Edition, CLI alias `meridian` on `salesforce-dev`.
**Source requirement:** [Pilot context, "Next controlled deliverable"](../agency-content/Meridian_Content_Pilot_Context.md) and the [6 Dec checkpoint](../../evidence/2026-12-06/pilot-account-progress/README.md).

Everything here is fictional simulation data. Do not enter a real person's name, phone, email or address.

## Scope

In scope: one Contact, one Asset, one Work Order, one Service Appointment and an inspection checklist, taken through to Completed / Closed.

Out of scope for this milestone: findings photos, quote and approval record, service report document, automated follow-up and reminder. Those are later items in the approved proof package.

## Record model (standard objects only, no metadata deployment)

| Pilot concept | Object | Link |
|---|---|---|
| Household | Account `TEST - Alexandria Household 001` | already exists (6 Dec) |
| Contact person | Contact | AccountId |
| Split system | Asset | AccountId, ContactId |
| Preventive service job | WorkOrder | AccountId, ContactId, AssetId |
| Booking | ServiceAppointment | ParentRecordId = WorkOrder |
| Inspection checklist | WorkOrderLineItem (one per check) | WorkOrderId |

Using Work Order Line Items as checklist steps is a design choice for this milestone. It avoids custom objects and Field Service mobile features. Revisit it before the findings and quote milestone.

## Pre-checks (read-only)

```
sf org list
sf data query --target-org meridian -q "SELECT Name, OrganizationType FROM Organization"
sf data query --target-org meridian -q "SELECT Id, Name FROM Account WHERE Name = 'TEST - Alexandria Household 001'"
sf sobject describe --target-org meridian --sobject ServiceAppointment > /tmp/sa-describe.json
```

Stop if the org is not Meridian Field Services. Note the Account Id as `ACC_ID`.
In the describe output, confirm which ServiceAppointment fields are required on create (normally `EarliestStartPermitted` and `DueDate`).

## Build (data changes: Hemayet runs or authorises each step)

Copy each new Id from the "Successfully created record" line into the next command.

1. Contact
   ```
   sf data create record --target-org meridian --sobject Contact --values "FirstName='TEST' LastName='Alexandria Contact 001' AccountId='ACC_ID' Description='Fictional simulation record'"
   ```
   → `CON_ID`
2. Asset
   ```
   sf data create record --target-org meridian --sobject Asset --values "Name='TEST - Wall-mounted split system 001' AccountId='ACC_ID' ContactId='CON_ID' Description='Fictional simulation record'"
   ```
   → `AST_ID`
3. Work Order
   ```
   sf data create record --target-org meridian --sobject WorkOrder --values "Subject='TEST - Preventive service, split system 001' AccountId='ACC_ID' ContactId='CON_ID' AssetId='AST_ID' Status='New' Description='Fictional simulation record'"
   ```
   → `WO_ID`
4. Service Appointment (Mon 14 Dec 2026, 10:00 to 11:00 Sydney = 23:00 to 00:00 UTC)
   ```
   sf data create record --target-org meridian --sobject ServiceAppointment --values "ParentRecordId='WO_ID' Subject='TEST - Preventive service booking 001' EarliestStartPermitted='2026-12-13T22:00:00.000Z' DueDate='2026-12-14T06:00:00.000Z' SchedStartTime='2026-12-13T23:00:00.000Z' SchedEndTime='2026-12-14T00:00:00.000Z' Status='Scheduled'"
   ```
   → `SA_ID`
5. Checklist, one line item per check (repeat with each subject)
   ```
   sf data create record --target-org meridian --sobject WorkOrderLineItem --values "WorkOrderId='WO_ID' Subject='CHECK 1 - Confirm equipment details match the asset record' Status='New'"
   ```
   Subjects: `CHECK 1 - Confirm equipment details match the asset record`, `CHECK 2 - Visual condition of indoor unit`, `CHECK 3 - Filter condition and cleaning within simulated scope`, `CHECK 4 - Basic operational check`, `CHECK 5 - Record findings and items needing approval`.
6. Run the job
   ```
   sf data update record --target-org meridian --sobject ServiceAppointment --record-id SA_ID --values "Status='Dispatched'"
   sf data update record --target-org meridian --sobject WorkOrder --record-id WO_ID --values "Status='In Progress'"
   sf data update record --target-org meridian --sobject ServiceAppointment --record-id SA_ID --values "Status='In Progress' ActualStartTime='2026-12-13T23:05:00.000Z'"
   ```
   For each line item: `--values "Status='Completed' Description='Synthetic finding: ...'"`. Keep findings neutral and factual (for example "Filter dusty, cleaned. No further action."), with no failure, saving or health claims.
   ```
   sf data update record --target-org meridian --sobject ServiceAppointment --record-id SA_ID --values "Status='Completed' ActualEndTime='2026-12-13T23:55:00.000Z'"
   sf data update record --target-org meridian --sobject WorkOrder --record-id WO_ID --values "Status='Completed'"
   sf data update record --target-org meridian --sobject WorkOrder --record-id WO_ID --values "Status='Closed'"
   ```

## Acceptance criteria

Run this query and save the output (record Ids are fine to keep; no personal data is involved):

```
sf data query --target-org meridian -q "SELECT WorkOrderNumber, Status, Account.Name, Contact.Name, Asset.Name, (SELECT Subject, Status, Description FROM WorkOrderLineItems), (SELECT AppointmentNumber, Status, SchedStartTime, ActualStartTime, ActualEndTime FROM ServiceAppointments) FROM WorkOrder WHERE Id = 'WO_ID'"
```

Pass when all of these hold:

1. The Work Order shows the TEST account, contact and asset, and Status = Closed.
2. Exactly one Service Appointment, Status = Completed, with actual start and end times.
3. Five line items, all Completed, each with a synthetic finding.
4. Every status change above succeeded without a validation error. Record any error verbatim; do not work around it silently.

If a status change is refused (for example by Field Service status-transition rules), stop and record the error. That is a finding, not a failure to hide.

## Rollback

Delete in reverse order with `sf data delete record --target-org meridian --sobject <Object> --record-id <Id>`: line items, Service Appointment, Work Order, Asset, Contact. Leave the 6 Dec Account in place.

## Evidence to save afterwards

`evidence/YYYY-MM-DD/pilot-inspection-path/README.md` with the date, the commands actually run, the acceptance query output, any errors, and a one-line build-log entry in `deliverables/build-log.md`.
