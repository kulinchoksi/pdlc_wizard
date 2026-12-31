# Product Compass — Product Vision and Requirements

**Status:** Proposed for approval; product capabilities and target architecture are not implemented.

**Last updated:** 2026-12-18

**Repository working rules:** [`AGENTS.md`](../AGENTS.md). This document describes the product and proposed solution; it does not override repository instructions.

## Current state

| Capability | Reported state |
|---|---|
| BMad v7.2.1 (37 invokable skills; Core Tools, Method, Creative, Founder, Toolsmith and TEA) | Installed, initialized and unmodified at the baseline |
| Windows, VS Code, OpenCode, Node.js, Python, uv and Git | Available; OpenCode and BMad setup exercised |
| Git baseline and GitHub checkpoint | Completed per user confirmation |
| Repository agent instructions | Present; context verified 2026-12-16 against `b55e869` and approved in `51e8a6b` |
| Artifact version-control policy | Established; canonical BMad artifacts tracked, raw sources and disposable output excluded (`_bmad-output/README.md`) |
| Native BMad pilot (`initiative-pilot-native-bmad`) | Evaluated through Phase 1 Discovery (finalized) and Phase 2 Requirements (externally approved as `draft` under `OQ-12`/`OQ-13`); recorded in [`native-bmad-pilot-evaluation.md`](../_bmad-output/initiative-pilot-native-bmad/native-bmad-pilot-evaluation.md); Options, Design and Planning not evaluated |
| PDLC Wizard skills, overrides, scripts and application code | None reported; next milestone is customization architecture |
| Five-phase workflow, custom quality gate and lifecycle state | Not implemented |
| OKF integration | Planned, not implemented |
| Structurizr / Podman integration | Planned, not implemented |

The local capability audit and synthetic native BMad pilot (`initiative-pilot-native-bmad`) execution-verified native facilitation, fresh-context `bmad-review` isolation, `progress.py`, `spec_lint.py` and `tickets.py` through Discovery and Requirements. Options, Design, Planning, Toolsmith and `bmad-eval` have not yet been execution-verified. The next milestone is the PDLC Wizard customization architecture informed by the pilot evaluation; everything below describes intended behaviour or proposed design.

## Vision

Product Compass turns rough product ideas into validated, build-ready specifications without requiring users to write a PRD first or re-derive the reasoning. It interrogates the problem, tests assumptions, reuses existing knowledge, evaluates alternatives, exposes risks and slices approved work into sprint-sized deliverables. Where evidence supports a process change or no-build decision, the wizard helps the user reach that outcome instead of forcing a software project.

The wizard is an extension of BMad, not a replacement. It applies a reuse-first approach to its own implementation as well as to the products it evaluates.

## Phases and specialist roles

Five distinct phases form the normal lifecycle for a product that proceeds to development. Each phase has a specialist responsible for its output; an independent reviewer assesses the output before advancement. Logical specialist roles need not correspond to newly created agents.

| Phase | Question it answers | Expected outcome | Proposed native mapping |
|---|---|---|---|
| 1. Discovery | Is this problem worth solving, and for whom? | Validated problem, users, desired outcomes, evidence, assumptions and scope boundaries | Mary — Analyst |
| 2. Requirements | What must be true for the solution to succeed? | Prioritized functional and non-functional requirements, constraints and measurable acceptance criteria | John — Product Manager |
| 3. Options | What is the best way to solve it, including not building? | Comparable alternatives, trade-offs and a justified decision | Mary / Winston; dedicated options workflow if needed |
| 4. Design | How should the selected solution work? | Architecture, applicable UX, interfaces, data and security decisions | Winston — Architect; Sally — UX Designer where applicable |
| 5. Planning | What should be delivered first, and in what slices? | Sprint-sized work, dependencies, acceptance criteria, test considerations and readiness verdict | Sofia — Product Owner |
| Independent review (all phases) | Is the output credible, complete enough and safe to advance? | Evidence-backed score, safety assessments, findings and verdict | `bmad-review` with PDLC-specific lenses; isolated reviewer context |

The mappings are proposed, not proven. The Options role remains distinct even if implemented using existing personas. A justified no-build outcome may close an initiative without claiming that unperformed phases passed. Reopening an earlier phase is allowed when evidence or decisions change.

## Requirements

These are high-level requirements. The native BMad initiative will own detailed, uniquely identified and traceable requirements, acceptance tests and implementation contracts.

### Intake and knowledge reuse

- The wizard shall accept a rough idea, transcript, brief or existing project material as its starting point.
- The wizard shall support discovery without requiring a pre-written PRD.
- Before questioning the user, the wizard shall inspect relevant available project documents, research, specifications and approved knowledge sources.
- The wizard shall retrieve and reuse relevant domain knowledge across phases.
- The wizard shall preserve provenance for reused information and decisions.
- The wizard shall identify missing or conflicting information rather than invent evidence.

### Interaction and critical thinking

- The wizard shall ask at most five multiple-choice questions per batch.
- The wizard shall accept shorthand answers such as `1B 2A 3C`.
- The wizard shall provide a recommended option and rationale when enough evidence exists to do so.
- The wizard shall accept alternative answers, clarifications and revisions to earlier decisions.
- The wizard shall avoid re-asking settled questions unless their basis has changed or a conflict needs resolution.
- The wizard shall challenge unsupported assumptions, contradictory requirements, premature solutions and unnecessary complexity, not only suggestions contradicted by evidence.
- The wizard shall distinguish verified evidence, assumptions and recommendations.
- The wizard shall record material challenges and their resolutions or unresolved status.

### Specialist responsibilities and options

- The wizard shall maintain distinct Discovery, Requirements, Options, Design and Planning responsibilities.
- The wizard shall reuse suitable native BMad specialists and workflows before introducing replacements.
- Before committing to a solution design, the wizard shall evaluate build, buy, reuse, process improvement and no-build alternatives.
- The wizard shall record the selection rationale, material trade-offs, rejected alternatives and uncertainties.
- When a no-build alternative is selected, the wizard shall record the rationale and obtain user approval for closure rather than generate unnecessary implementation tasks.

### Lifecycle orchestration and handoffs

- The wizard shall define explicit entry criteria, required artifacts and exit criteria for each phase.
- The wizard shall persist machine-readable lifecycle state for the active initiative.
- The wizard shall provide structured handoffs containing canonical artifact references, decisions, assumptions, unresolved questions and gate results.
- The wizard shall prevent phase advancement until the current phase meets its mandatory gate conditions.
- The wizard shall support returning to earlier phases when requirements or decisions change.
- When an upstream artifact or decision changes materially, the wizard shall invalidate affected downstream reviews and approvals until revalidated.
- The wizard shall preserve prior gate decisions and their superseded status for auditability.

### Review, quality and safety

- The wizard shall publish phase-specific scoring criteria before evaluation.
- The wizard shall obtain an independent review of each phase output in a fresh reviewer context, separate from the producing specialist's working session.
- The wizard shall require a quality score of at least 80/100 before phase advancement.
- The wizard shall assess each of the four mandatory safety categories: data loss and recovery, monetary risk, personal data and privacy, and access control and permissions.
- The wizard shall require documented evidence supporting each mandatory safety assessment.
- The wizard shall permit non-applicability only with a documented justification accepted by the independent reviewer.
- The wizard shall block advancement if a mandatory check fails, is missing, is unassessed or lacks adequate evidence.
- The wizard shall require reviewer acceptance, verified required artifacts and explicit user approval of the reviewed phase output before finalization.
- The wizard shall persist scoring details, evidence references, review findings, remediation actions, approvals and gate decisions.
- The wizard shall enforce transitions through a deterministic validator rather than relying only on agent instructions or keyword matches.

**Gate policy:** All of the following conditions must hold simultaneously for normal phase advancement (including final Planning completion):

| Condition | Required result |
|---|---|
| Phase quality | Score >= 80/100 under the agreed rubric |
| Data loss and recovery | Pass or justified, reviewer-accepted N/A |
| Monetary risk | Pass or justified, reviewer-accepted N/A |
| Personal data and privacy | Pass or justified, reviewer-accepted N/A |
| Access control and permissions | Pass or justified, reviewer-accepted N/A |
| Independent review | Accepted; no unresolved blocking findings |
| Evidence and phase exit criteria | Complete, current and validated |
| User approval | Explicit approval of the reviewed output |

Any missing, stale, invalid or failed mandatory condition blocks advancement. A high score or user approval cannot compensate for a failed safety assessment. Remediate findings, re-review the affected output and re-evaluate the gate before advancing. The same safety and review principles apply to an explicit early-closure decision; record closure separately from successful completion of all five phases.

The deterministic validator is responsible for checking transition eligibility, required records and evidence references. The independent reviewer assesses substantive quality and risk. The validator is not a substitute for that judgment, and neither component constitutes a guarantee of correctness or real-world safety.

### Build-ready deliverables

- The wizard shall produce a validated specification package appropriate to project complexity.
- The wizard shall trace mandatory requirements to applicable design decisions, acceptance criteria and planned work.
- The wizard shall slice implementation work into sprint-sized deliverables with explicit dependencies and completion criteria.
- The wizard shall record unresolved non-blocking questions and risks, with ownership and follow-up actions where applicable.
- The wizard shall withhold a build-ready verdict while material design decisions, blocking findings or mandatory acceptance criteria remain unresolved.
- The wizard shall stop at the approved planning handoff without starting application implementation.

The final package should cover the following, where applicable, using canonical native BMad artifacts rather than mandatory duplicate documents:

| Area | Minimum expected content |
|---|---|
| Product intent | Problem, users, desired outcomes, scope, non-goals and assumptions |
| Requirements | Prioritized functional and non-functional requirements, constraints and testable acceptance criteria |
| Options and decisions | Alternatives, selection rationale, trade-offs, decision records and source references |
| Solution design | Architecture, relevant UX, interfaces, data model and flows, security and operational considerations |
| Risk and validation | Safety assessments, risks, test approach, traceability and independent review evidence |
| Delivery plan | Sprint-sized tasks, dependencies, sequencing, completion criteria and unresolved non-blocking issues |
| Handoff | Canonical artifact index, approvals and final readiness verdict |

### Persistent state and versioning

- The wizard shall store canonical artifacts, decisions, assumptions, phase status, review records and evidence in files.
- The wizard shall resume from persisted state across sessions without depending on chat memory.
- The wizard shall restore the correct initiative, active phase and settled decisions after a session restart.
- The wizard shall selectively version durable canonical artifacts in Git without unnecessary duplication.
- The wizard shall keep secrets, personal settings, confidential test data and disposable outputs outside tracked artifacts.

## Proposed solution architecture

This is a target direction, not a finalized detailed design or proof of runtime compatibility. Validate the native BMad pilot before committing to implementation details.

| Component | Proposed responsibility | Approach / status |
|---|---|---|
| VS Code + OpenCode | Initial user interaction and agent execution in the local Windows workspace | Existing; approved LLM provider required; complex workflow compatibility to verify |
| BMad v7.2.1 | Specialist agents, native workflows, artifact conventions and routing | Installed; reuse |
| `bmad-facilitate` and templates | Guided elicitation and structured phase deliverables | Inspect, exercise and customize as needed |
| `spec_lint.py` | Requirement phrasing checks | Reuse; advisory by default, not a substantive safety gate |
| `tickets.py` | Ticket tree, dependency and traceability checks | Reuse where applicable |
| `bmad-review` | Independent document review with PDLC-specific lenses | Customize; verify reviewer isolation in OpenCode |
| Toolsmith + `bmad-eval` | Create upgrade-safe skills/modules and evaluate skill effectiveness against baselines | Verify harness compatibility before relying on them |
| Custom PDLC BMOD / orchestration skill | Five-phase routing, interaction, explicit handoffs and lifecycle control | Proposed custom development; packaging shape to validate |
| File-based lifecycle state + Python transition validator | Machine-readable state, gate records, fail-closed eligibility and downstream invalidation | Proposed custom development |
| OKF + native BMad knowledge indexing | Reusable domain knowledge, source provenance and retrieval | Planned; evaluate `knowledge.py`, custom topics and external sources before building an adapter |
| Structurizr + Podman | Architecture modelling and appropriate C4 views | Planned; confirm runtime and integration feasibility before adoption |
| Git + canonical Markdown/TOML and other approved artifact formats | Versioning, recovery, decisions and durable project state | Git available; tracking policy established in `_bmad-output/README.md` |

### Proposed flow

```mermaid
flowchart TD
    U[VS Code / OpenCode] --> O[PDLC orchestration]
    O --> S[Current phase specialist / native BMad workflow]
    S --> A[Canonical phase artifacts]
    K[Approved knowledge sources / OKF] --> S
    S -. Design phase .-> C[Structurizr / Podman]
    A --> R[Independent review]
    R --> G[Deterministic transition validator]
    A --> G
    P[Explicit user approval] --> G
    G -->|Pass| N[Advance or finalize planning]
    G -->|Blocked| S
    N --> O
    O <--> F[Persistent lifecycle state and Git]
    A --> F
    R --> F
    G --> F
```

Use native `sources:`, `companions:`, stable requirement IDs, decision ledgers and ticket traceability where applicable. Keep custom configuration outside shipped skill files and setup-owned paths. Investigate a dedicated BMOD through Toolsmith rather than editing native workflow logic. The custom gate must control the wizard's own advancement path; it cannot be assumed to prevent a user or agent from invoking arbitrary native skills outside that path. The detailed design must address that boundary explicitly.

### Integration scope

| Integration | Intended scope | Open verification |
|---|---|---|
| OKF | File-based, reusable domain knowledge with source provenance and cross-phase retrieval | Exact format/version, canonical knowledge paths, native BMad compatibility and access policy |
| Structurizr with Podman | Versionable architecture models and relevant C4 views for design and handoff | Podman availability, compatible runtime, model scope and artifact validation |

Neither integration is an implemented dependency of PDLC Wizard today.

## Non-goals

- Replacing BMad or reimplementing suitable native capabilities without justification.
- Modifying shipped BMad skills or setup-managed files directly.
- Application code generation or implementation during the planning workflow. This does not prohibit developing PDLC Wizard itself.
- A separate hosted web UI, controller service, daemon or database in the initial version; state remains file-based.
- Mandatory paid AI subscriptions or unapproved paid dependencies and infrastructure.
- Forcing every small initiative to produce every available BMad artifact.
- Claiming that a numerical score or automated gate guarantees real-world safety.

## Development constraints

Repository governance, dependency approval, confidentiality rules, evidence-based reporting and upgrade-safe customization are maintained in `AGENTS.md`. Use synthetic data in pilot and evaluation runs. Validate the actual execution environment and free-model availability before depending on them; free inference availability and data-handling suitability are not guaranteed.

## Success criteria

The following are proposed acceptance criteria for the initial version. Define the detailed rubrics, pilot scenarios and test fixtures in the native BMad initiative.

| Measure | Target / verification |
|---|---|
| Idea-to-spec | Complete a representative synthetic pilot from a rough idea without a pre-written PRD |
| MCQ interaction | No batch exceeds five questions; shorthand and alternative answers work |
| Quality threshold | No phase advances with a score below 80/100 |
| Safety completeness | All four categories assessed at every applicable gate; zero failed, missing or unassessed mandatory conditions at advancement |
| Independent review and approval | Every advancing phase has accepted independent review, current evidence and explicit user approval |
| Transition enforcement | All defined negative gate tests block; valid positive cases advance |
| Requirement traceability | 100% of mandatory requirements map to applicable acceptance criteria and planned deliverables |
| Change handling | Material upstream changes invalidate affected downstream approvals in tested scenarios |
| State restoration | A fresh session resumes the correct phase and settled decisions without unnecessary repeated questions |
| Build-ready handoff | Representative output accepted against the agreed readiness checklist, with no unresolved blocking findings or material design decisions |
| No-build path | Approved no-build decision closes cleanly without fabricating completion of unperformed phases |
| Skill effectiveness | Compare native and customized workflows with an agreed evaluation rubric and representative cases; use `bmad-eval` if runtime-compatible |

Measure refinement attempts, interaction effort, runtime and model usage as evaluation metrics. Do not cap the number of attempts needed to pass a gate or reward premature acceptance. A phase that cannot meet its criteria remains blocked or is explicitly closed without a build-ready verdict.

## Open questions and design decisions to validate

- What isolation and invocation mechanism reliably separates specialist and reviewer contexts in OpenCode? Is a different approved model useful for additional reviewer independence?
- What phase-specific scoring rubric, evidence rules and blocking-finding definitions will be used?
- What state schema, artifact revision identifiers and approval binding prevent stale gate records from authorizing advancement?
- What controls enforce the wizard's transition path, and how will out-of-band native skill invocation be treated?
- Which native handoff and customization hooks work in practice? Is a multi-skill BMOD preferable to a smaller initial orchestration skill?
- How should sprint size and build-readiness be defined for different teams and initiative sizes?
- Which OKF format and retrieval mechanism should be adopted? Which Structurizr models and views are needed?
- Which approved LLM providers are suitable for reliable pilot execution and acceptable data handling?

## Next steps

1. Complete repository context and product vision approval.
2. Artifact version-control policy is established in `_bmad-output/README.md`; create the pilot store under it, tracking canonical BMad artifacts rather than copying specifications into `docs/`.
3. Execute an uncustomized native BMad pilot using synthetic data, without application coding.
4. Verify native review isolation, customization resolution, Toolsmith and evaluation capabilities.
5. Create the detailed native BMad initiative for PDLC Wizard, seeded from this document; settle detailed requirements, design decisions and acceptance criteria.
6. Implement and evaluate the custom extension, including gates, state, handoffs and approved knowledge and architecture integrations.
7. Validate end-to-end behaviour and publish an approved readiness verdict before treating the wizard as operational.

Keep this document at vision and high-level requirements level. The native initiative owns detailed, traceable specifications and decisions; link to them instead of duplicating them.
