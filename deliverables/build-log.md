# Build log — Meridian Field Services Implementation

Every change, with the reason and the requirement it traces to. This is the
artefact that survives the project and the one an auditor or a successor reads.

| Date | Component | Type | Change | Why / requirement |
|---|---|---|---|---|
| 2026-12-18 | Contact (data) | Synthetic record | Created Test Contact 001 on TEST - Alexandria Household 001 | Pilot record chain, step 2 (see evidence/2026-12-18/pilot-contact) |
| 2026-12-18 | Asset (data) | Synthetic record | Created TEST - Hot Water System 001 on the household account and contact | Pilot record chain, step 3 (see evidence/2026-12-18/pilot-asset) |
| 2026-12-18 | Work Order + Service Appointment (data) | Synthetic record | Created Work Order 00000001 and SA-0001 (Scheduled 19/12 9-10 am) | Pilot record chain, steps 4-5 (see evidence/2026-12-18/pilot-work-order-appointment) |
| 2026-12-22 | Work Order + Service Appointment (data) | Synthetic record | Moved SA-0001 Scheduled > Dispatched > In Progress (actual start 10:15 am) > Completed (actual end 11:15 am, 60 min) and Work Order 00000001 New > In Progress > Completed > Closed | Pilot record chain, step 6: full job lifecycle (see evidence/2026-12-22/pilot-lifecycle) |
| 2026-12-29 | README + HVAC pilot runner | Prep & docs | Updated stale README progress status; recorded read-only baseline (0 WorkOrderLineItems, 0 validation rules); added `scripts/pilot/hvac_inspection_path.py` (uses `EarliestStartTime`, supersedes draft PR #14) — not executed yet | Pilot context alignment (Option A + 3). See `evidence/2026-12-29/pilot-hvac-inspection-path/README.md` |
