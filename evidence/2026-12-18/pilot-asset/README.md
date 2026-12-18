# Meridian pilot: synthetic asset

Date: 18 December 2026, Australia/Sydney. Target: Developer Edition, alias meridian (orgfarm-f3b6bc0743), run from salesforce-dev.

## What changed
Created one synthetic Asset, TEST - Hot Water System 001 (02igK0000046QaDQAU), Status Installed, on Account TEST - Alexandria Household 001 (001gK00001vwANSQA2) with Contact Test Contact 001 (003gK00001K2B0CQAV). Description: Synthetic training record.

## Why
Pilot record chain, step 3: Account, Contact, Asset, Work Order, Service Appointment.

## Checks
- Tooling query on Asset validation rules: 0 records.
- Guarded create: ran only if the account had 0 assets (observed existing assets=0).
- sf data create record: "Successfully created record: 02igK0000046QaDQAU".
- Follow-up query confirmed status, account and contact links.

## Not done
No Work Order or Service Appointment yet. No metadata deployed. No automation changed.
