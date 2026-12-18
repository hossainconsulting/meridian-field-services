# Meridian pilot: synthetic work order and service appointment

Date: 18 December 2026, Australia/Sydney. Target: Developer Edition, alias meridian (orgfarm-f3b6bc0743), run from salesforce-dev.

## What changed
- Work Order 00000001 (0WOgK000004b2i5WAA), Subject TEST - Hot water system service, Status New, linked to Account TEST - Alexandria Household 001, Contact Test Contact 001 and Asset TEST - Hot Water System 001.
- Service Appointment SA-0001 (08pgK000002MlrxQAC), Status Scheduled, Parent Record = the Work Order. Scheduled 19/12/2026 9:00-10:00 am AEDT (22:00-23:00 UTC 18/12). EarliestStartTime 8:00 am AEDT, DueDate 5:00 pm AEDT 19/12.

## Why
Pilot record chain, steps 4 and 5: Account, Contact, Asset, Work Order, Service Appointment.

## Checks
- Tooling queries on WorkOrder and ServiceAppointment validation rules: 0 records each.
- Guarded creates: each ran only if the parent had no existing child (observed 0 work orders, 0 appointments).
- First appointment create failed: "No such column 'EarliestStartPermitted' on sObject of type ServiceAppointment". Nothing was created.
- sf sobject describe on ServiceAppointment: the createable required fields in this org are EarliestStartTime and DueDate.
- Retry with EarliestStartTime succeeded: 08pgK000002MlrxQAC.
- Follow-up queries confirmed the Work Order links and the appointment's parent, status and scheduled times.

## Not done
Status transitions are not tested yet. Planned for the visit on 19/12: appointment Scheduled -> Dispatched -> In Progress -> Completed; work order New -> In Progress -> Completed -> Closed. No metadata deployed. No automation changed.
