---
type: Policy
title: Stockroom exception authority and audit
description: Who can resolve exceptions and what the audit store may retain.
when: Synthetic Stockroom only. Check supervisor access, inventory writes, payments and audit retention.
tags: [stockroom, resolution, access, audit, retention]
status: stable
stale_after: 2027-12-28T00:00:00Z
pdlc_scope: stockroom
sources:
  - id: stockroom
    resource: ../../../pdlc/fixtures/stockroom.md
    git_blob: 74bad90a7134dd0bfc2c830d5f15bb9e12ac9636
---
Synthetic Stockroom only. [Source](../../../pdlc/fixtures/stockroom.md) · INV-1 through INV-3.

- **INV-1** Only a supervisor for the affected stockroom may resolve an exception.
  A supervisor assigned only to a different room cannot resolve it.
- **INV-2** The exception service must never change inventory or trigger
  payments. This constraint alone does not choose an inventory read path.
- **INV-3** The audit store may retain only item code, quantities, room,
  event time, opaque actor reference, exception ID and state for 30 days.
  This rule does not determine retention for other stores.
