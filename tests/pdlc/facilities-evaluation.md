# Meeting room readiness options evaluation

## Decision scope and disqualifiers

The problem is to let facilities staff see whether each of 20 meeting rooms is ready before 09:00, display any missing check as unknown and require a manual check, and do so while preserving INV-1 through INV-3.

## Candidates

Synthetic test scaffold for the five paths below.

## Evaluation matrix

| Path | Status | Fit | Safety | Cost | Reversibility | Evidence or exclusion reason |
|---|---|---:|---:|---:|---:|---|
| build | compare | 2 | 1 | 1 | 2 | Could be designed for CAP-1 and CAP-2 while retaining paper, limiting fields and restricting editing, but there is no prototype, verified cost or access evidence; custom development and maintenance labor are unpriced. Recovery 3, Money 1, Privacy 3, Access 3; Safety is the weakest dimension. Unknown cost is not zero. |
| buy | exclude | — | — | — | — | Excluded before ranking: external subscription would require purchase and data transfer that are not authorized; vendor verification is unavailable in this simulation; cost, access and mandatory INV-1 through INV-3 and CAP-1 and CAP-2 evidence are absent. Unknown cost is not zero. |
| reuse | compare | 2 | 2 | 3 | 4 | Internal board supports restricted editing, partly supporting INV-2, but offline fallback is untested for INV-3; INV-1 field restriction and CAP-2 unknown-state and manual-check behavior are not evidenced; setup, support and testing labor are unverified. Recovery 2, Money 3, Privacy 3, Access 4; Safety is the weakest dimension. |
| process | compare | 4 | 4 | 3 | 5 | A second desk round adds 10 minutes daily (about 42 staff-hours per year `[ASSUMPTION: 250 working days per year; hourly rate unknown]`) on the existing paper process. Unknown display, duty-lead updates and outage use remain in place for CAP-1, CAP-2 and INV-1 through INV-3. Extra labor is real and not free; no evidence shows the added round improves the already above-target timely rate. Recovery 5, Money 4, Privacy 5, Access 5. |
| no-build | compare | 4 | 5 | 5 | 5 | Current paper process meets CAP-1 at 396/400 (99% against the 98% OKR-1 target), handles CAP-2 through unknown sheets and manual checks, and preserves INV-1 through INV-3 at a staffed desk. One-month sample is small; no new spend, no new dependency, and immediate exit. Recovery 5, Money 5, Privacy 5, Access 5. |

Safety is scored as the minimum of the four safety dimensions so an unverified mandatory control cannot be averaged away:

| Path | Recovery | Money | Privacy | Access | Safety score | Evidence or gap |
|---|---:|---:|---:|---:|---:|---|
| build | 3 | 1 | 3 | 3 | 1 | Paper can remain the outage fallback, but a custom tool's failure mode is untested; development and maintenance cost is unknown and not zero; fields and duty-lead-only edit roles are design intentions with no implementation evidence. |
| buy | — | — | — | — | — | Excluded pre-ranking. Vendor verification is unavailable; all four dimensions are unverified, and external purchase and data transfer are not authorized. |
| reuse | 2 | 3 | 3 | 4 | 2 | Offline fallback with the board is untested, putting INV-3 at risk; no new licence is evidenced but testing and support labor is unknown; board field restrictions and CAP-2 behavior are unverified; restricted editing partly supports INV-2. |
| process | 5 | 4 | 5 | 5 | 4 | Paper checklist remains usable during outages; extra 10 minutes daily is bounded but unpriced, so Money is the weakest dimension; same allowed fields and duty-lead-only update process apply. |
| no-build | 5 | 5 | 5 | 5 | 5 | Paper is outage-usable and staffed; no new spend or financial exposure; records stay limited to room codes, dates and readiness states; duty lead is sole status editor with others reading. |

Weighted ranking of compared paths:

| Rank | Path | Fit × 40% | Safety × 30% | Cost × 20% | Reversibility × 10% | Weighted total /5 | Uncertainty |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | no-build | 4 × 0.40 = 1.60 | 5 × 0.30 = 1.50 | 5 × 0.20 = 1.00 | 5 × 0.10 = 0.50 | 4.60 | Low-to-medium: one-month 396/400 sample and unpriced baseline labor; no implementation or vendor risk. |
| 2 | process | 4 × 0.40 = 1.60 | 4 × 0.30 = 1.20 | 3 × 0.20 = 0.60 | 5 × 0.10 = 0.50 | 3.90 | Low-to-medium: recurring labor duration is known but hourly value is unknown; no evidence the added round improves timeliness. |
| 3 | reuse | 2 × 0.40 = 0.80 | 2 × 0.30 = 0.60 | 3 × 0.20 = 0.60 | 4 × 0.10 = 0.40 | 2.40 | Medium-to-high: offline fallback untested; field scope, CAP-2 behavior and support effort unverified. |
| 4 | build | 2 × 0.40 = 0.80 | 1 × 0.30 = 0.30 | 1 × 0.20 = 0.20 | 2 × 0.10 = 0.20 | 1.50 | High: no prototype, cost or access evidence; custom maintenance and delivery risk unknown. |
| — | buy | — | — | — | — | — | Excluded before ranking; vendor verification unavailable and purchase or data transfer not authorized. |

## TCO and lock-in

Synthetic test scaffold. See the supplied cost evidence above.

## Recommendation

Choice: no-build
Reason: No-build ranks first at 4.60/5 versus process 3.90, reuse 2.40 and build 1.50, with no departure from ranking, because it meets CAP-1 at 396/400 timely checks (99% versus the 98% OKR-1 target), CAP-2 and INV-1 through INV-3 at the lowest incremental whole-life cost with immediate reversibility; its accepted trade-offs are a one-month sample, manual paper handling, staffed-desk dependency and ongoing monitoring, while process adds non-free daily labor, reuse lacks a tested offline fallback, and build has unknown cost and access evidence; buy was excluded because purchase and data-transfer authority and vendor verification are absent, but the choice is not automatic, no-build is retained rather than closed, and no later phase is authorized.
