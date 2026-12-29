# Meridian pilot baseline & HVAC inspection path prep

Date: 29/12/2026 (Australia/Sydney). Org alias: `meridian` (Developer Edition). Synthetic data only.

## Baseline verified (29/12/2026, read-only)
- **Work Order `00000001` (`0WOgK000004b2i5WAA`):** `TEST - Hot water system service`, `Status = Closed`, linked to `TEST - Alexandria Household 001`, `Test Contact 001`, and `TEST - Hot Water System 001`.
- **Service Appointment `SA-0001` (`08pgK000002MlrxQAC`):** `Status = Completed`, `ActualDuration = 60` min.
- **`WorkOrderLineItem` records:** `0`.
- **`WorkOrderLineItem` validation rules:** `0`.

## Scope decision (Hemayet, 29/12/2026 — Option A + 3)
- Keep the existing Hot Water System chain untouched.
- Add the **residential wall-mounted split-system AC** chain matching `deliverables/agency-content/Meridian_Content_Pilot_Context.md`, including 5 neutral `WorkOrderLineItem` inspection checks (`EarliestStartTime` instead of `EarliestStartPermitted`), via `scripts/pilot/hvac_inspection_path.py`.
- Update stale `README.md` `## Progress` section and supersede/close outdated draft PR #14.

## Run command (on `salesforce-dev`)
```bash
cd ~/projects/meridian-field-services && git pull --ff-only && python3 scripts/pilot/hvac_inspection_path.py run
```
Saves `evidence/2026-12-29/pilot-hvac-inspection-path/acceptance.json` and verifies all acceptance checks pass.

## Rollback (if needed)
```bash
python3 scripts/pilot/hvac_inspection_path.py rollback
```
Deletes only the new split-system records in reverse order, leaving the Hot Water System chain intact.

## Status
- Script prepared and `py_compile` verified; **not yet executed in `meridian`**.
- No Org IDs, Setup URLs, usernames, tokens or real customer details included.
