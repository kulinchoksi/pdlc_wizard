---
type: Policy
title: Employee access approval rules for Expenses
description: Required approvals and incompatible expense roles
when: Synthetic access initiative only. Check urgent grants and role conflicts.
tags: [access, expenses, approvals]
status: stable
stale_after: 2027-10-01T00:00:00Z
pdlc_scope: access
sources:
  - id: standard
    resource: ../../../pdlc/fixtures/access/policy.md
    git_blob: 261606ea6d4fb3289e222c23911790974fa7fd72
---
Synthetic access only. [Security standard v2](../../../pdlc/fixtures/access/policy.md).

Required policy (AC-1 to AC-3). For an active employee, obtain distinct
manager and application owner approvals for the exact role. Neither can
approve their own access. Urgency grants no exception. Check conflicting
preparer and approver roles including concurrent requests.
Implementation and enforcement are unverified.
