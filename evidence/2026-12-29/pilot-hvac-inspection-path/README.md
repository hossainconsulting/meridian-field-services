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

## Org snapshot verified (29/12/2026, Company Information)
- Developer Edition (`CAN96`), `en_AU`, `Australia/Sydney` (AEDT), `AUD` (multi-currency off), Fiscal Year July.
- Data space: **366 KB (7%)** · File space: **17 KB (0%)** · API requests (24h): **33 / 15,000**.
- Salesforce licences: **2 / 4 used (2 remaining)** · Analytics Cloud Integration User: **2 / 2** · Chatter Free: **1 / 5,000**.

## Execution result (29/12/2026, `salesforce-dev`)
Ran `python3 scripts/pilot/hvac_inspection_path.py run`:
- **`acceptancePassed`: `true`** · **`ACCEPTANCE: PASS`**
- All **5 `WorkOrderLineItem` checks** (`00000001`–`00000005`) created and transitioned to `Completed` with neutral synthetic findings:
  1. `CHECK 1 - Confirm equipment details match the asset record` (`Completed`)
  2. `CHECK 2 - Visual condition of indoor unit` (`Completed`)
  3. `CHECK 3 - Filter condition and cleaning within simulated scope` (`Completed`)
  4. `CHECK 4 - Basic operational check` (`Completed`)
  5. `CHECK 5 - Record findings and items needing approval` (`Completed`)
- Top-level JSON fields (`workOrderNumber`, `serviceAppointments`, exact timestamps) scrolled above the terminal screenshot; they are saved locally on `salesforce-dev` at `evidence/2026-12-29/pilot-hvac-inspection-path/acceptance.json` (not invented here).
- Existing Hot Water System chain (`Work Order 00000001` / `SA-0001`) left untouched.
- No Org IDs, Setup URLs, usernames, tokens or raw screenshots included.
