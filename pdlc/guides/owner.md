# Synthetic Discovery to Requirements

Use a disposable BMad initiative. Never run these steps on the historical
pilot. This profile is for synthetic data and a trusted local operator.
Read the [transaction and recovery guide](../../tools/pdlc/README.md) first.
Run commands from the repository root. Python 3.11+, uv and the installed
BMad script environments must be available offline.

## Before drafting

1. Select an existing native container under `_bmad-output/initiative-synthetic-<slug>`.
   Its same-named Markdown file starts with a YAML fence and `type: initiative`.
   Use a fresh unadopted run. Leave native initiative metadata unchanged
   after initialization. Never rely on the personal active pointer.
2. Give [Mary](specialists.md) the rough idea and approved synthetic sources.
   Agree the plan, proposed Discovery rubric, assigned producer and permitted
   actions first. Save the plan as `sources/plan.md` in the container. Include
   selected inputs, deliverables, exclusions with reasons, effort checkpoints,
   named responsibilities and how to challenge the recommendation.
3. Prepare `_pdlc/input/case.json` using the example below. Set the initiative
   to the directory name without the initial `initiative-`. Use distinct
   non-sensitive aliases. Use `{}` in history.json only for a genuinely empty
   prior inventory. Otherwise preserve each finding ID and impact.
   The sample policy digest corresponds to [this rubric](../policies/discovery.json).
   Obtain agreement before use. Do not copy a sample approval or review.

```json
{
  "version": 1,
  "initiative": "synthetic-labels",
  "phase": "Discovery",
  "generation": 1,
  "action": "advance",
  "producer": "session-a",
  "owner": "sample-owner",
  "completed": [],
  "policy": "ce57e6d348de1ba1fe5fb0a408800c400df20bba05a6273c0310cbd88fcc3d1a"
}
```

Example PowerShell helper and initialization for this synthetic case

```powershell
function Invoke-PdlcGate {
  python -B -m tools.pdlc @args --initiative _bmad-output/initiative-synthetic-labels --policy pdlc/policies/discovery.json
}
Invoke-PdlcGate init --native labels --generation 0 --actor sample-owner --plan sources/plan.md --reason "Agreed synthetic Discovery plan"
Invoke-PdlcGate status
```

The native slug selects both run names. An incomplete draft shows blockers.
The plan hash and native container revision are fixed for this pilot. Restore
the approved bytes or reconcile a new scope separately if either changes.
The tool cannot prove the plan predates the draft. Verify chronology yourself.

## Review and decision

After Mary finishes the Opportunity and index, use the generation from status.
Examples assume no intervening writes. Check the exit code and JSON on every step.

```powershell
Invoke-PdlcGate submit --generation 1 --actor session-a --reason "Freeze Discovery"
Invoke-PdlcGate status
```

Give the [reviewer](reviewer.md) a fresh isolated context. Verify the report
and observation independently. Substitute the actual unique dated filename.

```powershell
Invoke-PdlcGate record-review --generation 2 --actor session-b --report discovery-2026-12-19.json --reason "Independent review"
Invoke-PdlcGate status
```

A recorded rejection is a successful write. Stop after every review. Inspect
all evidence, risks, remaining obligations, action, bundle and generation.
Return work with `reject` or `disposition`, then require resubmission and a
fresh review. Use `suspend` on stalls or regression. Review scope before
resuming. An interrupted session restarts with status and the last checkpoint.

Only the owner may run the decision in a separate terminal. Supply the
personally inspected digest in place of the placeholder. Do not automate it.

```powershell
Invoke-PdlcGate advance --generation 3 --actor sample-owner --bundle "<reviewed digest>" --reason "Accept Discovery for Requirements"
Invoke-PdlcGate requirements
```

For early closure, set action to `no-build` before submission and add a
`closure` object with nonempty `rationale`, `residual_obligations` and `reopen`
strings. Use the matching `no-build` decision after review. Stop there.
No rollout, Requirements handoff or skipped phase credit follows closure.

## Requirements boundary

Only a current native advance yields the read-only `requirements` packet.
Give John the returned sources, IDs, obligations and approved bundle.
After drafting, run `Invoke-PdlcGate requirements --check-prd`. Inspect
the advisory lint and native status. Authorization refers to Discovery alone.
The command never approves Requirements, closes a native run, creates tickets
or starts implementation. If the upstream packet changes, stop and reopen
Discovery. Recheck status before continuing in any resumed session.
