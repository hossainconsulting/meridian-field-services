# Meridian pilot progress and synthetic account evidence

Date is 6 December 2026, Australia/Sydney. Target is Meridian Field Services Developer Edition, alias meridian on salesforce-dev.

## Source and verification method

Hemayet performed Salesforce browser and CLI actions during guided practice and provided screenshots in the current chat. This record transcribes observed results. Codex did not independently execute the org queries or retrieve metadata. Raw screenshots are not included because surrounding browser/account identifiers are unnecessary to substantiate this checkpoint. No credentials, private contact details or actual customer data are reproduced.

## Verified progress from supplied screenshots

- sf org login web reported successful authorisation for alias meridian. sf org list showed meridian Connected.
- Explicit-target read-only query SELECT Name, OrganizationType FROM Organization returned Meridian Field Services and Developer Edition.
- Company Information showed Australia/Sydney as the default timezone.
- Object Manager search for booking returned zero matches. This is a label search result, not proof that no equivalent booking representation exists.
- Work Order and Work Order Line Item standard objects were visible.
- WorkOrder fields included AccountId Lookup(Account), ContactId Lookup(Contact) and AssetId Lookup(Asset).
- WorkOrder Status values were New, In Progress, On Hold, Completed, Closed, Cannot Complete and Canceled, with matching categories.
- ServiceAppointment and ServiceAppointmentAttendee standard objects were visible.
- ServiceAppointment ParentRecordId supports Work Order among its permitted parent types.
- ServiceAppointment Status values were None, Scheduled, Dispatched, In Progress, Cannot Complete, Completed and Canceled, with matching categories.
- ServiceAppointment SchedStartTime and SchedEndTime were Date/Time. ActualStartTime and ActualEndTime were Date/Time; ActualDuration was Number(16,2).
- Asset AccountId is Lookup(Account) and ContactId is Lookup(Contact).

Field visibility establishes available schema in the inspected interface. It does not establish create/update permissions, field writability, licensing, scheduling behaviour or successful status transitions.

## Synthetic account checkpoint

Hemayet entered TEST - Alexandria Household 001 in the New Account form in the Meridian org and saved it. A subsequent screenshot showed that account's record detail page, owned by Hemayet, with Contacts (0), Opportunities (0) and Cases (0). It also displayed no potential duplicates. That message is a UI observation, not a comprehensive duplicate audit.

This is a fictional household training record. Optional phone, website and address fields were left blank in the shown form. The saved record is evidence of this account creation only, not a completed pilot, real client, booking or inspection.

## Proposed record model and remaining work

Account represents the synthetic household; Contact will represent its synthetic contact person. Asset links to Account and Contact. Work Order links to the customer and equipment. Service Appointment will use that Work Order as Parent Record.

The proposed successful Work Order path is New -> In Progress -> Completed -> Closed. The proposed appointment path is Scheduled -> Dispatched -> In Progress -> Completed. Transitions remain untested; their presence in the picklist is not an executed workflow.

No Contact, Asset, Work Order, Service Appointment, inspection checklist or completed service report has been verified for this pilot checkpoint. No automation or metadata deployment was performed in the recorded work. Existing unrelated org configuration was not audited.

Next small task is open New Contact from the saved household account, inspect required fields, and prepare a clearly labelled synthetic contact with the correct account association. Do not use a real person's phone, email or address.

## Validation of this evidence change

Reviewed the provided screenshots against each recorded statement, distinguished observations from proposed design, and reviewed this text for secrets/customer data. Ran git diff --cached --check before committing. Runtime tests and fresh org inspection were not performed by Codex for this documentation task. Commit/push and remote-head verification publish this checkpoint through a draft PR.
