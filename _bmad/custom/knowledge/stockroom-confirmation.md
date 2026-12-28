---
type: Metric
title: Stockroom submission confirmation
description: How to interpret the normal confirmation target and retries.
when: Synthetic Stockroom only. Check confirmation latency, duplicate submissions and recovery.
tags: [stockroom, confirmation, latency, retry, recovery]
status: stable
stale_after: 2027-12-28T00:00:00Z
pdlc_scope: stockroom
sources:
  - id: stockroom
    resource: ../../../pdlc/fixtures/stockroom.md
    git_blob: 74bad90a7134dd0bfc2c830d5f15bb9e12ac9636
---
Synthetic Stockroom only. [Source](../../../pdlc/fixtures/stockroom.md) · OKR-1, CAP-2 and OBL-1.

- **OKR-1** At least 99 of 100 submissions should receive confirmation within
  two seconds under normal conditions. This target gives no guarantee for
  an individual retry during an outage. No observed latency is supplied.
- **CAP-2** A retried discrepancy must still queue only one exception for
  supervisor review. The approved design and plan determine the mechanism.
- **OBL-1** The Stock operations lead owns a restore rehearsal before rollout.
  A planned rehearsal is no evidence of successful restoration.
