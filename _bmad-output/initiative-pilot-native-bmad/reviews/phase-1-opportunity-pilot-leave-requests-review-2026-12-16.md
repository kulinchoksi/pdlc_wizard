---
type: review
phase: 1
phase_name: Discovery (analysis)
artifact: ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
artifact_revision: sha256:52297CD18E8DE733B36D058CE2306758790CD02E376692D39D34553150169AD9
reviewed: 2026-12-16
reviewers: fresh-context bmad-review subagents (adversarial; edge-case-hunter)
status: findings-open
verdict: conditional — mandatory corrections required before finalize or approval
---

# Independent Discovery review — Employee Leave Management Opportunity (Synthetic Pilot)

## Context

- **Artifact under review:** [`opportunity-pilot-leave-requests.md`](../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md), frontmatter `status: draft`, updated 2026-12-16.
- **Revision reviewed:** SHA-256 `52297CD18E8DE733B36D058CE2306758790CD02E376692D39D34553150169AD9`.
- **Review trigger:** pilot owner request for an independent Discovery review after settling all ten Opportunity sections; this is not a finalize or advancement action.
- **Reviewer context:** two fresh-context subagents ran native `bmad-review` lenses independently: `adversarial` and `edge-case-hunter`. Each read its lens reference file and the artifact; both also read the linked research report and claims ledger for consistency checks. Neither edited files, invoked skills or spawned subagents.
- **Native customization resolved:** `uv run _bmad/scripts/resolve_customization.py --skill .agents/skills/bmad-review --project-root . --key workflow` returned `output_format: both`, `report_path: ""`, `reader_type: humans`, `style_guide: Microsoft Writing Style Guide`, `review_guidance: []`, and the shipped lens set. Because `report_path` is empty, the invoking workflow persisted this per-run file under `reviews/` per `_bmad-output/README.md`.
- **Lenses not run in this pass:** `structure` and `prose` (editorial) were not run; the requested review was substantive business reasoning. `verification-gap` is code-only and inapplicable to a document.
- **Native limitations disclosed:**
  - `bmad-review` emits findings only and explicitly carries no severity, priority or ranking. Severity, mandatory-versus-optional classification, consolidated dispositions, the safety-category assessment and the rubric score below are the invoking workflow's triage of the lens findings, not native lens output.
  - Native `bmad-review` has no dedicated safety-category, rubric-scoring or disposition script. No custom skill, script, lens or quality gate was introduced; the triage is recorded in this Markdown evidence file. The template's `rubric-planning.md` was applied by reading it directly.
  - The edges/risks in the four safety categories are drawn from the lens findings plus the artifact and research report; they are preliminary Discovery risks, not a legal or compliance assessment.

## Rubric score (`rubric-planning.md`)

**Verdict (two sentences):** The Opportunity has a clear thesis and honest synthetic framing, and its direction — validate the baseline, pilot controlled process-only changes first, commit no software — follows from the evidence reviewed. It is **not yet ready to finalize or approve** because the four safety categories are unaddressed, the cost target and break-even are not tied to the validated baseline, and key measurement and threshold edge rules are undefined.

**The three fixes that matter most:**

1. Add the four mandatory safety treatments: personal-data handling, access roles and segregation of duties, backup/restore/rollback and evidence retention, and cash authority/spend cap.
2. Bind the measurement design to the validated baseline: cost-target formula and precedence, SLA definition and aggregation, 6-month deciding window and missing-data rule, four-week-to-annual threshold annualisation, four-case threshold truth table, inconclusive ownership, and independent verification.
3. Correct the alternatives and cost presentation: conditional break-even, low-code Premium worst case, the "3–5×" basis, process-only control-effort assumption, and explicit `[ASSUMPTION]` tags for the 12% corrections rate and the Why-now threshold crossing.

| Dimension | Rating | Basis |
|---|---|---|
| Decision-ready | **Strong** | One clear thesis (process-only trial first, no software commitment); trade-offs and provisional status stated; alternative costs tabulated. Authorisation role and end-of-trial decision owner need naming (MJ-11). |
| Earned | **Adequate** | No persona, novelty or boilerplate theater; synthetic inputs tagged; but the 12% corrections figure is untagged, and cost figures recur across sections without derivation links. |
| Testable | **Adequate** | PASS/FAIL/INCONCLUSIVE bands, measurement period, owners and evidence defined; threshold boundaries, annualisation, SLA aggregation, cost precedence and missing-data rules are incomplete. |
| Honest scope | **Adequate** | Non-goals stated (internal-only, no revenue, no purchase/build commitment); inferences mostly tagged; Why-now crossing and 12% corrections are stated as fact; safety categories absent. |
| Usable downstream | **Adequate** | Terms mostly consistent; "correction" and "unexplained adjustment" undefined; euro figures need a derivation pointer to the research report; safety requirements need to be carried into any trial plan. |

**Template `done when` check:** The recommendation follows from the sections and a reader could disagree on the stated evidence. That condition is met at outline level, subject to the mandatory corrections below.

## Four mandatory safety categories (preliminary assessment)

| Category | Applicability | Preliminary risk | Evidence in artifact | Gap | Disposition |
|---|---|---|---|---|---|
| **Data loss** | Applies to the proposed single controlled leave record and measurement evidence. Not applicable to the Discovery artifact's contents, which are synthetic only. | **High if unaddressed** — concentrating all records in one owned file is riskier than today's several copies without backup/restore. | "one owned leave record", "protected structure, change history, adjustment log", "monthly reconciliation with named sign-off", "retain raw evidence for the trial and the annual review" (Success measures; Critical success factors). | No backup, tested restore, version-history retention, year-end snapshot, rollback procedure, evidence custodian, storage location or retention period. | **Mandatory — CR-3, MJ-13** |
| **Money** | Applies to the process-only trial (€1,800 implementation + €360/yr maintenance are synthetic assumptions) and any future software. No cash spend or purchase is authorized by the artifact. | **Low immediate** (no software commitment, no cash spend authorized); **Medium** if trial effort or Power Apps Premium (≈ €26,670/yr subscription) is treated as free or unbudgeted. | "€18,000 is the cost of staff time already being spent, not a cash saving"; "€11,160/year provisional target, subject to measured results and validated costs"; "no purchase, build or process change is authorized by this document" (Recommendation). | No cash ceiling, spend approver, approval threshold or budget line; Premium exposure omitted from the Opportunity; trial staff time not explicitly bounded for approval. | **Mandatory — CR-4** |
| **Personal data** | Applies to the future real leave records the process would hold (dates, leave type, possible health/family status). The Discovery artifact itself uses synthetic data only; no real person or dataset is described. | **High if unaddressed** for real operation — a consolidated leave record can become a searchable health-and-family record. | "Synthetic context only … No real organization, person or dataset is described anywhere in this run"; leave requests are the subject of the process. Research evidence cites FMLA (medical leave). | No lawful basis, minimisation rule, special-category handling, retention/deletion, subject-access route, disclosure limit, DPO/legal role, or redacted audit sampling; no rule keeping diagnosis/supporting documents out of the shared record. | **Mandatory — CR-1** |
| **Access control** | Applies to the proposed controlled record, adjustment log and measurement evidence. | **High** — the diagnosed failure is several people editing one shared spreadsheet; "protected structure" does not define who may read, edit or approve. | Current state: "a shared spreadsheet edited by several people" (Alternatives). Proposed: "protected structure", adjustment log "with reason and approver", "named HR lead signs off" (Success measures; Critical success factors). | No role model, least privilege, read-versus-edit separation, approver/recorder/reconciler segregation of duties, joiner/leaver revocation, shared-credential ban, or access logging. | **Mandatory — CR-2** |

No category is justified as non-applicable to the proposed process. For the synthetic Discovery artifact alone, personal data and data loss are non-applicable to its current contents (no real data), but they remain applicable to the process design it specifies.

## Consolidated triage

Severity: **Critical** = safety, authorization or factual-contradiction issue blocking finalize/approval; **Major** = mandatory reasoning, traceability or measurement gap that could change the decision; **Minor** = optional improvement or trial-plan detail. Dispositions are proposed by the invoking workflow; no artifact edits were applied after this review.

### Critical — mandatory

| ID | Finding | Lens refs | Disposition |
|---|---|---|---|
| CR-1 | **Personal data handling absent.** No lawful basis, minimisation, special-category rule, retention/deletion, subject-access route, disclosure limit, DPO/legal role, or rule keeping diagnosis/supporting documents out of the shared record; audit sampling may expose leave reasons to all editors. | A20, A19, E24 | **Accept — mandatory.** Add a data-handling section/constraint; restrict audit sampling to redacted data; name data-protection/legal owner. |
| CR-2 | **Access control role model absent.** "Protected structure" does not define roles, least privilege, read/edit separation, segregation of duties (approver = recorder/reconciler today), joiners/leavers or access logging. | A22, E23, E24 | **Accept — mandatory.** Define role-based permissions, revocation within 1 working day, no shared credentials, approver ≠ recorder/reconciler, access logging. |
| CR-3 | **Data loss / backup / rollback absent.** No backup, tested restore, version-history retention, year-end snapshot, rollback procedure or evidence custodian; one consolidated file concentrates risk. | A21, E25, E22 | **Accept — mandatory.** Add version retention, backup with tested restore, year-end snapshot, documented rollback and evidence custodian/storage/retention; lost evidence makes a window inconclusive. |
| CR-4 | **Money / cash authority absent.** No cash ceiling, spend approver or approval threshold; Power Apps Premium exposure (≈ €26,670/yr) omitted; trial staff time and €1,800 + €360/yr synthetic cost not bounded by an approval rule. | A23, E27, A19 | **Accept — mandatory.** State no spend without named approval; cap process-only trial spend; surface Premium subscription as unbudgeted if required; Finance validates cost. |

### Major — mandatory

| ID | Finding | Lens refs | Disposition |
|---|---|---|---|
| MJ-1 | **Break-even presented unconditionally.** "55–67% to beat process-only" holds only if process-only achieves the assumed 40% (€11,160); if process-only achieves 20% (€14,760), a dedicated tool wins earlier (Calamari at about 35% removed). Comparison also mixes 40% (process-only) and 50% (dedicated) assumptions. | A1, E16 | **Accept — mandatory.** Qualify the break-even inline and state the reduction assumption behind each cost row; add a short sensitivity line/table. |
| MJ-2 | **Cost target not tied to validated baseline; precedence/stop rule missing.** €11,160 is algebraically the 40% case on the unvalidated 400 h premise; "Reassess" has no owner/date; hours pass vs cost exceed precedence undefined; >€18,000 only says "reassess"; €11,160 is steady state while year-one cost is €12,960. | A2, A3, E12, E13, E14, E15 | **Accept — mandatory, keeping €11,160 as provisional target per user instruction.** Add formula `€360 + validated baseline hours × 0.60 × €45` with worked examples; state precedence (hours fail overrides cost pass; cost above €11,160 triggers reassessment regardless of hours; >€18,000 is a stop/fail); name reassessment owner/date; state steady state excludes the year-one €1,800 and how it is assessed. |
| MJ-3 | **SLA undefined/unbounded; no change control or aggregation rule.** No approving role, no baseline attainment against the same SLA, no start-blocker if unsigned, no mid-trial change rule, no denominator (withdrawn/overdue-open/zero-approval months), no monthly aggregation rule. | A4, E6, E7, E8 | **Accept — mandatory.** SLA proposed by HR process owner and approved by named HR lead, recorded before baseline; baseline attainment measured against it; trial does not start until signed; change restarts window; only decided approvals count, overdue-open count as misses, zero-approval month N/A; define aggregation (any month below 95% fails or six-month average). Optional: require measurable improvement over baseline attainment. |
| MJ-4 | **Measurement self-reported, incomplete and not like-for-like.** HR process owner authors the logs and benefits from PASS; per-request log under-captures periodic reconciliation/year-end work; four-week windows fall in different seasons; no request count or uncertainty reporting. | A6, A7, A8, E20, E21 | **Accept — mandatory.** Add independent re-time/validation sample (HR lead or Finance, e.g. at least 30 requests per window, discrepancy over 10% invalidates the window); log periodic work separately and include it in the annual total; compare per-request minutes or season-matched windows; report request counts. |
| MJ-5 | **Window, missing-data and inconclusive rules missing.** 3-month and 6-month results may disagree or be missing; incomplete baseline has no extension rule; no stabilisation exclusion or mid-trial-change logging; inconclusive band and failed-trial outcomes have no owner, method or deadline. | A9, E1, E2, E17, E18, A26, E26 | **Accept — mandatory.** State 6-month window governs and 3-month is a checkpoint; missing/invalid window is inconclusive and re-run; incomplete baseline extends up to 4 weeks then trial does not start and is reassessed; exclude first 2 weeks as stabilisation and log mid-trial changes; name investigator/owner, method, deadline and decision record for inconclusive/failed outcomes. |
| MJ-6 | **12% corrections rate untagged and "correction" undefined.** The rate decides the second no-build condition but is absent from the table, research report and ledger; "correction" is never defined or counted. | A10, E19 | **Accept — mandatory.** Tag `[ASSUMPTION: 12% of requests require a correction, synthetic, not measured]`; define correction operationally (e.g. re-keyed/changed after entry, resubmitted request, rejected-and-returned approval); state counting basis in the four-week baseline and annualise. |
| MJ-7 | **No-build threshold cases and annualisation undefined.** Four-week baseline compared with annual ~100 h/year with no conversion; only one condition holding has no rule; both holding has no owner/output/record. | A11, E3, E4, E5 | **Accept — mandatory.** Add annualisation `four-week hours × 46 ÷ 4`; add four-case truth table; both conditions → no-build/reassess; exactly one → mandatory reassessment/investigation before trial proceeds; name decision owner (HR lead with Finance), output and record. |
| MJ-8 | **Alternatives factual/assumption corrections.** "Second platform costs 3–5× dedicated tools" is subscription-only (steady-state total is 1.7–2.0×); low-code row omits Power Apps Premium worst case (≈ €37,110 steady / €47,310 year 1) and assumes unverified AppSheet coverage; process-only control effort is not costed or declared inside the residual while software carries maintenance. | A12, A13, A14 | **Accept — mandatory.** Correct the multiple basis or drop it; make low-code three-way incl. Premium worst case and carry into Recommendation; state explicitly whether control work is inside the 240 h residual or add a control-effort assumption line. |
| MJ-9 | **Why-now crossing stated as fact though unmeasured.** Headcount growth and threshold crossing are unverified; no headcount trend supplied; synthetic inputs would cross at ~30 employees. | A24 | **Accept — mandatory.** Tag as synthetic/unverified until baseline measured; phrase as conditional on the premise. |
| MJ-10 | **"Unexplained" adjustment undefined; missed reconciliation unhandled.** No definition/adjudicator for unexplained; tolerance change proposed by reviewer conflicts with user's zero-unexplained requirement; missed monthly reconciliation/sign-off has no consequence. | A5, E10, E11 | **Reject tolerance change — user-mandated "zero unexplained adjustments" retained. Accept definition/adjudicator and reconciliation consequence as mandatory.** Define unexplained as lacking reason, approver or source record; name adjudicator; missed reconciliation is a traceability fail or mandates recovery before next month. |
| MJ-11 | **Authorisation gate and decision owner unclear.** "Go" sits beside "not authorization"; no named authorising role, authorisation artifact, decision date, or owner for the end-of-trial gate; material condition changes mid-trial unhandled. | A26, E26 | **Accept — mandatory.** Name authorising role (role, not person), authorisation record, end-of-trial decision owner/date at the 6-month window; state no trial activity starts without explicit approval and material Microsoft 365/incumbent changes pause measurement and trigger reassessment. |
| MJ-12 | **Stakeholder roles missing.** Budget owner, Microsoft 365 tenant/licensing owner, data-protection/legal owner and employee representatives/works council are not named with decision rights. | A19 | **Accept — mandatory.** Add a role-based stakeholder/decision-rights list (budget owner, licensing owner, data-protection owner, employee representatives, authorising role). |
| MJ-13 | **Evidence custody/retention missing.** No custodian, storage location or retention period; loss of raw evidence or custodian departure makes results unverifiable. | E22 | **Accept — mandatory.** Name evidence custodian, storage, retention period; lost evidence makes the window inconclusive. |

### Minor — optional improvements

| ID | Finding | Lens refs | Disposition |
|---|---|---|---|
| OP-1 | Process-only downside range (€18,360 at 0%, €14,760 at 20%, €11,160 at 40%; matches no-build at about 2%). | A15 | **Accept — optional.** Add range and match point. |
| OP-2 | Process-only bundles record control, SLA and reconciliation; FAIL cannot attribute the cause. | A16 | **Defer to trial plan — optional.** State the trial measures the bundle and add per-component diagnostics. |
| OP-3 | Outsourced/managed leave administration (BPO/PEO) not considered; no-build lacks an explicit accept-risk framing. | A17 | **Optional, scoped limitation.** Add a one-line coverage limitation that managed/outsourced options were not researched in this run; frame "accept and monitor" if leadership wants it. Not a blocking gap because the research plan's dimensions were approved. |
| OP-4 | Line managers and employees are excluded as cost-bearers though the change shifts approval work to them; no adoption measure. | A18 | **Defer to trial plan — optional.** Add secondary measure for manager approval time/effort and employee re-submission; add adoption to CSFs later. |
| OP-5 | Staleness, synthetic FX and $5 per-app SKU end-of-sale provenance dropped. | A25 | **Accept — optional.** Add provenance line (FX synthetic, re-check dates 2027-03-07 / 2027-03-16, SKU end 2026-01-02). |
| OP-6 | Euro figures quoted without in-document derivation. | A27 | **Accept — optional.** Add derivation footnote or link each figure to research report section 5 row. |
| OP-7 | Adjustment log may never be exercised if zero adjustments are logged. | E9 | **Accept — optional.** Add minimum-evidence check: zero logged requires evidence that none occurred; sample verified. |

## Raw findings by lens

Kept in full; overlaps are note in the consolidated triage above rather than deduplicated here. No severity or ranking is assigned inside the raw lens output (per `bmad-review`).

### Adversarial lens (27 findings)

| # | Location | Trigger condition | Guard snippet | Potential consequence |
|---|---|---|---|---|
| A1 | Recommendation — break-even | 55–67% presented unconditionally; valid only if process-only achieves assumed 40% | State condition inline; add sensitivity table | Reader treats 55–67% as tool hurdle and dismisses a tool that beats a 20% process-only result |
| A2 | Success measures — cost target | €11,160 is 40% on unvalidated 400 h premise, contradicting baseline-first instruction | Express target as formula bound to validated baseline; worked examples | Target inherited from premise it was meant to replace |
| A3 | Success measures — cost row | "Reassess" breaks PASS/FAIL/INCONCLUSIVE vocabulary; action/owner/date undefined | Use same vocabulary; name decision owner, date, artifacts | Unfavourable cost result has no defined consequence |
| A4 | Success measures — SLA | SLA undefined/unbounded; no baseline attainment; bar can be met by generous SLA | Proposed by HR process owner, approved by named role, recorded before baseline; baseline attainment measured | 15-day SLA and 98% attainment reports success without change |
| A5 | Success measures — traceability | Zero-tolerance bar on manual process with ~115 corrections/yr; one clerical slip fails trial | Replace with bounded tolerance and resolution window (see disposition override) | False negative pushes toward software; invites backfilling |
| A6 | Success measures — owner | Every measure self-reported by HR process owner; Finance validates only cost | Independent re-time sample (e.g. ≥30 requests/window; >10% discrepancy invalidates) | Unverifiable 40% becomes basis for decision |
| A7 | Success measures — evidence | Per-request log under-captures periodic reconciliation/year-end work | Log periodic work separately and include in annual total | Baseline under-counted; reduction inflated; threshold spuriously tripped |
| A8 | Success measures — period | Four-week windows in different seasons; no sample-size reasoning | Match calendar months or adjust for seasonal volume; report request count and confidence interval | Seasonal artefact reads as 40% reduction |
| A9 | Success measures — period | No stabilisation/exclusion period; 3-month FAIL vs 6-month unresolved; mid-trial tweaks unlogged | Exclude first two weeks as stabilisation; 6-month decides; record changes in adjustment log | Implementation dip or unrecorded tweaks distort verdict |
| A10 | How big / threshold | 12% corrections untagged, unsourced, absent from table/report; "correction" undefined | Tag synthetic assumption; define correction; state baseline counting | Stop rule rests on a figure appearing from nowhere |
| A11 | Problem / threshold | Conjunctive threshold partial cases undefined | Four-case truth table with stated decisions | Mixed baseline interpreted after seeing numbers |
| A12 | Alternatives — incumbent add-on | "3–5×" is subscription-only; steady-state total is 1.7–2.0× | State basis explicitly or drop multiple | Reader finds 2× where text claims 3–5× and distrusts table |
| A13 | Alternatives — low-code | Binary omits Power Apps Premium worst case (€37,110/€47,310); assumes unverified AppSheet coverage | Three-way row incl. Premium worst case; carry into Recommendation | Low-code appears ~€13,000/yr cheaper than worst case |
| A14 | Alternatives — process-only | Control effort (reconciliation, SLA reporting, adjustment log) not costed while software carries maintenance | Add control-effort line or state it sits inside 240 h residual | Recommended option understated; ranking may reverse |
| A15 | Alternatives — process-only | Zero-improvement downside (€18,360 > €18,000 no-build) not stated | Publish €18,360 / €14,760 / €11,160 range | No signal that recommended option has a downside case |
| A16 | Alternatives — process-only | Three separable changes bundled under one 40% assumption; FAIL cannot attribute | Decompose with per-component expectations or state bundle limit | Negative result gives no next-step evidence |
| A17 | Alternatives — six options | No outsourced/managed option; no-build not framed as legitimate accept-risk choice | Add managed/outsourced row and accept-and-monitor row | Option set appears preselected |
| A18 | Who has it | Managers/employees excluded as cost-bearers though change shifts work to them | Add manager approval time/effort and employee re-submission measures; CSF adoption | HR hours fall while total organisational cost rises |
| A19 | Who has it / CSFs | Budget owner, tenant/licensing owner, data-protection owner, employee representatives missing | Role-based stakeholder table with interest and decision right | Change proceeds without required consultation/sign-off |
| A20 | General — personal data | Absence records can reveal health/family status; no lawful basis, retention, minimisation, subject access | Add data-handling section; keep special-category data out of shared record; name DPO role | Consolidated record creates compliance exposure larger than saving |
| A21 | CSFs / Evidence — data loss | "Change history" only; no backup, restore, version retention or snapshot | Version history retention, daily backup with tested restore, year-end snapshot | One corrupted file destroys 120 employees' balances |
| A22 | CSFs — access control | Only "protected structure"; no role model, least privilege, access logging or leavers rule | Named roles (owner edit, approver, employee own, auditor read-only); revocation within 1 day | Audit-trail claim cannot be evidenced; leavers retain visibility |
| A23 | Cost target / budget | Money only as staff time; no cash ceiling, approval threshold or budget line; Premium exposure absent | Cash authority statement; spend approver/cap; Premium ≈ €26,670/yr unbudgeted | "Free" decision becomes recurring unbudgeted subscription |
| A24 | Why now | Threshold crossing asserted though Problem says unmeasured; no headcount trend | Tag assumption; state crossing unverified until baseline measured | Readers treat crossing as established and skip baseline |
| A25 | Alternatives / General | Staleness map, $5 SKU end-of-sale and synthetic FX dropped though every euro figure derives from them | Carry provenance line | Reuse after prices change or recompute at real FX without warning |
| A26 | Recommendation / Status | "Go" beside "not authorization"; no authorising role, artifact, date or end-of-trial owner | Explicit ask to named role to authorise time-boxed trial ending at 6-month decision | "Go" read as approval, or trial stalls for lack of decision owner |
| A27 | Alternatives / Recommendation | Precise euro figures with no derivation; inputs only in research report | Derivation footnote or link to research section 5 row | Reviewer cannot reproduce figures; arithmetic errors survive |

### Edge-case-hunter lens (27 findings)

| # | Location | Trigger condition | Guard snippet | Potential consequence |
|---|---|---|---|---|
| E1 | Success measures — hours | 3-month and 6-month outcomes disagree or one window missing | 6-month governs; missing/invalid → inconclusive and re-run | Verdict undetermined; conflicting readings |
| E2 | Success measures — baseline | Four-week baseline logs incomplete, invalid or too few requests | Extend up to four weeks; if still invalid, trial does not start and is reassessed | Trial starts on unmeasured premise or stalls |
| E3 | Success measures — baseline/threshold | Four-week baseline compared with annual ~100 h threshold without conversion | Annualise: four-week hours × 46 ÷ 4 | Stop/continue depends on undefined annualisation |
| E4 | Success measures — threshold | Only one no-build condition holds | State one-condition rule (mandatory reassessment) | No rule whether trial proceeds |
| E5 | Success measures — threshold | Both no-build conditions hold ("stop and reassess") | Name decision owner, output, deadline, record | No accountable owner to halt trial |
| E6 | Success measures — SLA | SLA not agreed/recorded before trial, or changed mid-trial | No start until SLA signed; change restarts observation window | 95% attainment has no defined basis |
| E7 | Success measures — SLA | Zero-approval month; withdrawn, cancelled or open-past-SLA requests | Only decided approvals count; overdue-open = misses; zero-approval month N/A | 95% undefined or distorted |
| E8 | Success measures — SLA | One month below 95% while others meet it | Define aggregation (single month fails or six-month average) | Pass/fail depends on undefined aggregation |
| E9 | Success measures — traceability | Zero adjustments logged; log never exercised | Minimum-evidence check; zero logged requires evidence none occurred | Traceability passes without evidence control works |
| E10 | Success measures — traceability | Adjustment has reason but sufficiency or approver authority disputed | Define "unexplained" and adjudicator; missing reason/approver/source record fails | Pass/fail rests on unstated judgement |
| E11 | Success measures — traceability | Monthly reconciliation or HR lead sign-off missed | Missed reconciliation is fail or mandates recovery before next month | Gap passes unremedied or criterion unevaluable |
| E12 | Success measures — hours/cost | Hours pass but cost exceeds €11,160, or reverse | Cost above €11,160 triggers reassessment regardless of hours; hours fail overrides cost pass | Conflicting criteria leave verdict undefined |
| E13 | Success measures — cost | Validated cost above €18,000 no-build baseline; only "reassess" defined | Cost above €18,000 is fail; reassess only €11,160–€18,000 with owner/deadline | Trial continues on option costlier than doing nothing |
| E14 | Success measures — cost | Year-one cost €12,960 exceeds €11,160 target during trial | State €11,160 applies steady state only and how €1,800 one-off is assessed | Criterion cannot be met in year one; verdict ambiguous |
| E15 | Success measures — cost | Measured baseline differs from 400 h premise behind €11,160 | Recompute €11,160, €14,760 and 55–67% from validated baseline | Stale synthetic target applied to different baseline |
| E16 | Alternatives / Recommendation | Dedicated tool at 50% compared with process-only at 40% | Hold reduction constant or state basis | Break-even and gap misstated |
| E17 | Success measures — inconclusive | Trial lands in 20% to <40% inconclusive band | Name investigator, method, deadline, decision options | Inconclusive result drifts |
| E18 | Recommendation — flip conditions | Trial fails SLA, traceability or hours; tool reconsidered | Assign decision owner, deadline, decision record | Failed trial proceeds without owner/deadline |
| E19 | Success measures — threshold | "Correction" definition and monthly counting basis undefined | Define correction (re-keyed/changed after entry) and count over four-week baseline | Threshold cannot be evaluated consistently |
| E20 | Success measures — owner | HR process owner measures/reports baseline on own process | Independent baseline validation by HR lead or Finance before trial | Self-measured baseline can be shaped |
| E21 | Success measures — period | Four-week baseline and follow-ups cover different leave seasons | Compare per-request minutes or season-matched windows | Reduction reflects season, not change |
| E22 | Success measures — evidence | Raw evidence/timestamps lost, or custodian leaves before audit | Name custodian, storage, retention; lost evidence → inconclusive | Results unverifiable |
| E23 | Success measures — traceability/owner | Same HR process owner records, approves and reconciles adjustments | Separate duties; log approver per adjustment | Unauthorized adjustments undetected |
| E24 | Success measures — evidence/reasons | Leave or adjustment reasons visible to all shared-record editors | Role-based access; audit sampling uses redacted data | Personal/health leave data exposed |
| E25 | CSFs — controlled record | Trial fails/stops or record unavailable; revert to shared spreadsheet | Document rollback: restore verified copy, controlled record read-only, reconcile balances | Records lost or balances unverifiable during revert |
| E26 | Recommendation — status | User approval withheld, or Microsoft 365/incumbent conditions change mid-trial | No trial activity without explicit approval; material changes pause measurement and reassess | Trial proceeds unapproved or ignores changed conditions |
| E27 | Recommendation / CSFs — budget | Trial incurs €1,800 implementation + €360 maintenance without approved budget | Name spend approver and cap before trial starts | Unapproved spend or stalled work |

## Verdict and outstanding issues

**Verdict: Conditional — not approved for finalize or advancement.**

- The Opportunity's substantive direction is sound and consistent with the completed research report: validate the baseline, pilot controlled process-only improvements first, make no purchase or development commitment.
- **Mandatory corrections before finalize/approval:** CR-1 through CR-4 and MJ-1 through MJ-13 (above). These close the four safety categories, bind the cost target and break-even to the validated baseline, complete the threshold and measurement edge rules, correct the cost-table statements, and name the authorisation/decision owners.
- **Optional improvements:** OP-1 through OP-7.
- **Rejected finding:** A5's tolerance change to the zero-unexplained-adjustments criterion conflicts with the pilot owner's explicit success-measure instruction; the underlying definitional gap is accepted under MJ-10.
- **Outstanding after remediation:** re-review the corrected Opportunity as `reviews/phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r2.md` (per repository convention), then obtain explicit user approval. Discovery finalize, Requirements advancement, commits and pushes remain withheld pending that approval.

**Proposed disposition path:** accept CR and MJ items as mandatory corrections, apply them to the Opportunity, run the `-r2` re-review, then present the corrected document to the pilot owner for explicit approval. OP items may be applied in the same pass or deferred. No artifact changes were made by this review.
