---
type: customization-requirements
milestone: "7.3"
status: draft
edition: consolidated
updated: 2026-12-19
baseline_commit: 4c2fb532860f2752612515f4b1a3dfd3eb30e1af
bmad_version: "7.2.1"
tea_version: "4.10.3"
---

# PDLC Wizard customization requirements

## 1. Decision and evidence

This consolidation retains all 34 requirement families and 45 clause identifiers. It is ready for architecture work. Independent acceptance, pilot execution and release authorization remain separate decisions.

**Proposed decision.** Retain BMad for elicitation, artifact preparation and review. Add the smallest controls that can reject an invalid official handoff, explain the rejection and recover from interruption. First demonstrate this across Discovery and Requirements. Reserve judgment on the remaining phase implementations until their contracts are exercised.

This draft belongs to the planning store pending adoption. It authorizes no architecture, experiment, spend, implementation or real-data use. Preserve existing IDs at adoption. The milestone numbers in this register describe the wizard, independent of any pilot's business requirements.

| Key and location | Evidence and limits |
|---|---|
| [V](../../docs/pdlc-wizard.md) 53–138, 215–233 · [G](../../AGENTS.md) 7–17 · [S](../README.md) 44–71, 91 | Product intent, repository rules and artifact conventions. Intent alone establishes no runtime capability. |
| [M](../initiative-pilot-native-bmad/native-bmad-pilot-evaluation.md) 14–50 | Milestone 6 execution evidence reported by the pilot. M1–M16 below mean numbered objectives in its evaluation table. Only Discovery and Requirements ran. |
| [D](../initiative-pilot-native-bmad/reviews/phase-1-discovery-approval-2026-12-16.md) §2 · [H](../initiative-pilot-native-bmad/phase-1-to-2-requirements-handoff-2026-12-16.md) §4 | Discovery recorded external 90/100, an administrative close and eleven obligations carried forward. |
| [R](../initiative-pilot-native-bmad/reviews/phase-2-requirements-approval-2026-12-18.md) §§1–3 | Requirements received external pilot approval as a native draft. The 90.5 score preceded the targeted expiry correction. Native completion remained open. |
| SB · owner-supplied Milestone 7.2 evidence | Both remediation runs left semantic issues after clean lint. Finding labels drifted in one summary. Preserve identity and verify closure independently. No runtime dependency follows. |

Baseline discrepancies remain separate work. D1 and D2 concern historical README and agent context, D3 the reported project spelling, D4 review folders appearing as candidate runs, D5 placement resolved here under notes, D6 roadmap wording. Personal configuration and local Windows execution remain owner-reported. This assessment uses committed sources.

## 2. Native reuse map

Keys below identify inspected source ranges at the baseline commit. Evidence types are inspected source, reported execution, observed failure, owner-supplied benchmark and inference. Unverified host claims stay open. Numbered M references identify what the pilot actually exercised. Any gap attributed only to source inspection is an inference within that scope.

| Source | Useful behavior and boundary |
|---|---|
| [N](../../.agents/skills/bmod-method/help/routing.toml) module and routes · [P](../../.agents/skills/bmod-method/doc-templates/template-prd.md) 29–57 | Routes work by scope. The initiative template expects graded targets and an epic map. Deferred decisions can prevent native closure. |
| [F](../../.agents/skills/bmad-facilitate/SKILL.md) 14–78 · [J](../../.agents/skills/bmad-facilitate/references/finalize.md) 29–39 | Facilitation saves drafts, assumptions and section progress. Draft creation can precede detailed discussion. Close changes content. |
| [I](../../.agents/skills/bmad-review/SKILL.md) 36–52 · [B](../../.agents/skills/bmad-review/customize.toml) 19–141 · [Y](../../.agents/skills/bmod-method/doc-templates/rubric-planning.md) opening rubric | Lenses support separate reviewers when available, with sequential fallback. Findings are unranked. A configured report path alone cannot prove independent acceptance. |
| [O](../../.agents/skills/bmod-method/doc-templates/template-tech-evaluation.md) 18–85 · [A](../../.agents/skills/bmod-method/doc-templates/template-arch-spine.md) 47–72 · [W](../../.agents/skills/bmad-agent-po/references/slice.md) 20–28 | Precommit disqualifiers and weights, document architecture and check existing implementation conflicts. Full Options through Planning remains untested. |
| [T](../../_bmad/method/scripts/tickets.py) 1703–25, 2558–2718 · [L](../../_bmad/method/scripts/spec_lint.py) 39–65, 380–414 | Container discovery, coverage and ID checks, and phrasing lint. Clean output cannot establish upstream completeness or semantic agreement. |
| [C](../../.agents/skills/bmad-customize/references/central-and-rules.md) 9–27 · [X](../../.agents/skills/bmad-customize/references/document-templates.md) 19–26 · [K](../../_bmad/scripts/config_utils.py) 2771–2919 | Sparse rules, additive completion guidance and configured sources or destinations. External interoperability is unverified. |
| [U](../../.agents/skills/bmod-toolsmith/help/shapes.md) 12–22 · [E](../../.agents/skills/bmad-eval/customize.toml) 15–26 | Toolsmith offers extension choices. The evaluation command needs host validation. No packaging choice is assumed. |

### 2.1 Evidence for specific reuse decisions

These locators supplement the source keys. Numbers in the first column refer to PDLC-REQ clauses. Pilot observations describe that run only. A documented feature still needs a host check when marked F.

| Clauses | Source and gap | Evidence to retain |
|---|---|---|
| 01–02, 07–08, 24 | N routes and O lines 18–24 cover scope and weighted selection. [Opportunity](../../.agents/skills/bmod-method/doc-templates/template-opportunity.md) lines 19, 43 and 60–61 allow rejection. Neither proves all six options get equal scrutiny. | M1, M6, X2 and X3 |
| 04–06, 13, 21–23 | G14 supplies the question limit. F52–78 supports amendments but writes a draft at line 54. A plan-first instruction must run before facilitation. | M2–5 and M15, saved plan and sample turns |
| 03, 09–12, 17–20 | I36 permits sequential fallback. I50 forbids native severity ranking. B52 and B81–141 describe report and lens settings. J29–39 permits author triage. Collect raw findings separately from external gate decisions. | M9–14, D and R, distinct review evidence |
| 14–16, 25–28 | [Progress](../../.agents/skills/bmad-facilitate/scripts/progress.py) lines 111–136 checks sections. T1703–1725 can treat review directories as runs. [Replanning](../../.agents/skills/bmad-agent-po/references/replan.md) lines 7–15 addresses change impact. None establishes cross-phase approval validity. | H, M7–8, M12, D4 and X3 |
| 29–32 | K80–86 defines supported source and destination kinds. [Knowledge](../../_bmad/scripts/knowledge.py) lines 970–1021 indexes local content. C9–27, X22 and U12–22 offer extension choices. E18 has no configured command. | Configuration inspection, X4 and X5 |
| 33–34 | F74 supports assumption disclosure. L39–65 recognizes requirement syntax. T2558–2718 checks ticket relationships. Missing context and misleading totals still require judgment. | R, M13–14, SB and a seeded contradiction |

## 3. Lifecycle and handoff contract

Each phase has one accountable role. Mary and John are candidates for the first two phases, Mary or Winston for Options, Winston with Sally for Design and Sofia for Planning. Names are reuse candidates. An accepted predecessor supplies the next entry unless an approved intake demonstrates equivalent evidence. Requirements remain solution-neutral. Every exit below also requires the gate in section 5.

| Phase and candidate | Minimum entry | Minimum exit for advancement |
|---|---|---|
| Discovery · analyst Mary | Idea, conversation, brief or existing material | Affected users, evidenced pain or explicit hypothesis, baseline, success and falsification tests, constraints and reasons to continue |
| Requirements · PM John | Accepted problem and boundaries | Capabilities, measurable acceptance, constraints, obligations with owners and blocking stages, explicit exclusions |
| Options · designated analyst or architect | Accepted needs, disqualifiers and comparable measures | Decision, rejected paths, uncertainty, comparable costs, risks and evidence that would reverse the choice |
| Design · architect Winston with UX support as applicable | Approved option and constraints | Decisions, interfaces, data ownership, safety controls, failure and recovery behavior, verification approach and UX applicability |
| Planning · PO Sofia | Accepted design and traceable requirements | Sprint-sized work with dependencies, acceptance, completion criteria and the final readiness decision |

**Handoff packet.** Link canonical deliverables and evidence by revision. Include accountable role, accepted decisions, assumptions, changes, open issues with owner, next action and due gate, safety assessments, findings, score, reviewer verdict, user decision and permitted next step. Reuse the same record on restart. A future obligation can remain open only when the present phase has met its own requirements and the later activity remains blocked until due evidence is accepted.

**Separate decisions.** A phase can be unstarted, active, awaiting review, awaiting approval, blocked, suspended or accepted. Entry, advancement, reopening and closure are actions. Applicability belongs to individual obligations. A skipped phase receives no score or completion credit.

- Normal entry starts at Discovery. Later intake requires approved equivalence for each applicable prerequisite, with missing evidence routed to its owning phase.
- At Discovery or Options, a reviewed no-action, no-build or process-only recommendation can close after the full applicable gate and explicit owner approval. Record the rationale, residual obligations and reopening conditions. A process change requiring rollout continues through applicable planning or closes as advice only. No operational rollout is authorized.
- The owner can abandon at any time. Preserve failed checks and unresolved risks. Abandonment conveys no approval, readiness or permission to act.
- A failed check blocks immediately. Reopening for corrective work preserves prior history and grants no new authority. Suspension pauses work. Resumption requires a current record and resolution of the cause. A changed decision reopens the affected scope.

## Requirements

### 4. How to read the register

Each ID remains stable. The first priority is the product need, the second the additional work. P0 is essential for a trustworthy pilot when that path is exercised, P1 supports adoption, P2 is later readiness, and a dash means existing behavior suffices for the stated scope. Deferred integrations carry no current delivery obligation.

A = native, B = configuration, C = customization, D = deterministic enforcement, E = external integration, F = unresolved feasibility. Slash-separated letters distinguish reusable behavior from extra controls or uncertainty. Controls use p for prompt, w for workflow, d for mechanical check, s for substantive judgment and h for human authorization. H, M and L indicate confidence in the assessment, using direct evidence, partial evidence and untested assumptions respectively. X1–X6 refer to proposed tests in section 6.

### Roles, elicitation and choice

| ID | Required behavior | Class · control · priority · confidence | Evidence and risk | Acceptance example |
|---|---|---|---|---|
| `PDLC-REQ-01.1` | The wizard shall assign one accountable specialist to each executed phase. | A/F · w · P0/— · M | N, M1. Options fit uncertain. | Identify one owner per phase, test X2 before replacing anyone. |
| `PDLC-REQ-01.2` | The wizard shall reject a handoff from an unassigned producer. | C/D · wd · P0/P0 · M | N, M1. Role drift loses accountability. | An undeclared replacement cannot submit. Record authorized reassignment. |
| `PDLC-REQ-02.1` | The wizard shall accept rough or existing inputs without requiring a PRD. | A/C · w · P0/P1 · H | F, M1, R. Rigid templates can force guesses. | Start from a paragraph. Leave unsupported targets open under X1. |
| `PDLC-REQ-02.2` | The wizard shall require the section 3 contract for each phase through the Planning handoff. | C/D/F · wds · P0/P0 · M | N, W, H. Premature coding or missing artifacts. | Reject missing acceptance criteria. A valid final handoff starts no build. |
| `PDLC-REQ-04.1` | The wizard shall ask at most five multiple-choice questions per batch, with justified recommendations where evidence permits. | C · p · P0/P0 · H | G14, F60–77, M2–3. Native freeform turns can exceed the intended interaction scope. | Count visible prompts including nested questions. A sixth waits for the next batch. |
| `PDLC-REQ-04.2` | Where available, a verified host control shall flag oversized batches before delivery. | F · d · Deferred/Deferred · L | M3, X5. Output interception unproven. | Replay five and six questions. Transcript capture alone proves no interception. |
| `PDLC-REQ-05` | The wizard shall accept shorthand, alternative answers, clarifications and revisions without unnecessarily repeating settled questions. | A/C · p · P0/P1 · H | G14, M4. Misparsed answers corrupt decisions. | Parse 1B 2A, accept free text, clarify only ambiguity or changed premises. |
| `PDLC-REQ-06` | The specialist shall record material challenges to weak assumptions, contradictions, premature solutions and unnecessary complexity. | A/C · ps · P0/P1 · H | F, M5. Confirmation bias survives. | Challenge a preferred app. Separate facts, assumptions and recommendations. Record disposition. |
| `PDLC-REQ-07` | Before design commitment, the specialist shall assess buy, build, reuse, automation, process change and no action on comparable terms. | A/C/F · ws · P0/P0 · M | O, M6. Omitted alternatives distort decisions. | X2 checks predeclared criteria, comparable horizons, residual effort, exit costs and justified exclusions. |
| `PDLC-REQ-08` | When the preferred option loses, the specialist shall explain the rejection, winning trade-offs, uncertainty and reversal conditions. | A/C · ps · P0/P1 · M | O, M6. Preference can steer scoring. | Reverse the evidence in X2. The justified recommendation changes. |
| `PDLC-REQ-13` | The wizard shall identify each missing or disputed fact, its owner, required evidence and blocked activity. | A/C · ws · P0/P0 · H | H, R. Unowned gaps disappear. | Withhold a cap. State whose confirmation is needed and when spend stays blocked. |
| `PDLC-REQ-21` | Before drafting or materially expanding an artifact, the specialist shall present a proportionate plan for owner agreement. | C · ph · P0/P0 · H | F54, M15. Early writes cause rework. | Show reused material, deliverables, omissions and size estimate before writing. Honor a reduced scope. |
| `PDLC-REQ-22` | The wizard shall limit outputs to useful material and split delivery into sprint-sized increments. | A/C · ws · P0/P1 · M | W, M15. Unreadable packages or oversized slices. | Remove repeated prose. Demonstrate each slice fits stated capacity or record a sizing blocker. |
| `PDLC-REQ-23` | Before asking questions, the specialist shall inspect authorized relevant sources and preserve provenance for reused decisions. | A/B/C · ws · P0/P1 · M | F, K, H. Rework or stale assumptions. | Reuse a current policy across phases. Surface conflicts and inaccessible sources without guessing. |
| `PDLC-REQ-24.1` | The wizard shall support both new initiatives and changes to existing systems. | A/F · ws · P0/P1 · M | W, X3. Existing constraints can be overlooked. | Compare a blank project with a change affecting an existing interface. |
| `PDLC-REQ-24.2` | For later entry, the wizard shall verify prerequisite equivalence under section 3 before accepting existing artifacts. | C/D · dsh · P1/P1 · M | V81–86, H. Imported work can bypass gates. | Reject an imported design missing access evidence. Accept a complete reviewed equivalent. |

### Review and remediation

| ID | Required behavior | Class · control · priority · confidence | Evidence and risk | Acceptance example |
|---|---|---|---|---|
| `PDLC-REQ-03.1` | The wizard shall obtain an independent review in a fresh context separate from the producer. | A/F · ws · P0/— · M | I36, M9. Inline fallback compromises independence. | X6 permits a separate reviewer session. Sequential author lenses count only as preparation. |
| `PDLC-REQ-03.2` | The wizard shall reject gate reviews lacking credible independent session provenance. | C/D · ds · P0/P0 · H | I, B, M9. Self-certification or overwritten reports. | Reject matching or missing contexts and reused evidence paths. Distinct labels alone are insufficient. |
| `PDLC-REQ-09` | The wizard shall publish a versioned phase rubric before scoring and retain dimension scores with reasons. | C/D · dsh · P0/P0 · H | Y, M10. Moving criteria distort results. | Reject wrong rubric, out-of-range values or incorrect totals. Changed criteria require reassessment. |
| `PDLC-REQ-10` | IF the score is below 80/100, THEN the wizard shall block advancement. | D · d · P0/P0 · H | M10–12. Aggregate quality can be inadequate. | 79.99 blocks without rounding. Exactly 80 qualifies only with all other checks. |
| `PDLC-REQ-11` | The reviewer shall assess all four safety categories at each gate with current supporting evidence. | C/D · ds · P0/P0 · H | D, R, M11. Unexamined exposure. | Remove one evidence reference in turn. Each omission blocks. |
| `PDLC-REQ-12` | IF a mandatory condition fails or cannot be verified, THEN the wizard shall block immediately. | D · ds · P0/P0 · H | R, M12. High scores hide blockers. | 95 plus owner approval cannot override a rejected review or open blocker. |
| `PDLC-REQ-17` | The wizard shall preserve immutable finding identities and their complete disposition history across review rounds. | C/D · d · P0/P0 · H | I50, M13, SB. Lost or relabeled findings. | Reject deletion, reuse or renumbering. Link superseded, split, merged and reopened items. |
| `PDLC-REQ-18` | The wizard shall require independent verification of each claimed blocking fix against its current revision before closure. | C/D · ds · P0/P0 · H | M13, SB. Author claims can overstate closure. | An author marking all fixed leaves blockers active until verified or independently dismissed with evidence. |
| `PDLC-REQ-19` | The wizard shall protect upstream IDs, approved decisions and previously verified rules against unauthorized regression. | C/D · dsh · P0/P0 · H | M14, R. Compression removed an expiry rule. | Keep an ID but delete its obligation. Reopen the finding and reject the change. |
| `PDLC-REQ-20` | The reviewer shall check cross-section agreement on triggers, thresholds, authority and outcomes. | C · s · P0/P0 · H | L, SB. Clean lint misses contradictions. | An overdue open request cannot require a decision timestamp to count as overdue. |
| `PDLC-REQ-26` | The wizard shall permit non-applicability only with recorded rationale and independent reviewer acceptance. | A/C/D · wds · P0/P0 · H | F, D. Silent omissions conceal risk. | Allow justified absence of UI. Reject an unassessed safety category marked irrelevant. |
| `PDLC-REQ-27` | The wizard shall pause unattended cycles at the agreed checkpoint or on stalled progress, recurring regression or disproportionate growth. | C/D · dsh · P0/P0 · M | M14–16. Endless loops or premature success. | Trigger each pause. Require human direction to continue. No automatic waiver or fixed lifetime cap. |
| `PDLC-REQ-33` | The wizard shall prevent proposals from silently becoming approved facts, thresholds, tolerances, exceptions, permissions or legal conclusions. | C · sh · P0/P0 · H | R, M14. Unauthorized policy relaxation. | Reject a new self-approval exception or adoption tolerance. Require evidence from the responsible authority. |
| `PDLC-REQ-34.1` | The wizard shall check required references, companion presence, citation targets and IDs across the handoff package. | A/D · d · P0/P0 · M | T, H. Broken evidence chains. | Remove a mandatory companion. Detect the break while allowing documented optional exclusions. |
| `PDLC-REQ-34.2` | The reviewer shall reconcile consequential numbers, claims and responsibilities across linked artifacts. | C · s · P0/P0 · H | H, SB. Valid links can disagree. | Flag double-counted effort and conflicting signatories. Keep disputed claims open. |

### Continuity and adoption

| ID | Required behavior | Class · control · priority · confidence | Evidence and risk | Acceptance example |
|---|---|---|---|---|
| `PDLC-REQ-14.1` | The wizard shall preserve machine-readable phase state, decisions and gate history sufficient for independent recovery. | A/D · wd · P0/P0 · H | S, T, M7. Folder discovery can mislead. | Recover the right initiative after cloning without personal settings. Ambiguous selection requires clarification. |
| `PDLC-REQ-14.2` | After interruption, the wizard shall restore the last complete checkpoint with remaining questions and blockers. | A/C/D · wd · P0/P0 · H | F, M8. Partial drafts can look complete. | Interrupt between review and approval. Resume pending approval without replaying settled intake. |
| `PDLC-REQ-15.1` | The wizard shall enforce the transition rules in sections 3 and 5 for official decisions. | D · dh · P0/P0 · H | V102–117, M12. Unsafe progression. | Exercise advancement, automatic block, return, suspension, resumption, closure and abandonment separately. |
| `PDLC-REQ-15.2` | Where supported, direct native invocation shall warn about unmet gates on managed initiatives. | C/F · p · P1/P1 · L | C, X4. Users can bypass guidance. | Compare a managed blocked initiative and unrelated standalone work. Only the former receives a warning. |
| `PDLC-REQ-16.1` | The wizard shall bind reviews, dispositions, handoffs and approvals to exact artifact revisions using content digests. | C/D · d · P0/P0 · H | D, R. Approval can become stale. | Change one byte or submit conflicting revisions. Neither advances on stale approval. |
| `PDLC-REQ-16.2` | When an upstream decision or artifact changes materially, the wizard shall invalidate all affected downstream acceptances until revalidated. | C/D · ds · P0/P0 · H | V86, M14. Dependent decisions drift. | Change an access policy. Reopen dependent phases, retain superseded history and justify unaffected scope. |
| `PDLC-REQ-16.3` | For administrative closure changes, the wizard shall require verified evidence of substantive equivalence before carrying approval forward. | D · dsh · P0/P0 · H | D §2, J. Close alters bytes. | Link both digests and the verified diff. Reject a hidden rule deletion inside a formatting change. |
| `PDLC-REQ-25` | The wizard shall trace every mandatory requirement through decisions, applicable design, acceptance evidence and planned work. | A/C/D · wds · P0/P0 · M | T, H, X3. Ticket coverage can miss upstream obligations. | Remove an upstream design link while retaining ticket coverage. Withhold readiness. |
| `PDLC-REQ-28` | The wizard shall support switching models without losing decisions or treating interrupted outputs as trusted evidence. | B/C · ws · P0/P1 · M | M8, SB. Provider dependence risks lost progress. | Resume a synthetic checkpoint with a different model and verify identical pending obligations. |
| `PDLC-REQ-29` | The wizard shall preserve provenance for reusable external domain knowledge. | B/E/F · ws · P2/P2 · M | K. Unverified OKF compatibility. | Trace a reused claim to an approved source revision. Defer adapter work. |
| `PDLC-REQ-30` | The wizard shall support references to versioned external architecture descriptions. | B/E/F · ws · P2/P2 · L | A, K. External model drift. | Flag a stale design reference. Defer Structurizr and Podman integration. |
| `PDLC-REQ-31` | The wizard shall keep extensions outside setup-owned assets and preserve standalone BMad behavior. | B/C/F · wd · P0/P0 · M | C, X, U. Upgrades can erase changes. | X4 checks configuration validity, discovery and unchanged shipped files. |
| `PDLC-REQ-32.1` | The wizard shall maintain reproducible positive and negative cases for every official gate condition. | D · d · P0/P0 · H | M12, V225. Untested checks inspire false confidence. | Vary one condition per case. Repeat from a clean checkpoint with identical eligibility results. |
| `PDLC-REQ-32.2` | The wizard shall compare native and customized behavior using repeatable synthetic scenarios. | A/F · ws · P1/P1 · M | E, SB. One run cannot establish superiority. | Repeat matched inputs, record model, conditions, effort, failures and variation. Test harness compatibility separately. |

## 5. Gate decisions and final readiness

**Proposed acceptance rules for 02.2, 09–12, 15.1 and 16.** Apply in order. Keep every reason for a block visible.

1. Establish initiative, phase, current inputs, expected outputs and the previously agreed rubric. Validate the complete package against the reviewed revision. Missing, disputed, incomplete or stale evidence blocks the affected decision immediately. Concurrent changes require reconciliation before either version advances.
2. Record separate assessments for data loss and recovery, financial exposure, personal data and privacy, and access control. Each needs evidence appropriate to this phase and either a pass or justified reviewer-accepted non-applicability. Missing, partial or failed assessments block. A requirement describing future restoration tests cannot count as a successful restore.
3. Treat a finding as blocking when it threatens safety, violates a mandatory requirement, changes a material decision or prevents verification of an exit condition. The reviewer records impact and rationale. Disputed classifications remain blocking pending independent resolution. Other findings need an owner, follow-up and due point.
4. Require complete dimension scores under the frozen rubric, an unrounded sum of at least 80 out of 100, zero open blockers and an explicit independent acceptance verdict. Reject missing dimensions, invalid weights and totals that cannot be reproduced. A passing score cannot cure inadequate evidence. Preserve native draft status when native completion rules are unmet. Record native status and PDLC eligibility separately. A deferred native condition requires an approved applicability decision before PDLC advancement.
5. Request a recorded owner decision for the exact reviewed scope. Missing approval leaves eligible work waiting. Refusal returns it for revision or explicit closure. Only an authorized person may advance, approve no-build, abandon or resume suspended work. Automatic invalidation, suspension and blocking require no permission.
6. Before recording advancement, check evidence currency again. An administrative change suspends reliance on prior approval until equivalence is verified. Record the old and new revisions, reviewer evidence and permitted change. Until equivalence is accepted, no downstream gate may rely on either version. Treat uncertainty as substantive pending review.

**Final Planning decision.** Require all applicable gates, an indexed specification package, complete mandatory traceability, no unresolved material design decisions or missing acceptance criteria, and a feasible first sprint. Each work item needs scope, dependencies, acceptance and completion evidence expected from later implementation. A missing item withholds build readiness. Approved readiness ends at handoff. It grants no implementation authority.

Official verdicts are the control boundary. A warning cannot prevent direct skill calls. Digests identify content changes but cannot authenticate a person, establish semantic truth or protect against deliberate replacement of the entire history.

## 6. Minimum scope and evidence still needed

The 45 clauses express 39 P0 product behaviors. Two use available specialist and reviewer capabilities conditionally. Eight have P1 improvements and 29 have P0 gaps. These counts describe obligations, not components. No runtime, storage layout, integration or packaging decision is approved.

| P0 group | Why retain it and how to minimize work |
|---|---|
| 01.2, 02.2, 04.1, 07, 13, 21 | Prevent role drift, omitted choices and unnecessary drafting. Begin with agreed instructions and phase exit evidence. Require the Options behavior when Options runs. |
| 03.2, 09–12, 26, 27 | A high total can hide missing evidence. Reuse native reviewers, require independent acceptance, and pause for direction without limiting authorized attempts. |
| 17–20, 33, 34 | Finding loss and changed rules survived lint. Check identity and evidence mechanically. Focus independent judgment on decisions, cross-document conflicts and affected regressions. |
| 14, 15.1, 16, 25 | A session restart or upstream edit can invalidate work. Reuse existing handoffs, references and ticket links. Require additional checks only for gaps. |
| 31, 32.1 | Changes must survive updates and demonstrate rejection of unsafe cases. Start with synthetic fixtures and source comparisons. |

**Proposed experiments only.** Run the minimum needed to unblock an actual decision. X1, X4 discovery and X6 independence affect the first pilot. A BMad resolver check alone cannot establish host discovery or isolation. X2 and X3 precede later phase commitments. X5 can wait. Each negative case must fail for the intended reason.

| ID and uncertainty | Smallest discriminating check and expected evidence | Decision if unsuccessful |
|---|---|---|
| X1 · inherited completion guidance | Merge a disposable PRD extension. Inspect combined instructions and compare an owned deferral with an unexplained omission. Only the justified case may qualify for tailored completion. | Keep native draft status. Consider a separate template before relaxing any criterion. |
| X2 · Options coverage | Give the proposed specialist paired scenarios with opposite evidence and the same pro-build preference. Require six dispositions, predeclared weights and a defensible winner in both. | Identify missing guidance before considering a new specialist. |
| X3 · Design and Planning continuity | Trace a synthetic two-epic non-UI case. Remove an upstream decision link, then a ticket link separately. Record which omissions native checks actually flag. | Limit reuse claims to detected failures. Specify missing upstream checks. |
| X4 · extension discovery and warning | Load a disposable custom skill from a supported location in a fresh host session. Separately compare a managed blocked case and standalone invocation. Record actual discovery, warning and source diff. | Reassess packaging if undiscovered. Defer advisory behavior independently if unreliable. |
| X5 · Windows evaluation | Run a harmless fixture non-interactively with synthetic inputs. Check transcript, exit, isolation and unchanged sources. Test pre-delivery intervention separately if pursued. | Use documented matched sessions. Never infer interception from captured output. |
| X6 · reviewer fallback | Compare isolated review with unavailable, interrupted and same-context review. Only completed independent evidence may satisfy the review condition. | Require a separate verifiable reviewer session or stay blocked. |

A failed experiment changes the reuse assumption. It does not authorize a new agent, template or adapter automatically.

Full end-to-end testing of Options, Design, Planning, established projects and upgrade recovery remains outstanding. Decide rubric weights, authority assignments and checkpoint triggers before their respective trials. Do not infer effectiveness from a clean schema check.
