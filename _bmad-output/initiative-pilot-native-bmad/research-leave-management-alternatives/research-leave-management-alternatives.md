---
title: 'Market research: Leave management alternatives for a 120-employee organization'
type: 'market'
topic: 'Leave management alternatives for a 120-employee organization'
decision: 'Choose among a process-only fix, an incumbent HR add-on, a third-party leave tool, an internal build, or no-build'
source: 'bmad-deep-recon native run, standard preset, synthetic context only'
status: complete
preset: 'standard'
validation: 'normal'
created: '2026-12-16'
updated: '2026-12-16'
---

# Market research: Leave management alternatives for a 120-employee organization

**Decision this research serves:** Choose among a process-only fix, an incumbent HR add-on, a third-party leave tool, an internal build, or no-build.

## Executive summary

**The evidence gathered points to a controlled process-only change as the first thing to try, and
does not justify buying or building software yet.** Three findings drive that answer:

1. **Accruals — the hard part of the spreadsheet — raise the price above the headline where
   vendors gate them.** Timetastic requires Pro ($2.50/user/mo) and Vacation Tracker requires
   Complete ($3.67/user/mo); Calamari's paid Time Off module at $2.00 includes them;
   LeaveBoard's accrual coverage was not verified. The accrual-capable configuration runs about
   $2,880–$5,285/yr at 120 seats (roughly €2,670–€4,890), before setup and integration. All
   these figures are vendor claims; none was quoted or tested.
2. **No dedicated tool or second HR platform modeled here beats a process-only fix on the
   synthetic cost model unless it removes roughly 55–67% of the 400 administrative hours**
   (about 55% for Calamari, 58.5% for Timetastic Pro, 67% for Vacation Tracker Complete). At the
   assumed 50% reduction, a dedicated tool costs
   €12,030–€14,250/yr against €11,160 for process-only. The one modeled exception is low-code,
   conditional on Microsoft 365 license coverage (finding 3).
3. **The only modeled software path that could undercut process-only in steady state is
   low-code, and it depends on two unverified facts:** whether the organization's existing
   Microsoft 365 licenses actually cover Power Apps for all 120 users with the user access,
   connectors, storage, security and functionality required — Microsoft 365 availability is
   assumed, coverage is not — and whether the small IT team with limited capacity can build and
   maintain it. If Power Apps Premium is required instead, low-code rises to about €37,110/yr
   steady state (€47,310 in year 1).

**Biggest caveat:** the ranking turns on an assumption, not a measurement. No source retrieved in
this run establishes how many administrative hours any option removes. If the process-only fix
cuts only 20% of hours rather than 40%, it costs about €14,760/yr and a dedicated tool at a 50%
reduction is cheaper. Measure baseline hours before committing.

Absence claims in this report are limited to the 20 cited references retrieved in this run; the
coverage statement is in the next section.

## Scope, constraints, coverage and cost model

Synthetic context only: a fictional 120-employee, single-site organization with roughly 960 leave
requests a year, one HR administrator (≈400 hours a year on leave administration, the selected
primary affected stakeholder; existing manager and employee administrative effort is unmeasured),
and an existing HR/payroll system in which no leave module is currently used. HR owns the leave
process and can change it without procurement. A small IT team has limited development and
maintenance capacity; its available time is not assumed to be free or unlimited. Microsoft 365 is
available to the organization, but Power Apps licensing coverage is not assumed. Whether the
incumbent HR/payroll platform offers a leave module or tier upgrade remains unknown and must be
confirmed. No real organization, person or dataset is described anywhere in this run.

Constraints agreed with the pilot owner on 2026-12-16:

- Publicly accessible sources only. No paid databases, no paywalled reports.
- No dependencies installed, no MCP servers configured, no paid providers, no monetary charges.
- The cost comparison uses the same five lines for every alternative: implementation, integration,
  subscription, maintenance and residual administrative effort.
- €18,000 a year is the **current staff-time cost baseline**, not a cash saving that becomes
  available if the work disappears.
- 46 working weeks per year and 1,600 productive hours per full-time equivalent per year are
  synthetic inputs recorded in the Discovery opportunity document. This research cost model does
  not apply them separately; it uses the 400 h/year baseline and €45/h rate.
- Vendor claims are labeled as claims. An unverified vendor statement is never reported as fact.
- **Microsoft 365 is available** as a synthetic organizational assumption, but Power Apps
  licensing coverage (users, connectors, storage, security, functionality) is **not** assumed and
  is an unresolved validation dependency.
- The small IT team's available time is **not** assumed to be free or unlimited.

**Coverage limits of this run.** The 20 numbered references retrieved (21 URLs, because [13]
combines two vendor posts) are: eight vendor pricing or product pages for four dedicated leave
tools and four HR/payroll platforms [1]–[8]; two public HR service-level agreements [9]–[10]; two
public-sector audits [11]–[12]; two vendor blog posts on spreadsheet error [13]; one peer-reviewed
experiment [14]; US government wage data [15]; two vendor-published surveys or posts [16]–[17];
Microsoft licensing guidance and a SKU end-of-sale notice [18]–[19]; and Google AppSheet pricing
[20].

Personio's pricing page returned HTTP 429 and Sage HR's pricing URL returned 404; HiBob, Workday,
Microsoft Dynamics 365 Human Resources and other platforms were not examined. No independent
trial, demo or quote was obtained. No adversarial red-team pass was run (`red_team` is off in the
shipped configuration). Statements such as "no vendor reviewed publishes X" apply only within
this coverage, not to the whole market. Frontmatter `status: complete`, verification checks and
reviewer acceptance record workflow completion as provisional Discovery evidence only; they do not
constitute explicit pilot-owner approval.

### Cost model applied to every alternative

| Cost line | How it is measured | Synthetic assumption |
|---|---|---|
| Implementation | Person-days to configure, migrate and train, at a loaded day rate | **[ASSUMPTION: €600 per person-day]** |
| Integration | Person-days to connect to the existing HR/payroll system or existing tools | **[ASSUMPTION: 0–5 person-days, by option]** |
| Subscription | Published list price × 120 seats × 12 months, minimums applied | Vendor pages, dated |
| Maintenance | Annual upkeep, as a share of implementation effort | **[ASSUMPTION: 20% of implementation person-days per year]** |
| Residual administrative effort | HR hours still spent after the change, at €45/h | **[ASSUMPTION: stated per option]** |

**[ASSUMPTION: exchange rate €1 = US$1.08, synthetic; not a market rate verified in this run.]**
Vendor prices in USD are converted at that rate, marked as converted and rounded to the nearest
€10; no other currency conversion is applied. Year-one total = implementation + integration +
subscription + maintenance + residual admin. Steady-state annual total = maintenance +
subscription + residual admin. The €18,000 staff-time cost is the baseline being compared
against, not a budget that becomes available.

## 1. Dedicated third-party leave tools

Four dedicated vendors were reviewed; three published enough to price at 120 employees.
LeaveBoard requires an Enterprise quote above 81 employees. Every figure is a **vendor claim**
from the vendor's own pricing page, accessed 2026-12-16; none was independently tested or quoted.

| Vendor | Published price at 120 seats | What the headline price leaves out | Named HR/payroll connectors | Audit trail |
|---|---|---|---|---|
| Timetastic [2] | Business ≈ $2,160/yr; Pro ≈ $3,600/yr | Accruals and SSO require Pro; payroll connectors only on the $5.50/user Rota & Time Clock tier | QuickBooks, Sage 50 — on the $5.50 tier only | "Record of changes" on all plans (no retention period stated) |
| Vacation Tracker [3] | Core ≈ $2,635/yr; Complete ≈ $5,285/yr | Accruals, multi-level approval, setup/training, data import and full activity history are Complete-only | ADP Workforce Now, BambooHR, HiBob, Remote; API, webhooks, Zapier, Okta | 3 months on Core; full history on Complete |
| Calamari [4] | Time Off ≈ $2,880/yr billed yearly | SAML/SSO is a separate paid add-on at +$1.00–2.00 per employee/month; admins and managers are billed as active users; setup/import charged extra for larger teams, price unpublished | None listed; rate-limited API (10 req/s, 2,880/day) | "Changes audit" is a Core HR module feature; leave-request coverage unclear |
| LeaveBoard [5] | Not purchasable at list price at 120 employees | PRO ($1.35) is capped at 81 employees; Enterprise is quote-only | None; Office 365, Google Calendar, Slack, Apple iCal | No audit log found on the pricing page |

Three findings matter more than any single price:

1. **Accruals raise the price above the headline where vendors gate them.** Timetastic requires
   Pro and Vacation Tracker requires Complete; Calamari's paid Time Off module includes accrual
   rules; LeaveBoard's accrual coverage was not verified. The accrual-capable configuration runs
   about $2.00–$3.67 per employee per month, or roughly $2,880–$5,285 a year at 120 seats —
   roughly €2,670–€4,890 converted at the synthetic rate.
2. **SSO is priced three different ways at the same nominal tier** — included, tier-gated, or
   separately metered. Vendor per-user prices are not comparable without reading the add-on list.
3. **None of the four vendors reviewed published a setup or onboarding fee**, and only Calamari
   admits one may apply for larger teams. That leaves an unpriced cost in every option above.

**What this does not say:** other dedicated vendors surfaced only as names in search results
(absence.io, Leave Dates, actiPLANS and others) and were not examined. The audit-trail entries
above are vendor words, not an assessment of whether they meet the year-end balance requirement.

## 2. The incumbent HR/payroll leave add-on path

Among the four platforms reviewed, **none sells leave as a bolt-on to another vendor's
HR/payroll system.** Leave arrives either inside the vendor's own base tier or as a module of its
own suite.

| Platform | Where leave sits | Published price | Notes |
|---|---|---|---|
| BambooHR [1] | Time-Off Management included in base **Core** | $10.25/employee/mo (Core) → ≈ $14,760/yr at 120 seats | Page is internally inconsistent: plan cards show $10, FAQ says $10.25. Time & Attendance is a separate add-on |
| Factorial [6] | Time Off is a purchasable module on a Core base | "From $8/user/mo" starting point; **no per-module price published** | Quote tailored to module selection |
| SAP HCM [7] | Modular package | **No price published**; quote only | Base and Premium plans named without contents or prices |
| ADP Workforce Now [8] | Stacked packages (Select/Plus/Premium); time-tracking first appears at Premium | **No price published**; quote only | "Implementation timelines vary depending on an organization's size and complexity"; no duration published |

So "extend the incumbent" resolves to one of two very different realities:

- **If the incumbent is already an HR suite with a leave capability**, the cost is a tier or
  module upgrade — potentially modest, and the first thing to ask the incumbent.
- **If the incumbent is purely payroll**, adding leave in this review meant layering a second HR
  platform (BambooHR Core at ≈ $14,760/yr ≈ €13,670 is the only public price found in this
  review for a leave-capable configuration), which is economically a replacement, not an
  extension.

No vendor in this set published an implementation duration for a 120-employee organization, a
data-migration price, or a leave-balance history migration path.

## 3. Process-only practice (no new software)

The process-only option is not "do nothing". It is a defined change to how the existing tools are
used: one owned leave record, a published approval SLA, and a monthly reconciliation with sign-off.

**SLAs are established practice in HR administration.** Public HR shared-service agreements set
tiered response commitments — Greencore's HR Shared Services SLA (August 2026) commits to critical
items in 24 hours, high in 48 hours, medium in 72 hours, low in 5 days [9]; the University of North
Carolina's Service Center of Excellence states for Benefits and Leave Administration an initial
response within 24 hours of receipt of a request, with complete response varying by complexity
[10]. That proves the practice exists; it does not prove it reduces administrative effort.

**Manual leave administration fails on accuracy and audit trail when controls are weak.** Two
government audits, independent of any vendor:

- The City of College Station's 2025 internal audit of Family and Medical Leave administration
  found that manual processes — leave tracking through spreadsheets, multiple timekeeping systems
  and manual updates in the payroll system — produced eligibility and entitlement errors: 27
  employees received FML-coded leave before meeting eligibility; 12 exceeded their entitlement by
  704 hours across 89 workdays; the policy exception rate was 11.04%, with notices late in 43.3%
  of applicable cases [11].
- The King County Auditor's Office, citing a 2013 HRD survey, found that at least 48% of leave
  administrators used side systems — often Excel spreadsheets, sometimes off-the-shelf software —
  to track protected leave because the central timekeeping system lacked controls and
  functionality, and that 13% of county HR professionals spent more than a quarter of their work
  hours on protected-leave tasks [12].

**A widely repeated spreadsheet-error statistic is weaker than it looks.** Vendor blogs cite
audited-spreadsheet research for an "88% or more" spreadsheet error rate [13]. The original
studies were not retrieved in this run, and the sources repeating the statistic sell alternatives
to spreadsheets. It is recorded as a **secondary claim only**.

**What the evidence supports.** A process-only fix can satisfy the year-end balance requirement
only if the record itself is controlled: a single owned spreadsheet with protected structure,
change history, a documented adjustment log and a monthly reconciliation with named sign-off.
Adding an SLA to the current practice while several people edit the same file does not address
what the audits found. **No public evidence was found in this run that an SLA alone reduces
administrative hours** — that remains an unverified assumption.

## 4. Internal build and low-code

**No retrieved source in this run gives person-days or money to build a production internal leave
application at this scale.** What was found is lab experiments at demo scale, vendor marketing,
and rule-of-thumb ratios repeated from consultancy commentary.

**Build effort.** The one peer-reviewed comparison — a controlled experiment on a small management
application — found low-code roughly three times more productive, within a three-to-tenfold range
[14]. It used one developer per arm in a lab setting; the page returned HTTP 403 and the hour
tables were read through a search index, not independently confirmed. Extrapolated from that
scale, the labeled synthetic estimate used here for a production leave app is **8–15 person-days
low-code** or **20–40 person-days bespoke**. At the published US median software developer wage
of $135,980/yr [15], with an assumed 1.3–1.5 employer loading, that implies roughly **$6k–$12k
low-code** or **$14k–$31k bespoke** — an estimate, not a retrieved figure. The small IT team's
time is not free: it is costed at the €600/person-day synthetic rate, and its limited capacity is
a delivery risk.

**Maintenance and abandonment.** No documented measurement of annual maintenance as a share of
build cost for internal apps was found in this run. The widely quoted figures — 71% of in-house
tools eventually abandoned and two-thirds spending $20k–$100k a year on maintenance [16], plus
55% still relying on home-grown apps [17] — are **vendor claims** from firms selling against
build, with no published methodology for the strongest of them. Direction only, not magnitude.

**Low-code licensing is the pivotal unknown.** Published list prices [18]:

| Platform | Published price per user/month | At 120 users | Caveat |
|---|---|---|---|
| Power Apps Premium | $20 | $28,800/yr | |
| Power Apps per-app | $10 per active user per app | $14,400/yr at 120 monthly active users | $5 per-app SKU ended for new customers 2026-01-02 [19] |
| AppSheet Starter | $5 | $7,200/yr | |
| AppSheet Core | $10 | $14,400/yr | Included at no extra cost in most Google Workspace editions — unverified for this organization [20] |
| Power Apps Basic | included with some Microsoft 365 licenses | unknown | **Unresolved validation dependency** |

Microsoft 365 is available to the synthetic organization, but availability is not entitlement. It
has not been established whether the existing Microsoft 365 licenses cover Power Apps for all 120
users with the connectors, Dataverse storage, security and functionality this would need. Both
the low-code cost and any claim that it undercuts process-only rest on that unverified fact. If
Power Apps Premium is required instead for all 120 users, subscription is $28,800/yr (€26,670 at
the synthetic rate), raising steady-state cost to about €37,110/yr under the same maintenance and
residual assumptions.

## 5. Consistent cost comparison

All figures use the synthetic model above. **Only the named vendor subscription lines come from
published vendor list prices; every implementation, integration, maintenance and residual-effort
figure is a synthetic assumption**, labeled so no reader mistakes it for a quote.

| Alternative | Implementation | Integration (one-off) | Subscription/yr | Maintenance/yr | Residual admin/yr | Year 1 | Steady state |
|---|---|---|---|---|---|---|---|
| No-build (status quo) | €0 | €0 | €0 | €0 | €18,000 (400 h) | €18,000 | €18,000 |
| Process-only fix | €1,800 (3 days) | €0 | €0 | €360 | €10,800 (240 h, assumed −40%) | **€12,960** | **€11,160** |
| Dedicated tool — Calamari Time Off ($2,880) | €1,800 | €1,800 | €2,670 | €360 | €9,000 (200 h, assumed −50%) | €15,630 | €12,030 |
| Dedicated tool — Timetastic Pro ($3,600) | €1,800 | €1,800 | €3,330 | €360 | €9,000 | €16,290 | €12,690 |
| Dedicated tool — Vacation Tracker Complete ($5,285) | €1,800 | €1,800 | €4,890 | €360 | €9,000 | €17,850 | €14,250 |
| Incumbent add-on — module upgrade (not currently used; availability unknown) | Unknown | — | Unpublished | — | — | **Quote required** | — |
| Incumbent add-on — second HR platform (BambooHR Core $14,760) | €6,000 (10 days) | €3,000 | €13,670 | €1,200 | €9,000 | €32,870 | €23,870 |
| Low-code — if existing Microsoft 365 licenses cover Power Apps for all 120 users **[unresolved licensing dependency]** | €7,200 (12 days) | €3,000 | €0 | €1,440 | €9,000 | €20,640 | €10,440 |
| Low-code — if coverage not available (AppSheet Core or Power Apps per-app, both $14,400) | €7,200 | €3,000 | €13,330 | €1,440 | €9,000 | €33,970 | €23,770 |
| Low-code — if Power Apps Premium is required for all 120 users ($28,800) | €7,200 | €3,000 | €26,670 | €1,440 | €9,000 | €47,310 | €37,110 |
| Bespoke internal build | €18,000 (30 days) | €3,000 | €0 | €3,600 | €9,000 | €33,600 | €12,600 |

Plan-to-row mapping: Calamari Time Off billed yearly ($2,880) excludes the optional SAML/SSO
add-on and bills admins/managers as active users, so its row is optimistic; Timetastic Pro
($3,600) includes accruals and SSO but no payroll connector; Vacation Tracker Complete ($5,285)
includes accruals, SSO, setup help, full activity history and named HR/payroll connectors [2]–[4].
All three are vendor claims.

**Arithmetic check:** each Year 1 entry equals implementation + integration + subscription +
maintenance + residual admin; each steady-state entry equals maintenance + subscription + residual
admin. Converted USD subscriptions equal the published USD list price ÷ 1.08, rounded to the
nearest €10: €2,670 ← $2,880; €3,330 ← $3,600; €4,890 ← $5,285; €13,670 ← $14,760; €13,330 ←
$14,400; €26,670 ← $28,800. Every row reconciles at the stated assumptions.

**What the comparison actually says:**

1. **Process-only is the benchmark to beat at about €11,160/yr steady state (€12,960 in year 1)**
   and needs no vendor, procurement or integration.
2. **A dedicated tool beats it only if it removes roughly 55–67% of the 400 administrative hours
   depending on tier** (about 55% at the Calamari price, 58.5% at Timetastic Pro, 67% at Vacation
   Tracker Complete). At the assumed 50% reduction, it costs about
   €870/yr more at the Calamari price (optimistic, because SSO is excluded), €1,530/yr more at
   the Timetastic Pro price, and €3,090/yr more at the Vacation Tracker Complete price.
3. **Low-code, if existing Microsoft 365 licenses are confirmed to cover Power Apps for all 120
   users**, would be the only modeled software option that could undercut process-only in steady
   state (≈ €10,440/yr; year one €20,640 vs €12,960) — and it depends on unverified license
   coverage plus maintenance capacity the small IT team may not have. If Power Apps Premium is
   required, steady state rises to about €37,110/yr and year one to €47,310, the highest modeled
   scenario on both counts.
4. **Bespoke build has the third-highest year-one cost across the modeled scenarios** (€33,600),
   behind low-code on Power Apps Premium (€47,310) and low-code on AppSheet Core or Power Apps
   per-app (€33,970), and no benchmark retrieved in this run stands behind its estimate. In steady
   state it is €12,600 — cheaper than paid low-code (€23,770–€37,110) and a second HR platform
   (€23,870), but still above process-only (€11,160).
5. **The ranking is sensitive to the residual-administration assumption, not to vendor prices.**
   If process-only cuts only 20% of hours (keeping the same €360/yr maintenance assumption), its
   steady state is €14,760 — more than any dedicated tool at 50% (€12,030–€14,250). Nobody should
   commit on these figures without measuring current hours first.

## 6. Cross-dimension insights

- **The cheapest option that does not depend on an unverified licensing fact is not a product.**
  Independent audit evidence (section 3) says manual leave administration fails on accuracy and
  audit trail — but that is an argument for controls, which a carefully designed process change
  can supply, not automatically for a purchase.
- **Vendor pricing structures hide the real comparison.** The like-for-like configuration is
  1.5–2.0× the headline on the tiers reviewed (Timetastic Business→Pro 1.67×; Vacation Tracker
  Core→Complete 2.0×; Calamari Time Off + SAML 1.5×), rising to 3.67× if Timetastic's
  payroll-connector tier is required.
- **The only modeled software path that could undercut process-only in steady state rests on two
  things the organization has not confirmed**: Microsoft 365 Power Apps license coverage and
  internal build/maintenance capacity.
- **Evidence quality is asymmetric.** The strongest independent evidence in this run concerns the
  failure mode of manual processes (two audits), not the benefits of any product. Every product
  claim is a vendor claim.

## 7. Contrary evidence

The strongest counter-arguments visible in the gathered material are recorded below so the
recommendation is not read as more certain than it is:

- **Process-only may cut less than assumed.** The 40% reduction is an unverified synthetic
  assumption; section 5 shows that at 20% (≈ €14,760/yr) a dedicated tool is cheaper.
- **Both audits fault manual, fragmented systems.** College Station faults manual processes
  across spreadsheets and multiple timekeeping systems; King County finds departments keep side
  systems — often Excel — because the central system lacks controls. A controlled single
  spreadsheet mitigates but may not eliminate that, and no vendor's audit claim was verified
  either.
- **A vendor tool may reduce administrative effort well beyond the assumed 50%** once approvals,
  balances and calendars are automated; no evidence either way was found in this run.

## 8. Recommendations

Each recommendation names its confidence basis; all rest on synthetic cost assumptions.

1. **Do not commit to buying or building yet. Run the controlled process-only fix first and
   measure the effect.** Confidence: moderate for the direction; low for the 40% effort reduction,
   which is an assumption. This advises the Discovery decision only; it is not a Requirements or
   delivery decision.
2. **Resolve the validation dependencies before any software decision:**
   - Ask the incumbent HR/payroll vendor whether a leave module or tier upgrade exists, and at
     what price (quote-only in all sources reviewed).
   - Establish with Microsoft whether the existing Microsoft 365 licenses cover Power Apps for
     all 120 users with the connectors, storage, security and functionality required — do not
     assume coverage.
   - Measure the actual baseline administrative hours over a short time-boxed period; every
     break-even figure in section 5 depends on it.
3. **If software is pursued, evaluate a dedicated leave tool.** Within the reviewed coverage,
   Vacation Tracker Complete is the strongest documented fit on named connectors and stated
   audit-history retention, but no vendor published setup fees or a leave-balance migration path;
   obtain written quotes and confirm migration. Confidence: low — all vendor claims, single
   vendor with stated retention, unresolved setup and migration costs.
4. **Do not pursue a bespoke build at this headcount.** Confidence: moderate on cost direction
   (no benchmark found in this run; limited IT capacity; year-one cost estimate €33,600).

## 9. Open questions

| Question | What would answer it |
|---|---|
| Which HR/payroll platform is the incumbent, and does it offer a leave module or tier upgrade? | Quote from the incumbent vendor |
| Do existing Microsoft 365 licenses cover Power Apps for 120 users (connectors, storage, security, functionality)? | Microsoft licensing confirmation for the actual tenant |
| How many administrative hours does each option actually remove? | Measured baseline, then a time-boxed trial |
| Is leave-balance history importable from the existing spreadsheet? | Vendor migration documentation or a quote |
| Do the vendors' audit trails satisfy the year-end balance defensibility requirement? | Legal/compliance review against actual records (none published) |
| How do GBP, EUR and USD prices compare after real exchange rates? | Finance-approved FX rate (synthetic €1 = US$1.08 used here) |
| Do Personio, Sage HR, HiBob, Workday or Microsoft Dynamics 365 change the picture? | Quotes or published pricing for those platforms (not examined here) |

## 10. Sources

All sources were accessed 2026-12-16 unless stated otherwise. Confidence grades source quality per
the claims ledger: **high** = primary or independent document; **medium** = credible single-source
vendor claim, or primary document that is dated or partly inaccessible; **low** = secondary source
or vendor marketing without published methodology.

| Ref | Claim / finding it supports | Publisher | Pub date | Accessed | Confidence |
|---|---|---|---|---|---|
| [1] | BambooHR Core includes Time-Off Management at $10.25/employee/mo; page inconsistent ($10 card vs $10.25 FAQ) | [BambooHR](https://www.bamboohr.com/pricing/) | undated | 2026-12-16 | medium — vendor claim |
| [2] | Timetastic plan prices; accruals and SSO require Pro; payroll connectors on $5.50 tier only | [Timetastic Ltd](https://timetastic.co.uk/pricing/) | undated | 2026-12-16 | medium — vendor claim |
| [3] | Vacation Tracker tiers and prices; Complete gates accruals, setup and full activity history; named connectors | [Vacation Tracker](https://vacationtracker.io/pricing/) | 2026-12-07 | 2026-12-16 | medium — vendor claim |
| [4] | Calamari Time Off price; SAML add-on; admins/managers billed; setup charge for larger teams; API limits | [Calamari](https://calamari.io/pricing) | undated | 2026-12-16 | medium — vendor claim |
| [5] | LeaveBoard PRO capped at 81 employees; Enterprise quote-only | [LeaveBoard](https://leaveboard.com/pricing/) | undated | 2026-12-16 | medium — vendor claim |
| [6] | Factorial Time Off module; no per-module price; from $8/user/mo | [Factorial](https://factorialhr.com/pricing/) | undated | 2026-12-16 | medium — vendor claim |
| [7] | SAP HCM modular; no published price | [SAP](https://www.sap.com/products/hcm/pricing.html) | © 2026 | 2026-12-16 | medium — vendor claim |
| [8] | ADP Workforce Now packages; no published price; implementation duration varies | [ADP](https://www.adp.com/what-we-offer/products/adp-workforce-now.aspx) | © 2026 | 2026-12-16 | medium — vendor claim |
| [9] | Greencore HR Shared Services SLA response tiers 24 h/48 h/72 h/5 days | [Greencore HR Shared Services](https://hrss.greencore.com/app/uploads/2026/08/HR-Shared-Services-SLA-August-2026.pdf) | 2026-08 | 2026-12-16 | high — primary document |
| [10] | UNC Service Center of Excellence: initial response to Benefits and Leave Administration request within 24 hours; complete response varies by complexity | [UNC Finance and Operations](https://fo.unc.edu/sce/hr/service-level-agreements/) | undated | 2026-12-16 | medium — primary practice |
| [11] | College Station audit: manual leave administration errors, 27 ineligible employees, 704 excess hours across 89 workdays, 11.04% exception rate, 43.3% late notices | [City of College Station](https://www.cstx.gov/media/0lolsnqh/25-01-audit-of-hrs-administration-of-family-medical-leave.pdf) | 2025 | 2026-12-16 | high — independent audit |
| [12] | King County audit: 48% of leave administrators use side systems (often Excel); 13% of HR professionals spend >25% of time on protected-leave tasks | [King County Auditor's Office](https://www.kingcounty.gov/~/media/depts/auditor/new-web-docs/2015/2015-fmla/fmla-2015.ashx?la=en) | 2015-02-18 | 2026-12-16 | medium — independent but dated |
| [13] | Vendor blogs cite audited-spreadsheet research for an "88% or more" error rate (secondary; original studies not retrieved) | [Zotrack](https://www.zotrack.com/blog/spreadsheet-vs-leave-software-breaking-points-10-20-30) / [Peepel](https://peepel.io/en/resources/peepel-vs-excel) | 2026-01-24 / 2026-10-06 | 2026-12-16 | low — secondary, vendor |
| [14] | ACM Queue experiment: low-code ~3× more productive, range 3–10×; read via search index (403) | [ACM Queue](https://queue.acm.org/doi/full/10.1145/3631183) | 2023-10-31 | 2026-12-16 | medium — peer-reviewed, caveated |
| [15] | US median software developer wage $135,980/yr; $64.44/hr combined developer/QA | [US Bureau of Labor Statistics](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) | 2026-11-30 | 2026-12-16 | high — government |
| [16] | Exclaimer claims 71% of in-house tools abandoned; two-thirds spend $20k–$100k a year on maintenance | [Exclaimer](https://exclaimer.com/blog/reversibility-curve-build-vs-buy/) | 2026-05-01 | 2026-12-16 | low — vendor claim, no methodology |
| [17] | Retool survey: 55% still rely on home-grown apps; 86% say time on internal tools held or rose | [Retool](https://retool.com/blog/state-of-internal-tools-2023) | 2023-05-01 | 2026-12-16 | medium — vendor claim, self-selected |
| [18] | Power Apps Premium $20/user/mo; per-app $10; Basic rights included with select Microsoft 365 licenses | [Microsoft](https://www.microsoft.com/licensing/guidance/Power-Platform) | undated | 2026-12-16 | medium — vendor claim |
| [19] | $5 Power Apps per-app SKU ended for new customers 2026-01-02 | [Microsoft](https://www.microsoft.com/en-us/licensing/news/power-app-per-app-end-of-sale) | 2026-01-14 | 2026-12-16 | high — official notice |
| [20] | AppSheet pricing tiers; Core included in most Google Workspace editions | [Google](https://about.appsheet.com/pricing/) | undated | 2026-12-16 | medium — vendor claim |

## 11. Staleness map

Freshness windows follow the market pack: pricing and licensing claims were evaluated on a 3-month
bar; practice, audit and behavior evidence on 24 months; wage and GTM benchmarks on 12 months; the
peer-reviewed method on 36 months and secondary vendor blogs on 12 months. Undated vendor pages
are dated from their access date (2026-12-16) as a conservative proxy.

Current secondary vendor blog [13] combines two posts that remain within their 12-month window
(re-check by 24 January 2027 for Zotrack and 6 October 2027 for Peepel). Among pricing and
licensing claims, the earliest valid re-checks are [3] by 7 March 2027 and the other current
pricing/licensing sources [1]–[2], [4]–[8], [18], [20] by 16 March 2027 (current non-pricing
sources re-check May 2027 [16], November 2027 [15], 2027 [11], August 2028 [9] and December 2028
[10]). Already past their windows at the date of this report (2026-12-16):
[14] (method, re-check October 2026 — just past its 36-month window), [17] (survey, re-check May
2024 — stale), [19] (SKU notice, re-check April 2026 — stale on the 3-month licensing bar) and [12] (audit, re-check February
2017 — stale, though retained as independent evidence of the failure mode). Re-run Refresh or
Deepen when prices or licenses change, or when the organization confirms its incumbent platform
and Microsoft 365 entitlement.
