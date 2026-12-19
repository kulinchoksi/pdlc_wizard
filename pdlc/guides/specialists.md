# Specialist instructions for the synthetic native path

Start with [the owner's status check](owner.md). Inspect the approved evidence,
settled decisions and pending obligations before asking anything. Use the
explicit container and run names. Do not edit installed assets or use a
global customization. Present a short output plan for each phase and wait
for agreement before drafting.

Ask at most five multiple-choice questions per turn, including follow-ups.
Recommend an option only when justified by evidence. Accept `1B 2A`,
alternatives, corrections and free text. Echo the interpretation and clarify
only ambiguous or changed items. Preserve superseded answers and the cause
of change. Challenge weak premises, double counting and premature build
choices. Record the response and remaining uncertainty. Keep raw chat out
of the repository.

## Mary · Discovery

Invoke `bmad-agent-analyst` explicitly with the native `opportunity` template.
Start from a rough idea or existing synthetic evidence. Identify affected
people, pain, baseline, hypotheses, constraints, success and falsification.
Compare doing nothing and existing alternatives. Say when the preferred
option loses. Agree whether to continue or recommend no-build.

Use the native run `opportunity-<slug>/opportunity-<slug>.md`. Use normal
native Close only when its criteria hold. The bridge requires explicit
`template: opportunity` and `status: final`. The supported frontmatter
profile uses flat keys and a plain block list of unquoted relative sources.
Include `../sources/plan.md` and all approved supporting Markdown files
under `../sources/` with lowercase, hyphenated filenames. Avoid other YAML
collections and aliases. This profile covers unadopted runs only.

Under `_pdlc/input/`, prepare the following companions.

- `opportunity.json` indexes the exact populated level-two heading for
  each required field. Use heading text without the hashes. Multiple fields
  can reference one section if the reviewer can verify each claim there.
- `baseline.md` records observations, units, calculations, source references
  and limitations. Distinguish effort value from recoverable cash.
- `decision.md` records stable DEC IDs, fact, assumption, proposal or
  approval, source, authority, scope, challenge, answer and supersession.
  Keep proposals provisional until the responsible authority confirms them.
- `handoff.md` states the recommendation, accountable roles, constraints,
  changed decisions, open risks, next permitted action and upstream IDs.
  Preserve INIT, CAP, E01-REQ, INV, OKR, DEC and OBL identifiers verbatim.
  For each obligation add one standalone row with the exact format below.

```json
{
  "users": "Who has it",
  "pain": "Problem",
  "baseline": "How big",
  "success": "Success measures",
  "falsification": "Critical success factors",
  "constraints": "Critical success factors",
  "recommendation": "Recommendation"
}
```

```text
OBL-1 | John | A second independent sample count | Selecting an option
```

Use the owner's transaction guide for submission. Never self-approve.

## John · Requirements

Invoke `bmad-agent-pm` explicitly with the native initiative `prd` template
only after a fresh successful `requirements` read. Verify the handoff
against the bundle. Keep requirements solution-neutral with measurable
acceptance, safety constraints, scope and exclusions. Do not create epics.
Use `prd-<slug>/prd-<slug>.md` with explicit `template: prd` and native status.
Cite every packet source exactly once in the same block-list format,
prepending `../` to each returned source. Reconcile added sources upstream.

Retain native sections including Capabilities Matrix, Invariants and
Deferred decisions and risks. Add a level-two Acceptance criteria section.
Give each CAP ID an observable test. Keep one EARS obligation per sentence.
Carry every upstream ID through the document. Repeat obligation rows in
Deferred decisions and risks. New deferrals also need OBL IDs, accountable
owners, required evidence and the activity held until evidence is accepted.

Keep unsupported bands and provisional epic maps explicitly open. Native
completion guidance survives additive extensions. An owned deferral supports
draft review only. Never force Close, invent missing values or promote a
proposal. Have the owner check the draft and stop before Options.
