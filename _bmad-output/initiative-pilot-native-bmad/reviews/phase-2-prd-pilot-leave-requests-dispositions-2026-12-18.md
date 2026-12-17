---
type: disposition-record
phase: 2
phase_name: Requirements
artifact: ../prd-pilot-leave-requests/prd-pilot-leave-requests.md
review: phase-2-prd-pilot-leave-requests-review-2026-12-18.md
review_verdict: REQUIRES_TARGETED_REMEDIATION
review_score: 70/100
revised: 2026-12-18
revised_prd_sha256: EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3
status: targeted remediation record only; not finalization, approval or authorization
---

# Phase 2 PRD Pilot — Targeted Remediation Dispositions (2026-12-18)

## 1. Fingerprints, scope and method

| Artifact | SHA-256 | Size and baseline |
|---|---|---|
| Original PRD (`prd-pilot-leave-requests.md`) | `C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C` | 44,790 bytes, 313 lines, 5,754 body words, 72 invariants |
| Independent review (`phase-2-prd-pilot-leave-requests-review-2026-12-18.md`) | `32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B` | Preserved byte-for-byte; not edited |
| Revised PRD (`prd-pilot-leave-requests.md`) | `EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3` | 56,745 bytes, 345 lines, 7,403 body words, 77 invariants |

**Authorized scope:** targeted remediation of the Phase 2 PRD after the independent Requirements review returned `REQUIRES_TARGETED_REMEDIATION` (70/100), plus mechanical validation only. No finalization, Options advance, child artifacts, epic creation, commit or push was performed. No existing review was modified. `OQ-16` and `OQ-17` remain recorded pilot-owner decisions (not Discovery facts).

**Method and deviations:** Edits were made directly as John (`bmad-agent-pm`) rather than through a `bmad-facilitate` run; this is a disclosed process deviation. Original invariant IDs `INV-1`..`INV-73` were preserved; `INV-74`..`INV-77` were added to split compound stop/change/safety rules per F-30. The synthetic-only boundary remains unconditional; no real employee, organization or business data was processed or stored.

## 2. Mandatory corrections A–E and safety boundary

| Correction | Status | Revised PRD location and rationale |
|---|---|---|
| A — zero denominator cannot override a separate valid mandatory FAIL | Addressed | `INV-34` explicitly records the SLA criterion inconclusive on a zero six-month denominator unless approved alternative evidence applies, "never suppressing a separately evidenced FAIL"; `OQ-16` precedence steps 3–5 and the decision table retain separate valid FAILs. |
| B — invalid six-month re-run cannot suppress a separate mandatory failure | Addressed | `INV-60` requires recording the re-run evidence inconclusive and reassessing with Finance "without suppressing a separately evidenced FAIL"; precedence paragraph states invalid evidence cannot suppress a valid mandatory FAIL. |
| C — safety stop must include inability to demonstrate safe continuation | Addressed | `INV-71` stops the trial if a lapse is systemic or uncontainable "or safe continuation cannot be demonstrated"; the safety-response paragraph repeats the trigger and lists stopping conditions. |
| D — read-only and reconciliation cannot obstruct containment, recovery or evidence | Addressed | `INV-8` makes the record read-only on stop/failure "unless containment, recovery, evidence or safety requires otherwise"; split `INV-74` reconciles balances "when safe without blocking containment, recovery or evidence"; safety-response paragraph aligns read-only/reconcile with safety. |
| E — hard FAIL only on valid evidence establishing breach | Addressed | `INV-51` classifies effort-transfer/adoption block as FAIL only when valid evidence establishes an approved hard-FAIL threshold breach and otherwise inconclusive; decision table guard row applies the same rule. |

**Synthetic-only boundary:** §Scope "Synthetic boundary" declares this PRD and every repository artifact, fixture, template, sample, test and review synthetic, distinguishes hypothetical future operational trial records requiring separate written authorization, and states this pilot authorizes no real-data processing. `INV-37` binds that class unconditionally; `INV-13` and `INV-66` continue to gate any real employee data in logs or records.

**Safety categories:** §Safety prerequisites and response defines four cumulative categories — Data loss and recovery (HR lead authorizes; IT/tenant owner and independent validator verify), Money and financial exposure (budget owner authorizes; Finance verifies), Personal data (data-protection/legal owner authorizes; HR lead verifies), Access control (HR lead authorizes each grant/change; IT/tenant owner implements/logs; Finance or internal audit reviews). Suspension, containment/preservation, escalation, impact assessment, stop and gated resumption are separated across `INV-69`..`INV-72`, `INV-74`, `INV-76`, `INV-77`; money lapses stop new commitments until written budget-owner approval and a recorded revised cap; affected windows are inconclusive unless assessment evidences no effect; a safety stop's disposition is recorded within 10 working days under `INV-65`.

## 3. Disposition of F-01 to F-31

| Finding | Severity | Status | Affected IDs/sections | Rationale and resolution |
|---|---|---|---|---|
| F-01 | Major | Addressed | §Measurement definitions (Effort units, Uncertainty and zero denominators); §Decision model effort row; OKR-1; `INV-9`, `INV-53`, `INV-55`, `INV-56`; CAP-4 | Total minutes per request now adds periodic-work minutes normalized to window request count; periodic work is never omitted and duplicates count zero; zero denominators, uncertainty ranges and boundary-touch rules are explicit; CAP-4 carries acceptance/evidence. |
| F-02 | Major | Addressed | §Measurement definitions (Annualization, Correction, Counting unit and timestamps, Window anchors); CAP-2; `INV-29`..`INV-31`, `INV-34`, `INV-42`..`INV-46`, `INV-53` | Restores 46-week annualization and €45 per hour; correction definition; receipt-based SLA clock, calendar and timezone; request counting rules and snapshot non-summing; window anchors and stabilization; citations updated. |
| F-03 | Major | Addressed | OKR-4; §Decision model SLA row and SLA remediation; `INV-34`; OQ-7 | Alternative evidence is confined to a zero-denominator/N/A six-month window, requires written HR lead, Finance and budget-owner agreement with stated sufficiency and bounded duration, and never overrides a measured aggregate below 95%; measured sub-95% remains FAIL. |
| F-04 | Major | Addressed | `INV-42`, `INV-47`, `INV-50`, `INV-60`; §Decision model SLA remediation, cost boundaries, baseline and no-build; OQ-6 | SLA reassessment requires either tightened SLA with re-scored baseline timestamps or guardrail metric excluded from PASS evidence and never proof of improvement; no-build and cost reassessments record outcome, owner and deadline; annual-review trigger and outcomes bind to the decision model. |
| F-05 | Major | Addressed | §Safety prerequisites and response table/paragraphs; `INV-8`, `INV-10`, `INV-11`, `INV-69`..`INV-72`, `INV-74`, `INV-76`, `INV-77`; OQ-17 | Enumerates categories, prerequisites, authorizing owners and verifiers; defines suspension, containment, escalation, impact assessment, stop, resumption, affected-window treatment and safety-stop disposition; qualifies read-only/reconcile; adds money-lapse response. |
| F-06 | Major | Addressed | `INV-20`, `INV-23`, `INV-73`; OQ-3; CAP-1; §Epic map gate table | Each grant/change requires recorded HR lead approval; access changes are logged; periodic access review at approved frequency records removal and remediation; OQ-3 and go-live gate include review frequency and remediation owner. |
| F-07 | Major | Addressed | `INV-21`, `INV-24`..`INV-26`; §Decision model adjustment row; OQ-3; UJ-3 | Defines unexplained to include approver without recorded authority; adjustment approver is distinct from recorder, reconciler and validator; final-month missed reconciliation is unrecovered; missing/invalid log and unverified unused log are INCONCLUSIVE; segregation allows roles or people with an HR-lead-approved pre-baseline compensating control. |
| F-08 | Major | Addressed | §Scope Synthetic boundary; `INV-13`, `INV-37`, `INV-66`; §Safety response | Defines synthetic artifacts, fixtures, templates, samples, tests and reviews versus hypothetical operational trial records requiring separate written authorization; pilot authorizes no real-data processing; `INV-37` names its class; `INV-13`/`INV-66` gate real employee data. |
| F-09 | Major | Addressed | `INV-18`, `INV-28`, `INV-54`; UJ-4; E01; CAP-4 | Independent validator validates baseline and HR lead signs; validator must be Finance or outside the leave process and never the HR process owner, adjustment approver or decision-maker; six-month audit role is distinct from the re-timing validator. |
| F-10 | Major | Addressed | `INV-10`, `INV-11`, `INV-38`..`INV-41`, `INV-50`; §Cost boundaries; §Safety response; gate table Spending and Final operational adoption; OQ-5, OQ-11; OKR-5 | Cap breach or unapproved spend is a money safety lapse and stops new commitments until written budget-owner approval and a recorded revised cap; annual review by HR lead with Finance and budget owner recomputes the target and reassesses; further spend needs budget-owner approval. |
| F-11 | Major | Addressed | `INV-39`..`INV-41`; §Safety response; E01; OQ-11 | Authorization end date is computed from the measurement plan; any extension must be confirmed in writing before the end date; activity after expiry requires reauthorization; expiry before the six-month report leaves the outcome inconclusive under `INV-65`. |
| F-12 | Major | Addressed | §Problem and users; UJ-3; CAP-1; E02 | HR administration staff are the primary affected stakeholder; UJ-3 serves their chasing, re-keying, reconciliation and adjustment work; CAP-1/E02 deliver the controlled route. |
| F-13 | Major | Addressed | §Measurement definitions Adoption and effort transfer; `INV-33`, `INV-52`, `INV-57`; OKR-3; CAP-1; E02 | Adoption route, numerator/denominator and observation point are defined; adoption minimum and decline tolerance are fixed before baseline; missing three-month adoption blocks PASS under `INV-33`, not `INV-57`; CAP-1 maps to OKR-3. |
| F-14 | Minor | Addressed | §Problem and users; §Scope; §Gate sequencing | Nine trial-binding obligations gate trial activity; OQ-9 and OQ-10 apply only to a definitive Options recommendation; wording corrected consistently. |
| F-15 | Minor | Addressed | CAP-2 Requirements; `INV-53` | CAP-2 cites `INV-53`, which now includes timestamp and counting rules, plus §Measurement definitions, `INV-34` and `INV-42`. |
| F-16 | Minor | Addressed | UJ-2, UJ-3 | Line manager records the decision and timestamp; HR administrator records the request once, reconciles and records adjustments; consistent with `INV-21`. |
| F-17 | Minor | Addressed | `INV-19` | Export requires recorded written HR lead approval. |
| F-18 | Minor | Addressed | E01 Done when | Done-when requires every E01 gate-table prerequisite evidenced, independent validator validation, and HR lead signature on baseline validation record and no-build decision; gate table is authoritative. |
| F-19 | Minor | Addressed | E02, E03 | E02 done-when ends at the go-live milestone; first monthly reconciliation is signed in E03; E03 Needs the go-live milestone, not E02 acceptance. |
| F-20 | Minor | Addressed | CAP-1 to CAP-4; E01 to E03 | Capability OKR mappings and epic OKR lists align by union: E01 OKR-1..5, E02 OKR-3 and OKR-6, E03 OKR-1..6. |
| F-21 | Minor | Addressed | §Gate sequencing; `INV-31`; E01 | Added No-build stop row with closure decision by HR lead with Finance and budget owner, budget-owner notification, E02/E03 disposal and accept-and-monitor residual risk. |
| F-22 | Minor | Addressed | OQ-7; CAP-4; E03; §Risks to the whole | Component diagnostics by activity category added to CAP-4 acceptance/evidence/requirements and E03 deliverables; bundle-attribution limitation recorded in risks. |
| F-23 | Minor | Addressed | §OKRs preamble; §Decision model; `INV-51` | Clarifies four mandatory criteria versus the fifth counter-metric guard row; hard FAIL only on valid evidence establishing an approved threshold breach; OQ-16 unchanged. |
| F-24 | Minor | Addressed | §Decision record; §SLA remediation; `INV-57`; `INV-35`, `INV-75` | Valid adverse three-month checkpoint opens an early-stop decision (continue, adjust or stop) without classifying the trial; missing/invalid checkpoint is investigated at checkpoint only; monthly SLA remediation is owned with effect re-measured in the next snapshot. |
| F-25 | Minor | Addressed | `INV-35`, `INV-75`; §Decision record; `INV-62` | Material platform, entitlement or baseline change pauses measurement, reassesses within 10 working days and restarts only affected windows; season-matched repeat replaces the affected window and consumes the one re-run unless a written extension is recorded. |
| F-26 | Minor | Addressed | §Decision record; `INV-65`; §Safety response | HR process owner produces the six-month report within 10 working days of window close; validator confirms validity; HR lead records classification and decision with Finance and budget owner within 10 working days; missed deadline is an open decision blocking adoption/spend; safety-stop disposition is recorded within 10 working days. |
| F-27 | Minor | Addressed | `INV-27`, `INV-68`; §Safety response | HR process owner proposes the SLA and HR lead signs; any SLA change after baseline scoring requires restarting SLA observation and re-scoring baseline timestamps before trial start or deferral. |
| F-28 | Minor | Addressed | `INV-30`, `INV-43`, `INV-44`, `INV-55`; OQ-7 | Defines discrepancy denominator (self-reported minutes), arithmetic-mismatch consequence (inconclusive), representativeness-adjustment method, trial-plan minimum baseline requests, rounding and sampling rules in the signed procedure/OQ-7. |
| F-29 | Minor | Addressed | §Cost boundaries; OKR-5; OQ-7 | Names OKR-5 variables (actual maintenance, actual cash, annualized follow-up hours × €45) and states €360/€0 are assumptions not an approved budget; fixes boundary wording: below both passes, equal to baseline inconclusive, above baseline FAIL and stop. |
| F-30 | Minor | Addressed | `INV-8`, `INV-21`, `INV-35`, `INV-70`, `INV-74`..`INV-77` | Compensating control may be HR-lead approved before baseline and uses roles or people; compound stop/change/safety rules are split into single-obligation IDs `INV-8`/`INV-74`, `INV-35`/`INV-75`, and `INV-70`/`INV-76`/`INV-77`; original IDs 1..73 preserved. |
| F-31 | Minor | Addressed | UJ-4; `INV-65`; §Decision record | UJ-4 aligns with HR lead, Finance and budget owner decision; classification authority is stated in the decision record. |

**Disposition counts:** 31 of 31 findings addressed — 13 Major addressed, 18 Minor addressed; 0 Critical, 0 open Major, 0 open Minor. This is the remediating author's disposition, not an independent re-review.

## 4. Scenario re-evaluation (reasoning only; not executable tests)

The 16 review scenarios and seven added boundary scenarios were re-evaluated by reading the revised text. This is documented reasoning, not a test run or a deterministic validation gate.

| Scenario | Refs | Outcome implied by revised PRD |
|---|---|---|
| S-01 valid effort ≥40%, cost above validated no-build baseline | `INV-48`, OKR-5, decision table | FAIL and stop; effort PASS does not override cost stop. |
| S-02 valid effort 30%, cost PASS, zero-denominator SLA | `INV-34`, `INV-56`, OQ-16 | Effort 20% to <40% inconclusive; SLA zero-denominator inconclusive unless approved alternative evidence; overall INCONCLUSIVE unless a separate valid mandatory FAIL exists. |
| S-03 steady-state cost equals no-build baseline | `INV-50`, cost boundaries, decision table | Inconclusive; reassess within 10 working days with recorded outcome, owner and deadline; not PASS or FAIL. |
| S-04 uncertainty range spans 40% effort or another boundary | `INV-56`, §Measurement definitions | Criterion inconclusive before numerical classification; other criteria classified separately. |
| S-05 baseline SLA 96% with prior no-op reassessment | `INV-42`, OKR-4, SLA remediation | No-op not permitted: record tightened SLA with baseline timestamps re-scored or guardrail metric reported separately, excluded from PASS evidence, never proof of improvement. |
| S-06 six-month aggregate SLA 90% with purported alternative evidence | OKR-4, SLA remediation, `INV-34` | FAIL (<95%); alternative evidence is confined to zero-denominator/N/A windows and cannot override measured sub-95%. |
| S-07 missing three-month adoption, valid six-month adoption | OKR-3, `INV-33`, `INV-57` | Missing three-month adoption blocks PASS under `INV-33`; six-month validity does not cure it. |
| S-08 zero adjustments, log never exercised or verified unused | adjustment row, `INV-9`, `INV-55` | Evidence missing/unverified: INCONCLUSIVE, never PASS. |
| S-09 adjustment with reason, approver, source but approver lacked authority | `INV-24`, `INV-25`, adjustment row | Unexplained adjustment: FAIL. |
| S-10 final-month reconciliation missed with no later month | `INV-25`, `INV-26`, adjustment row | Unrecovered: FAIL. |
| S-11 baseline logs contain real request references and dates | §Scope Synthetic boundary, `INV-13`, `INV-37`, `INV-66` | Synthetic-only artifacts remain synthetic; real operational trial records require separate written authorization and applicable gates before any real data enters logs/records. |
| S-12 leaver access not revoked within one working day | `INV-22`, safety table, `INV-69`..`INV-72` | Access-control prerequisite lapse: suspend affected activity, contain/preserve, notify and assess, stop if systemic/uncontainable; affected window inconclusive unless evidenced unaffected; gated resumption. |
| S-13 spend exceeds authorized cap without new written approval | `INV-10`, `INV-11`, `INV-38`..`INV-41`, safety response | Money safety lapse; stop new commitments until written budget-owner approval and recorded revised cap; disposition recorded. |
| S-14 authorization ends at 8 months while plan requires longer | `INV-39`..`INV-41`, safety response, `INV-65` | End date is plan-derived; written extension must precede expiry; activity after expiry requires reauthorization; expiry before report leaves outcome inconclusive. |
| S-15 cross-season windows, season-matched repeat, one re-run already used | `INV-62`, `INV-59`, `INV-41` | Season-matched repeat replaces affected window and consumes one re-run unless written extension recorded. |
| S-16 SLA changes after baseline scoring but before trial start | `INV-27`, `INV-68` | Restart SLA observation and re-score baseline timestamps before trial start or defer; pre-start change cannot bypass reassessment. |
| R-01 periodic work logged per request and duplicated; activity totals disagree | Effort units, `INV-53`, `INV-55` | Periodic work normalized and never omitted; duplicate counts zero; arithmetic mismatch makes window inconclusive, not a false PASS. |
| R-02 zero baseline denominator plus separate cost above no-build baseline | `INV-34`, OQ-16, `INV-48` | Zero-denominator criterion inconclusive cannot suppress the separately evidenced mandatory FAIL; FAIL and stop. |
| R-03 baseline SLA 96%, guardrail chosen, trial SLA 90% | `INV-42`, SLA row, SLA remediation | Measured aggregate below 95% remains FAIL; guardrail is excluded from PASS evidence and not proof of improvement. |
| R-04 approved access review not performed at frequency | `INV-73`, safety table, `INV-69`..`INV-72`, `INV-74`, `INV-76`, `INV-77` | Access-control prerequisite lapse triggers suspension/containment/escalation/assessment; affected window inconclusive unless no effect; gated resumption and remediation record. |
| R-05 unapproved spend or cap breach during trial | `INV-10`, `INV-11`, gate Spending, safety response | Money safety lapse; new commitments stop until written budget-owner approval and revised cap; unapproved spend is recorded and cannot proceed. |
| R-06 valid three-month checkpoint shows effort <20% or cost above no-build baseline | `INV-57`, decision record | HR lead with Finance and budget owner open an early-stop decision (continue, adjust or stop) without classifying the trial; missing/invalid checkpoint is investigated only. |
| R-07 annual review finds cost drifted above recomputed target | `INV-50`, §Cost boundaries, OKR-5, gate Final operational adoption | HR lead with Finance reassess within 10 working days and record outcome (continue, adjust, discontinue or refer to Options) with owner and deadline; further spend needs budget-owner approval; above baseline fails and stops. |

## 5. Validation evidence and remaining limits

**Executed mechanical checks (2026-12-18):**

- `uv run _bmad/method/scripts/spec_lint.py "<prd>" --fail-on-findings` — 0 findings, exit 0. This is advisory lint, not substantive completeness or safety proof.
- `uv run .agents/skills/bmad-facilitate/scripts/progress.py --help` — exit 0; file exists at `.agents/skills/bmad-facilitate/scripts/progress.py`. The independent review's statement that `progress.py` was absent is not reproducible; no BMad asset was modified. Actual run with `--project-root . <prd> .agents/skills/bmod-method/doc-templates/template-prd.md`: `total: 9`, `settled: 0`, all nine sections open, `place: 1`, `missing: []`, `extra: []`, exit 0.
- `uv run _bmad/method/scripts/tickets.py --project-root . status` — exit 0; container `initiative-pilot-native-bmad`, 0 tickets, PRD listed as an unadopted draft run; no tickets or epics created.
- Scripted integrity checks — 77 unique `INV-1`..`INV-77` definitions, no missing or duplicate IDs, no references outside 1..77, all `OQ-1`..`OQ-17` rows present, all Markdown tables have consistent column counts, all 11 relative links resolve, no trailing whitespace, and epic-OKR lists match capability unions (E01 OKR-1..5, E02 OKR-3/6, E03 OKR-1..6).
- Fingerprints — revised PRD SHA-256 `EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3`; review SHA-256 unchanged at `32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B`; original PRD snapshot hash matched `C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C` before edits.

**Remaining limitations and decisions:**

- This record is author remediation, not an independent re-review, finalization or approval. A fresh independent review is still required before any advance.
- `OQ-12` Good/Excellent bands remain unset; no thresholds were invented. `OQ-13` formal epic creation/selection remains unauthorized; E01 is a provisional logical first slice only.
- `OQ-2`..`OQ-5`, `OQ-8`, `OQ-11` remain downstream evidence/authorization gates; `OQ-7` remains the trial-plan determination for sampling, thresholds, adoption minimum/tolerance, alternative-evidence sufficiency/duration and boundary methods; `OQ-9`/`OQ-10` block only definitive Options recommendations; `OQ-14` is optional; `OQ-15` awaits downstream confirmation.
- `OQ-16` and `OQ-17` are preserved as recorded pilot-owner decisions; no decision-record date or authority was added.
- No executable tests or CI exist; scenario results above are reasoning over the requirements text. Job/feature work, epic creation, Options advancement, commit and push were not performed.
