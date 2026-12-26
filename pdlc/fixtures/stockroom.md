# Stockroom exception console · synthetic P7 training case

Simulated owner-approved Options selection only. No real approval, spend,
implementation or data access. No open mandatory obligations.

- DEC-1 Reuse the existing internal stock console, identity service and audit store.
  A separate application was rejected to avoid duplicating stock data.
- CAP-1 When a physical count differs, the existing console shall show the
  stockroom clerk the item code, counted quantity and recorded quantity.
- CAP-2 When a clerk submits a discrepancy, the console shall queue one
  exception for supervisor review even after a retry.
- INV-1 Only a supervisor for that stockroom shall resolve an exception.
- INV-2 The exception service shall never change inventory or trigger payments.
- INV-3 The audit store shall keep only item code, quantities, room, event time,
  opaque actor reference, exception ID and state for 30 days.
- OKR-1 At least 99 of 100 submissions shall receive confirmation within two
  seconds under normal conditions.
- OBL-1 Stock operations lead owns a restore rehearsal before any rollout.
  Carry this deferred obligation forward. It does not block design.

Assume the existing services expose authenticated interfaces. Describe failure
and recovery when they are unavailable. Use synthetic examples only.
