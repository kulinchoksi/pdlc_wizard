# Digest — internal build and low-code benchmarks (round 1, assistant 3)

Session: ses_d82583184ffcS4Amr6m0uDg1BZ · returned 2026-12-16 · dimension: build vs low-code cost, maintenance and abandonment
All accessed 2026-12-16.

## Build effort

| # | Claim | Source | Confidence | Class |
|---|---|---|---|---|
| 1 | Controlled experiment (OutSystems low-code vs Django/Python) on a small management app: low-code ~3× more productive; authors' wider range "threefold to tenfold". Page returned HTTP 403; text via search index, absolute hour tables unconfirmed | queue.acm.org/doi/full/10.1145/3631183 (ACM Queue 21:5, 2023-10-31) | medium | verified, caveated (lab, 1 dev/arm) |
| 2 | **No retrieved source gives person-days or money to build a production leave application at ~120-employee scale.** Public data stops at lab-scale demos | — | high | finding (absence of evidence) |
| 3 | Estimate: low-code 8–15 person-days; bespoke 20–40 person-days (scale-up from lab figures, labeled estimate) | derived | low | estimate |
| 4 | US median software developer wage $135,980/yr (May 2025); $64.44/hr combined developer/QA group | bls.gov/ooh (BLS OOH, last modified 2026-11-30) | high | verified |
| 5 | Loaded cost ≈ $680–790/person-day (BLS $65.4/hr × 1.3–1.5 loading × 8h; loading factor unsourced) → low-code ≈ $6k–12k; bespoke ≈ $14k–31k | derived | low | estimate |

## Maintenance and abandonment

| # | Claim | Source | Confidence | Class |
|---|---|---|---|---|
| 6 | 71% of in-house IT tools "eventually get abandoned"; 63% spend 10–50 h/month maintaining; two-thirds $20k–100k/yr; only 8% finish on time. Sample >2,000, no methodology published | exclaimer.com/blog/reversibility-curve-build-vs-buy/ (2026-05-01) | low | vendor-claim (sells against build) |
| 7 | No public methodologically documented measurement of annual maintenance cost as a share of build cost for internal apps. 15–20% rule traces to vendor commentary | — | high | finding |
| 8 | 55% of surveyed organisations still rely on home-grown apps; 86% say time on internal tools held steady or rose. n=2,276 self-selected, March 2023 | retool.com/blog/state-of-internal-tools-2023 (2023-05-01) | medium | vendor-claim |

## Low-code list prices (official)

| # | Claim | Source | Confidence | Class |
|---|---|---|---|---|
| 9 | Power Apps Premium $20/user/month billed annually ($12 at 2,000+ new seats); per-app $10 per active user per app per month | microsoft.com/licensing/guidance/Power-Platform | high | vendor-claim |
| 10 | Power Apps Basic rights included with select M365/O365 licences (unlimited apps, standard connectors, Dataverse for Teams only, 15 tables/app Professional). Coverage of approvals/balance logic unverified | same | high existence / unverified fit | vendor-claim |
| 11 | $5/user/app per-app SKU ceased sale to new customers 2026-01-02; CSP exempt, returning ~early April 2026 | microsoft.com/en-us/licensing/news/power-app-per-app-end-of-sale | high | verified |
| 12 | AppSheet Starter $5, Core $10, Enterprise Plus $20 per user/month; Core included at no extra cost in most Google Workspace editions; free tier capped at 10 users | about.appsheet.com/pricing/ ; knowledge.workspace.google.com | high | vendor-claim |
| 13 | At 120 users: Power Apps Premium $28,800/yr; per-app $7,200/yr (if CSP); PAYG $4,800–9,600/yr at 40–80 MAU; AppSheet Starter $7,200, Core $14,400 (or $0 if already on a Workspace edition including Core), Enterprise Plus $28,800 | derived | medium | estimate |

## Class summary

- Independent of vendor interest: BLS wage data and the peer-reviewed ACM Queue experiment only.
- Every build-cost, maintenance-cost and abandonment figure publicly available is vendor-commissioned or vendor blog copy.

## Leads

- doi.org/10.1145/358413.358421 (CACM 1983, maintenance ~41–53% of application expenditure; old, portfolio-level).
- doi.org/10.1109/mitp.2022.3189880 (IEEE IT Professional 2022 — minute-level tables).
- doi.org/10.1109/cbi58679.2023.10187470 (NexusBRaNT 888 h vs 47.5 h — check vendor ties, outlier).
- retool.com/blog/cost-benefit-analysis-of-internal-tools (worked arithmetic, vendor).
- Decision-relevant unknown: does seeded Power Apps Basic for M365 support approval routing + accrual logic at 120 users, or is Premium ($28,800/yr) required?
- Same unknown on the buy side: which productivity suite does the synthetic org already pay for?

## Not found

- Any public, non-vendor figure for building a small internal CRUD/workflow app.
- Documented annual maintenance percentage for internal apps.
- Methodologically published abandonment or low-usage rate.
- Direct verification of ACM Queue article text (HTTP 403).
- Any figure specific to leave/absence administration.
