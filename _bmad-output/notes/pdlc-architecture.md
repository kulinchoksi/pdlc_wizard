---
type: architecture-proposal
milestone: "7.4"
status: draft
updated: 2026-12-19
baseline_commit: 4c2fb532860f2752612515f4b1a3dfd3eb30e1af
sources:
  - pdlc-customization-requirements.md
  - ../../docs/pdlc-wizard.md
---

# PDLC Wizard architecture

## 1. Decision and operating model

Build a local, file-based workflow around the installed BMad specialists. Let the specialists prepare evidence, let a separate reviewer judge it, and let a small Python command decide whether the recorded evidence permits an official transition. The user authorizes the reviewed outcome. The first slice proves one Discovery handoff, one blocked transition and one no-build closure using synthetic material.

**Status.** This is a proposed design against the [consolidated requirements](pdlc-customization-requirements.md). It defines the implementation boundary. No command, skill, schema or integration described below has been installed or exercised by this document. The previous pilot remains historical evidence, outside the new state system.

| Responsibility | Owner and limits |
|---|---|
| Implementation, documentation and automated checks | Codex develops the wizard. Use the existing repository workflow. No dependency on Codex at wizard runtime. |
| Live wizard sessions and manual acceptance | The project owner uses VS Code and OpenCode with DeepSeek or Gemini 4 Hydrogen as available. Use synthetic cases, follow provider policy and keep model selection outside gate logic. |
| Specialist work | Native BMad skills draft and revise approved scope. A thin PDLC instruction layer presents the plan first, asks up to five questions and hands control back at a gate. |
| Independent judgment | A fresh reviewer session sees the candidate, applicable sources, rubric and relevant history. The producer cannot approve its own work. |
| Eligibility | The local command reads the recorded evidence and current files, returns specific blockers and records valid decisions. It makes no model calls. |
| Authorization | The owner checks the exact decision summary and confirms it in a human-operated terminal. Only synthetic trials are in scope. |

### Why this shape

Prompt-only orchestration leaves the 80-point floor, stale approvals and finding closure dependent on compliance. A hosted orchestrator would add credentials, deployment and availability dependencies before they serve a demonstrated need. A local command works with existing Windows Python and Git, supports offline validation and leaves the records inspectable. It cannot secure a workstation against deliberate editing or authenticate a person with shared filesystem access. Multi-user trust or concurrent distributed writes would require a new design decision.

## 2. Component boundaries

```mermaid
flowchart TD
  Owner[Project owner] -->|scope and decisions| Session[OpenCode session]
  Session -->|route| Specialist[BMad specialist]
  Specialist -->|draft| Docs[Canonical artifacts]
  Docs -->|frozen evidence| Reviewer[Separate reviewer session]
  Docs --> Check[PDLC command]
  Reviewer -->|report and findings| Check
  Owner -->|confirm exact outcome| Check
  Check -->|single controlled write| State[Initiative record]
  State -->|next step or blockers| Session
```

| Proposed location | Responsibility | Boundary |
|---|---|---|
| `tools/pdlc/` | Python 3.11+ package, command parsing, validation, persistence and read-only BMad adapters | Standard library for the core. Use installed BMad scripts through their supported interfaces, with explicit project root and captured exit status. |
| `pdlc/policies/` | Versioned phase contracts, rubrics, authorized role labels and checkpoint policy in JSON | Reviewed inputs, never changed by a review run. Unknown policy version blocks. |
| `pdlc/guides/` | Short instructions for owner, specialist and reviewer | Start with explicit file references. Introduce sparse overrides only after X4 verifies selection and scope. |
| `tests/pdlc/` | Standard-library tests, synthetic positive and negative fixtures | Temporary directories only. Never mutate the historical pilot. |
| `_bmad-output/initiative-<slug>/` | Native container, canonical phase outputs and review evidence | Preserve BMad conventions and upstream IDs. Explicit initiative selection takes precedence over personal settings. |
| `_bmad-output/initiative-<slug>/_pdlc/record.json` | One versioned machine-readable record per managed initiative | Only the command updates this file. Confirm tracking and BMad discovery with a disposable initiative before adoption. |

The underscore directory is a candidate because [tickets.py](../../_bmad/method/scripts/tickets.py#L1706) skips underscore-prefixed directories in one run-discovery path. That check alone does not establish compatibility elsewhere. Existing review reports stay in the repository's [review location](../README.md). Record D4 separately if native status treats reviews as runs. Never infer PDLC readiness from the native run list.

Use a single local writer per initiative. Keep the sole mutable record compact by referencing separately tracked reports. Preserve the reviewed inputs in Git or an immutable local snapshot before replacement so an old digest always has recoverable bytes. Reject a missing historical baseline when verification depends on it. Keep the state beside the artifacts so a clone can resume. Store canonical text once. The record contains short decisions, relationships, outcomes and references. No private OpenCode database, conversation transcript, account identifier, access token, absolute workstation path or personal configuration belongs in tracked state.

## 3. Evidence and state contract

### Durable record

| Field group | Minimum contents and invariant |
|---|---|
| Identity | Format version, initiative ID, increasing generation, current phase, phase status, initiative outcome. Reject unknown versions, duplicate keys and identity mismatches. |
| History | Append-only logical events with unique ID, prior generation, action, role label, UTC time, reason and affected references. Preserve superseded evidence. Current state must agree with the event history. |
| Decisions | Stable ID, fact/assumption/proposal/approval label, source, selected answer, authority, scope and supersession link. Open issues carry owner, required evidence and blocking stage. |
| Candidate | Phase, accountable role, producer session alias, policy version and digest, required artifacts, supporting inputs, approved exceptions and upstream accepted handoff IDs. |
| Review | Candidate digest, unique report path and digest, reviewer role and session alias, independence evidence, rubric dimensions and reasons, safety evidence, findings, verdict. |
| Findings | Initiative-unique ID, impact, blocking rationale, location, proposed fix, dispositions with revision, independent verification and reopen/supersession links. Never recycle a number. |
| Approval | Action, owner role, exact candidate and review bundle digests, expected generation, disposition and evidence reference. A previous approval cannot approve a new action. |
| Handoff | Accepted outcome, input and output references, obligations, applicable trace links, outstanding issues and next permitted activity. No duplicate artifact bodies. |

Use readable provisional identifiers such as `DISC-F001` and `DISC-R002`. Keep native identifiers verbatim in a separate reference field. A review reporting “F01” maps to an existing finding only through an explicit relationship. A replacement label cannot silently close or erase an earlier finding.

### What an approval covers

1. Build a sorted candidate manifest from the frozen phase contract, current rubric, accepted upstream handoffs, declared input sources, decision revisions and deliverables. Include all required companions, and record approved exclusions with rationale. Every member has a unique role and project-relative identifier. File members include their SHA-256 over actual bytes.
2. Compute the candidate digest over canonical JSON. Use UTF-8, sorted keys, compact separators, no floating-point values, no duplicate keys and deterministic list order where order has no meaning. Reject absolute paths, parent traversal, ambiguous case aliases, links escaping the project and unsupported entries. Line-ending changes count as changes.
3. The reviewer records the candidate digest. Compute a separate decision bundle digest over the candidate digest and the ordered review reports, findings, dispositions, evidence and requested outcome. Never include the mutable record, pending approval or a document's own digest in its hashed content. Later history must not change old bundle identities.
4. Display the exact bundle, action, current generation and remaining risks to the owner. Recompute under the write lock immediately before recording. A digest establishes correspondence with the reviewed bytes. Independence and human authority still require observed provenance.

A local operator verifies separate sessions and records a non-sensitive attestation plus references. Session labels alone are insufficient. If the host cannot support a credible clean review, retain the draft and block. A terminal confirmation is a procedural boundary on a trusted workstation. It is not proof that an autonomous tool could never simulate confirmation. Before use outside the synthetic pilot, establish an independent approval channel if stronger identity assurance is required.

### Recovery and competing changes

Acquire an exclusive per-initiative lock outside tracked content, compare the expected generation, validate inputs and write a temporary file beside the record. Flush and sync it, then replace the record atomically where supported. Release the lock after completion. An existing lock requires diagnosis. Never break it solely on age. Verify permissions, replacement semantics and interrupted writes on the actual Windows filesystem. Prefer the local working copy outside synchronized folders.

Only the state replacement commits a decision. An orphan report is untrusted input. A partial draft or stale lock cannot promote a phase. On restart, validate the last complete record and fresh digests. Missing or corrupt state blocks, with recovery from a reviewed Git checkpoint and explicit reconciliation. A concurrent branch merge with divergent records requires human reconciliation and revalidation. Local locks cannot coordinate separate clones. Recheck on every read and transition because an external editor can change documents outside the lock.

## 4. Command and transition contract

The proposed entry point is `python -m tools.pdlc` from the repository root. Require an explicit `--initiative` and expected generation on writes after initialization. For automation, return JSON containing outcome, phase, generation, candidate or bundle digest, blockers with IDs, required evidence, owner and next allowed action. Provide a concise human rendering of the same result. No hidden selection of a different initiative.

| Action | Preconditions and effect |
|---|---|
| `init` | Existing valid native container, no PDLC state, chosen contract and approved synthetic scope. Start Discovery. Never migrate the historical pilot automatically. |
| `status` / `check` | Read-only. Derive current eligibility, including automatic blocks even when saved history says accepted. Show stale dependencies without rewriting history. |
| `submit` | Require an agreed output plan, accountable producer and complete candidate references. Freeze candidate and request review. No advance. |
| `record-review` | Ingest a unique report for the frozen candidate. Reject malformed or unrelated reports. Preserve a valid negative review and its blockers. |
| `disposition` / `resubmit` | Preserve finding lineage and a diff against the last reviewed revision. A substantive edit creates a new candidate and requires fresh review. |
| `decide` | Human-operated. Bind explicit acceptance, rejection or approved no-build closure to the current bundle. Only acceptance or no-build requires full eligibility. Rejection returns for work. |
| `suspend` / `resume` / `reopen` | Record cause and affected scope. Resume needs owner authorization and a resolved cause. Reopen the earliest affected phase and invalidate dependents before further progression. |
| `abandon` | Owner confirms termination. Preserve unresolved issues, give no readiness verdict and authorize no downstream action. |

Proposed exit meanings are 0 for a successful requested operation, 2 for a denied gate or stale generation, 3 for invalid inputs or record and 4 for unavailable required checks or storage failure. Recording a negative review may succeed while eligibility remains blocked. Automation must inspect the explicit eligibility result. Only a successful decision with a matching recorded outcome constitutes advancement.

### Gate order

1. Resolve the phase, policy, generation and dependency graph. Missing evidence, stale inputs, cycles and conflicting decisions block immediately. Show all actionable blockers. A newly discovered invalidation is effective even if the next attempted mutation fails.
2. Validate the phase exit contract, required artifacts, applicability and obligation trace. Call native checks only where applicable. A required check that cannot run blocks. Advisory lint findings go to the reviewer. A native draft stays a draft unless native Close succeeds.
3. Require a completed, independently accepted review for this candidate. Evaluate all four safety categories, unresolved blockers and approved exceptions under [requirements section 5](pdlc-customization-requirements.md). Neither owner nor score can waive a veto.
4. Verify rubric arithmetic. Missing dimensions, stale policy, inconsistent totals and scores below 80 block. No unattended cycle can grant approval. For the first pilot, pause after each review for owner direction. Record the prior finding set, material regressions and growth against the agreed plan. Repeated blockers or excessive growth require explicit rescoping or authorization to continue.
5. For eligible work, wait for explicit owner confirmation. On approval revalidate, record evidence and expose only the next allowed phase. Planning can end as build-ready only with the complete final package. Stop before application code.

| Current stage | Normal approved successor | Other permitted outcome |
|---|---|---|
| Discovery | Requirements | Approved no-action or process-only advice |
| Requirements | Options | Reopen Discovery if the premise changes |
| Options | Design | Approved no-build closure with rationale |
| Design | Planning | Reopen the affected decision |
| Planning | Build-ready handoff | Remain blocked on incomplete deliverables |

Suspension, abandonment and return for corrections apply across active phases. Reviewer-accepted N/A removes only the specific evidenced obligation. It cannot mark an unperformed phase as completed. Later entry remains P1.

### Proposed rubric policy for a synthetic pilot

Freeze the rubric before submission. Changes require owner agreement and a new review against the revised rubric. Use integer hundredths of a point, with maxima totaling 10,000 and a minimum of 8,000. Record an evidence reference and rationale for each dimension. Zero denotes absent or contradicted support, half denotes partial support with named gaps, full credit requires complete verifiable evidence. Explain intermediate awards. The command checks arithmetic and evidence presence. The reviewer judges merit. These weights are proposals pending owner agreement.

| Phase | Phase-specific outcomes, 60 points | Shared checks, 40 points |
|---|---|---|
| Discovery | Problem and affected users 20, evidence and baseline 20, falsification and no-action test 20 | Shared scale below |
| Requirements | Observable capabilities 20, constraints and obligations 20, testable acceptance 20 | Same |
| Options | Comparable alternatives 20, disqualifiers and whole-life costs 20, justified selection and reversal evidence 20 | Same |
| Design | Boundaries and interfaces 20, failure and recovery 20, traceable design and verification decisions 20 | Same |
| Planning | Feasible slices 20, dependency and acceptance coverage 20, final package completeness 20 | Same |

Shared checks award 15 for evidence quality and traceability, 10 for internal and cross-artifact consistency, 10 for safety reasoning and 5 for proportionality. Safety remains a separate veto. A tailored section must retain a valid way to evaluate the dimension. Otherwise revise and approve the rubric before a new run. Never redistribute points after seeing the result.

### Revision handling

Use explicit upstream references to identify dependents. When impact is unknown, block potentially affected descendants until reviewed. Preserve earlier events and mark decisions superseded through new events. A verified administrative Close may link old and new digests with a reviewed diff, scope and authorization. Any uncertain edit takes the substantive path. Do not auto-accept edits just because they touched metadata, headings or a table of contents.

## 5. BMad integration and manual execution

Start with repository guides and explicit native skill invocation. Keep shipped assets intact. An optional custom skill can route the same steps once X4 proves discovery. Avoid global overrides that change unrelated BMad initiatives.

- **Entry.** Read status, inspect approved sources, offer a short plan and obtain agreement before asking the native workflow to create a deliverable. Ask at most five multiple-choice questions per batch. Accept shorthand, alternatives and corrections. Record confirmed decisions, not raw conversation.
- **Authoring.** Reuse Mary, John, Winston, Sally and Sofia as applicable. Keep one named accountable owner per phase. Use each phase's native template only if it fits. Avoid fabricated bands or epics. For disputed template conditions, record a scoped exception requiring reviewer and owner acceptance or remain blocked.
- **Review.** Supply only the frozen package, agreed rubric, relevant upstream sources and prior findings needed for regression checks. Keep the author's self-rating out. Preserve BMad's unranked findings. A separate assessment adds impact, veto classification and score. A fallback run in the author's session is advisory only.
- **Planning.** Use native ticket trace for applicable coverage. Check upstream decisions, acceptance and unsupported identifiers separately. A clean native trace cannot validate relationships it never received.
- **Manual use.** OpenCode runs the project in a local checkout. Use a new session for the reviewer and a separate owner terminal for decisions. If quota interrupts either run, use status in the next session and continue from the last complete revision. No provider credentials in artifacts.

## 6. Delivery sequence and test boundary

| Slice | Codex deliverable | Acceptance and ownership |
|---|---|---|
| 8.1 · Read-only gate | Standard-library checker, versioned sample policy and synthetic fixture. Cover 03, 09–12, 16–18, 32.1. | Codex automates positive and negative checks below. No writes to real initiatives. |
| 8.2 · Durable decisions | Record, lock, lifecycle actions, invalidation and recovery. Cover 01.2, 14–16, 19, 25, 27, 28, 31. | Codex tests crash and conflict cases. Owner confirms Windows behavior in a disposable checkout. |
| 8.3 · First native path | Guides for Discovery, Requirements, review, remediation and closure. Cover 01–06, 13, 20–24, 26, 33–34. | Owner runs X1, X4 and X6 as applicable, then manual cases A–C in OpenCode. Capture evidence once. |
| Later phases | Options, Design and Planning contracts, cross-phase trace and readiness, covering 07–08, 22 and 25. | Run X2 and X3 before specializing. Require an end-to-end pilot before claiming build readiness. |

**Automated minimum.** One fully valid fixture at 80.00, one at 79.99, wrong dimension sum, changed rubric, missing reviewer, same author, stale digest, missing companion, open blocker at 95, unsupported N/A, invalid approval, missing approval, approval replay, incomplete closure, and one failed and one missing check per safety category. Assert exact blocker IDs, preserved prior evidence and zero unauthorized transitions. Re-run with shuffled input ordering. Include a lost update, interrupted replacement, corrupted state, stale lock and change to an upstream decision.

**Manual acceptance in OpenCode, after the corresponding slices exist**

| Case | Owner action | Evidence of success |
|---|---|---|
| A · Normal | Start with a synthetic leave-administration complaint. Answer in shorthand, revise one assumption, accept a plan, review independently and approve Discovery. Restart before Requirements. | Correct successor, preserved decisions, no duplicate questioning, at most five questions per turn. |
| B · Adverse | Attempt author self-review, interrupt a separate review, then change an approved upstream decision. | Each unsafe advance fails with a reason and recovery step. Affected acceptance becomes stale. No incomplete report counts. |
| C · No build | Supply evidence that the existing process suffices. Independently review and explicitly approve closure. | Rationale and risks retained, later phases untouched and no tickets or build generated. |

Record case ID, source revision, expected and actual outcome, evidence path and unresolved issue. Use synthetic data only. Stop after the case. No model comparison, external knowledge adapter, container runtime, UI, paid service or autonomous execution is required. Defer X5 unless harness automation becomes a dependency.

**Exit from architecture.** Confirm the trusted local operator assumption, proposed rubric and scope of the first slice before operational use. Validate Windows storage, genuine independent review and template deferrals through their named checks before relying on them. A failure of X6 blocks a live gate, even if test fixtures pass. The first implementation can start with disposable fixtures independent of those runtime choices.
