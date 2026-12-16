---
title: Employee Leave Management — Opportunity (Synthetic Pilot)
template: opportunity
version: 1.3.0
status: final
created: 2026-12-16
updated: 2026-12-16
view: offer
mode: step-by-step
sources:
  - ../../../docs/pdlc-wizard.md
  - ../../../AGENTS.md
  - ../../README.md
  - ../research-leave-management-alternatives/research-leave-management-alternatives.md
---

# Employee Leave Management — Opportunity (Synthetic Pilot)

## Table of Contents

- [Problem](#problem)
- [Who has it](#who-has-it)
- [How big](#how-big)
- [Alternatives](#alternatives)
- [Why us](#why-us)
- [Why now](#why-now)
- [Success measures](#success-measures)
- [Critical success factors](#critical-success-factors)
- [Recommendation](#recommendation)

## Problem

Leave requests are administered by hand. A request arrives by email, is forwarded to whoever
holds the record, and is then re-keyed into a spreadsheet that several people edit. The selected
primary recurring administrative burden lands on the HR administrator who chases the approval,
re-keys the entry and reconciles the duplicate copies.

**[ASSUMPTION: no measured evidence exists yet.]** This is the premise the pilot evaluates, not
a finding. The pilot owner confirmed that no support ticket, time log, error count or interview
supports the claim. What would confirm it: HR time logs showing recurring weekly hours on leave
administration, a count of corrected or re-keyed records, and a queue of requests older than the
agreed approval SLA. What would kill it: HR spending under ~100 hours a year on leave
administration **and** recording fewer than three corrections a month. Both conditions holding
together mean the problem is too small to justify work; either condition holding alone requires
reassessment before a trial proceeds (see [Success measures](#success-measures)).

Improving approval transparency is a stated goal of the organization but was **not** selected as
the dominant pain; it is recorded as secondary and unmeasured. A solution is deliberately absent
from this section.

## Who has it

**HR administration staff** is the **selected primary affected stakeholder** — the person or small
team who own the leave spreadsheet and absorb the central chasing, re-keying and reconciliation.
They are reachable through the HR function and are the group that would notice immediately if the
current central handling disappeared, because keeping the balance record reconciled would remain
theirs to do another way.

Line managers and employees also participate in submitting, reviewing and approving requests;
their existing administrative effort is **unmeasured rather than established to be absent**, and
they were not selected as the primary affected stakeholder for sizing the `400 h/year` HR premise.
**They must not become unreported cost-bearers of a shifted burden.** A change that cuts HR hours
by pushing chasing, re-entry or approval effort onto managers or employees would not be a net
improvement; [Success measures](#success-measures) therefore records baseline and follow-up
measures of manager approval effort and employee request and re-submission effort.

**[ASSUMPTION: the synthetic organization has at least one dedicated HR administrator.]** The
headcount and the number of administrators are fixed in the next section.

### Stakeholder roles and decision rights (role-based; no real person named)

| Role | Interest and decision right |
|---|---|
| HR process owner | Runs the leave process and trial logs; proposes the SLA; owns day-to-day controls |
| HR lead | Accountable sign-off for measurement reports, SLA, baseline validity and trial decisions |
| Finance | Validates cost evidence and threshold arithmetic; confirms staff-time value is not cash |
| Budget owner | Approves any cash spend or committed staff time; holds the budget boundary |
| Small IT team / Microsoft 365 tenant and licensing owner | Confirms Power Apps entitlement, manages controlled-record storage, backup, access and revocation |
| Data-protection / legal owner | Confirms lawful basis, minimization, retention/deletion, consultation and subject-access handling in the applicable jurisdiction |
| Employee representatives (if applicable) | Consulted on approval monitoring and absence-record changes as required in the jurisdiction |
| Independent validator (Finance, or a role outside the leave process that does not decide the window) | Verifies baseline completeness and re-times a sample of requests |
| Internal audit or Finance (sampling) | Performs or witnesses the six-month adjustment audit with redacted evidence |

Roles are synthetic proposals. Titles and any consultation or approval requirements are to be
confirmed by the organization and recorded as dependencies, not assumed.

## How big

All figures below are **synthetic pilot inputs agreed by the pilot owner on 2026-12-16**. None is
measured; none comes from a real organization, dataset or vendor.

| Step | Calculation | Result |
|---|---|---|
| Headcount | synthetic input | 120 employees |
| Leave requests per employee per year | synthetic input | 8 |
| Leave requests per year | 120 × 8 | 960 |
| Administration minutes per request | synthetic input, **end-to-end average including chasing, re-keying and reconciliation** | 25 min |
| Administration hours per year | 960 × 25 ÷ 60 | 400 h |
| Weekly equivalent | 400 ÷ **[ASSUMPTION: 46 working weeks per year, synthetic]** | ≈ 8.7 h/week |
| Capacity equivalent | 400 ÷ **[ASSUMPTION: 1,600 productive hours per FTE per year, synthetic]** | ≈ 0.25 FTE |
| Cost per year | 400 h × **[ASSUMPTION: €45/h fully loaded, accepted as fictional]** | €18,000 |
| Correction rate (diagnostic only) | **[ASSUMPTION: 12% of requests require a correction; synthetic, not measured; no error count or support ticket exists]** | 12% |
| Corrections per year and month | 960 × 12% = ≈115/year; ÷ 12 | ≈ 10/month |
| Annualization for threshold | total measured baseline hours × (46 ÷ measured baseline weeks), where weeks = 4 or the extended baseline up to 8 | annual equivalent before applying ~100 h/year |
| Annualized corrections | corrections counted in baseline × (46 ÷ measured baseline weeks) ÷ 12 | monthly equivalent before applying <3/month |
| No-build threshold | agreed synthetic threshold (both conditions) | ~100 h/year **and** fewer than 3 corrections/month |

**Definition of a correction [ASSUMPTION: proposed operational definition for the baseline].** A
correction is a leave request whose recorded data had to be changed after initial entry, a
re-keyed or resubmitted request, or an approval returned for rework. The count is per request over
the measured baseline period (4 weeks, or up to 8 if extended) and is annualized using the row
above; the same definition is used in any later measurement.

The agreed no-build threshold is exceeded on both synthetic counts: the current handling consumes
about a quarter of a full-time administrator and €18,000 a year in synthetic staff value (4× the
~100 h/year bar), and the 12% corrections diagnostic implies about 115 corrected requests a year
(~10 a month), above the fewer-than-3-a-month bar. The 12% correction rate is a synthetic
diagnostic assumption, not a measured error count. On this evidence the problem is large enough to
be worth an initiative — **the size of the problem does not by itself justify building software**,
and nothing above selects a solution.

€18,000 is the **cost of staff time already being spent**, not a cash saving released by fixing
the process. A 25% reduction in administration time recovers time, not budget; only a headcount or
recharge decision turns it into money. Any alternative is therefore compared on total cost —
implementation, subscription, integration, maintenance and residual administrative effort — not
against €18,000 as if it were available to spend.

**Correction, 2026-12-16.** An earlier revision of this section reported 448 h and €20,160 by
adding 48 h of rework (12% of requests × 25 min) to the 400 h base. That double-counted the
correction work: the 25-minute input is an end-to-end average over all requests and therefore
already includes it. The 12% rework rate is retained only as a diagnostic of where the time goes.
The corrected figures are 400 h and €18,000; the threshold conclusion is unchanged.

Sensitivity: halving headcount or halving minutes per request would each still clear the
threshold; both falling by more than half would not.

## Alternatives

Today the organization has one way of coping: email → forward to the spreadsheet owner → re-key
into a shared spreadsheet edited by several people. Approvals live in mailboxes, the balance lives
in the sheet, and nothing automatically reconciles the two. No other alternative or incumbent
HR/payroll leave module is currently in use, and whether the incumbent platform offers a leave
module or tier upgrade remains unknown.

The six alternatives below were researched in a native `bmad-deep-recon` run. Full evidence, source
list and cost model:
[`../research-leave-management-alternatives/research-leave-management-alternatives.md`](../research-leave-management-alternatives/research-leave-management-alternatives.md).
Rendered briefing (self-contained HTML):
[`../research-leave-management-alternatives/research-briefing.html`](../research-leave-management-alternatives/research-briefing.html).
All figures are synthetic-model outputs, not quotes; vendor prices are unverified vendor claims.
Only the named vendor subscription lines come from published list prices; every implementation,
integration, maintenance and residual-effort figure is a synthetic assumption. USD prices are
converted at **[ASSUMPTION: €1 = US$1.08, synthetic; not a verified market rate]** and rounded to
the nearest €10. Vendor pricing was read on 2026-12-16; re-check Vacation Tracker pricing by
2027-03-07 and other pricing and licensing claims by 2027-03-16. The $5 Power Apps per-app SKU
ended for new customers on 2026-01-02. Derivations are in section 5 of the research report:
implementation at €600/person-day, maintenance at 20% of implementation person-days per year,
and residual effort at €45/h, with formulas shown below and alongside each cost figure.

| Alternative | Steady-state annual cost (synthetic model) | Where it falls short |
|---|---|---|
| No-build / status quo (accept and monitor) | €18,000 staff-time value; no cash spend | Accept-and-monitor is a legitimate leadership choice: controls unchanged and residual audit risk explicitly accepted by the budget owner, with annual re-test. Manual errors and weak audit trail (two independent government audits); exceeds the synthetic ~100 h/year threshold |
| Process-only fix: one owned record, change history, approval SLA, monthly reconciliation sign-off | ≈ €11,160 steady; ≈ €12,960 in year 1 (assumed 40% reduction). Range: €18,360 at 0%, €14,760 at 20%, €11,160 at 40%; matches no-build at ≈2% reduction. Control work (reconciliation, SLA reporting, adjustment log) is **[ASSUMPTION: included inside the 240 h residual; unmeasured]** | Only works with the controls in place; no public evidence that an SLA alone cuts hours; assumed 40% time reduction is unverified; bundles three changes so a failed result cannot attribute which component failed |
| Dedicated leave tool | €12,030–€14,250 steady; €15,630–€17,850 in year 1 (assumed 50% reduction) | Vendor claims; setup fees unpublished; at 50% reduction costs €870–€3,090/yr more than process-only at its assumed 40% (€11,160). Beats that benchmark only if it removes ≈55–67% of hours by tier; if process-only achieves only 20% (€14,760), a dedicated tool at 50% already wins and its break-even falls to ≈35–47%. Integration to the incumbent is API/CSV, not native |
| Incumbent HR add-on (software rows assumed 50% reduction) | Module or tier upgrade: quote-only, price unpublished. If a second HR platform is needed (BambooHR Core): ≈ €23,870 steady; ≈ €32,870 in year 1 | No leave module is currently used on the incumbent platform, and module-upgrade availability and price remain unknown. No vendor reviewed sells leave as a bolt-on to another system's payroll. Second-platform subscription (€13,670) is 2.8–5.1× the dedicated-tool subscriptions (€2,670–€4,890); steady-state total (€23,870) is 1.7–2.0× dedicated totals (€12,030–€14,250) because the residual-effort assumption is the same |
| Low-code (assumed 50% reduction) | ≈ €10,440 steady / €20,640 year 1 at the assumed 50% reduction and **only if** existing Microsoft 365 licenses cover Power Apps for all 120 users. If not: ≈ €23,770 / €33,970 via AppSheet Core (assumes unverified Google Workspace coverage) or Power Apps per-app. If Power Apps Premium is required for all 120 users: ≈ €37,110 steady / ≈ €47,310 year 1 (subscription ≈ €26,670/yr, unbudgeted). At 40% reduction, covered low-code is ≈ €12,240 and no longer undercuts process-only | License coverage is unresolved and not assumed; build effort is a synthetic estimate from lab experiments; maintenance unmeasured; small IT team has limited capacity and its time is not free |
| Bespoke internal build (assumed 50% reduction) | ≈ €12,600 steady; ≈ €33,600 in year 1 | Third-highest year-one cost modeled once the Power Apps Premium case is included (behind Premium low-code ≈ €47,310 and AppSheet Core/per-app ≈ €33,970); no benchmark retrieved in this run (public data stops at lab scale); maintenance burden and limited IT capacity at 120 employees |

**Derivation check (synthetic).** Process-only steady state = €360 maintenance (20% × 3
person-days × €600) + 240 h × €45 = **€11,160**; year 1 adds €1,800 implementation (3 days ×
€600) = **€12,960**. At 0% reduction the same model is €360 + 400 h × €45 = **€18,360**; at 20%,
€360 + 320 h × €45 = **€14,760**. Dedicated steady state = €360 maintenance + €2,670–€4,890
subscription + 200 h × €45 = **€12,030–€14,250**; year 1 adds €1,800 implementation + €1,800
integration = **€15,630–€17,850**. All software options (dedicated, second platform, low-code and
bespoke) use the same assumed 50% reduction in residual admin hours (200 h); process-only uses
40% (240 h). All non-subscription inputs are synthetic assumptions, not quotes, and must be
recomputed from the validated baseline before any decision. Because subscription cost is fixed
while residual effort scales with baseline hours, the break-even percentages below hold at the
400 h premise only.

**What the comparison shows.** The alternatives are not "not enough" in an absolute sense — the
comparison turns on unknowns rather than on vendor prices: how much administrative time a
process-only change actually removes (assumed 40%, unmeasured), whether the organization already
holds Microsoft 365 licenses that cover Power Apps for all 120 users (unresolved), whether the
incumbent HR/payroll platform has a leave module or tier upgrade (unknown; must be asked), and
whether the small IT team has capacity to build and maintain low-code (limited; time not free).
Under the stated assumptions the process-only fix is the cheapest credible option that does not
rest on an unverified license fact when it delivers close to the assumed 40% reduction.
Low-code could undercut process-only in steady state only if existing Microsoft 365 licenses are
confirmed to cover Power Apps and it achieves the same assumed 50% reduction (≈ €10,440 at the
400 h premise; at 40% it is ≈ €12,240 and does not undercut process-only); if Premium is required
it costs ≈ €37,110, the most expensive steady-state option modeled. A dedicated tool at published
prices is the only priced software option that does not rest on an unverified platform entitlement.

**Break-even depends on the process-only result, not only on the tool.** The 55–67% hurdle is
conditional: it is what a dedicated tool must remove to beat process-only **if process-only
achieves the assumed 40% reduction (€11,160)**. If process-only achieves only 20% (€14,760), a
dedicated tool at the assumed 50% reduction (€12,030–€14,250) already costs less; at the 400 h
premise the tool's hurdle falls to roughly 35–47% removed depending on tier. These two ranges are
400 h values only: for validated baseline hours H and process-only reduction r, a tool with
annual subscription S needs roughly x = r + S ÷ (€45 × H) removed to match, with the same €360
maintenance on both sides, so a different baseline changes the hurdle. If process-only achieves
0%, its steady
state is €18,360 — above today's no-build €18,000 — and it has consumed €1,800 of implementation
effort. The ranking turns on the measured baseline hours and measured reductions, which do not
exist yet. Process-only is a bundle of record control, SLA and reconciliation; a failed trial
cannot show which component failed, so the trial logs separate activity time to support
high-level component attribution.

**Options not priced in this run.** Outsourced or managed leave administration (for example a
payroll bureau or BPO service) was not researched in this run and is recorded as an alternative
for later Options evaluation, not silently excluded; no quote or coverage claim is made here. A
no-build "accept and monitor" decision is also a legitimate leadership option, with residual
audit risk explicitly accepted by the budget owner.

**What the research could not establish.** No implementation duration for a 120-employee
organization was published by any vendor; no setup or migration fee was published; leave-balance
history migration is undocumented; and no vendor's audit-trail claim was independently verified
against the year-end balance requirement.

**A dedicated tool beats process-only only above the break-even line.** At the assumed 50% hours
reduction a dedicated tool costs €870–€3,090/yr more than process-only at its assumed 40%
reduction; if process-only cuts only 20% of hours, process-only itself costs ≈ €14,760/yr and is
more expensive than any dedicated tool at 50%. The 55–67% hurdle is not a property of the tool
alone.

## Why us

**HR owns the leave process and can change it without procurement.** That is the specific
advantage: the group carrying the cost controls how the work is done, so a process-only change can
be tried without software procurement, vendor selection or an IT project. A trial still needs the
budget owner's written authorization for any committed time or cash and the safety prerequisites,
but no capital request, external vendor selection or software procurement case is required before
testing the lowest-cost alternative. This is an
organizational advantage, not a technical one, and another organization could copy it; it is not a
durable moat.

What the organization does **not** have is an in-house build advantage. The small IT team has
limited development and maintenance capacity and its time is not free or unlimited, so custom
software is not a strength to lean on. Microsoft 365 is available, but whether the existing
licenses cover Power Apps for all 120 users is unresolved. The advantage justifies trying the
controlled process-only change first; it does not justify building software.

## Why now

**[ASSUMPTION: headcount is about 120 and has grown; no headcount history was supplied, and the
threshold crossing is unverified until the baseline is measured.]** On the synthetic inputs 120
employees imply 960 requests a year at 25 minutes each: 400 hours a year, about 8.7 hours a week
or 0.25 FTE, roughly four times the agreed ~100 h/year no-build threshold. At the same
per-employee rates the ~100 h/year bar alone would be met at around 30 employees, so if the
premise holds the trigger is growth rather than a new technology or a vendor deadline. The
baseline validation required in [Success measures](#success-measures) is what confirms or
removes this trigger.

The research retrieved no external trigger or deadline that forces a purchase now, so the timing
is organizational. That argues for using the moment to trial the low-cost controlled process-only
change while volume is large enough to matter, not for rushing into software. Timing would be
killed by a measured baseline meeting both no-build conditions (annualized below ~100 h/year
**and** fewer than three corrections a month); either condition alone triggers reassessment
before the trial.

## Success measures

**Settled 2026-12-16** from the pilot owner's custom answer. All figures and periods below are
synthetic assumptions; no baseline has been measured. These definitions apply to the process-only
trial, not to any software decision.

### Measurement definitions and rules
**[ASSUMPTION: synthetic proposal, to be confirmed in the trial plan]**

- **Baseline gate, representativeness and validation.** The baseline window measures the current
  process before any process change, but its logs record real request references, dates and leave
  types; therefore the baseline may not start until the baseline-applicable safety prerequisites
  are evidenced and recorded (personal-data sign-off and minimization, role-based access and
  custody/backup/restore for the measurement evidence, signed SLA, and written budget-owner
  authorization/cap). Cut-over and opening-balance reconciliation apply after baseline validation,
  before go-live of the controlled leave record. Measure the actual baseline over four consecutive
  normal working weeks (avoid holiday or peak periods, or record a representativeness adjustment)
  before implementing any process change; do not start the trial on the 400 h/year premise. If the logs are incomplete, invalid, or cover too few requests to count
  confidently, extend the baseline by up to four weeks. If still invalid or unmeasurable, the
  trial does not start and the HR lead with Finance reassesses and records the decision. The
  independent validator is Finance, or a role outside the leave process that does not decide the
  window's PASS/FAIL; the validator verifies baseline log completeness and re-times a random
  sample of at least 30 requests per window (or every request if fewer than 30 occur). A
  discrepancy of more than 10% between re-timed and self-reported minutes invalidates the window,
  which becomes inconclusive and is re-run. The HR process owner does not validate their own
  baseline.
- **Period and windows.** A four-week validated baseline (up to eight weeks if extended), then
  four-week follow-up windows at 3 and 6 months after the trial starts. Exclude the first two
  weeks after implementation as stabilization. The 3-month window is a checkpoint that can
  trigger investigation or adjustment; a missing or invalid 3-month checkpoint alone triggers
  investigation (it is inconclusive at checkpoint level) but does not make the overall outcome
  inconclusive while the 6-month window remains valid. The 6-month window decides PASS or FAIL. If the 3- and 6-month results disagree, the 6-month window governs. Only a missing or
  invalid 6-month deciding window makes the outcome inconclusive; re-run that window once within
  four weeks, and if it remains unavailable or invalid the outcome is inconclusive and reassessed
  by the HR lead with Finance. Any process change affecting measured hours or approvals restarts
  the affected window, or is deferred until after the 6-month window; if a restarted SLA window is
  shorter than six months at the planned endpoint, extend the trial until six months of SLA
  observation are complete or declare SLA inconclusive — never judge on a partial window. Every
  change is logged with its reason and date. SLA and adjustment checks run monthly. Authorization
  covers roughly eight to nine months from authorization to decision (baseline up to eight weeks,
  implementation, 6-month follow-up and a possible four-week re-run); the end date is recorded in
  the authorization, and any extension needs written HR lead and budget-owner confirmation.
- **Like-for-like efficiency vs. actual total annual hours, and uncertainty.** Distinguish two
  metrics so volume changes are never confused with efficiency gains:
  1. **Normalized administrative effort per request** — `efficiency reduction = 1 − [follow-up total minutes per request ÷ baseline total minutes per request]`, where `total minutes per request = request-specific minutes per request + periodic-work minutes normalized to the window's request count`. This metric measures per-request process efficiency (not total annual hours removed when request volume changes) and **governs the primary trial `≥40%` PASS / `<20%` FAIL / `20% to <40%` INCONCLUSIVE criterion**, agreed in the trial plan before the baseline with no post-hoc choice of aggregation.
  2. **Actual annualized total administrative hours and staff-time value** — `annualized hours = total measured window hours × (46 ÷ measured weeks)` and `annualized staff-time value = annualized hours × €45`. This metric **governs the pre-trial no-build threshold (`~100 h/year` alongside `<3` annualized corrections/month), the steady-state cost target and validated no-build cost baseline, and any later Options/break-even comparison**. Both metrics and the request count are reported together for every window. Periodic work is recorded separately and also annualized using `46 ÷ measured weeks` and compared by category; annual-only tasks are reported separately and are not allowed to decide a four-week window alone. Where baseline and follow-up windows fall in different leave seasons, report the seasonal difference and repeat a season-matched window before reaching a verdict if needed. Report measurement uncertainty; if the plausible range spans the 20% or 40% boundary, treat the window as inconclusive and investigate.
- **Owner and segregation of duties.** The HR process owner owns the logs and reports and
  proposes the SLA; the HR lead signs off each measurement report and owns trial decisions;
  Finance validates cost evidence; the independent validator performs the re-time sample and must
  not decide that window's PASS/FAIL (Finance validates when the HR lead decides). The person
  recording an adjustment, approving it and reconciling it must be different roles or people; no
  self-approval.
- **Evidence and custody.** Per-request time log for request-specific work only (request
  reference, date, minutes, activity: chasing, re-keying, request-specific exception handling,
  other); a separate periodic-work log (monthly reconciliation and sign-off, SLA reporting,
  annual/year-end balance work) with dates and minutes, never entered in the per-request log,
  included in total hours and annualized for comparison; request timestamps (received, decided);
  adjustment log with reason, approver and source record; signed monthly reconciliations; vendor
  invoices or quotes; Finance validation sheet; re-time sample results. The validator checks that
  total activity minutes equal the reported total and that no task is entered twice. Audit
  sampling uses redacted records. The HR process owner maintains the evidence; the HR lead is
  accountable custodian; evidence is held in an access-controlled HR location, not personal
  mailboxes or devices. Retention covers the trial and annual review and for the period set by
  the data-protection/legal owner (unresolved dependency). Lost or incomplete evidence makes the
  affected window inconclusive; an inconclusive
  3-month checkpoint triggers investigation, while only an invalid 6-month deciding window makes
  the overall outcome inconclusive. Exact retention periods and legal requirements are not
  invented here.

| Criterion | Definition | Pass | Fail or inconclusive | Period, owner and evidence |
|---|---|---|---|---|
| HR administrative hours (primary — normalized per-request effort) | Reduction in **normalized administrative effort per request** (`1 − [follow-up total minutes per request ÷ baseline total minutes per request]`, request-specific plus periodic work normalized to window requests) against the validated baseline. **Governs the trial efficiency verdict** (`≥40%` / `<20%`); actual annualized total hours (`measured hours × 46 ÷ measured weeks`) and request count are reported alongside it, while total annual hours and staff-time value govern the no-build threshold and steady-state cost criterion below | ≥40% reduction in normalized administrative effort per request | **Fail:** <20% reduction in normalized effort per request. **Inconclusive:** 20% to <40%, or uncertainty range spanning a boundary — HR process owner investigates with Finance, and HR lead with Finance and budget owner record the decision within 10 working days | 4-week validated baseline (up to 8 if extended); 4-week follow-ups at 3 and 6 months; 6-month window decides. HR process owner; HR lead sign-off; independent validator (not the window decision-maker) re-times sample. Time logs, calculation sheet, signed baseline validation, re-time sample |
| Balance adjustment traceability | Every leave balance adjustment can be traced to a reason, approver and source record. **Unexplained** means missing any of reason, approver or source record, or an approver without authority confirmed by the HR lead; adjudicated by the HR lead with Finance. If zero adjustments occur, the reconciliation must evidence that none occurred and the sample review must verify the log state | All adjustments traceable; zero unexplained adjustments; log exercised or verified unused | **Fail:** any unexplained adjustment, or a missed monthly reconciliation/sign-off not recovered before the next month's reconciliation | Monthly reconciliation plus 6-month audit. HR process owner maintains; HR lead signs off; Finance/internal audit samples redacted records. Adjustment log, signed reconciliations, sample audit |
| SLA attainment | Share of leave approvals completed within the agreed SLA. The SLA is proposed by the HR process owner, approved and recorded in writing by the HR lead before the baseline, and states a maximum approval duration in working days. Baseline attainment is recorded against the same SLA. The trial does not start until the SLA is signed; any SLA change after trial start restarts the SLA observation window. The 6-month window aggregate is the counting base: each request is counted once at window end by its then-current status — decided within SLA is in numerator and denominator; decided after exceeding SLA is a miss in the denominator; still open beyond SLA at window end is a miss in the denominator; still open within the SLA duration at window end is excluded from the denominator and reported separately; withdrawn or cancelled requests are excluded and reported. Monthly reports are snapshot only and are never summed. A zero-approval single month is reported as not applicable (`N/A`) in that monthly snapshot only. **A zero-denominator (or `N/A`) 6-month deciding window does not automatically satisfy or waive the SLA criterion: it makes the SLA criterion and overall trial classification `INCONCLUSIVE` unless sufficient alternative evidence (such as an explicitly agreed observation extension until approvals are counted, recorded in writing by the HR lead with Finance and budget owner) is established.** Any month below 95% triggers documented remediation. If measured baseline attainment already meets 95%, the HR lead reassesses the SLA after baseline validation and before trial start, recording the outcome: either tighten the working-day duration before trial start and re-score the baseline request timestamps against the tightened SLA (so baseline and trial still share the same SLA without restarting a trial window), or record the SLA as a guardrail metric reported separately rather than evidence of improvement; failure below 95% still fails | ≥95% of counted requests within SLA across a non-zero six-month aggregate window (or explicitly agreed alternative evidence) | **Fail:** <95% over the aggregate window. **Inconclusive:** zero-denominator / `N/A` 6-month deciding window (unless sufficient alternative evidence is explicitly agreed in writing), missing timestamps or unrecorded SLA, or an SLA window restarted after trial start and shorter than six months at the planned endpoint unless the trial is extended | Monthly snapshot reporting and 6-month aggregate. HR process owner; HR lead sign-off. Request timestamps, signed SLA, monthly SLA report, window count sheet |
| Cost target (provisional — actual annualized hours and staff-time value) | Validated steady-state annual cost of the process-only change (`actual annual maintenance + annual cash + actual annualized follow-up total hours × €45`, where `actual annualized hours = measured follow-up hours × 46 ÷ measured weeks`) against the validated-baseline formula: **€360 + (validated annual baseline hours × 0.60 × €45)**. **Governs total annual resource-cost evaluation** (distinct from normalized per-request efficiency when request volume changes). At the synthetic 400 h premise this is €11,160; worked examples **[ASSUMPTION: illustrative]**: 250 h → €7,110; 600 h → €16,560. The validated no-build baseline is validated annual baseline hours × €45 (€18,000 at 400 h). Recompute the target, no-build baseline and break-even from the validated baseline before any cost comparison; €11,160 remains the provisional reference target, not a fixed value detached from the baseline | At or below the formula target **and** below the validated no-build baseline | **Fail:** validated steady-state cost above the validated no-build baseline — stop. **Inconclusive / reassess:** above the formula target but at or below the no-build baseline — HR lead with Finance reassesses within 10 working days | 6 months, then annually. Finance validates with HR; budget owner approves spend. Invoices, quotes, time logs, Finance validation sheet, written reassessment note |

**Cost rules.** The formula target covers steady state after year one and excludes the one-off
€1,800 implementation cost (3 person-days × €600) and any one-off integration cost; year-one cost
is reported separately (= steady state + one-off costs; €12,960 at the synthetic 400 h/40% case)
and assessed against budget approval, not counted as a steady-state target failure. Finance
records actual maintenance, any cash, and actual annualized follow-up hours (`measured hours × 46 ÷ measured weeks`) against the assumed €360 maintenance, €0 cash, and baseline request volume before
applying the precedence rules. Only when annualized request volume, €360 maintenance, and €0 cash
all remain unchanged is the steady-state cost formula algebraically identical to the 40%
normalized per-request effort bar (in that constant-volume case a cost PASS merely restates the
efficiency result); whenever request volume, maintenance, or cash changes (for example, rising
request volume keeping actual annual hours high despite lower minutes per request), the cost
criterion independently evaluates actual total annual hours and staff-time value. Any
validated steady-state cost above the formula target triggers reassessment even if normalized per-request effort passes ≥40%; a
validated steady-state cost above the validated no-build baseline is a FAIL and stop; a normalized per-request effort
FAIL (<20%) overrides any cost PASS (for example, a cost drop caused solely by lower request volume). The HR lead with Finance owns the reassessment, records the
decision (continue, adjust, stop, or refer to Options) in a written reassessment note within 10
working days, and any further spend needs budget-owner approval. All model figures are synthetic
staff-time values, not cash available to spend.

**Secondary effort-transfer and adoption measures.** To ensure the change does not merely move
the work, the trial records baseline and follow-up: manager time per approval (log or sampled
survey), employee time per request and re-submission rate, and adoption. Baseline adoption is
not applicable because the new route does not yet exist; adoption is first measured in the
3-month follow-up and tracked to the 6-month window. A material increase in manager or employee
effort, or falling adoption between the 3- and 6-month windows (or below the trial-plan minimum),
blocks **PASS** (classified as inconclusive unless the trial plan sets a hard FAIL threshold): the
HR process owner investigates with Finance, and the HR lead with Finance and the budget owner
record the decision within 10 working days. The threshold for "material" and any hard FAIL bar are
proposed in the trial plan. HR process owner collects; independent validator samples. An HR-hours
PASS alone does not establish a net organizational benefit.

**High-level component attribution.** Trial logs split time by activity (chasing, re-keying,
request-specific exception handling, periodic reconciliation, other) and track record-control
errors, SLA latency, reconciliation adjustments and total hours. The trial measures the
process-only bundle; a failure cannot by itself isolate which component failed, and the
component diagnostics are a trial-plan obligation.

**No-build threshold (retained; separate from the trial criteria).** The original threshold is
~100 h/year **and** fewer than 3 corrections/month. Apply it to the validated baseline before
implementing the trial, not to the trial's results. Annualize using the measured baseline weeks
(4, or up to 8 if extended): **annual hours = measured baseline hours × (46 ÷ measured weeks)**
and **monthly corrections = corrections counted in the baseline × (46 ÷ measured weeks) ÷ 12**,
using the definitions in [How big](#how-big). A single condition holding is not enough to
declare no-build; both conditions are required for no-build, and either condition alone triggers
mandatory reassessment before the trial. The HR
lead with Finance owns the decision and records it in a written reassessment note within 10
working days of baseline validation **[ASSUMPTION: proposed operating rule]**; the independent
validator confirms the counts.

| Annualized baseline hours | Annualized corrections/month | Decision before the trial |
|---|---|---|
| > 100 | ≥ 3 | Threshold not met: trial may proceed only after explicit approval and the safety prerequisites in [Critical success factors](#critical-success-factors) |
| > 100 | < 3 | One condition met: mandatory reassessment by HR lead with Finance before the trial proceeds; investigate whether corrections are under-recorded; record the decision |
| ≤ 100 | ≥ 3 | One condition met: mandatory reassessment by HR lead with Finance before the trial proceeds; investigate data integrity and error handling; record the decision |
| ≤ 100 | < 3 | Both conditions met: no-build — do not proceed; HR lead with Finance records the no-build decision |

This threshold is distinct from the trial's PASS/FAIL/INCONCLUSIVE criteria: ≥40% is the trial's
pass bar, <20% its fail bar, and 20% to <40% is inconclusive and triggers investigation and
reassessment.

**Outcome handling.** PASS requires all four criteria to pass (including non-zero 6-month SLA
attainment ≥95% or explicitly agreed alternative evidence) and no material increase in
manager or employee effort or material adoption decline. On PASS, the HR lead with Finance and
the budget owner record a decision within 10 working days of the 6-month report: adopt the
process-only change permanently, continue monitoring to the annual review, or refer to Options
for comparison; PASS still authorizes no purchase or build. On a trial FAIL (`<20%` normalized
per-request effort reduction, unexplained adjustment, SLA below 95%, or validated steady-state
cost above the validated no-build baseline), or on an inconclusive result (including 20% to
`<40%` normalized per-request effort reduction, validated steady-state cost above the formula
target but at or below the no-build baseline, zero-denominator/`N/A` 6-month SLA deciding window
without explicitly agreed alternative evidence, missing/invalid 6-month deciding window,
boundary-spanning uncertainty, or material effort transfer or adoption decline), the HR process
owner investigates with Finance where needed and the HR lead with Finance and the budget owner
record a decision within 10 working days of the 6-month report whether to discontinue, investigate
further, adjust the process, or evaluate software in a later Options phase. A zero-denominator or
`N/A` SLA deciding window never satisfies the SLA criterion automatically, and material effort
transfer or adoption decline blocks PASS (inconclusive unless the trial plan sets a hard FAIL bar)
and cannot be recorded as PASS.

**Software bar (only if a software decision is later considered).** The percentages here are
computed at the 400 h synthetic premise and must be re-derived as an absolute comparison for
validated baseline hours H (formula above). If process-only achieves the assumed 40% reduction at
400 h (€11,160), a dedicated tool must remove ≈55–67% of hours depending on tier to beat it; if
process-only achieves only 20% (€14,760), a dedicated tool at 50% reduction already costs less
and its hurdle at 400 h falls to ≈35–47%. Low-code is considered only with confirmed Microsoft
365 Power Apps coverage for all 120 users, costed IT time, and a written quote; its ≈ €10,440
steady-state figure assumes the same 50% reduction (at 40% it is ≈ €12,240 and does not undercut
process-only); if Power Apps Premium is required, steady state is ≈ €37,110 and year one
≈ €47,310, including an ≈ €26,670/yr subscription that is not budgeted. This is not a criterion
for the process-only trial.

No revenue measure applies: the pilot is internal-only and the organization does not sell or
release this capability.

## Critical success factors

**Settled 2026-12-16.** What must be true or built; the measured baseline is the top risk.

| Factor | True today? | Risk or check |
|---|---|---|
| HR owns the process and can change it without procurement | Yes (synthetic assumption, pilot owner) | The enabling condition for the process-only option |
| One controlled leave record: owned, protected structure, change history, access roles, adjustment log, monthly reconciliation with named sign-off | No — must be built | Without it, process-only does not satisfy the year-end balance and audit-trail need the two government audits expose. Must include backup/restore, version history, year-end snapshot and rollback (see safety constraints) |
| Published approval SLA, signed before baseline | No — must be built | SLA is established HR practice, but there is no evidence in this run that an SLA alone cuts hours; if measured baseline attainment is already ≥95%, HR lead tightens the duration before trial start (re-scoring baseline timestamps) or records the SLA as a guardrail metric |
| Measured baseline of administrative hours, independently verified | No — 400 h/yr is a synthetic premise | **Top risk:** every break-even figure and threshold decision depends on this measurement. Baseline must be validated by someone outside the leave process |
| Data protection, access control, backup/restore and cash authority prerequisites met before the baseline window (for measurement logs and spend) and before controlled-record go-live (including cut-over reconciliation) | No — dependencies unresolved | Mandatory safety constraints below; no real request data enters the baseline or controlled record and no spend is committed until each stage's prerequisites are confirmed and evidenced |
| Manager and employee adoption; no effort transferred to them | Not established | Secondary effort and adoption measures must show the change does not shift the burden; material increase or adoption decline blocks PASS (inconclusive unless the trial plan sets a hard FAIL bar) and requires a recorded decision within 10 working days |
| Named budget owner and written cash/staff-time authority for the trial | Not established | Synthetic €1,800 implementation + €360/yr are not an approved budget; any real cash or committed HR/IT time needs approval |
| Incumbent HR/payroll platform's leave-module or tier-upgrade availability and price | Unknown | Must be asked before any software recommendation (pilot owner answer 2C); quote-only in all sources reviewed |
| Microsoft 365 license coverage: Power Apps for all 120 users with required connectors, storage, security and functionality | Unknown | Microsoft 365 availability is not entitlement (pilot owner answer 1A); must be confirmed before the low-code cost is treated as real. Premium would add ≈ €26,670/yr subscription |
| Small IT team capacity if low-code or bespoke is pursued | Not established — capacity is limited and time is not free or unlimited | Named IT time must be committed or the low-code/bespoke options are not viable |
| Budget and procurement route for any software, plus leave-balance history migration | Unknown | Vendors publish no setup or migration fees or balance-history migration path |

### Mandatory safety constraints (Discovery level)

The synthetic Discovery artifact itself contains no real employee, organization or dataset and no
live service; personal-data and data-loss risk to real people therefore does not arise from its
contents. The constraints below belong to the real-world process it proposes. They record risks,
preliminary control objectives, roles, decision constraints and unresolved dependencies only; no
permission matrix, backup configuration, retention period or legal determination is invented
here. Detailed resolution is a downstream obligation recorded in the register after this table.

**Data loss.** *Risk:* one controlled leave record concentrates 120 employees' balances and audit
evidence; corruption or loss could be worse than today's copies. *Objectives and constraints:*
version/change history retained; verified backup with tested restore; year-end balance snapshot;
documented rollback to a verified copy with the controlled record read-only and balances
reconciled if the trial stops or fails; opening balances loaded, reconciled to the source
spreadsheet and signed off before the controlled record is used, with a pre-conversion snapshot
retained; evidence custodian, storage location and retention period recorded; lost evidence makes
the affected window inconclusive. No real request data enters the baseline logs until personal-data sign-off, access control and
backup/custody for the measurement evidence are evidenced; no real leave data enters the
controlled record at trial go-live until the cut-over check, controlled-record restore test,
rollback runbook and access controls are evidenced. *Roles:* HR process
owner performs and maintains the record; IT/tenant owner provides storage, backup, restore and
version capability; HR lead is accountable and signs off opening balances; independent validator
checks evidence. *Dependency and downstream obligation:* approved managed storage/backup
capability and retention period are unknown; Design/trial plan must define the cut-over
reconciliation and pre-conversion snapshot; Requirements/Design must define backup, restore test,
version retention, snapshot and rollback runbook; IT/HR lead; evidence is a documented restore
test for measurement storage before baseline and a signed opening-balance reconciliation plus
controlled-record restore test before trial go-live.

**Money.** *Risk:* staff time treated as free; unbudgeted spend; if Power Apps Premium is
required, subscription is ≈ €26,670/yr (steady ≈ €37,110, year one ≈ €47,310); vendor setup and
migration prices unpublished; €18,000 is the value of staff time already spent, not cash available
to spend. *Objectives and constraints:* no cash spend, purchase or committed HR/IT time without
written budget-owner approval; cash and staff-time value tracked separately; the trial has a named
budget owner and written cap before it starts. **[ASSUMPTION: the modeled €1,800 implementation
plus €360/yr maintenance are synthetic cost estimates, not an approved budget; a proposed trial
cap would cover only authorized cash and named HR/IT time.]** Any software spend follows a later
approval; Finance validates costs; no staff-time value is reported as cash saved. *Roles:* budget
owner approves; Finance validates; HR lead requests; IT estimates its time. *Dependency and
downstream obligation:* actual budget limits, approval thresholds and organizational financial
policies are unknown and not invented; trial plan/Requirements must record the budget envelope,
written approval and cost tracking; budget owner with Finance; evidence is written approval and
actuals.

**Personal data.** *Risk:* real leave records (dates, leave type, adjustment reasons) can reveal
health or family status and may be special-category data; a consolidated record increases
exposure. No real employee information is introduced in this pilot. *Objectives and constraints:*
the data-protection/legal owner confirms lawful basis and any required assessment or consultation
before real data is processed; minimize fields to leave type, dates, approval and balance; store
leave type at the minimum granularity and coarsen or separately restrict special-category leave
types; no diagnosis, medical evidence or supporting documents in the shared record; purpose
limitation;
need-to-know access; redacted audit samples; retention/deletion and subject-access routing set
before the trial; no export outside HR; no vendor access without approval. Jurisdiction-specific
legal rules and retention periods are not invented. *Roles:* data-protection/legal owner is
accountable for the legal determination and retention rule; HR process owner applies
minimization; IT implements retention and access; HR lead owns operational compliance. *Dependency
and downstream obligation:* jurisdiction, lawful basis, retention periods and employee/works-council
consultation requirements are unknown; Requirements (before any trial with real data) must record
permitted fields, retention/deletion rule, subject-access route, redaction rule and written
data-protection/legal confirmation; accountable role data-protection/legal owner; evidence is the
written sign-off or assessment.

**Access control.** *Risk:* the diagnosed failure is several people editing one shared file;
centralizing records can widen access, permit self-approval or leave leavers with visibility.
*Objectives and constraints:* least privilege and need-to-know; role-based access (record owner
edit; approver read and approve; employee own records only; auditor/validator read-only
redacted); segregation of duties so recorder, approver and reconciler are different people; no
shared credentials; access granted and revoked through the HR leavers process within one working
day **[ASSUMPTION: proposed operating rule]**; access changes logged; vendor access limited.
No real employee records enter the record until roles, access review and revocation are
implemented and tested. *Roles:* HR lead approves access; IT/tenant owner implements, revokes and
logs; HR process owner defines roles; Finance or internal audit reviews. *Dependency and downstream
obligation:* current identity, Microsoft 365, HR and payroll permission capabilities are unknown;
Requirements/Design must define the role model, permission matrix, joiner/mover/leaver revocation
workflow, access review and logging; IT with HR lead; evidence is the approved role model and
pre-trial access test.

### Downstream obligations register

| Obligation | Phase due | Proposed accountable role | Required evidence |
|---|---|---|---|
| Personal-data lawful basis, minimization, special-category leave-type granularity/coarsening, retention/deletion, subject access, redaction, consultation | Requirements, before baseline or any real data | Data-protection/legal owner with HR lead | Written sign-off or assessment |
| Cut-over and opening-balance reconciliation to source, pre-conversion snapshot and sign-off | Design/trial plan, before controlled-record go-live (after baseline validation) | HR process owner with HR lead; IT/tenant owner | Reconciled opening balances and signed cut-over check |
| Access role model, permission matrix, revocation workflow, access logging | Requirements/Design: measurement-log access before baseline; controlled-record access before trial go-live | IT/tenant owner with HR lead | Approved role model and pre-baseline / pre-trial access tests |
| Backup, restore test, version-history retention, year-end snapshot, rollback runbook | Requirements/Design: evidence-storage backup/restore before baseline; controlled-record backup/restore and rollback runbook before trial go-live | IT/tenant owner with HR lead | Documented restore tests and runbook |
| Cash/staff-time authority, trial cap, budget tracking | Trial plan, before baseline or any spend | Budget owner with Finance | Written approval and actual cost record |
| SLA text, maximum working-day duration and approval | Before baseline | HR lead | Signed SLA |
| Independent re-time sample, uncertainty/seasonality method, secondary effort measures, component diagnostics | Trial plan | HR process owner with Finance/independent validator | Signed measurement procedure and sample results |
| Evidence custody, storage location and retention period | Requirements/trial plan, before baseline or any real data | HR lead with data-protection/legal owner | Custody and retention record |
| Incumbent leave-module quote, Microsoft 365/Power Apps entitlement, vendor setup/migration quotes, IT capacity | Options/Requirements, before any software decision | Budget owner, HR lead, IT/tenant owner | Written quotes, license confirmation, named IT time |
| Outsourced/managed leave services evaluation | Options | HR lead with budget owner | Options assessment |
| Trial authorization and end-of-trial decision record | Before trial and at 6-month report | HR lead with Finance and budget owner | Written authorization and decision note |

## Recommendation

**Settled 2026-12-16 as a provisional Discovery recommendation.** It is not authorization to
implement the process change and not a Requirements or delivery decision. Research completion is
not independent reviewer acceptance or explicit user approval; the research remains provisional
Discovery evidence, and its unresolved vendor claims and licensing assumptions stay visible.

**Go is a recommendation for authorization, not authorization itself: investigate and pilot
controlled process improvements first. No-go on purchasing or developing software now.** The
request to the HR lead, with the budget owner for any spend, is to authorize a time-boxed
process-only trial ending at the 6-month decision window against the criteria in
[Success measures](#success-measures); the authorization is a written decision record stating
the expected end date. The end-to-end period is roughly eight to nine months from authorization
to decision (baseline up to eight weeks, implementation, the six-month follow-up window and a
possible four-week re-run); a re-run extension requires written HR lead and budget-owner
confirmation. No trial activity starts without that explicit approval and the safety
prerequisites below. Under the synthetic cost model and the public evidence reviewed,
process-only at the assumed 40% reduction is the cheapest credible option that does not rest on
an unverified license fact: ≈ €11,160/yr steady state (€12,960 in year 1) against €18,000 for
no-build. Its range is €18,360 at 0% (above no-build), €14,760 at 20%, and €11,160 at 40%; it
matches no-build at ≈2% reduction. Each dedicated tool costs €12,030–€14,250/yr at the assumed
50% reduction; at the 400 h premise it beats process-only if the tool removes roughly 55–67% when
process-only achieves 40%, but only ≈35–47% if process-only achieves 20%. A second HR platform
(BambooHR Core) is ≈ €23,870/yr; a bespoke build is €12,600 steady state but €33,600 in year one
with no benchmark retrieved in this run behind its estimate. Low-code could undercut process-only
(≈ €10,440/yr at the same assumed 50% reduction; ≈ €12,240 at 40%) only with confirmed Microsoft
365 Power Apps coverage; if Power Apps Premium is required it rises to ≈ €37,110/yr steady and
≈ €47,310 in year one, including a ≈ €26,670/yr unbudgeted subscription. All vendor prices remain
unverified vendor claims and all non-subscription figures are synthetic assumptions.

**Safety and authorization preconditions.** Before the baseline window starts or any real
employee data is processed in measurement logs, the baseline-applicable controls across the four
safety categories in [Critical success factors](#critical-success-factors) must be evidenced:
lawful-basis/retention confirmation, minimization and special-category handling (personal data);
role-based access and custody/backup/restore for the measurement logs (access control and data
loss); signed SLA; and written budget-owner approval with a cash/staff-time cap (money). Before
trial go-live on the single controlled record (after baseline validation), controlled-record
access controls, segregation of duties, backup/restore test, version history, year-end snapshot,
opening-balance cut-over reconciliation with pre-conversion snapshot, and rollback runbook must
be evidenced. No purchase, build or process change is authorized by this document. Two independent
government audits (College Station 2025, King County 2015) show manual leave administration
failing on accuracy and audit trail without controls — a gap the process-only change can supply;
no independent evidence establishes product benefit. The trial also measures manager and employee
effort so the change does not simply transfer the burden to them. If material conditions change
(incumbent platform, Microsoft 365 entitlement or baseline), measurement pauses and the HR lead
with Finance records a reassessment.

**Before any software decision, resolve:** the incumbent HR/payroll platform's leave module or
tier upgrade and price (answer 2C); Microsoft 365/Power Apps license entitlement for all 120 users
(answer 1A); the measured baseline administrative hours; and, if software is still considered,
written quotes covering setup, integration and balance-history migration, named IT capacity for
low-code, and explicit budget approval for any subscription (including the ≈ €26,670/yr Premium
case). Outsourced or managed leave administration is recorded for evaluation in Options; it was
not priced in this run.

**What evidence would change this recommendation:**

- Process-only fails to produce a controlled, auditable record, or a measured trial removes under
  20% of normalized per-request effort (or validated steady-state cost exceeds the validated
  no-build baseline) → HR lead with Finance and budget owner decide within 10 working days whether
  to discontinue, investigate, or evaluate a dedicated tool in Options.
- The trial lands in the inconclusive 20% to <40% normalized-effort band, exceeds the steady-state
  cost formula target without exceeding no-build, has a missing/invalid or zero-denominator/`N/A`
  6-month deciding window (without explicitly agreed alternative evidence), boundary-spanning
  uncertainty, or shows material manager/employee effort transfer or adoption decline → HR process
  owner investigates with Finance, and the HR lead with Finance and the budget owner record a
  decision within 10 working days on whether to continue, adapt, discontinue or evaluate Options.
- The incumbent offers a modestly priced leave module or tier upgrade → evaluate that quote first.
- Microsoft confirms existing licenses cover Power Apps and the IT team commits named capacity →
  re-run the comparison at the same reduction assumption; low-code at ≈ €10,440/yr (assumed 50%
  reduction) could beat process-only, but ≈ €37,110/yr if Premium is required, and at 40% it is
  ≈ €12,240.
- A dedicated-tool quote plus measured hours show it beats process-only above the applicable
  break-even (at the 400 h premise ≈55–67% if process-only achieves 40%, or ≈35–47% if it
  achieves 20%; recompute for validated baseline hours) with acceptable setup and migration costs
  → an Option may compare it.
- Measured baseline meets both no-build conditions (~100 h/yr annualized and fewer than three
  corrections a month annualized) → the problem is too small; no-go on the initiative.

**Confidence:** moderate on the direction (process-only first); low on the assumed 40% reduction
and all cost figures, which are synthetic assumptions rather than quotes or measurements.

**Status:** provisional Discovery recommendation, not authorization to implement. Independent
review and explicit user approval are required before Discovery is finalized or advanced to
Requirements; no purchase, build or process change is authorized by this document.
