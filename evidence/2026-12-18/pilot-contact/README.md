# Meridian pilot: synthetic contact

Date: 18 December 2026, Australia/Sydney. Target: Developer Edition, alias meridian (orgfarm-f3b6bc0743), run from salesforce-dev.

## What changed
Created one synthetic Contact, Test Contact 001 (003gK00001K2B0CQAV), on the synthetic Account TEST - Alexandria Household 001 (001gK00001vwANSQA2). Description: Synthetic training record. No phone, email or address.

## Why
Next step from the 6 December checkpoint: the pilot chain is Account, Contact, Asset, Work Order, Service Appointment.

## Checks
- Tooling query on Contact validation rules: 0 records.
- Guarded create: ran only if exactly 1 matching account with 0 contacts (observed accounts=1 contacts=0).
- sf data create record: "Successfully created record: 003gK00001K2B0CQAV".
- Follow-up query confirmed the contact and its account link.

## Not done
No Asset, Work Order or Service Appointment yet. No metadata deployed. No automation changed.
