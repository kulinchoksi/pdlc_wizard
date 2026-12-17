---
type: review
phase: 2
phase_name: Requirements
review_round: r1
review_scope: Independent Phase 2 Requirements review of the Initiative PRD against Discovery and the external pilot rubric
artifact: ../prd-pilot-leave-requests/prd-pilot-leave-requests.md
artifact_revision: sha256:C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C
discovery_checkpoint: 36e2602
sources:
  - ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
  - ../phase-1-to-2-requirements-handoff-2026-12-16.md
  - phase-1-discovery-approval-2026-12-16.md
  - ../research-leave-management-alternatives/research-leave-management-alternatives.md
reviewed: 2026-12-18
reviewer: one primary fresh-context reviewer plus two fresh-context bmad-review subagents (adversarial, edge-case-hunter)
status: complete — independent review only; verdict is not authorization to advance, finalize or implement
verdict: REQUIRES_TARGETED_REMEDIATION
external_score: 70/100
---

# Phase 2 — Independent Requirements Review, Round 1

**Target:** `prd-pilot-leave-requests.md` (Initiative PRD, `status: draft`, `version: 1.5.0`, 44,790 bytes, 313 lines).

## 1. Fingerprint and review scope

- **Expected SHA-256:** `C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C`
- **Verified SHA-256 before review:** `C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C` — match.
- **Verified SHA-256 after review:** unchanged (re-computed after this record was written; the PRD was not modified).
- **Repository checkpoint:** HEAD `36e2602` (Discovery checkpoint). The PRD folder is untracked (`??`); no commit or push was made.
- **Scope:** Requirements baseline only. No PRD or Discovery edits, no Options work, no epics, tickets or code, no dependency installation, no new external research.

## 2. Reviewer context and native mechanisms executed

**Primary reviewer:** fresh-context independent reviewer. Loaded native `bmad-review`, its `customize.toml`, the `adversarial`, `edge-case-hunter`, `structure` and `prose` lens references, `editorial-common.md` and `structure-models.md`; read `AGENTS.md`, `docs/pdlc-wizard.md`, `_bmad-output/README.md`, the finalized Opportunity, the Discovery approval record and the Phase 1→2 handoff, plus the native `template-prd.md` and `rubric-planning.md`.

### Native mechanisms executed

| Mechanism | Executed | Result / note |
|---|---|---|
| `bmad-review` skill activation | Yes | Resolved lens plan from `{workflow.lenses}`. |
| `resolve_customization.py --key workflow` | Yes | No custom overrides; shipped lenses, `output_format: both`. |
| `adversarial` lens | Yes — fresh-context subagent `ses_d7aaf6982ffest8c9AINRbQr1L` | 23 candidate findings returned (no severity). |
| `edge-case-hunter` lens | Yes — fresh-context subagent `ses_d7aaf6980ffeuAcehe2x2vFT6O` | 43 candidate boundary/path findings returned (no severity). |
| `verification-gap` lens | No | `applies_to: code`; content is a requirements document. |
| `structure` lens | Yes — primary reviewer (subagent cap reached at 2) | 3 editorial rows below. |
| `prose` lens | Yes — primary reviewer, after structure | 3 editorial rows below; skipped structure-CUT passages. |
| `spec_lint.py` | Yes | 0 findings (advisory; not a substantive gate). |
| `tickets.py status` | Yes | Container `initiative-pilot-native-bmad`, 0 tickets, PRD an unadopted draft run. |
| `progress.py` | No | Not present in this installation; template completion checked manually. |
| Native numerical score / deterministic gate | No | Native rubric labels are qualitative; no deterministic enforcement exists. |

### Editorial lens output (structure → prose)

Purpose read: this document exists to let architects, epic authors and the pilot owner grade a controlled process-only leave trial and slice it under binding safety controls. Structure model applied: **Strategic/Context (Pyramid)** — conclusion and decision rules should lead, evidence supports.

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| structure | §OKRs `### Decision model and precedence` — dense PASS/FAIL prose buried after six OKR rows | MOVE to a named top-level section immediately after §Scope, or open §OKRs with the decision table before the result rows | Most decision-critical content sits mid-document; front-loading improves comprehension (approx. 0 words cut). |
| structure | Thresholds and rules restated in OKR cells, decision model, §Invariants, gate table and §Epic map (e.g. cost boundary; INV-43..45; INV-69..72) | Keep each rule once (invariant or decision model) and cite IDs from OKR cells, gate table and epic map | True redundancy across five locations has already produced drift (OKR-1 formula; "bind every slice"). CONDENSE ~250–350 words. |
| structure | §Deferred decisions `Status: 1 requirement defined, 2 control specified, 3 evidence available, 4 control verified` and numeric `1` cells | Use words in the Status cell or repeat the legend as a table footnote | Reader must hold a legend while scanning two long tables (MOVE/CONDENSE, ~20 words). |
| prose | "It builds on the Opportunity… It serves the HR process owner…" (`Problem and users`) | "This PRD builds on the Opportunity… The initiative serves…" | Ambiguous "It" antecedents (document vs. initiative). |
| prose | Decision-model sentences of 120–150 words chaining semicolon clauses (e.g. `Precedence and outcomes`, `Safety, stop and pause`) | Split at semicolons into one idea per sentence; keep IDs | Longest sentences impede comprehension of the classification order. |
| prose | "controlled record" / "controlled leave record" / "record"; "evidence store" / "evidence storage" / "evidence record" | Use one term per concept, defined in §Shared nouns | Consistent terminology for downstream readers (llm and human). |

### Disposition of native candidates

- **Adversarial (23):** 20 consolidated into findings below. Three were not accepted as defects: `A7` (unset Good/Excellent bands) — disclosed as OQ-12, and the brief forbids inventing bands; `A19` (pilot-owner authority) — the brief directs recognition of OQ-16/OQ-17 as recorded pilot-owner decisions; `A21` (OKR-5 columns) — not a contradiction; treated as minor wording issue F-29.
- **Edge-case (43):** consolidated into F-01..F-13 and F-14..F-29; overlapping boundaries merged. Raw arrays remain in the two subagent session messages; this record keeps the material, non-duplicated findings.
- **Structure/prose (6 rows):** reflected in OBS-02 and the Minor findings.
- No recursive delegation: each subagent was instructed to return only findings, invoke no skill and spawn no subagent; both did so.

## 3. Consolidated findings

Severity uses the review brief: **Critical** = serious safety exposure, unauthorized action or fundamentally invalid decision-making; **Major** = material contradiction, missing requirement or ambiguity that can change a business outcome, invalidate acceptance or prevent a reliable handoff; **Minor** = localized clarity/consistency without material decision impact; **Observation** = improvement or native limitation.

**Finding counts:** 0 Critical, 13 Major, 18 Minor, 5 Observations.

### Critical

None. No single defect authorizes an action or directly exposes serious safety harm; the safety defects below are missing/ambiguous controls that must close before requirements approval.

### Major

**F-01 — Primary normalized-effort measure is under-defined and omits periodic-work normalization** *(Major)*
- **Sections/refs:** §OKRs OKR-1 (line 68); §Decision model Normalized effort (line 88); §Capabilities Matrix CAP-4; Discovery §Success measures ("like-for-like efficiency").
- **Evidence:** OKR-1 states `1 − (follow-up minutes per request ÷ baseline minutes per request)` and never defines "minutes per request". Discovery defines total minutes per request = request-specific minutes + periodic-work minutes normalized to the window's request count. "periodic" appears nowhere in the PRD. No rule covers a zero baseline-minutes/zero-request denominator, no invariant requires an uncertainty range to be reported (INV-56's trigger is therefore optional), and no boundary-touch rule exists.
- **Consequence:** A trial can compute effort from request-specific time only, excluding the monthly reconciliation and SLA reporting the process change adds, producing a false ≥40% PASS; or the formula is undefined at zero baseline. Boundary uncertainty can flip PASS/INCONCLUSIVE.
- **Minimum correction:** Define total minutes per request (request-specific + periodic normalized to window requests), state periodic work is never omitted, define zero-denominator as inconclusive, require reporting an uncertainty range and define boundary-touch; cite from OKR-1, CAP-4 and INV-56.
- **Detected by:** Native edge-case (E1–E3, E24) + additional instructed assessment.

**F-02 — Governing measurement definitions the gates depend on are absent** *(Major)*
- **Sections/refs:** §OKRs OKR-4/OKR-5; §Invariants INV-29, INV-30, INV-31, INV-34, INV-42, INV-43, INV-44, INV-46; §Capabilities Matrix CAP-2 (line 225); Discovery §Success measures and §How big.
- **Evidence:** (a) No annualization constants/formula (46 working weeks; hours × 46 ÷ measured weeks; corrections × 46 ÷ measured weeks ÷ 12) despite INV-31 and OKR-5 using "annualized". (b) CAP-2 acceptance says "the six-month aggregate applies the counting rules" but no counting rule is stated (open-within-SLA excluded/reported, open-beyond-SLA miss, withdrawn/cancelled excluded, each request counted once at window end); no invariant requires timestamp capture, defines clock start (receipt vs. manager assignment), timezone or working-day calendar. (c) INV-31 uses "monthly corrections" without the Discovery definition or counting unit. (d) "Three and six months" has no anchor (trial start, go-live or implementation) and the stabilization exclusion (INV-46) is not tied to a date.
- **Consequence:** A four-week 25-hour baseline can be compared directly to the 100-hour bar and trigger a false no-build stop, or cost target computed from unannualized hours; the ≥95% SLA denominator is undefined (open or withdrawn requests counted differently); the correction count flips the no-build gate; window boundaries shift.
- **Minimum correction:** Add one measurement-definitions block/invariants restating the Discovery constants, the SLA counting and timestamp/clock rules, the correction definition and the window anchor; cite it from OKR-4/OKR-5, CAP-2 and INV-29..31/34/42..46.
- **Detected by:** Native adversarial (A2–A4) + edge-case (E7, E18–E20, E37) + additional.

**F-03 — SLA alternative evidence is unqualified and can override a measured sub-95% aggregate** *(Major)*
- **Sections/refs:** §OKRs OKR-4 (line 76); §Decision model SLA row (line 90) and Evidence validity (line 98); INV-34; OQ-7; Discovery SLA criterion.
- **Evidence:** PASS reads "≥95% … or written alternative evidence"; FAIL reads "<95% over the aggregate". Discovery confines alternative evidence to zero-denominator/N/A windows, with written agreement of HR lead with Finance and budget owner, and never as a substitute for a measured miss. The PRD defines no sufficiency criteria, approver, record or duration for "alternative evidence".
- **Consequence:** A measured 90% aggregate can be classified PASS under the "or alternative evidence" clause and FAIL under the "<95%" clause; an unbounded zero-approval observation extension could convert an unmeasurable window into PASS.
- **Minimum correction:** Restrict alternative evidence to a zero-denominator/N/A six-month window; define sufficiency, approver (HR lead with Finance and budget owner), written record and bounded duration; keep a measured sub-95% aggregate a FAIL.
- **Detected by:** Native edge-case (E5, E6, E8) + additional.

**F-04 — Reassessment triggers lack required outcomes; the SLA reassessment can be a no-op** *(Major)*
- **Sections/refs:** §Invariants INV-42, INV-47, INV-50, INV-60; §OKRs OKR-4; OQ-6; §Decision model Baseline/no-build (line 100); Discovery §Success measures.
- **Evidence:** INV-42 only says the HR lead "shall reassess the SLA in writing". Discovery requires recording one of two outcomes: tighten the duration and re-score baseline timestamps, or record the SLA as a guardrail metric "rather than evidence of improvement". OQ-6 lists the outcome as an outstanding determination, but OKR-4 and the decision model still count ≥95% as a PASS criterion. INV-47 and INV-50 require reassessment without a recorded decision/next action (Discovery requires a written note with continue/adjust/stop/refer); INV-60 likewise.
- **Consequence:** Baseline 96% → written no-op reassessment → trial 96% → SLA PASS with no improvement. One no-build condition met → no-op reassessment → trial proceeds. Cost reassessment → no recorded outcome.
- **Minimum correction:** Require a written recorded outcome for each reassessment: SLA (tighten + re-score, or guardrail excluded from PASS evidence); no-build and cost (proceed/adjust/stop/refer, owner, deadline); bind these outcomes into the decision model.
- **Detected by:** Native adversarial (A12, A13 partly) + edge-case (E15, E17, E21) + additional.

**F-05 — Safety suspension/resumption control set is incomplete and internally inconsistent** *(Major)*
- **Sections/refs:** §Invariants INV-8, INV-13, INV-22, INV-25, INV-69–INV-72; §Decision model Safety, stop and pause (line 102); OQ-17; §Deferred decisions.
- **Evidence:** (a) INV-69/70 trigger on "a mandatory safety prerequisite" but the set is never enumerated (are INV-22 leaver revocation, INV-26 monthly reconciliation, INV-10/11 cap approval, INV-20 access least-privilege all "safety prerequisites"?). (b) INV-72 requires "documented owner authorization" but names no owner per category; no role verifies restoration. (c) INV-8 is unconditional read-only + reconcile on stop/fail, while line 102 says read-only applies "where applicable and safe without blocking containment, recovery or evidence". (d) Nothing states that a safety lapse invalidates or re-runs the affected measurement window (INV-35 pauses only on platform/entitlement/baseline change). (e) A safety stop before the six-month report has no disposition/decision route under INV-65.
- **Consequence:** A missed leaver revocation or cap breach may not trigger suspension; a read-only record can block restore/containment on a data-loss stop while a suspension leaves an access-control lapse writable; measurements taken across a lapse can be counted; a safety-stopped trial has no recorded decision.
- **Minimum correction:** Enumerate the safety prerequisites by category (gate-table entries plus personal-data, access and money invariants); name the authorizing owner and verifying role per category; qualify INV-8 and state the suspension response; invalidate/re-run affected windows unless the assessment evidences no effect; define the safety-stop disposition under INV-65.
- **Detected by:** Native adversarial (A17, A18) + edge-case (E32–E34, E42) + additional.

**F-06 — Access control: grant-approval authority and periodic access review are missing** *(Major)*
- **Sections/refs:** §Invariants INV-20–INV-23, INV-63, INV-64; OQ-3; Discovery §Mandatory safety constraints (Access control).
- **Evidence:** INV-20 lets the IT/tenant owner grant access "by role, need-to-know and named person only" with no approving role. Discovery states "HR lead approves access; IT/tenant owner implements, revokes and logs" and "Requirements/Design must define … access review and logging". No access-review requirement appears in the PRD or OQ-3.
- **Consequence:** IT can grant controlled-record access without HR approval; mover and stale access persists undetected; access-control safety is partial.
- **Minimum correction:** Add an invariant requiring HR lead approval for each grant/change, and a periodic access review (frequency, reviewer, evidence, remediation) or an OQ with owner/stage/evidence; include both in OQ-3 and the go-live gate.
- **Detected by:** Additional instructed assessment; amplifies native adversarial A8 (partial).

**F-07 — Adjustment-integrity criterion and approval authority are not fully defined** *(Major)*
- **Sections/refs:** §OKRs OKR-6; §Decision model Adjustment integrity (line 89); §Invariants INV-21, INV-24–INV-26; UJ-3; CAP-3; INV-54; OQ-3/OQ-7; Discovery §Success measures.
- **Evidence:** "Unexplained" is never defined; Discovery defines it as missing reason, approver or source record, **or an approver without authority confirmed by the HR lead**. No named adjustment approver exists: recording is HR process owner, reconciliation sign-off is HR lead (INV-26), the independent validator is Finance or a role outside the process (INV-54), so if HR lead approves, approval and reconciliation are the same person; if Finance approves, the validator audits its own approvals. Zero adjustments with a log neither exercised nor verified unused matches neither PASS nor FAIL. A lost/invalid adjustment log has no INCONCLUSIVE cell (table shows `—`, though INV-9 says inconclusive). A missed final-month reconciliation has no "next reconciliation" to recover before.
- **Consequence:** An unauthorized approver can be treated as explained; INV-21 is unsatisfiable within named roles or is satisfied by self-approval; a clean trial with no adjustments cannot be classified; a final-month miss is unclassifiable.
- **Minimum correction:** Define "unexplained" including unauthorized approver; assign an adjustment approver distinct from recorder, reconciler and validator (with a conflict rule); add the INCONCLUSIVE path for missing/invalid evidence and unverified zero-adjustment logs; define final-month reconciliation due date.
- **Detected by:** Native adversarial (A5, A8) + edge-case (E11–E14) + additional.

**F-08 — "Pilot artifact" is undefined and INV-37 conflicts with the real-data baseline** *(Major)*
- **Sections/refs:** §Scope Never (line 59); §Invariants INV-37, INV-13, INV-66; §Decision model Safety (line 102); §Problem and users (line 40); Discovery baseline definition.
- **Evidence:** INV-37 says "synthetic data only in every pilot artifact and test", while the baseline measures the real current process and its logs record "real request references, dates and leave types" (Discovery), and INV-13/INV-66 gate real employee data into "a log or record". The PRD never defines which artifacts are "pilot artifacts" and which are controlled trial logs/records.
- **Consequence:** Read literally, INV-37 forbids the real baseline the trial depends on; read narrowly, real data can enter any artifact labelled a "log". Enforcement depends on interpretation.
- **Minimum correction:** Define both classes in §Scope/§Shared nouns (synthetic-only fixtures, tests, templates and samples vs. approved real-data baseline and controlled-record stores) and make INV-37 name its class, leaving INV-13/INV-66 to govern the other.
- **Detected by:** Native adversarial (A6) + additional.

**F-09 — Baseline validation authority and validator independence conflict and are weakened** *(Major)*
- **Sections/refs:** §Invariants INV-28 and INV-54; §Journeys UJ-4; §Epic map E01; §Capabilities Matrix CAP-4; OQ-7; §Problem and users role list; Discovery §Success measures.
- **Evidence:** INV-28 says "The HR process owner shall validate the baseline before any process change starts." Discovery states "the HR process owner does not validate their own baseline"; E01 has the HR lead sign the validation record, and UJ-4/CAP-4 rely on the independent validator's re-time. INV-54 only bars the validator from deciding the window's PASS/FAIL, dropping Discovery's requirement that the validator be "Finance, or a role outside the leave process"; the PRD's role list says only "an independent validator".
- **Consequence:** The HR process owner can self-validate the baseline under INV-28; an HR-process insider can be appointed "independent validator" and self-validate the measurement the trial decides on.
- **Minimum correction:** Reword INV-28 so the independent validator validates and the HR lead signs; restore "outside the leave process and not the HR process owner" in INV-54; assign the six-month adjustment audit to a role distinct from the re-timing validator.
- **Detected by:** Native adversarial (A8) + edge-case (E38, E39) + additional.

**F-10 — Money: no cap-breach rule and no annual-review consequence** *(Major)*
- **Sections/refs:** §Invariants INV-10, INV-11, INV-38–INV-41, INV-48, INV-50; §OKRs OKR-5; §Epic map gate table Spending; OQ-5; Discovery §Mandatory safety constraints (Money).
- **Evidence:** INV-11 requires a cash and staff-time cap in the authorization, but nothing states what happens when actual/committed spend reaches or exceeds it (no suspension, stop or new written approval). INV-10 requires prior approval for any spend; no consequence is defined for unapproved spend. OKR-5 reads "six months, then annually" but no requirement defines the annual review's owner, criteria or consequence if cost drifts above the formula target or baseline.
- **Consequence:** Spending can exceed the authorized cap and continue; unapproved spend has no defined response; post-adoption annual cost drift has no reassessment path.
- **Minimum correction:** Treat cap breach or unapproved spend as a money safety lapse (suspend new commitments, stop if uncontainable/systemic, require written budget-owner approval to continue); define the annual review owner, criteria and consequence or record it as an OQ with owner/stage/evidence.
- **Detected by:** Native edge-case (E10, E41) + additional.

**F-11 — Authorization time-box and extension boundary are not derived from the measurement plan** *(Major)*
- **Sections/refs:** §Invariants INV-40, INV-41, INV-43–INV-45, INV-46, INV-59, INV-65; §Decision model Other stops (line 102); E01.
- **Evidence:** INV-40 sets an end date "about eight to nine months after issue". The mandated worst-case plan is baseline up to 8 weeks + implementation + 2-week stabilization exclusion + 6-month follow-up + 4-week re-run ≈ 10+ months; nothing requires the end date to be computed from the plan. INV-41 requires an extension to be confirmed in writing but not **before** the end date. Line 102 says the end date ends the trial unless extended but defines no classification/decision if it ends before the six-month report.
- **Consequence:** A valid trial can expire before its deciding window, producing an undefined or inconclusive result; an extension confirmed after expiry leaves activity unauthorized past the end date.
- **Minimum correction:** Derive the end date from the plan (or require a pre-expiry written extension when the plan exceeds it); state that activity after expiry requires reauthorization; define the outcome and decision route if authorization ends before the report.
- **Detected by:** Native edge-case (E30, E31) + additional.

**F-12 — The selected primary affected stakeholder has no served role or journey** *(Major)*
- **Sections/refs:** §Problem and users (line 40); §Journeys UJ-1–UJ-4 (UJ-3); Discovery §Who has it; handoff §2.
- **Evidence:** The premise's 400 hours is HR administration staff's time, and Discovery selects HR administration staff as the primary affected stakeholder. The PRD's served list names HR process owner, HR lead, Finance, budget owner, IT/tenant owner, data-protection/legal owner and validator; HR administration staff are absent. UJ-3's person is the HR process owner, and no journey covers the chasing, re-keying and reconciliation work the trial is meant to remove.
- **Consequence:** The group whose burden justifies the initiative has no journey or acceptance condition; requirements can optimize for the process owner and validator while the measured burden is shifted rather than removed.
- **Minimum correction:** Add HR administration staff to the served list and a journey (or extend UJ-3) for the administrative work being measured, with the capability and epic that carries it.
- **Detected by:** Native adversarial (A9).

**F-13 — Adoption (OKR-3) is not operationalized and its three-month dependency is inconsistent** *(Major)*
- **Sections/refs:** §OKRs OKR-3; §Invariants INV-33, INV-52, INV-57; §Decision model Effort transfer and adoption (line 92), Evidence validity (line 98); CAP-1–CAP-4; E02.
- **Evidence:** "Adoption of the controlled route" — the route itself (submission channel, who enters requests, what counts as adoption) is undefined and no capability or epic delivers it. Adoption's numerator, denominator and observation point are undefined. INV-52 requires the material effort threshold and any hard FAIL adoption bar before baseline but not the adoption minimum or a decline tolerance; OKR-3's "not falling between three and six months" admits no tolerance. Line 98 says a missing three-month adoption comparison blocks PASS while citing INV-57, which only makes a missing three-month checkpoint "checkpoint only".
- **Consequence:** A mandatory PASS criterion measures an unspecified thing; the adoption minimum can be set post-hoc; missing three-month adoption is both harmless (INV-57) and fatal (OKR-3); a trivial decline blocks PASS with no agreed tolerance.
- **Minimum correction:** Define the controlled route as a capability/E02 deliverable and define adoption's measure; require the adoption minimum and decline tolerance to be fixed in INV-52 before baseline; state that missing three-month adoption blocks PASS under INV-33 (not INV-57).
- **Detected by:** Native adversarial (A12–A14) + edge-case (E40) + additional.

### Minor

**F-14 — "All eleven obligations bind every slice as cumulative gates" contradicts OQ-9/OQ-10 scope** *(Minor)*
- §Problem and users line 40 vs §Epic map Gate sequencing line 267 and OQ-9/OQ-10. The register and gate paragraph limit OQ-9/OQ-10 to a definitive software/outsourcing recommendation, not trial gates. **Correction:** say the nine trial-binding obligations bind every slice and OQ-9/OQ-10 bind Options only.

**F-15 — CAP-2 acceptance is not traceable to invariants** *(Minor)*
- §Capabilities Matrix CAP-2 (line 225) requires received/decision timestamps and "monthly snapshots are reported without summing", but its Requirements column cites only INV-27, INV-34, INV-42. **Correction:** add or cite invariants for timestamp capture and non-summing (counting rules covered by F-02).

**F-16 — UJ-2 and UJ-3 disagree on who records the decision** *(Minor)*
- §Journeys UJ-2 has the line manager "record decision and timestamp"; UJ-3 says "Manager approves; HR records the decision". **Correction:** assign one recorder per step, consistent with INV-21.

**F-17 — INV-19 export approver unnamed** *(Minor)*
- INV-19 bars export "without approval" but names no approver. **Correction:** name the approver and require a recorded approval.

**F-18 — E01 done-when omits the gates E01 delivers** *(Minor)*
- §Epic map E01 Delivers lists trial authorization, budget-owner approval, legal sign-off, measurement-log access, evidence backup/restore, signed SLA and measurement procedure; Done when names only the baseline validation record and no-build decision. **Correction:** make done-when the union of delivered gates, or state the gate table is the authoritative completion test.

**F-19 — E02 done-when creates a circular dependency with E03** *(Minor)*
- E02 Done when includes "the first completed monthly reconciliation is signed after its operating period"; E03 Needs "go-live from E02". **Correction:** separate the go-live milestone from E02 acceptance and move the first reconciliation to E03, or state E03 starts at the go-live milestone.

**F-20 — Epic-map OKR traceability is asserted, not derived** *(Minor)*
- §Capabilities Matrix: CAP-1/CAP-3 → OKR-6; CAP-2 → OKR-4; CAP-4 → OKR-1,2,3,5. §Epic map E02 lists OKR-5, OKR-6 (owns CAP-1/CAP-3, only OKR-6); E03 lists OKR-1 to OKR-6 (owns CAP-2/CAP-4, none moving OKR-6). **Correction:** align each epic's OKR list with its owned capabilities' mappings, or add the missing capability mapping.

**F-21 — No-build stop has no closure/disposition rule** *(Minor)*
- INV-31 stops the initiative; no rule records a closure decision, notifies the budget owner, disposes of E02/E03, or records residual-risk acceptance (Discovery accept-and-monitor requires budget-owner acceptance); the gate table has no no-build row (E01's no-build decision signature exists). **Correction:** add a no-build closure rule and gate-table row.

**F-22 — Component diagnostics have no delivery/verification path** *(Minor)*
- OQ-7 carries "component diagnostics" and the risks omit the bundle-attribution limitation; no invariant, CAP acceptance or E03 deliverable carries them. **Correction:** add an E03 deliverable and acceptance condition; add the attribution limitation to Risks to the whole.

**F-23 — "Four mandatory criteria" vs a five-row decision table** *(Minor)*
- §Decision model line 84 says PASS requires "all four mandatory criteria"; the table has five rows and gives the effort-transfer/adoption row PASS/FAIL/INCONCLUSIVE cells. **Correction:** label the fifth row as a conditional counter-metric/blocking criterion and state how a hard-FAIL finding is recorded.

**F-24 — Three-month adverse checkpoint and monthly SLA remediation lack effects** *(Minor)*
- A valid three-month checkpoint showing effort <20% or cost above baseline has no stated effect or early-stop authority; "Any month below 95% SLA triggers documented remediation" (line 94) has no owner, evidence or consequence. **Correction:** define both.

**F-25 — Platform pause and seasonal repeat lack restart/extension rules** *(Minor)*
- INV-35 pauses measurement on a material platform/entitlement/baseline change with no owner, deadline or restart scope; INV-62 "repeat a season-matched window" does not say whether it replaces the window, consumes the one re-run (INV-59) or requires an extension (INV-41). **Correction:** define.

**F-26 — Decision deadline, six-month report and classification authority gaps** *(Minor)*
- INV-65's 10-working-day decision has no consequence if missed; no owner or due date is named for producing/signing the six-month report (so the clock may never start); overall PASS/FAIL/INCONCLUSIVE classification authority is only implied. **Correction:** name the report owner/due date, the classifying authority and the missed-deadline consequence.

**F-27 — Pre-trial-start SLA change and SLA proposer/signatory separation** *(Minor)*
- INV-68 restarts SLA observation only for changes after trial start; a change after baseline scoring but before trial start has no re-score/restart rule. INV-27 names only the HR lead signatory (Discovery: HR process owner proposes, HR lead signs). **Correction:** add the pre-start rule and proposer role.

**F-28 — Residual measurement-procedure boundaries** *(Minor)*
- INV-30's "more than 10 percent" has no denominator or rounding rule; INV-55's arithmetic mismatch has no consequence; INV-43's "representativeness adjustment" has no method; INV-44's "cover too few requests" has no minimum. **Correction:** define each (or record as OQ-7 trial-plan determinations with owner/stage/evidence).

**F-29 — Cost-boundary wording and OKR-5 variables** *(Minor)*
- Line 96 "If the target equals or exceeds baseline, cost below passes" does not say below the target or the baseline; OKR-5 does not state that €360/€0 are assumptions while actual maintenance and cash are measured inputs. **Correction:** name the boundary and the variables.

**F-30 — Invariant atomicity and INV-21 feasibility** *(Minor)*
- INV-8, INV-35 and INV-70 bundle multiple obligations under one ID; INV-21 says "different people" where Discovery allowed "different roles or people", which may be unstaffable in a small HR team. **Correction:** split compound invariants; allow a documented compensating control for thin staffing.

**F-31 — UJ-4 signatory differs from INV-65** *(Minor)*
- UJ-4 says "HR lead signs (E03)"; INV-65 requires the HR lead, Finance and the budget owner to record the decision. **Correction:** align the journey wording.

### Observations

- **OBS-01 — Native template completeness (partial; reported separately in §7).** Good/Excellent bands unset (OQ-12) and first epic not chosen (OQ-13); both are disclosed/deferred, not to be filled by inventing thresholds.
- **OBS-02 — Proportionality/duplication.** 44,790 bytes / 313 lines; the OKR cells, decision model, invariants, gate table and epic map restate several rules, and §Problem and users exceeds the template's half-page cue. Drift is already visible (OKR-1 formula; line 40 vs line 267). The template's "padding to look thorough is the failure" cue is partially triggered.
- **OBS-03 — OQ-16/OQ-17 recognized.** Recorded as later pilot-owner decisions (not Discovery facts), as the brief directs; no decision-record date or authority citation appears in the PRD (observation only; not a defect).
- **OBS-04 — Capability acceptance table is an instructed Phase 2 addition** (disclosed at line 229); the native matrix has no acceptance column. The provenance note in the body could move to a changelog/frontmatter note.
- **OBS-05 — Mechanical checks.** `spec_lint.py`: 0 findings (advisory). `tickets.py status`: container initiative, 0 tickets, PRD an unadopted draft run. No `progress.py`, no native numerical score, no deterministic gate.

## 4. Independent scenario analysis

| # | Synthetic scenario | Refs | Expected outcome | Outcome implied by the PRD | Conflict / ambiguity |
|---|---|---|---|---|---|
| S-01 | Valid effort PASS (e.g. 45%) and steady-state cost above the validated no-build baseline | OKR-1, OKR-5, INV-48, cost row | FAIL and stop | FAIL and stop | None |
| S-02 | Valid effort 30%, cost PASS, zero-denominator SLA | OKR-1, OKR-4, INV-34, OQ-16 | INCONCLUSIVE | INCONCLUSIVE | None |
| S-03 | Steady-state cost exactly equals the no-build baseline | OKR-5, INV-50, line 96 | Reassess within 10 days; not PASS or FAIL | Same | None |
| S-04 | Effort uncertainty 38–42% (spans 40%); cost or SLA uncertainty spans its boundary | INV-56, decision step 2, OKR-4/5 | Effort inconclusive before thresholds; other criteria undefined | Effort consistent; no uncertainty rule for cost/SLA/no-build | F-01, F-02 |
| S-05 | Baseline SLA 96%; HR lead records a reassessment with no change; trial SLA 96% | INV-42, OKR-4, OQ-6, Discovery | Tighten + re-score, or record guardrail not evidence of improvement | Written no-op reassessment satisfies INV-42; SLA PASS at 96% | F-04 |
| S-06 | Six-month aggregate SLA 90% with "written alternative evidence" | OKR-4, line 90, INV-34, Discovery | FAIL (<95%); alternative evidence only for zero-denominator/N/A | PASS under "or written alternative evidence"; FAIL under "<95%" | F-03 |
| S-07 | Missing three-month adoption comparison; valid six-month adoption | OKR-3, INV-33, INV-57, line 98 | Blocks PASS (INV-33) | Line 98 blocks PASS but cites INV-57, which says checkpoint only | F-13 |
| S-08 | Zero adjustments for six months; log never exercised or verified unused | OKR-6, line 89, CAP-3 | Not PASS; inconclusive | Matches neither PASS nor FAIL | F-07 |
| S-09 | Adjustment has reason, approver and source; approver lacked authority | OKR-6, INV-24/25, Discovery | Unexplained → FAIL | Treated as traceable; "unexplained" undefined | F-07 |
| S-10 | Final-month reconciliation missed; no subsequent month in window | INV-25, line 89 | FAIL/unrecoverable | "Recovered before the next month's reconciliation" cannot be evaluated | F-07 |
| S-11 | Baseline logs contain real request references and dates | INV-37, INV-13/66, line 59, OKR-1 | Real data only after prerequisites; baseline is real-data measurement | INV-37 forbids synthetic-only "in every pilot artifact"; term undefined | F-08 |
| S-12 | Leaver access not revoked within one working day | INV-22, INV-69–71, line 102 | Access-control lapse → suspend/contain/assess, stop if uncontainable | Not classified as a mandatory safety prerequisite | F-05 |
| S-13 | Spend exceeds the authorized cap without new written approval | INV-10/11, INV-39, INV-48 | Unauthorized; suspend/stop; written approval required | Prior-approval rule exists; no cap-breach response | F-10 |
| S-14 | Authorization ends at 8 months; extended baseline 8 weeks + implementation + stabilization + six-month window + 4-week re-run | INV-40/41/43–46/59/65 | Pre-expiry extension or reauthorization; else defined outcome | End date expires before decision; INV-41 has no before-expiry rule; no outcome defined | F-11 |
| S-15 | Cross-season windows; season-matched repeat; one re-run already used | INV-62, INV-59, INV-40 | Defined replace/re-run/extension | Undefined | F-25 |
| S-16 | Approved SLA changes after baseline scoring but before trial start | INV-42, INV-68, INV-35 | Re-score/restart or defer | INV-68 covers only post-start changes | F-27 |

## 5. External pilot scoring rubric (independent; not a native score)

| Dimension | Max | Awarded | Evidence supporting the assessment | Specific deductions |
|---|---:|---:|---|---|
| Discovery fidelity and traceability | 15 | 11 | All 11 Discovery obligations are carried as OQ-1..OQ-11 with owner, stage, evidence and blocked activity; four safety categories bound; assumptions listed (line 184); OQ-16/OQ-17 disclosed as new. | −4: periodic-work normalization lost (F-01); measurement constants/counting/clock/anchor lost (F-02); reassessment outcomes and SLA guardrail lost (F-04); "pilot artifact" undefined (F-08); validator independence and baseline validation altered (F-09); HR administration staff omitted (F-12); access approval/review and adoption route lost (F-06, F-13). |
| Requirements completeness | 15 | 10 | 72 invariants, 4 capabilities, 4 journeys, 3 epic slices, 6 OKRs, 17 OQs, gate table and epic map present. | −5: missing cap-breach response and annual-review consequence (F-10); missing access approval/review (F-06); adjustment approver and classification holes (F-07); safety prerequisite set/owner (F-05); time-box/extension rule (F-11); traceability gaps F-15, F-18, F-20, F-21, F-22. |
| Measurability and testability | 15 | 11 | Most invariants are binary EARS rules; capability acceptance table is concrete; decision table and OKR measures exist. | −4: primary metric under-defined, zero denominator and uncertainty reporting missing (F-01); SLA counting/clock/correction/anchor missing (F-02); adoption measure and minimum undefined (F-13); SLA alternative-evidence criteria undefined (F-03); rounding/denominator details (F-28). |
| Internal consistency and decision logic | 15 | 10 | OQ-16 precedence is coherent; cost equality and effort-below-20% precedence handled; six-month governs and re-run limits mostly clear. | −5: SLA alternative evidence can override a measured miss (F-03); reassessment can be a no-op (F-04); INV-28 vs UJ-4/E01/CAP-4 and INV-54 weakened (F-09); INV-8 vs line 102 (F-05); authorization time-box/extension boundary (F-11); table holes (F-07); F-14, F-16, F-19, F-23, F-31. |
| Safety and risk coverage | 20 | 13.5 | Data loss and personal data adequate; money and access partial; safety lapse/suspension/resumption rules exist; risks to the whole listed. | −6.5: money partial (F-10, −1.5); access partial (F-06, −2); safety prerequisite set, owner, INV-8 conflict, window invalidation and safety-stop route (F-05, −2); pilot-artifact ambiguity (F-08, −0.5); mid-trial restore/invalidation (F-05/OQ-4, −0.5). |
| Solution neutrality and scope discipline | 10 | 9 | No software selection; controlled process-only trial; no-build gate retained; OQ-9/OQ-10 deferred to Options; PASS authorizes no purchase/build; no business-value ranking. | −1: CAP-1 "controlled record" presumes a record capability (inherited, platform undecided) and "operational" labels; otherwise neutral. |
| Handoff readiness | 5 | 2.5 | Epic map, gate table, OQ register and capability matrix give a usable skeleton. | −2.5: 13 unresolved Majors; first epic not chosen (OQ-13); Good/Excellent unset (OQ-12); journeys unconfirmed (OQ-15); E02/E03 sequencing and epic-OKR traceability (F-19, F-20). |
| Documentation proportionality | 5 | 3 | Sections are complete and scannable; tables carry much of the content. | −2: 44,790 bytes/313 lines; the same rules restated in five places; §Problem and users exceeds the half-page cue; drift already visible (F-01, F-14); meta/process notes in body (OBS-02, OBS-04). |
| **Total** | **100** | **70** | | |

**Threshold check:** 70/100 is below the 80/100 approval threshold. The score is an independent manual assessment against the brief's rubric; it is not a calibrated native score.

## 6. Mandatory safety assessment (Requirements phase adequacy)

| Category | Coverage | Relevant requirements / obligations | Missing or contradictory controls | Outstanding downstream evidence | Blocks Requirements approval? |
|---|---|---|---|---|---|
| Data loss and recovery | **Adequate** | INV-2–INV-9, INV-16, INV-18, INV-30, INV-59, INV-72; OQ-4, OQ-8; E01/E02 | No mid-trial restore/invalidation and post-restore reconciliation rule; INV-8 unconditional vs "where applicable and safe"; data-loss lapse classification (F-05); RPO/RTO and schedule deferred. | OQ-4 documented backup plan, restore tests, version retention, snapshot capability and runbook; OQ-8 custody/location/retention. Owners, stages and blocked activities are clear. | No (adequate at this phase); F-05's generic safety rules still require correction. |
| Money and financial exposure | **Partial** | INV-10–INV-12, INV-38–INV-41, INV-48–INV-50, INV-65; OKR-5; OQ-5, OQ-11 | No rule when the cap is reached/exceeded; no consequence for unapproved spend; no annual-review owner, criteria or consequence (F-10). | OQ-5 written approval, cap and actual-cost tracking; OQ-11 trial authorization and decision note. | **Yes** — close F-10 before approval. |
| Personal data | **Adequate** | INV-13–INV-19, INV-66; OQ-1; CAP-1; gate table | "Pilot artifact" undefined, making the synthetic/real-data boundary interpretation-dependent (F-08); INV-19 approver unnamed (F-17). No breach-notification rule (not a Discovery requirement; legal determination is OQ-1). | OQ-1 written legal sign-off/assessment, lawful basis, permitted fields/granularity, retention/deletion rule, subject-access route, consultation; OQ-8 custody. | No (adequate at this phase); close F-08 for enforceability. |
| Access control | **Partial** | INV-13, INV-19–INV-23, INV-63, INV-64, INV-66; OQ-3 | No HR lead grant approval; no periodic access review (F-06); access-lapse classification undefined (F-05); validator independence weakened (F-09, measurement integrity). | OQ-3 approved role model, permission matrix, revocation workflow, access tests before baseline (measurement logs) and go-live (record); OQ-1 legal gate. | **Yes** — close F-06 (and F-05/F-09 safety links) before approval. |

**Safety summary:** 2 of 4 categories adequate, 2 partial. The approval condition "all four safety categories adequate" is not met. Deferred obligations remain acceptable where owner, stage, evidence and blocked activity are clear (OQ-1, OQ-3, OQ-4, OQ-5, OQ-8, OQ-11); the defects above are missing or contradictory **requirements**, not missing later implementation evidence.

## 7. Native rubric and template completeness (separate from the external score)

### Native rubric assessment (qualitative only)

The installed `rubric-planning.md` scale is qualitative: **Strong / Adequate / Thin / Broken**. No numeric scoring, threshold or deterministic gate is defined or enforced natively, and no threshold was invented for this review.

| Native rubric dimension | Rating | Evidence |
|---|---|---|
| Decision-ready | **Thin** | One clear thesis and a decision model with precedence are present, but required outcomes (F-04), metric/counting definitions (F-01, F-02), approval authority (F-06, F-07) and time-box boundaries (F-11) leave key decisions unresolved. |
| Earned | **Adequate** | Grounded in the finalized Opportunity, the 11 Discovery obligations and prior research; no generic NFR or novelty theater. Material Discovery fidelity losses are recorded in F-01..F-13. |
| Testable | **Thin** | Many binary EARS-style invariants and concrete acceptance conditions exist, but primary effort, SLA and adoption measures lack denominators/counting rules, and several boundary outcomes are incomplete (F-01..F-03, F-13, F-28). |
| Honest scope | **Adequate** | Scope, non-goals, assumptions and owner/stage/evidence deferrals are disclosed; OQ-16 and OQ-17 are explicitly marked new pilot-owner decisions. The undefined "pilot artifact" boundary (F-08), extension expiry (F-11) and all-eleven-vs-nine obligation scope inconsistency (F-14) keep this from Strong. |
| Usable downstream | **Thin** | Capability matrix, epic map, gate table and OQ register provide a usable skeleton, but 13 unresolved Major findings, unset Good/Excellent bands (OQ-12), unchosen first epic (OQ-13), epic-OKR traceability gaps (F-20) and duplicate rule restatements limit reliable slicing. |

### Native template completeness (manual inspection; partial)

The installed template's done-when areas were inspected manually; `progress.py` is absent, so this is not a native pass/fail result.

- **Sections present:** Problem and users; OKRs; Scope and non-goals; Invariants; Shared nouns and seams; Journeys; Capabilities Matrix; Epic map; Deferred decisions and risks.
- **Not met — three OKR bands:** Passable and production-measure columns are present, but Good and Excellent are blank for every OKR (OQ-12 records this as a deferred pilot-owner decision). No Good/Excellent thresholds were invented by this review.
- **Not met — first epic chosen:** Three candidate epics are mapped, but first-slice selection is deferred to OQ-13; child epics are unauthorised.
- **Present — matrix and ownership register:** every `CAP-N` maps to owning epics and `OKR-N` targets, and OQ owners/needed-by points are named; semantic epic-OKR traceability still needs correction (F-20).
- **Partially met — slices ready:** epic done-when criteria, gates and invariant atomicity have the gaps recorded in F-15..F-31, and the first slice is not selected.
- **Decision provenance:** OQ-16 and OQ-17 are recognized as recorded later pilot-owner decisions per the review instructions; the PRD itself cites no decision-record date or authority (OBS-03).
- **Other completeness limits:** `spec_lint.py` reported 0 findings, but that check is advisory and does not establish substantive completeness. Native template completeness is therefore **partial**, reported separately from the external score and verdict.

## 8. Review verdict

**Verdict: `REQUIRES_TARGETED_REMEDIATION`.**

This verdict rests on all four approval conditions, not on any single mechanical check:

1. **External score:** 70/100, below the required ≥80/100.
2. **Safety:** 2 of 4 categories adequate (data loss and recovery, personal data); 2 partial (money and financial exposure, access control). The "all four adequate" condition is not met.
3. **Findings:** 0 Critical, 13 Major unresolved, 18 Minor and 5 Observations. The Major findings collectively change possible PASS/FAIL outcomes and leave safety controls incomplete.
4. **Assumptions and authorization boundaries:** the assumptions list and most deferred authorizations are explicit, but the "pilot artifact" synthetic-only boundary (F-08), authorization expiry/extension boundary (F-11) and safety-precondition/owner set (F-05) are not sufficiently explicit for approval.

Native template completeness is partial (OQ-12, OQ-13), reported separately and not used to invent thresholds. This review verdict is **not** authorization to finalize requirements, advance a phase, create epics/tickets, implement, commit or push.

## 9. Recommended minimum remediation scope

Address the 13 Major findings before requesting re-review; the 18 Minor findings and relevant observations should be corrected in the same pass. No child Epic PRDs or implementation artifacts are required at this phase.

1. **Measurement and adoption definitions (F-01, F-02, F-03, F-13):** restore periodic-work normalization and total-minutes-per-request; add Discovery annualization constants, SLA counting/clock/timezone/calendar rules, correction definition and window anchor; restrict alternative evidence to zero-denominator/N/A windows with named approvers and bounded duration; define the controlled route, adoption measure, pre-baseline adoption minimum and decline tolerance, and fix the three-month evidence citation.
2. **Decision outcomes and safety controls (F-04, F-05, F-06, F-07, F-10):** require recorded outcomes for SLA/no-build/cost reassessments; enumerate safety prerequisites and per-category owners/verifiers; qualify INV-8; invalidate/re-run affected measurements after a safety lapse unless evidenced unaffected; define safety-stop disposition; require HR lead access approval and periodic access review; define "unexplained", adjustment approver independence, zero-adjustment/evidence INCONCLUSIVE paths and final-month reconciliation; add cap-breach/unapproved-spend responses and annual-review consequence.
3. **Fidelity, trust boundary and scope (F-08, F-09, F-11, F-12, F-14):** define synthetic-only artifacts vs controlled real-data trial logs; restore baseline validation and independent-validator authority; derive the authorization end date from the plan with pre-expiry extension and expiry outcome; add HR administration staff to the served list and a journey; correct the "eleven obligations bind every slice" statement to match OQ-9/OQ-10.
4. **Traceability and editorial corrections (F-15..F-31):** align CAP-2 citations, UJ-2/UJ-3 recorder, export approver, E01/E02/E03 done-when and dependency, epic-OKR mapping, no-build closure, component diagnostics, "four vs five criteria" wording, report/deadline and classification authority, pre-start SLA change, residual boundary definitions, cost wording, atomicity and UJ-4 signatory. Keep each rule in one place to stop the already-visible drift.

After remediation, re-verify the PRD fingerprint and perform a fresh review round. `OQ-12` and `OQ-13` remain deferred pilot-owner/downstream decisions unless the owner records them; they should not be closed with invented bands or unauthorized epic selection.

## 10. Deviations, limitations and evidence boundaries

- **Only this review record was created.** The PRD, Opportunity, Discovery approval, handoff, BMad assets, configuration and scripts were not modified; no dependencies were installed; no commit, push or destructive operation was performed. Git status shows the PRD folder and this review file untracked.
- **No `progress.py` in this installation.** Native template completion was therefore checked manually against `template-prd.md`; no native completion verdict or score exists.
- **`spec_lint.py` is advisory.** Its 0-finding result does not mean the PRD is substantively complete, consistent or safe.
- **Native review limits:** lens plan executed; `verification-gap` is code-only and not applicable to this document; `structure` and `prose` were performed by the primary reviewer after the two-subagent cap was used for `adversarial` and `edge-case-hunter`; no further rounds, delegation or speculative research were run. Raw subagent candidate outputs are not persisted in this record; consolidated findings are.
- **No new external research** was performed. The review used the installed BMad materials, the finalized Discovery artifacts and the brief's external rubric.
- **External score is a manual judgment:** the 70/100 breakdown is the primary reviewer's independent assessment against the brief's rubric, not a calibrated or deterministic native score. Native rubric ratings are qualitative and reported separately.
- **Recorded decisions:** OQ-16 and OQ-17 were treated as recorded later pilot-owner decisions as instructed; their lack of a cited decision record/date in the PRD is only an observation (OBS-03), not a new blocking finding.
- **Fingerprint:** verified before review and re-verified unchanged after this record was written (`C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C`).

