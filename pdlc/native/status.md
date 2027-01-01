# Current decision and next action

Use this guidance in the PDLC menu and independent review. Keep the native
initiative, phase documents and review reports as the only records.

## Verify the workspace first

Check the actual working directory, repository root and exact
`_bmad-output/initiative-native-<name>/` folder directly. Accept only a
lowercase alphanumeric name, no paths. Confirm the initiative document
matches the requested work. Use only this checkout. Reject escaping links.
A Git listing can omit local files. Never scan sibling folders for projects.

For an expected project that is absent, unreadable or ambiguous, report
what was checked, the working folder and what could not be verified.
Do not declare that approvals never existed. Ask the PM to reopen the
original project folder in Desktop and repeat their request in a fresh
chat. Do not create a substitute, reconstruct records or change settings.
If a tool fails, name the failed check and offer one safe recovery step.
A missing project is never permission to start over.

Use native ticket commands with explicit paths, for example from the verified
root (substitute the verified absolute folder). The agent handles the command.

```text
uv run --offline _bmad/method/scripts/tickets.py --project-root . --no-workspace status "<absolute-initiative-folder>"
```

A different active initiative must never supply evidence. Do not switch it.
Respect the work brief's write restriction. For a new idea or a generic
help request skip existing project checks that do not apply.

## Read before advising or resuming

Apply [phase entry](../../portable/skills/product-compass/entry.md) to the named phase on resume.
For a separate training initiative verify TRAINING ONLY and its recorded
starting phase before routing. Keep decisions within the exercise. End at
Planning. Never use training to clear a hold on another initiative.

1. Follow initiative Notes to the current phase documents. Check the relevant
   reports in this initiative's `reviews/` even if Notes lacks the latest
   link. Match the actual scope, upstream decisions, phase, round and revision.
   File times and template versions alone cannot identify a reviewed draft.
   For cited domain rules recheck source revisions per `pdlc/native/knowledge.md`.
   For a cited architecture companion recheck its revision and meaning
   per `pdlc/native/architecture.md` before relying on an approval.
   Distinguish a changed source from a material change to the rule it supports.
2. The **dated owner decision in the matching review** governs. Native final
   status, a proposed decision record, a score, HTML or a recommendation
   alone cannot grant approval. Read the latest applicable owner answer and
   its limits. A missing Notes entry does not erase that answer. If evidence
   conflicts, scope is unclear or a material change affects the decision,
   pause advancement and name the evidence needed for revalidation.
3. Lead with the phase, what the owner decided, what remains on hold and
   one next action. Cite the report. Mention a missing or stale Notes link.
   In consultation or read-only mode make no writes. For an explicit request
   to sync Notes, add only verified missing references as described below.
   Never recreate a missing decision from chat.

## Owner summary

Keep each routine reply within 150 words, including the handoff. Answer
the question first. Give the project and phase, latest owner decision and
scope, any hold, your recommendation and why, then one permitted next
action. Name the owner of missing evidence when known. Ask only the
decision needed now. Use the choices in `pdlc/native/rubric.md`. Keep full
findings in the review. Never omit a material risk to meet the word limit.

Before replying, read and apply the [shared owner communication rules](../../portable/skills/product-compass/owner.md)
including the final message check. These apply to every PDLC role and review.

Distinguish observed evidence, proposed checks and assumptions. Say
"planned, execution unverified" unless there is actual test evidence. A clean trace
or ready ticket never proves behavior or authorizes implementation.
If the native advisor suggests Build, the owner's limits still govern.
OpenCode Build mode permits file edits and confers no project authority.

## Before changing a settled choice

Compare the new request with the latest explicit owner answers, including
drafting choices in Notes. A stronger outcome does not imply permission
to change the method, permissions or cost. For a possible reversal:

1. Describe the approved choice and proposed replacement in everyday
   language. Explain why it matters and link the source. Check which
   requirements, user tasks, interfaces, tests, tickets and reviews would
   change. Summarize the practical differences.
   Offer keep, replace as proposed, defer or a custom alternative. Ask before
   editing. In read-only mode report the impact only. An unanswered proposal
   has no effect. If discovered in a draft, hold its approval.
2. Require an explicit answer naming the change. A generic approval cannot
   ratify a silent reversal. In an authorized drafting session preserve the
   old entry and append a dated owner direction referencing it, with rationale,
   scope and affected IDs. Mark it pending independent review. In a review
   send an unconfirmed change back to its producer. Never fix the draft there.
3. For a material change mark affected approvals stale in Notes and stop
   relying on them immediately, even if the link update is missing. Preserve
   historical reports. Route to the earliest affected phase and revalidate
   dependent work in order through fresh reviews and explicit owner decisions.
   Leave unrelated approvals intact. For editorial changes verify unchanged
   meaning before carrying approval forward. If uncertain, pause.
4. On resume check for newer evidence, unresolved proposals and changed
   dependencies even when IDs and versions are unchanged. Do not ask again
   for a replacement already explicitly ratified in a matching owner report.

## After an explicit decision

Save the answer in the matching review first. Then append one dated line
under `## Notes` in the initiative document with phase, round, revision,
owner disposition, authorized scope, remaining holds and a relative Markdown
link to that report. Use the existing heading or add it if absent. Preserve
history. Skip an identical decision already linked. A correction must cite
the superseded entry. Do not edit reviewed content or reopen a final document.

Re-read both records and check the link. If interrupted, report which write
succeeded and stop. On resume, reconcile just the missing entry in a permitted
write session. Never repeat the review or solicit the same approval to repair
a link. A review awaiting an answer stays pending.

After an approval, flag any reusable change or model conflict evident in
the reviewed material per `pdlc/native/maintenance.md`. A reviewer stays
within the original evidence and two write targets. Never launch a
specialist or store a proposal in the review. Leave wider comparison for
the next resume. An optional maintenance suggestion never overrides a hold.

## Route the owner

For a proposed change, check the earliest affected decision before suggesting
a route, including after clarification. For existing tickets consult only
the impact assessment in [Sofia's native REPLAN](../../.agents/skills/bmad-agent-po/references/replan.md)
before consent. If an approved Design commitment would
change, revisit Design before Planning unless an earlier decision is affected.
Start with Planning only when the evidence shows upstream commitments still
hold. If unsure, name the decision to verify and pause. If the route changes,
explain which new evidence changed it. For a hypothetical, explain the
conditional route only. Never launch work or treat clarification as consent.

Respect explicit stopping points. For a hold give the first unmet
prerequisite. Do not offer a launch prompt for a blocked step. A request
for read-only advice can be answered without advancing.

When a handoff is permitted, give one copyable prompt in a separate text
block. Use `<role> PDLC <name> <phase>` for a specialist. Fill in the real
role, same initiative name and phase. Say whether to stay in the review
or start a fresh chat. For separate training include TRAINING ONLY,
scenario reference, phase and scope in every handoff. Skip maintenance
routing for training. In OpenCode use Plan for advice and Build only for permitted
local writing. Never send a producer conversation to the reviewer.

- Requested knowledge maintenance after approval → offer a fresh
  `Mary PDLC <name> knowledge` chat to preview the change. Only a separate
  confirmation there can authorize a topic edit. This does not advance a phase.
- Interrupted draft → resume with its specialist in a fresh chat from the
  last saved work, preserving answers. A draft cannot go to approval.
- Pending review → `Review <name> <phase> independently following pdlc/native/review.md.`
- Awaiting decision → return to that independent review for the owner answer.
  If the chat was lost, use the same review prompt in a fresh independent
  chat to resume the saved report. Recheck eligibility and revision first.
  Do not produce another report for the same revision.
- Interrupted Notes update → preserve the recorded answer. Offer only
  `<role> PDLC <name> sync Notes` for explicit repair of a verified missing
  link. Never repeat the decision. If records conflict, pause for clarification.
- Revise → original specialist and phase, referencing the saved findings.
- Defer, Reject, exhausted revision or unresolved prerequisite → stop and
  state what would allow reconsideration.
- Approved → follow only the scope granted. Discovery leads to John for
  Requirements, Requirements to Winston for Options, a selected software
  route to Winston for Design, and approved Design to Sofia for Planning.
  Example for an authorized transition is `Sofia PDLC stockroom Planning`.
  Planning ends here. No execution is authorized.
- A validation strategy alone keeps the initiative open pending evidence.
  Name the prerequisite and stop before Design. Monitoring, process-only
  or no-build decisions also stop. Close only on explicit owner instruction.
