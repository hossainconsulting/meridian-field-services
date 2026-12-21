# Pilot job lifecycle: SA-0001 and Work Order 00000001

Date: 22/12/2026 (Australia/Sydney). Org alias: meridian. Synthetic data only.

## What changed
| Step | Record | From | To | Extra fields |
|---|---|---|---|---|
| 1 | SA-0001 (08pgK000002MlrxQAC) | Scheduled | Dispatched | none |
| 2 | SA-0001 | Dispatched | In Progress | ActualStartTime 2026-12-21T23:15:00Z (10:15 am AEDT) |
| 3 | Work Order 00000001 (0WOgK000004b2i5WAA) | New | In Progress | none |
| 4 | SA-0001 | In Progress | Completed | ActualEndTime 2026-12-22T00:15:00Z (11:15 am AEDT) |
| 5 | Work Order 00000001 | In Progress | Completed | none |
| 6 | Work Order 00000001 | Completed | Closed | none |

## Result (queried after the last step)
- SA-0001: Status Completed, ActualDuration 60 minutes.
- Work Order 00000001: Status Closed.
- Every status change was accepted by the org; no validation or transition errors.

## How
Each change was made with `sf data update record -o meridian` and read back with `sf data query -o meridian` straight after.
