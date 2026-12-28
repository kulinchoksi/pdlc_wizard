# Browser access for project managers

**Recommendation** · Try BMad's local HTML view during the [native pilot](native.md).
Defer a custom portal. The first question is whether a project manager can find
the current decision and its evidence quickly. A separate question is whether
they can run a project without opening OpenCode.

## What exists

- **Owner feedback** · The earlier terminal trial scored 7/10 for usability.
  After browser reading was introduced, readability, navigation and identifying
  changes each scored 8/10. These were different trials with one owner.
- **Inspected** · [BMad Close](../../.agents/skills/bmad-facilitate/references/finalize.md)
  supports a self-contained HTML file beside the document for eligible runs.
  Ask for it before Close. Standalone Markdown targets or disabled views can
  prevent generation. The view may contain scripts. Use trusted synthetic inputs,
  check the source and reopen the updated file after a change. The Markdown
  remains authoritative. A view made before review cannot show a later approval.
- **Inspected** · The [previous viewer](../../tools/pdlc/viewer.py) reads a
  Wizard journal. The [owner form](../../tools/pdlc/owner.py) uses a temporary
  local server tied to that journal. Neither directly handles native project
  files. Bringing those dependencies back would reintroduce the format coupling
  that interrupted the lending pilot.

## Try now

Ask Mary at the user read step, if a view is supported,

> Please provide the local HTML view at Close. Lead with the decision I need
> to make, what changed, unresolved risks and the next step. Link to the
> supporting sections. Show the document version and date.

Check the latest independent report for review findings and owner decisions.
Continue conversations, role switches and approvals in OpenCode. This workflow
still needs someone to set up the project and demonstrate fresh sessions.

## Investment decision after the pilot

1. **If reading across files is the obstacle**, timebox a proposed read-only
   browser prototype to one day, subject to approval. Show one project's
   latest reviewed version and current draft separately, decision history,
   changes, risks, evidence links and a copyable next prompt. Use explicit
   source links, accessible headings and keyboard navigation. Flag missing
   or ambiguous decisions as unknown. Show snapshot time and stale state.
   No command execution, uploads or writeback.
2. **If switching tools is the obstacle**, skip that prototype. First evaluate
   an approved host's existing browser chat for isolated sessions and role
   selection. A shared portal would require authentication, project permissions,
   protected decision history and checks for changed documents before approval.
   Avoid a second workflow engine.
3. **Proposed test** · Give three project managers a synthetic project with a
   superseded draft. Each should identify the current version, latest change,
   blocker and next action unaided in two minutes, with zero stale decisions
   and usability of at least 8/10. If the native route already meets this bar,
   stop. A full browser workflow would also have to demonstrate intake through
   owner decision without terminal use or loss of reviewer independence.

This is an assessment. Live browser usability and host integration remain untested.
