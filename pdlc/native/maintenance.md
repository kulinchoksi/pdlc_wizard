# Maintaining shared knowledge after an owner decision

Use this brief inside the existing PDLC menu. Synthetic evidence only.
The original source, dated decision and implementation evidence each
answer different questions. A topic helps find them. It grants no authority.

## When to suggest a change

On approval the reviewer checks for a reusable rule or architecture mismatch
from the reviewed inputs alone. Leave maintenance to a fresh specialist.
On the next guide or specialist resume, compare the relevant approved
decisions with in-scope topics and any cited Design model, even if the
reviewer left no reminder. Use the checks in [knowledge](knowledge.md).
For an explicitly requested read-only inspection report the same differences.
Never edit shared topics from review, phase, guide, status, readiness or
consultation.

- Mary checks shared terms, rules and measures. John identifies changed
  requirements with their original IDs. Suggest only durable knowledge
  another task would need. Keep one-off decisions in the review.
- Winston checks affected views and relationships per [architecture](architecture.md).
  Route a material conflict to the earliest affected decision. Never
  rewrite an approved model to match a new plan.
- If nothing changed, do nothing. If an affected source is inaccessible,
  ambiguous, expired or disputed, identify the missing proof or show both
  readings. Set the affected claim aside until resolved. Do not infer
  deletion from missing evidence. Continue unrelated work.
- For a supported change, briefly explain the old and new meaning, evidence,
  scope and practical impact. Offer a separate maintenance chat if permitted.
  Keep the phase outcome and all holds intact. Maintenance is optional.

## Distinguish intent from reality

Label each claim where it appears, including in a topic body or model
description. Give the source, revision and relevant date or environment.
Keep separate claims when approved intent and current behavior differ.

| Claim | Minimum support |
|---|---|
| Proposed idea | Original suggestion. Keep outside the index. |
| Proposed implementation | Candidate approach or unconfirmed assumption. Keep outside the index. |
| Approved plan | Matching dated owner decision plus the exact approved rule or design. State limits and remaining holds. |
| Implemented in code | Inspected implementation path and revision. Describe only the inspected behavior. Execution remains unverified. |
| Verified behavior | Observed result with matching revision, environment, scenario and date. Limit the claim to that check. |

Keep proposals in the originating draft or chat. Preserve approved decisions
in their reports. For partial work name the implemented part and list
what remains planned. Never promote every claim in a document together.
A policy can establish a required rule without establishing compliance.
A ticket, diagram, approval or planned test cannot prove implementation.
A passing test cannot prove deployment. Require separate release evidence
to claim a live change. An existing implementation can predate the plan.
Describe any gap explicitly. If the evidence is insufficient, say unknown.

For example, a proposed retry strategy may differ from an approved requirement
to prevent duplicates. If existing code still creates duplicates, keep that
observation beside the requirement. Do not replace either with the proposal.

## Mary · dedicated knowledge session

Only a fresh, explicit `Mary PDLC <name> knowledge` request may use this
write path. Confirm the initiative, checkout and matching dated approval
using [status](status.md). Check the underlying evidence and current sources.
Do not rely on a handoff message as proof. If the initiative or a valid
decision is missing, stop. Require authorized use of this shared library.
No phase transition, project review, setup or implementation.

1. Use the [team topic format](../guides/u6-knowledge.md#maintaining-the-library).
   Search for an existing equivalent topic. Inspect the exact destination,
   its scope and other claims before proposing an edit. Never merge unrelated
   initiatives. Preserve fixture topics and any unrelated local edits.
   If two active topics disagree, surface the conflict and pause.
   Skip identical content before requesting confirmation. A changed
   source revision needs a new check even when the wording is identical.
2. Show the exact proposed change in chat, including destination, previous
   revision or absence, evidence and expiry. For each claim include its
   label, rule ID if present, readable link and source entry with a local
   relative resource and full Git blob. Use a dated change note within
   the topic for the confirmed change, identifying the superseded revision
   when applicable. Keep superseded claims out of the current text.
   Cite the approved decision for intent and distinct evidence for
   implementation. Confirm the domain
   owner and review deadline. The shared audience must be allowed to see
   every cited source. Never copy private or unavailable evidence.
3. Wait for explicit domain owner confirmation of that exact change.
   A phase approval, opening the chat or enabling edits is insufficient.
   Offer revise, defer or decline. Silence, cancellation or a read-only
   session leaves files unchanged. No proposal file or background process.
4. Immediately before writing, recheck the decision, sources and target
   against the preview, including absence for a new file. If anything
   changed, stop and show a new proposal for confirmation. Reject path
   escapes, symlinks, linked aliases and unreviewed overwrites. Require a
   recoverable prior version before replacement. If the confirmed content is
   already present, skip the write. Do not refresh dates merely because
   a session resumed.
5. In a write-enabled maintenance session save only the confirmed local
   `_bmad/custom/knowledge/<slug>.md` in this checkout. Use a simple
   lowercase hyphenated slug, one active topic, `pdlc_scope` matching the
   initiative, `status: stable` and the agreed UTC `stale_after`. Preserve
   source history through the existing repository process. Never edit
   reviews, Notes, tickets, DSL, settings or BMad files outside that one
   topic. No deletion, commit, push or publication.
6. Reopen the file and compare against the confirmed change. Run native
   search and `--topic custom/<slug>` in fresh invocations. Confirm scope,
   sources and labels against the original file again. Report local save
   and retrieval separately. If interrupted or verification fails, disclose
   what changed, pause reliance and inspect before retrying. Never silently
   overwrite a partial result. A fresh session must verify independently.
