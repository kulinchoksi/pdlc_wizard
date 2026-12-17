---
title: "Employee Leave Management — Initiative PRD (Synthetic Pilot)"
template: prd
label: "Initiative PRD"
version: 1.7.0
status: draft
created: 2026-12-17
updated: 2026-12-18
sources:
  - ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
  - ../phase-1-to-2-requirements-handoff-2026-12-16.md
  - ../reviews/phase-1-discovery-approval-2026-12-16.md
  - ../research-leave-management-alternatives/research-leave-management-alternatives.md
  - ../research-leave-management-alternatives/claims.md
---

# Employee Leave Management — Initiative PRD (Synthetic Pilot)

## Table of Contents

- [Problem and users](#problem-and-users)
- [Journeys](#journeys)
- [Scope and non-goals](#scope-and-non-goals)
- [OKRs](#okrs)
- [Invariants](#invariants)
- [Shared nouns and seams](#shared-nouns-and-seams)
- [Capabilities Matrix](#capabilities-matrix)
- [Epic map](#epic-map)
- [Deferred decisions and risks](#deferred-decisions-and-risks)

## Problem and users
<!-- open -->

This PRD sets the requirements baseline for the leave-administration change Discovery approved. It builds on the [Opportunity](../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md) and the [Phase 1 to 2 handoff](../phase-1-to-2-requirements-handoff-2026-12-16.md); those hold the evidence, research and cost model.

Leave requests are administered by hand. A request arrives by email, is forwarded to the record holder, and is re-keyed into a shared spreadsheet that several people edit. Approvals live in mailboxes, balances in the sheet, and nothing reconciles the two.

**HR administration staff are the primary affected stakeholder**: the people who chase the approval, re-key the entry and reconcile the duplicate copies, and the group that would notice immediately if the central handling disappeared. The sizing is a synthetic, unmeasured premise: 120 employees, 8 requests each a year, 25 minutes per request, 400 hours a year, €18,000 of staff-time value. That is the value of time already spent, not cash. No baseline exists; the first slice measures one. The premise clears the no-build threshold fourfold, so a trial is worth running, not proof that it is.

The initiative also serves the HR process owner, HR lead, Finance, budget owner, IT/tenant owner, data-protection/legal owner and an independent validator. Managers and employees participate and must not become cost-bearers of a shifted burden. Nine Discovery obligations (OQ-1 to OQ-8 and OQ-11) and the four safety categories bind every slice as cumulative gates; OQ-9 and OQ-10 bind only a definitive Options recommendation. Legal sign-off alone authorises no real-data processing.

## Journeys
<!-- open -->

| UJ | Person | Starts with | Gets | Steps and carrying epic |
|---|---|---|---|---|
| UJ-1 — Request leave | Employee | An absence need | A decision within the SLA and a balance that reflects it | Submit, receive the decision, see the balance (E02) |
| UJ-2 — Decide | Line manager | A pending request | A recorded decision with a timestamp | Read, decide and record the decision and its timestamp; the SLA clock is measured in E03 |
| UJ-3 — Administer | HR administrator (primary affected stakeholder) | A decided request | A reconciled balance and a traceable adjustment | Chase approvals and record requests, adjustments (with reason, approver and source) or reconciliations across separated recording, approval and reconciliation roles/people with self-approval unconditionally prohibited (INV-21, INV-24) (E02) |
| UJ-4 — Verify | Independent validator | A measurement window | A validated window and a written decision | Re-time the sample and confirm validity without joining the decision panel (E01 baseline, E03 follow-up); the HR lead with Finance and the budget owner record the decision (INV-54, INV-65) |

## Scope and non-goals
<!-- open -->

**In now.** The requirements baseline: four capabilities with observable acceptance conditions, binary invariants, measurement and decision rules, and the nine trial-binding Discovery obligations as binding gates; OQ-9 and OQ-10 apply only to definitive Options recommendations. The controlled process-only change is the validation vehicle, not a selected solution.

**Synthetic boundary.** This PRD and every artifact, fixture, template, sample, test and review in this repository are synthetic and hold no real employee, organization or dataset; INV-37 binds that class unconditionally. The requirements describe a hypothetical future operational trial whose records — baseline logs, timestamps, reconciliations, the controlled leave record and the evidence store — would exist only under separate written authorization, the four safety categories and the pre-baseline and pre-go-live gates in §Epic map. This pilot authorizes no real-data processing, and nothing here may be read as authorization to process real data.

**Later.** Epic-level acceptance criteria and atomic EARS requirements belong to Epic Inception; formal epic creation is unauthorized (OQ-13). Options may run a preliminary evaluation of the dedicated tool, low-code, incumbent module, bespoke build and outsourced service after a validated baseline and recomputed comparison. A definitive procurement or implementation recommendation requires OQ-9 and OQ-10 evidence: written quotes, licence confirmation and named IT time. Missing business-value ranking or vendor quotations do not block a preliminary Options evaluation.

**Never.** An external product release or revenue measure; real employee data in any pilot artifact or test, without exception; a purchase, build or process implementation authorised by this document or by a PASS verdict; software requirements written to fill a template; a change to a finalized Discovery artifact; an invented approval, legal conclusion, budget limit or operational fact; a business-value ranking of capabilities.

## OKRs
<!-- open -->

**Objective 1 — Administrative effort falls without moving the work onto managers or employees.**

| OKR | Key result and measure | Today | Passable | Good | Excellent | How measured, when read | Epics |
|---|---|---|---|---|---|---|---|
| OKR-1 | Normalized effort per request: 1 − (follow-up total minutes per request ÷ baseline total minutes per request), where total minutes = request-specific + periodic work normalized to window requests | Unmeasured; synthetic 25 minutes per request, 400 hours a year | ≥40% reduction | — | — | Baseline, three- and six-month windows; six-month decides (§Measurement definitions) | E01, E03 |
| OKR-2 | Manager minutes per approval (log or sampled survey), employee minutes per request, re-submission rate | Unmeasured | No material increase; material threshold and any hard FAIL bar fixed before baseline (INV-52) | — | — | Baseline and both follow-ups; HR process owner collects; independent validator samples | E01, E03 |
| OKR-3 | Adoption: share of eligible requests handled through the approved route (§Measurement definitions) | Not applicable; the route does not exist | At or above pre-approved trial-plan minimum and no decline from three to six months (INV-33, INV-52) | — | — | At three and six months; missing comparative evidence blocks PASS unless adequate alternative evidence was explicitly approved under a pre-established rule without overriding a measured decline (INV-33) | E01, E02, E03 |

**Objective 2 — The record is accurate for year-end balances and audit, and the cost is known.**

| OKR | Key result and measure | Today | Passable | Good | Excellent | How measured, when read | Epics |
|---|---|---|---|---|---|---|---|
| OKR-4 | SLA attainment over a non-zero six-month aggregate | Unmeasured; SLA not signed | ≥95% of counted requests within SLA | — | — | Six-month aggregate; baseline ≥95% requires recorded tightened SLA or guardrail mode (no improvement credit; <95% remains FAIL) (INV-42; §Decision model) | E01, E03 |
| OKR-5 | Validated steady-state cost: actual annual maintenance + actual annual cash + annualized follow-up hours × €45 | Synthetic €18,000 no-build premise; €360 maintenance and €0 cash are assumptions, not an approved budget | At or below the formula target €360 + (validated annual baseline hours × 0.60 × €45) and strictly below the validated no-build baseline | — | — | Six months, then annually against recomputed target (INV-50); Finance validation sheet; one-off costs separate | E01, E03 |
| OKR-6 | Record integrity: unexplained adjustments and unrecovered missed monthly reconciliations over the six-month window | Unmeasured; 12% correction rate is a synthetic diagnostic only | Zero unexplained adjustments; every monthly reconciliation signed before the next; adjustment log exercised or verified unused | — | — | Monthly reconciliation sign-off; six-month audit sample of redacted records | E02, E03 |

A dash (`—`) means not established. Discovery fixes one bar per criterion and forbids invented targets, so every Good and Excellent band is unset (OQ-12). OKR-1, OKR-4 (or guardrail under INV-42), OKR-5 and OKR-6 are the mandatory criteria; OKR-2 and OKR-3 are the counter-metric guards, keeping OKR-5 honest against dropped control work.

### Measurement definitions

Discovery §Success measures holds the full procedure. These rules are authoritative here and cited, not repeated, elsewhere.

- **Effort units.** Total minutes per request = request-specific minutes + periodic-work minutes normalized to the window's request count; duplicate activity entries count zero (INV-55). Periodic work (monthly reconciliation and sign-off, SLA reporting, year-end balance work) is logged separately, never in the per-request log and never omitted from the effort measure; annual-only tasks are reported separately and cannot decide a four-week window alone.
- **Annualization.** Annualized hours = measured window hours × (46 ÷ measured weeks); staff-time value = annualized hours × €45; annualized monthly corrections = corrections counted in the window × (46 ÷ measured weeks) ÷ 12. Measured weeks are 4, or up to 8 for an extended baseline.
- **Correction.** A leave request whose recorded data had to be changed after initial entry, a re-keyed or resubmitted request, or an approval returned for rework, counted per request over the measured period.
- **Counting unit and timestamps.** Every eligible counted request carries a received timestamp, and a decided timestamp only where a decision has occurred; an open overdue request at window end lacks a decided timestamp legitimately and counts as an SLA miss using the evaluation timestamp and open status (not missing evidence), whereas missing required timestamps remain evidence defects. The SLA clock starts at receipt, not manager assignment, using the working-day calendar and timezone fixed in the signed procedure (OQ-7). Each request is counted once at window end by status: decided within SLA (numerator and denominator), decided after SLA or open beyond SLA (miss in denominator), open within SLA or withdrawn/cancelled (excluded, reported separately); duplicates count once and remain a correction. Monthly snapshots are never summed; a zero-approval month is N/A in that snapshot only.
- **Window anchors.** Baseline: four consecutive normal working weeks before implementation, extended by up to four weeks when invalid or too thin. Follow-ups: four-week windows at three and six months after the go-live milestone, the first two weeks after implementation excluded as stabilization. The six-month window decides.
- **Uncertainty and zero denominators.** Every quantitative criterion reports applicable uncertainty evidence as a closed plausible interval without inventing ranges, statistical methods or numerical targets (INV-78). Using each criterion's existing thresholds as outcome regions, a valid closed interval passes/clears only when the entire interval lies in the passing region, fails when the entire interval lies in a failure region (effort `<20%`, SLA `<95%`, six-month cost `>baseline`, or approved hard-FAIL breach), and is otherwise inconclusive/reassessed before numerical classification (INV-56); for effort reduction, `[15%, 20%]`, `[20%, 25%]` and `[35%, 40%]` are inconclusive, while `[40%, 45%]` is PASS. Zero baseline minutes/request, zero requests in a window, zero six-month SLA denominator, or lost/invalid evidence makes the affected criterion/window inconclusive, never PASS (INV-9, INV-34).
- **Adoption and effort transfer.** Adoption is the share of eligible requests (requests within trial scope) handled through the solution-neutral, process-defined route (one controlled record, required timestamps captured, scheduled reconciliation current) at window end, measured at three and six months; manager minutes/approval, employee minutes/request and re-submission rate are measured at baseline and both follow-ups. Before baseline collection, the HR lead with Finance approves—subject to applicable authorizations—the route definition, eligible scope, observation point, adoption minimum, measurement method, material effort threshold, any hard-FAIL threshold and any pre-established rule for approving alternative comparative evidence (OQ-7, INV-52). Missing comparative evidence blocks PASS unless adequate alternative evidence explicitly approved under that pre-established rule establishes the required comparison; alternative evidence cannot override a measured decline.

### Decision model and precedence

PASS requires all four mandatory criteria (OKR-1, OKR-4, OKR-5, OKR-6) satisfied on valid evidence—or, when OKR-4 is a guardrail under INV-42, OKR-1, OKR-5 and OKR-6 satisfied plus the guardrail satisfied (≥95%, or approved alternative evidence on zero-denominator/N/A only; no improvement credit; <95% remains FAIL)—with neither counter-metric guard blocking (OKR-2, OKR-3) and no safety blocker. OQ-16 mandatory failure precedence governs in both modes. PASS authorises no purchase or build.

| Criterion | PASS | FAIL | INCONCLUSIVE or reassess |
|---|---|---|---|
| Normalized effort (OKR-1) | Entire valid closed interval ≥40% | Entire valid closed interval <20% | Interval in 20% to <40% or spanning multiple regions (`[15%, 20%]`, `[20%, 25%]`, `[35%, 40%]`); zero or unavailable denominator |
| Adjustment integrity (OKR-6) | All adjustments traceable; zero unexplained; log exercised or verified unused | Any unexplained adjustment (missing reason, approver, source or INV-24 authority), or unrecovered missed reconciliation including final month | Missing/invalid log; unverified unused log (INV-9) |
| SLA (OKR-4) | Entire valid closed interval ≥95% over non-zero six-month aggregate (criterion, or guardrail with no improvement credit under INV-42) | Entire valid closed interval <95% (normal or guardrail mode); alternative evidence never overrides a measured miss | Zero-denominator/N/A window without approved alternative evidence (both modes); missing required timestamps or unrecorded SLA; uncertainty spanning 95%; restarted window under six months unless extended |
| Steady-state cost (OKR-5) | Entire valid closed interval ≤ formula target and strictly below validated no-build baseline | Entire valid closed interval above validated no-build baseline at six-month assessment — FAIL and stop | Above target and ≤ baseline, equal to baseline, or interval spanning target/baseline — reassess within 10 working days |
| Counter-metric guard (OKR-2, OKR-3; INV-32, INV-33) | Entire valid intervals show no material effort rise, adoption ≥ minimum and no three-to-six-month decline | Only when entire valid interval establishes breach of an approved hard-FAIL threshold (INV-51) | Material effort rise, below-minimum or declining adoption, missing comparative evidence without pre-established approved alternative evidence establishing comparison, or boundary-spanning interval blocks PASS (inconclusive unless hard FAIL breached) |

**SLA remediation and alternative evidence.** Any month below 95% triggers HR-process-owner remediation re-measured in the next monthly snapshot; only the six-month aggregate decides. Under INV-42, baseline attainment ≥95% requires recording before trial start either a tightened SLA (with baseline timestamps re-scored) or guardrail mode (per the table above). Approved alternative evidence—a written HR lead, Finance and budget-owner agreement stating sufficiency, bounded duration and continued observation—applies only to a zero-denominator/N/A six-month window and never overrides a measured miss (INV-34).

**Cost boundaries.** OKR-5 sums actual annual maintenance, actual annual cash and annualized follow-up hours × €45 (€360 and €0 are assumptions, not budget). At six months, valid cost above the validated no-build baseline fails and stops (INV-48); equal to baseline or above target but ≤ baseline is inconclusive and reassessed within 10 working days by HR lead with Finance (distinct from validation), recording outcome (continue, adjust, discontinue or refer to Options), owner and deadline, with further spend needing budget-owner approval (INV-50). At three months, adverse cost triggers early-intervention (INV-57) without final classification. Annual review recomputes the target and reassesses under INV-50 on the same terms.

**Baseline and no-build.** Baseline measurement/extension follows INV-43 to INV-45 and §Measurement definitions; baseline SLA ≥95% triggers INV-42 before trial start. Both no-build conditions holding stops the initiative (INV-31); one holding—or uncertainty spanning a condition—requires HR lead with Finance to reassess and record outcome, owner and deadline before trial start (INV-47).

### Safety prerequisites and response (OQ-17)

A mandatory safety prerequisite is any invariant in the category row below, together with the gate-table entries that cite it. The four categories are cumulative at every gate; legal sign-off alone authorises no real-data processing, and pilot artifacts remain synthetic-only (INV-37).

| Category | Mandatory prerequisites | Authorizing owner | Verifying role |
|---|---|---|---|
| Data loss and recovery | INV-1 to INV-9, INV-74 | HR lead | IT/tenant owner for restore tests; independent validator |
| Money and financial exposure | INV-10 to INV-12, INV-38 to INV-41 | Budget owner | Finance |
| Personal data | INV-13 to INV-19, INV-37, INV-66 | Data-protection/legal owner | HR lead |
| Access control | INV-20 to INV-23, INV-63, INV-64, INV-73 | HR lead for each grant or change (IT/tenant owner implements, logs and revokes) | IT/tenant owner and HR lead run operational review; Finance or internal audit independently verifies review evidence and remediation (never its own access activity) |

INV-69 to INV-72, INV-76 and INV-77 govern immediate suspension, containment, evidence preservation, escalation, impact assessment, stop, resumption and affected windows. The entire trial stops when a lapse is systemic, cannot be contained, endangers personal data, financial assets, authoritative records or access-control integrity, or prevents safe continuation from being demonstrated (INV-71). A safety stop is not a performance classification: HR lead with Finance and budget owner record a disposition within 10 working days (INV-65); resumption requires remediation, category-owner verified restoration, assessment of affected records/measurements, documented owner authorization and any written extension, leaving affected windows inconclusive unless evidenced unaffected (INV-72). Reaching the authorized cap halts additional expenditure or committed staff time without prior written approval of a revised cap (unavailable funding blocking required measurement records that limitation inconclusive unless an independent mandatory FAIL governs); exceeding the cap or unapproved spend is a money safety lapse stopping new commitments until written approval and a recorded revised cap (INV-10, INV-11). Safety violations, unauthorized expenditure, actual budget breaches and independent mandatory stops (INV-31, INV-35, INV-40/41) remain immediately enforceable at every stage; at six months, cost above baseline fails and stops (INV-48). Trial execution and measurement cease at the authorized end date unless a written extension was approved before expiry under INV-41; resumption after expiry requires written reauthorization by the INV-39 signatories (HR lead, Finance and budget owner), which does not retrospectively validate incomplete evidence or permit activity during the expired authorization period. Expiry does not prevent required safety intervention, containment, evidence preservation, reconciliation, reporting or administrative closure under applicable authority. If authorization expires before required measurements or the six-month report are complete without an approved INV-41 extension, incomplete measurement evidence is recorded INCONCLUSIVE under OQ-16 precedence (independently established mandatory failures remain FAIL), and the HR lead with Finance and the budget owner record a written disposition within 10 working days of expiry, even when no six-month report is available (INV-65).

**Precedence and outcomes (OQ-16).** Apply at trial classification: (1) criterion validity and applicability; (2) closed-interval uncertainty before numerical thresholds; (3) mandatory failures on valid, sufficient evidence; (4) if any, record FAIL and retain inconclusive findings; (5) else INCONCLUSIVE if any mandatory criterion (or guardrail SLA lacking approved alternative evidence) is inconclusive or a counter-metric blocks PASS; (6) PASS requires all four mandatory criteria satisfied—or OKR-1, OKR-5 and OKR-6 satisfied plus guardrail OKR-4 satisfied under INV-42—with no counter-metric or safety block. Applies in both normal and guardrail SLA modes. Invalid/insufficient evidence never establishes FAIL, and zero denominators, invalid re-runs, unavailable-funding limitations or authorization expiry never suppress a separately evidenced mandatory FAIL; if authorization expires before required measurements or the six-month report are complete without an approved INV-41 extension, incomplete measurement evidence is recorded INCONCLUSIVE while independently established mandatory failures remain FAIL. Safety intervention is separate. At six months, valid effort <20% after uncertainty overrides any cost PASS and cost above baseline is FAIL and stop (INV-48, INV-49).

**Decision record.** Within 10 working days of six-month close, HR process owner produces the report; the independent validator (distinct from anyone exercising final decision authority—no person validates their own decision) confirms validity (INV-54); within 10 working days of the report, HR lead records classification and, with Finance and budget owner, the decision (INV-65); if authorization expires before required measurements or the six-month report are complete without an approved INV-41 extension, the HR lead with Finance and the budget owner record a written disposition within 10 working days of expiry even when no six-month report is available, and reauthorization under INV-39 does not retrospectively validate incomplete evidence or permit activity during the expired period. Missed deadlines create open decisions blocking adoption and spend. At three months, valid adverse performance (<20% effort or cost above baseline) triggers an early-intervention decision (continue, adjust or stop) without classifying final trial performance; invalid checkpoints are investigated at checkpoint only (INV-57). Season-matched repeats consume the one re-run unless extended in writing (INV-62); material platform, entitlement or baseline changes pause measurement, trigger 10-day reassessment and restart only affected windows (INV-35, INV-75). PASS permits adoption, annual monitoring or Options referral; FAIL/INCONCLUSIVE permits discontinuation, investigation, adjustment or later Options evaluation. Inconclusive is never PASS.

## Invariants
<!-- open -->

Binary rules every slice inherits. Graded thresholds live in the OKRs and are cited, not repeated; the rules below carry pass-or-fail conditions and procedure constants.

- **INV-1 — Single record:** The controlled leave record shall be the only authoritative source of leave balances.
- **INV-2 — Change history:** The controlled leave record shall retain a change history for every request and balance change.
- **INV-3 — Evidence backup and restore:** The IT/tenant owner shall document a backup plan and successful restore test of the evidence storage before baseline collection.
- **INV-4 — Record backup and restore:** The IT/tenant owner shall document a backup plan, version-history retention and successful restore test of the controlled record before go-live.
- **INV-5 — Year-end snapshot:** The HR process owner shall verify year-end snapshot capability before go-live and capture a signed snapshot when due.
- **INV-6 — Opening balances:** The HR lead shall retain the pre-conversion snapshot before cut-over and sign the cut-over check and opening-balance reconciliation to source before controlled-record use.
- **INV-7 — Rollback:** The IT/tenant owner shall document a rollback runbook before go-live.
- **INV-8 — Stop condition:** The HR process owner shall make the controlled record read-only on stop or failure unless containment, recovery, evidence or safety requires otherwise.
- **INV-9 — Lost evidence:** IF evidence is lost or incomplete, THEN the HR lead shall record the affected window as inconclusive.
- **INV-10 — Written authority:** The budget owner shall approve in writing any cash spend or committed HR/IT time before it starts; unapproved spend is a money safety lapse (INV-69).
- **INV-11 — Trial cap:** The budget owner shall record a cash and staff-time cap; reaching it halts further commitments without a revised cap, and exceeding it triggers INV-69.
- **INV-12 — Value is not cash:** The HR lead shall report staff-time value separately from cash spend.
- **INV-13 — Real-data gate:** IF any applicable safety prerequisite is not evidenced, THEN the HR process owner shall keep real employee data out of every log and record.
- **INV-14 — Minimum necessary data:** The HR process owner shall record only the minimum personal data that each approved purpose requires.
- **INV-15 — Special category:** The HR process owner shall coarsen special-category leave types and exclude medical evidence from the shared record.
- **INV-16 — Retention:** The IT/tenant owner shall apply the retention and deletion rule that the data-protection/legal owner sets.
- **INV-17 — Subject access:** The HR process owner shall route every subject-access request to the data-protection/legal owner.
- **INV-18 — Redacted samples:** The independent validator shall use redacted records for audit sampling; internal audit or Finance, distinct from the re-timing validator, performs or witnesses the six-month review.
- **INV-19 — No export:** The HR process owner shall not export leave records outside HR without recorded written HR lead approval.
- **INV-20 — Least privilege:** The IT/tenant owner shall grant or change controlled-record access only on recorded HR lead approval, by role, need-to-know and named person only.
- **INV-21 — Segregation:** The HR process owner shall unconditionally prohibit self-approval and separate recording, approval and reconciliation; no individual may waive this, blocking unmet activity.
- **INV-22 — Revocation:** The IT/tenant owner shall revoke leaver access through the HR leavers process within one working day.
- **INV-23 — Access log:** The IT/tenant owner shall log every access change to the controlled record.
- **INV-24 — Traceable adjustment:** The HR process owner shall keep each adjustment traceable to reason, recorded-authority approver and source; that approver is distinct from recorder, reconciler and validator.
- **INV-25 — Zero unexplained:** The HR lead shall fail the trial for any adjustment lacking reason, approver, source or INV-24 authority, or any unrecovered final-month reconciliation.
- **INV-26 — Monthly reconciliation:** The HR lead shall verify monthly reconciliation readiness before go-live and sign each monthly reconciliation before the next one.
- **INV-27 — SLA first:** The HR lead shall sign the approval SLA that the HR process owner proposes before baseline collection.
- **INV-28 — Baseline first:** The HR lead shall sign the baseline validation record that the independent validator validates before any process change starts.
- **INV-29 — Independent re-time:** The independent validator shall re-time a random sample of at least 30 requests per window, or every request if fewer occur.
- **INV-30 — Discrepancy:** IF re-timed minutes differ by more than 10 percent of the self-reported minutes, THEN the independent validator shall invalidate the window.
- **INV-31 — No-build gate:** IF annualized baseline hours are at most 100 and annualized monthly corrections are below three, THEN the HR lead shall stop the initiative.
- **INV-32 — Effort transfer:** The HR lead shall block PASS if manager or employee effort rises materially.
- **INV-33 — Adoption:** The HR lead shall block PASS on below-minimum adoption, any three-to-six-month decline, or missing comparative evidence lacking pre-established approved alternative evidence.
- **INV-34 — Zero denominator:** The HR lead shall record zero-denominator SLA (normal or guardrail) inconclusive unless approved alternative evidence applies, without suppressing a separately evidenced FAIL.
- **INV-35 — Change log:** The HR process owner shall log each change with its reason and date.
- **INV-36 — Window restart:** IF a process change affects measured hours or approvals, THEN the HR process owner shall restart the affected window or defer the change.
- **INV-37 — Synthetic only:** The HR process owner shall keep every artifact, fixture, template, sample, test and review synthetic without exception; hypothetical operational trial records require separate written authorization.
- **INV-38 — Separate authorization:** The HR lead shall obtain written budget-owner authorization before any purchase, build or process change beyond the authorized trial starts.
- **INV-39 — Trial authorization:** The HR lead, Finance and budget owner shall record written trial authorization with an end date and cap before any trial activity starts.
- **INV-40 — Time-box:** The trial authorization shall state an end date computed from the measurement plan: baseline, implementation, stabilization exclusion, six-month follow-up and one four-week re-run.
- **INV-41 — Extension:** IF the plan exceeds the authorized end date, THEN the HR lead and budget owner shall confirm a written extension before the end date.
- **INV-42 — SLA reassessment:** IF baseline SLA attainment is ≥95%, THEN the HR lead shall record tightened SLA with re-scored baseline timestamps or guardrail mode before trial start.
- **INV-43 — Baseline window:** The HR process owner shall measure four consecutive normal working weeks, avoid holiday or peak periods, or record a representativeness adjustment under the signed procedure.
- **INV-44 — Baseline extension:** IF baseline logs are incomplete, invalid or below the trial-plan minimum, THEN the HR process owner shall extend the baseline by up to four weeks.
- **INV-45 — Baseline unmeasurable:** IF the extended baseline remains invalid or unmeasurable, THEN the HR lead shall block trial start and record a Finance reassessment.
- **INV-46 — Stabilization:** The HR process owner shall exclude the first two weeks after implementation from every follow-up window as stabilization.
- **INV-47 — One-condition reassessment:** IF only one no-build condition is met, THEN the HR lead with Finance shall reassess, record the outcome, owner and deadline before the trial proceeds.
- **INV-48 — Cost stop:** IF validated steady-state cost exceeds the validated no-build baseline at the six-month deciding assessment, THEN the HR lead shall record FAIL and stop.
- **INV-49 — Effort precedence:** IF valid six-month effort reduction is below 20 percent after uncertainty rules, THEN the HR lead shall record FAIL over any cost PASS.
- **INV-50 — Cost reassessment:** IF steady-state cost equals baseline or exceeds target at six-month or annual review, THEN HR lead with Finance shall reassess within 10 working days.
- **INV-51 — Effort-transfer classification:** At six-month trial classification, the HR lead shall record effort-transfer or adoption FAIL only on valid evidence breaching an approved hard-FAIL threshold, otherwise inconclusive.
- **INV-52 — Trial-plan thresholds:** The HR lead with Finance shall approve the material effort threshold, adoption minimum, measurement method and any hard-FAIL bar before baseline under applicable authorizations.
- **INV-53 — Measurement procedure:** The HR process owner shall record the signed measurement procedure, required-timestamp and counting rules, sampling and aggregation before baseline collection.
- **INV-54 — Validator independence:** The independent validator shall be Finance or a role outside the leave process, distinct from window decision-makers; nobody validates their own decision.
- **INV-55 — Evidence arithmetic:** The independent validator shall confirm total activity minutes equal reported totals and no task appears twice; a mismatch makes the window inconclusive.
- **INV-56 — Uncertainty boundary:** IF a criterion's closed uncertainty interval spans multiple outcome regions, THEN the HR lead shall classify it inconclusive before numerical thresholds.
- **INV-57 — Three-month checkpoint:** The HR lead shall investigate invalid three-month checkpoints without invalidating six-month windows and trigger early-intervention decisions on adverse checkpoints without final classification.
- **INV-58 — Six-month governs:** IF the three- and six-month results disagree, THEN the HR lead shall apply the six-month result.
- **INV-59 — Six-month re-run:** IF the six-month deciding window is missing or invalid, THEN the HR process owner shall re-run it once within four weeks.
- **INV-60 — Second six-month failure:** IF the six-month re-run is invalid, THEN the HR lead shall record the evidence inconclusive and reassess with Finance without suppressing a separately evidenced FAIL.
- **INV-61 — SLA restart extension:** IF a restarted SLA window is under six months at endpoint, THEN the HR lead shall extend the trial or declare SLA inconclusive.
- **INV-62 — Seasonal check:** IF baseline and follow-up fall in different leave seasons, THEN the HR process owner shall report the difference and repeat a season-matched window.
- **INV-63 — No shared credentials:** The IT/tenant owner shall prohibit shared credentials for controlled-record access.
- **INV-64 — Vendor access:** The IT/tenant owner shall limit vendor access to the controlled record to written HR lead approval.
- **INV-65 — Post-trial decision:** HR lead with Finance and the budget owner shall record a written decision or disposition within 10 working days of the six-month report or expiry.
- **INV-66 — Legal sign-off:** The HR process owner shall obtain written data-protection/legal sign-off before any real employee data enters a log or record.
- **INV-67 — Adoption prerequisite:** The HR lead shall not record final operational adoption without a recorded PASS.
- **INV-68 — SLA change restart:** IF the SLA changes after baseline scoring, THEN the HR lead shall restart SLA observation and re-score baseline timestamps before trial start, or defer it.
- **INV-69 — Safety lapse:** IF a mandatory safety prerequisite lapses, THEN the HR process owner shall immediately suspend the affected activity.
- **INV-70 — Containment:** IF a mandatory safety prerequisite lapses, THEN the HR process owner shall contain exposure and preserve evidence.
- **INV-71 — Safety stop:** IF a lapse is systemic, uncontainable, endangers personal data, financial assets, authoritative records or access-control integrity, or prevents safe continuation, THEN HR lead shall stop.
- **INV-72 — Safety resumption:** The HR lead shall resume only after remediation, category-owner verified restoration, impact assessment, documented owner authorization and any written extension; affected windows remain inconclusive.
- **INV-73 — Access review:** IT/tenant owner and HR lead shall run operational access reviews and record remediation, while Finance or internal audit independently verifies without self-review.
- **INV-74 — Stop reconciliation:** On stop or failure, the HR process owner shall reconcile balances when safe without blocking containment, recovery or evidence.
- **INV-75 — Material change response:** IF platform, entitlement or baseline changes materially, THEN the HR process owner shall pause measurement, reassess within 10 working days and restart only affected windows.
- **INV-76 — Safety escalation:** IF a mandatory safety prerequisite lapses, THEN the HR process owner shall notify the category owner.
- **INV-77 — Safety impact assessment:** IF a mandatory safety prerequisite lapses, THEN the HR process owner shall assess the impact.
- **INV-78 — Uncertainty reporting:** The HR process owner shall report applicable uncertainty evidence as closed plausible intervals for each quantitative criterion in every measurement report.

Discovery tags as assumptions: role titles and authorities, the one-working-day leaver revocation (INV-22), the ten-working-day decision turnaround and the trial measurement definitions. The trial authorization and trial plan confirm them. Measurement reports shall distinguish established Discovery rules from these synthetic assumptions and from outstanding organizational determinations.

## Shared nouns and seams
<!-- open -->

| Noun | What it is | States | Record held by |
|---|---|---|---|
| Leave request | An employee's dated absence request | Received, decided, withdrawn, expired | Controlled record |
| Leave balance | Entitlement less leave taken and adjustments | Open, adjusted, reconciled, snapshotted | Controlled record |
| Balance adjustment | A correction with reason, approver and source | Proposed, approved, reconciled, audited | Controlled record and adjustment log |
| Approval SLA | The signed maximum approval duration in working days | Proposed, signed, restarted | Signed SLA document |
| Measurement window | A baseline or follow-up period | Planned, collected, validated, inconclusive, decided | Evidence store |
| Evidence record | Time logs, timestamps, reconciliations and samples | Collected, verified, retained, lost | Access-controlled HR location |
| Access role | A named permission set | Granted, changed, revoked | Identity and tenant system |
| Trial authorization | The written decision with cap and end date | Requested, approved, extended, closed | Decision record |

| Seam | What crosses | Owner of the other side |
|---|---|---|
| Source spreadsheet | Opening balances at cut-over | HR process owner |
| Controlled record store | Requests, balances, adjustments, history | IT/tenant owner; platform undecided |
| Identity and tenant | Access grants and revocation | IT/tenant owner |
| HR leavers process | Leaver revocation trigger | HR process owner |
| Incumbent HR and payroll platform | Balance feed; leave module availability unknown | HR lead; platform unknown |
| Data-protection/legal function | Lawful basis, retention, consultation | Data-protection/legal owner |
| Finance and budget process | Approval, cap and cost validation | Budget owner and Finance |

## Capabilities Matrix
<!-- open -->

| ID | Capability | Owning Epics | OKRs Moved |
|---|---|---|---|
| CAP-1 | Controlled leave record: one authoritative record with change history, access roles, restore, year-end snapshot and rollback support (operational) | E02 | OKR-3, OKR-6 |
| CAP-2 | Approval SLA: signed maximum approval duration with required timestamps, attainment measurement and remediation (operational) | E01, E03 | OKR-4 |
| CAP-3 | Balance reconciliation and adjustment control: traceable adjustments, adjustment log, monthly reconciliation readiness, named sign-off and the six-month audit (operational) | E02, E03 | OKR-6 |
| CAP-4 | Measurement and trial governance: validated baseline, independent re-time, window rules, evidence custody and the decision record (governance) | E01, E03 | OKR-1, OKR-2, OKR-3, OKR-5 |

Rows follow dependency and risk order, not business value (OQ-14): CAP-4 and CAP-2 precede baseline collection; CAP-1 and CAP-3 precede go-live. CAP-1 and CAP-3 map to OKR-6 (record integrity); CAP-1 also moves OKR-3 because it delivers the route whose adoption is measured.

| CAP | Capability acceptance condition (verification, not business outcome) | Verification method or evidence | Requirements |
|---|---|---|---|
| CAP-1 | One authoritative record holds each request, decision, balance change and history; only authorised named roles can change it; backup, restore and year-end snapshot capability work; operational access review removes unnecessary access with remediation recorded and independently verified by Finance or internal audit | Access test, operational access-review record and independent verification, restore test, change-history sample, signed opening balances, cut-over check, year-end snapshot capability test | INV-1, INV-2, INV-4 to INV-7, INV-20 to INV-23, INV-63, INV-64, INV-73 |
| CAP-2 | Every eligible counted request carries a received timestamp, and a decision timestamp where decided (open overdue requests count as misses using evaluation timestamp and open status), against a signed SLA; monthly snapshots are reported without summing and the six-month aggregate applies the counting rules | Signed SLA, timestamps, monthly SLA reports, aggregate count sheet | INV-27, INV-34, INV-42, INV-53; §Measurement definitions; OKR-4 |
| CAP-3 | Every adjustment shows reason, approver and source, or the log is verified unused; monthly reconciliation readiness is verified before go-live, then each reconciliation is signed before the next; six-month audit is independent of re-timing | Adjustment log, readiness check, signed reconciliations, redacted audit sample | INV-18, INV-24 to INV-26; OKR-6 |
| CAP-4 | The signed measurement procedure is applied; safety-lapse response runs when triggered; every window is independently checked and classified valid or inconclusive; component diagnostics are reported by activity category; a written decision is recorded within the turnaround | Signed procedure, baseline validation sign-off, re-time sample, window reports, diagnostic report, lapse record, decision note | INV-9, INV-13, INV-28 to INV-30, INV-35, INV-36, INV-39 to INV-62, INV-69 to INV-78, OKR-1 to OKR-6 |

Capability verification, measurement validity and business outcome are separate: capability acceptance confirms controls work (CAP-1/CAP-3 control tests, CAP-2 signed-SLA timestamping, CAP-4 procedure execution and decision recording), while OKR-1 to OKR-6 grade business performance separately; an inconclusive or invalid measurement is never PASS.

## Epic map
<!-- open -->

Provisional and unauthorised: naming a slice creates no container, ticket or epic PRD.

### E01 — Baseline readiness and validated baseline

- **CAP:** CAP-2, CAP-4
- **Delivers:** trial authorization, budget approval, legal sign-off, log access/custody/backup/restore, signed SLA (and INV-42 reassessment if ≥95%), signed measurement procedure, validated baseline and no-build decision.
- **Done when:** every E01 prerequisite in §Gate sequencing is evidenced, the independent validator validates the baseline and HR lead signs baseline validation and no-build decision. The gate table is the authoritative completion test.
- **OKRs:** OKR-1, OKR-2, OKR-3, OKR-4, OKR-5
- **Needs:** nothing; every slice depends on it and the largest risk sits here.
- **Saved for this epic:** time-log fields and categories; sampling/re-time, representativeness and seasonality rules; material effort threshold, adoption minimum, measurement method and any hard FAIL adoption bar, approved before baseline collection.

### E02 — Controlled record and reconciliation at go-live

- **CAP:** CAP-1, CAP-3
- **Delivers:** controlled record with change history, access roles/logging/revocation, backup/retention/restore, year-end snapshot capability, rollback runbook, pre-conversion snapshot, reconciled opening balances/cut-over check, adjustment log and monthly reconciliation readiness.
- **Done when:** opening balances/cut-over check are signed, restore test and rollback runbook documented, year-end snapshot and monthly reconciliation readiness verified, and go-live is reached (first monthly reconciliation signed in E03).
- **OKRs:** OKR-3, OKR-6
- **Needs:** validated baseline, passed no-build gate and go-ahead from E01; every cumulative pre-go-live control evidenced before real data enters the record.
- **Saved for this epic:** permission matrix values; retention and deletion rule; backup schedule; cut-over checklist; monthly reconciliation readiness check, each determined and evidenced before go-live.

### E03 — Trial windows and decision

- **CAP:** CAP-2, CAP-3, CAP-4
- **Delivers:** three- and six-month follow-ups with independent re-time, SLA attainment, adjustment audit, effort-transfer/adoption measures, component diagnostics and 10-working-day written decision.
- **Done when:** first monthly reconciliation is signed after its operating period, six-month report is signed and post-trial decision is recorded.
- **OKRs:** OKR-1 to OKR-6
- **Needs:** the go-live milestone from E02 (not E02 acceptance) and the signed measurement procedure and thresholds fixed in E01.
- **Saved for this epic:** the written decision note and any extension confirmation.

Four capabilities map to three slices: CAP-4 spans both gates; CAP-1 and CAP-3 ship together because a record without reconciliation is not trustworthy. E01 is the provisional logical first slice by dependency order; selection remains OQ-13 and formal epic creation remains unauthorized.

### Gate sequencing

Gates are cumulative; legal sign-off alone authorises no real-data processing, and pilot artifacts and tests remain synthetic-only (INV-37). The nine trial-binding obligations (OQ-1 to OQ-8, OQ-11) gate trial activity; OQ-9 and OQ-10 apply only to a definitive Options recommendation.

| Activity | Prerequisites evidenced before the activity | Obligations |
|---|---|---|
| Baseline collection | Trial authorization with end date and cap; written budget-owner approval for any spend or committed time; data-protection/legal sign-off on lawful basis, minimum necessary data, special-category handling, retention/deletion, subject access, redaction and consultation; measurement-log access roles; evidence custody, backup and restore test; signed SLA; signed measurement procedure, sampling and thresholds; log retention rule | OQ-1, OQ-3, OQ-4, OQ-5, OQ-6, OQ-7, OQ-8, OQ-11 |
| Controlled-record go-live | All baseline prerequisites still evidenced; baseline validated and no-build gate passed; cut-over reconciliation to source with pre-conversion snapshot before cut-over and signed check; role model, permission matrix, unconditional self-approval ban and segregation (INV-21, INV-24), revocation, access logging, no shared credentials, vendor-access rule, operational access-review frequency, remediation owner and independent Finance/internal-audit verification (INV-73); record backup, version retention, restore test, verified year-end snapshot capability and rollback runbook; record retention/deletion rule; monthly reconciliation readiness verified | OQ-1 to OQ-5, OQ-11 |
| Trial execution | Go-live prerequisites evidenced; signed procedure in force; authorization and end date in force; monthly SLA snapshots and reconciliations running | OQ-7, OQ-11 |
| Spending | Written budget-owner approval with cash and staff-time cap before any cash spend or committed HR/IT time; reaching the cap halts further spend or committed time without prior written approval of a revised cap (recording incomplete measurement inconclusive unless an independent mandatory FAIL governs); exceeding the cap or unapproved spend is a money safety lapse (INV-10, INV-11); separate written authorization before any purchase, build or process change beyond the trial (INV-38) | OQ-5, OQ-11 |
| Final operational adoption | Recorded PASS; written post-trial decision by HR lead with Finance and budget owner within 10 working days of the six-month report; applicable controls still evidenced; recurring spend approved and annual review against the recomputed target recorded (INV-50); no purchase or build without a later Options decision and budget approval | OQ-11 |
| No-build stop | Both no-build conditions met on the validated baseline | HR lead with Finance and budget owner record a closure decision, notify the budget owner, dispose of E02 and E03, and record accept-and-monitor residual risk (INV-31); OQ-11 |

## Deferred decisions and risks
<!-- open -->

Status: 1 requirement defined, 2 control specified, 3 evidence available, 4 control verified. No obligation reaches 3 or 4; an invariant or an open question records a requirement, and neither supplies evidence.

| OQ | Obligation and constraint established now | Status | Class | Outstanding determination | Owner | Stage | Evidence | Blocks |
|---|---|---|---|---|---|---|---|---|
| OQ-1 | Personal data: lawful basis, purpose-specific minimum necessary data, special-category handling, retention and deletion, subject access, redaction, consultation, no export (INV-13 to INV-19, INV-66) | 1 | Substantive requirement; operational authorization | Lawful basis; permitted fields and granularity per purpose; retention period; subject-access route; consultation duty | Data-protection/legal owner, HR lead | Requirements and Design; before any real data | Written sign-off; permitted-field and retention rule | Baseline logs; record use |
| OQ-2 | Cut-over and opening-balance reconciliation to source, pre-conversion snapshot, signed cut-over check (INV-6) | 1 | Downstream design; pre-go-live gate | Reconciliation method; source-record identification; cut-over check | HR process owner, HR lead, IT/tenant owner | Design and trial plan; after baseline validation, before go-live | Reconciled balances; signed cut-over check; retained snapshot | Controlled-record go-live |
| OQ-3 | Access role model, permission matrix, HR-lead grant authorization, IT implementation/logging/revocation, segregation without self-approval (unmet segregation blocks activity pending authorized future requirements decision), no shared credentials, vendor access, operational access review and independent Finance/internal-audit verification without self-verification (INV-20 to INV-24, INV-63, INV-64, INV-73) | 1 | Downstream design; pre-baseline and pre-go-live gates | Role definitions; permission values; revocation detail; vendor approval rule; adjustment approver role and authority; access-review frequency, organizational assignments and remediation owner | IT/tenant owner, HR lead; Finance or internal audit (independent verification) | Requirements and Design; measurement-log access before baseline, record access before go-live | Approved role model; access tests; operational access-review record; independent verification of review evidence and remediation | Baseline logs; record use |
| OQ-4 | Backup, restore test, version-history retention, year-end snapshot capability, rollback runbook (INV-2 to INV-7) | 1 | Downstream design; pre-baseline and pre-go-live gates; year-end when due | Backup frequency; version retention; restore-test schedule; snapshot procedure; runbook | IT/tenant owner, HR lead | Requirements and Design; evidence-storage backup/restore before baseline; record backup/restore, snapshot capability and rollback before go-live; signed year-end snapshot when due | Documented backup plan, restore tests, snapshot capability test and runbook; signed year-end snapshot when due | Baseline logs; record use |
| OQ-5 | Cash and staff-time authority, trial cap, budget tracking (INV-10 to INV-12) | 1 | Operational authorization; pre-baseline and pre-spend | Budget owner identity; cap; approval thresholds; tracking method | Budget owner, Finance | Trial plan; before baseline or any spend | Written approval; cap; actual cost record | Baseline; any spend |
| OQ-6 | SLA text, maximum working-day duration, approval; recorded reassessment if baseline attainment is already ≥95% (INV-27, INV-42) | 1 | Substantive requirement; pre-baseline | Duration in working days; signatory; recorded reassessment outcome (tightened duration with re-scored baseline timestamps, or guardrail metric excluded from PASS evidence) | HR lead | Before baseline; reassessment after baseline validation and before trial start | Signed SLA; written reassessment | Baseline; OKR-4 |
| OQ-7 | Independent re-time sample, sampling/aggregation rules, route definition and adoption measure, uncertainty and seasonality method, secondary effort measures, alternative-evidence rules, component diagnostics, material effort threshold, adoption minimum and any hard FAIL adoption bar (INV-29, INV-30, INV-51 to INV-62, INV-78) | 1 | Substantive requirement; trial plan; pre-baseline | Sample procedure; aggregation; uncertainty and seasonality rules; representativeness adjustment method; minimum countable baseline requests; rounding rule; route definition and eligible-request scope; material threshold; adoption minimum and measurement method; hard FAIL bar; diagnostics; SLA alternative-evidence sufficiency and duration; pre-established rule for approving alternative comparative evidence (must establish comparison and never override measured decline) | HR lead, HR process owner, Finance, independent validator | Trial plan; signed and approved before baseline collection under applicable authorizations | Signed measurement procedure; sample results | Baseline collection; trial windows; PASS decision |
| OQ-8 | Evidence custody, storage location, retention period (INV-3, INV-9) | 1 | Downstream design; pre-baseline gate | Custody holder; location; retention period | HR lead, data-protection/legal owner | Requirements and trial plan; before any real data | Custody and retention record | Baseline logs |
| OQ-9 | Incumbent leave-module quote, Microsoft 365/Power Apps entitlement, vendor setup and migration quotes, IT capacity | 1 | Downstream Options evidence | Module availability and price; entitlement; named IT time | Budget owner, HR lead, IT/tenant owner | Options and Requirements; before a definitive software recommendation | Written quotes; licence confirmation; named IT time | Definitive software procurement or implementation recommendation only; not preliminary Options evaluation |
| OQ-10 | Outsourced or managed leave services evaluation | 1 | Downstream Options evidence | Viability and cost | HR lead, budget owner | Options; before a definitive outsourcing recommendation | Preliminary Options assessment; quotes before definitive recommendation | Definitive outsourcing recommendation only; not preliminary Options evaluation |
| OQ-11 | Trial authorization with end date, time-box, cap, post-trial decision record and annual review (INV-10, INV-11, INV-39 to INV-41, INV-50, INV-65, INV-67) | 1 | Operational authorization; pre-baseline and post-trial | Authorization text; end date; cap; post-trial decision; annual-review method | HR lead, Finance, budget owner | Before any trial activity (baseline is trial activity); decision within 10 working days of six-month report; annually thereafter | Written authorization; decision note; annual-review record | Trial activity; final operational adoption |

| OQ | Question | Class | Owner | Needed by | Blocks |
|---|---|---|---|---|---|
| OQ-12 | Good and Excellent bands for OKR-1 to OKR-6 are unset | Native template completeness limitation | Pilot owner | Final template grading | Native template completion and final grading only; not baseline, trial or Options |
| OQ-13 | Epic ownership and first-slice selection are provisional; child epics are unauthorised | Downstream design decision; authorization for epic creation | Product owner | Epic Inception | Epic creation only |
| OQ-14 | Capability order is gate order only; no business-value ranking exists | Optional improvement | HR lead, budget owner | Options if desired | Nothing; not a requirement for preliminary Options evaluation |
| OQ-15 | Journeys, nouns and seams are derived from Discovery, not yet confirmed | Downstream design confirmation | HR process owner | Design confirmation | Downstream Design confirmation only; not Options preliminary evaluation |
| OQ-16 | Decision precedence (pilot-owner decision, not Discovery fact): validity/uncertainty before thresholds; valid-evidence FAIL overrides unrelated inconclusive findings; else inconclusive/block yields INCONCLUSIVE unless hard failure; PASS requires all criteria (or guardrail SLA satisfied) and no block; safety separate (OKRs) | Pilot-owner decision (resolved) | Pilot owner | Applied in decision model | None; governs classification |
| OQ-17 | Safety lapse (pilot-owner decision, not Discovery fact): suspend, contain/preserve/notify/assess; stop entire trial if systemic, uncontainable, endangers personal data, financial assets, authoritative records or access-control integrity, or prevents safe continuation from being demonstrated; read-only/reconcile where safe; gated resumption; all categories; synthetic-only unconditional (INV-69 to INV-72) | Pilot-owner decision (resolved) | Pilot owner | Applied in safety requirements | None; governs suspension, stop and resumption |

**Classes used.** Native limitation: OQ-12. Substantive determinations: OQ-1, OQ-6, OQ-7. Pilot-owner decisions (resolved): OQ-16, OQ-17. Downstream design: OQ-2, OQ-3, OQ-4, OQ-8, OQ-13, OQ-15. Authorization blockers: OQ-5, OQ-11, and pre-baseline/pre-go-live gates in OQ-1 to OQ-8. Optional: OQ-14. Definitive Options evidence: OQ-9, OQ-10 (blocks only definitive software/outsourcing recommendations, not preliminary Options evaluation).

**Risks to the whole**

- The 400-hour premise and 40% reduction are unmeasured; E01 measures baseline first, and window rules prevent weak results passing.
- One record concentrates data-loss and privacy exposure; data-loss and personal-data invariants are unevidenced.
- Effort can shift to managers/employees; OKR-2/OKR-3 and INV-32/INV-33 block PASS on burden shifting or declining adoption.
- Process-only bundles record control, SLA and reconciliation, limiting component failure attribution despite category diagnostics.
- Budget owner, approval thresholds and legal determinations remain unnamed; OQ-1 and OQ-5 block baseline.
- Pilot-owner decisions OQ-16 and OQ-17 (not Discovery facts) enforce valid-evidence FAIL precedence and safety-lapse suspension/stop/resumption.
