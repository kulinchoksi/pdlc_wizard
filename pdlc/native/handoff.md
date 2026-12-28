# From owner intent to a testable plan

Use this in the PDLC menu and in the independent review. Apply only the
sections relevant to the phase. Work in the existing documents, ticket
criteria and review summary. For consultation, status or readiness, keep
the result in chat. Never launch writing workflows in these modes. Never require a second specification or a fixed table.

## Coverage from Requirements onward

Start with the approved sources, including exclusions, owner corrections,
measures and deferred obligations. Find missing needs **before** reading
the draft's coverage claims. For each mandatory behavior follow its source
to a requirement or constraint, an observable check, then the applicable
design choice and planned story as those become available. Reverse-check
new commitments against authority. Keep IDs and cite precise sections.
A clean ticket trace cannot reveal a need omitted from the declaration.
For example, try a retry after the original request has completed and its
reply was lost. A story that checks only the first submission misses this
case even if it lists the correct requirement ID.

Check actor and scope, normal and prohibited actions, threshold units,
exact boundaries, missing evidence, concurrent actions and failure recovery
where relevant. Compare conflicting definitions and numbers across documents.
For each material gap show one concrete failing example, consequence and
smallest correction. Hold the affected decision on unsupported commitments,
contradictions or missing mandatory checks. Distinguish safe later work with
an owner, checkpoint and required evidence. Never defer away a current blocker.

## Stockroom retry F-6

Stockroom only. The [fixture](../fixtures/stockroom.md) defines CAP-2.
F-6 is the [historical retry exercise](../guides/p8.md) used to challenge
that capability. It is a test scenario, not a new approval. Key A creates
an exception. Key B for the same active discrepancy matches it. Lose B's
reply, resolve the exception and retry B. Require the original ID, no
second exception and no duplicate audit event. Check the actual approved
Design and Planning decisions before claiming coverage.

## Design and Planning depth

- No user-facing change → skip UX work. For one familiar flow, reuse the
  existing design. Check loading versus empty, success, error, denial, retry,
  keyboard and accessible feedback where applicable. Use Sally's native
  `ux-quick` only for an unresolved interaction.
- For shared navigation or multiple interacting journeys use Sally's
  `ux-system`. For a specific existing epic with its own complex flow use
  `ux-epic` with parent design references. Use the native template companions
  within this initiative. When a separate pass is warranted, explain why
  and offer one fresh chat with `Sally PDLC <name> Design` and the affected
  scope. Wait for owner direction. Link the result in the current review
  scope. Revalidate affected approvals if adding it later.
- For routine work keep test examples in existing acceptance criteria.
  For material safety, integration, concurrency or recovery risks read
  Steps 2, 2A and 3 of `.agents/skills/bmad-tea-test-design/checklist.md`.
  Apply the relevant TEA guidance in place. Name the risk, likelihood and
  impact with rationale, priority, cheapest adequate test level, setup,
  failure stimulus, expected state and forbidden side effects. Map to the
  affected ID. Identify evidence, owner and timing. Use approved performance
  thresholds or flag unknowns. Avoid duplicating the same check across levels.
- If an independent test plan is warranted by cross-system risk, recommend
  `bmad-tea-test-design` at system scope with PRD and architecture, or epic
  scope with stories. Its configured shared output is outside this pilot.
  Do not run Create or change settings here. If essential evidence is missing
  hold readiness. Checklist use alone is not a completed TEA workflow.

## Planning handoff

For a cited architecture model apply `pdlc/native/architecture.md` to the
affected stories and their review. Skip this for Mermaid-only work.

Sofia checks native ticket status, dependencies and trace at initiative and
epic levels. Use the installed tickets.py with explicit container paths.
Inspect actual story criteria, missing context, parked scope, dependency
cycles and unrefined work. Require a verifiable outcome per slice and
evidence of feasible sizing before claiming a sprint commitment. With an existing plan also inspect `tickets.py next` without
starting work. The reviewer independently checks the links and scenario
meaning. Lead with three separate conclusions in plain language.

1. **Owner decision** — cite the latest applicable review and any pending
   changes. Only a matching dated approval settles Planning.
2. **Build readiness** — say **Hold** when a material decision is unsettled,
   a required input, dependency path, failure check or trace is missing,
   a mandatory safety judgment lacks support, the score is below 80/100,
   the slices cannot be verified independently in order, or review or approval
   is missing, stale or unsafe. Otherwise say **Ready for handoff** with the
   first feasible slice, dependencies and evidence. A reviewer awaiting an
   owner answer may recommend approval while reporting that pending hold.
   Recompute after the answer. Never infer readiness from a ticket flag.
3. **Execution** — always on hold in this pilot. Separate pre-build blockers
   from pre-rollout obligations. Cite owners and remaining proof. No starts,
   publication or rollout. Planned tests are not executed evidence.

Report the smallest next decision or stop. Keep the first response within
150 words and offer details on request. A what-if question changes no record.
