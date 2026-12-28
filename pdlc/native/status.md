# Current decision and next action

Use this guidance in the PDLC menu and independent review. Keep the native
initiative, phase documents and review reports as the only records.

## Read before advising or resuming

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

## Before changing a settled choice

Compare the new request with the latest explicit owner answers, including
drafting choices in Notes. A stronger outcome does not imply permission
to change the method, permissions or cost. For a possible reversal:

1. Show **previous choice → proposed replacement**, reason, source and which
   requirements, UX, interfaces, tests, tickets and reviews would change.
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

## Route the owner

Respect explicit stopping points. If the owner limits approval to this phase,
report the hold and stop. Use native role names and the PDLC menu. Offer one short fresh-session prompt
only when the action is permitted. Keep the same initiative name. Use
`<role> PDLC <name> <phase>` for a specialist. For a hold give the first
unmet prerequisite instead of a launch prompt.

- Pending review → `Review <name> <phase> independently following pdlc/native/review.md.`
- Awaiting decision → return to that independent review for the owner answer.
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
