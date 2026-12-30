# Employee access requests | Synthetic case · access

Operations supports 5,000 employees across 35 applications. Staff email the
service desk, managers reply by email and operators track approvals in a
spreadsheet. New starters chase requests and supervisors cannot always tell
whether an approved role was actually granted. Finance wants faster access
without weakening control. All organizations, systems and figures are invented.

## Decision requested
Should we change the process, reuse existing tools, buy, build or stop?
Start with employee grants and revocations for the expense application.
Exclude contractors, password resets and replacement of the identity platform.
Include HR termination events. Compare whole-life costs, including staff time
and exit costs. No budget, external service, real data or operational work
is authorized. No approach has been selected.

## Evidence and goals
- [November extract](requests.csv) covers all 800 fulfilled grants opened
  in November 2026 across the portfolio, followed to completion. One row
  per request. APP01 is Expenses. Hours count staffed time from receipt to
  confirmed grant, eight per business day. Follow-up counts requests with
  at least one manual chase. Rejections, cancellations and revocations are
  absent. Open backlog, cause of delay and actual losses are unknown.
- Operations reports a portfolio mean of 3.5 business days and 18% chased.
  Compare Expenses separately. Aim for a mean of at most one business day
  and fewer than 5% chased. Guard against hiding delays by excluding slow
  cases. No unauthorized or conflicting grant is acceptable. Every approval
  and revocation must be traceable.
- [Current policy](policy.pdf) from Security and its [text copy](policy.md)
  are one source. [Desk card](desk-card.md) is still in circulation.
- [System map](structurizr/workspace.dsl) and [adapter excerpt](adapter.py)
  describe the existing estate. Inspect as text. These sources carry no
  design approval or production verification. The service desk supports
  configurable routing. Connector licensing, enforcement of independent
  approvals, audit retention and recovery guarantees are unconfirmed.

Application owners decide role eligibility. Security owns policy interpretation,
Identity Operations owns recovery and Finance owns spending decisions.
