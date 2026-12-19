# Milestone 8.1 · Synthetic Discovery check

From the repository root with Python 3.11 or newer, run

```sh
python -B -m tools.pdlc check --fixture tests/pdlc/discovery --policy pdlc/policies/discovery.json
python -B -m unittest discover -s tests/pdlc -v
```

Add `--human` for a text summary. The Python entry point is
`tools.pdlc.evaluate(fixture_directory, policy_path)`, returning (result, exit code).
No command writes a decision. Even `authorized=true` means the supplied synthetic
approval matches the simulated request. It grants no real permissions.

| Exit | Outcome | Meaning |
| --- | --- | --- |
| 0 | qualified | All checks and the simulated approval match |
| 2 | waiting | Eligible to request the missing owner approval |
| 2 | blocked | Inspect every blocker before retrying |
| 3 | invalid_input | Correct malformed input or unsupported schema |
| 4 | unavailable | Resolve an I/O failure and repeat |

Eligibility covers conditions before the owner decision. An invalid approval can
leave eligibility true while blocking authorization. Use only a disposable copy
for experiments. For example, remove the approval key from a copy of case.json
to see waiting, or append one space to decision.md to see a stale review.

## Fixture contract and trace

Use the sample as the exact v1 schema. Each folder is a closed manifest with
seven regular files. Unknown names and symlinks are rejected. Store the policy
outside it. Never point the command at a native initiative.

- PDLC-REQ-03.1 and 03.2. The operator attestation describes a fresh review
  session and identifies producer, reviewer, observer and observation. This
  simulation trusts the observer. It cannot authenticate the session.
- PDLC-REQ-09 through 12. The provisional Discovery policy uses hundredths.
  Each score cites a candidate file and gives a reason. Every safety verdict
  cites evidence. N/A also needs explicit acceptance and justification.
- PDLC-REQ-16.1 through 16.3. SHA-256 covers exact artifact bytes including
  newlines. The candidate covers the file hashes, policy and case scope excluding
  review, generation and approval. The review binds the candidate, policy and
  exact history and attestation bytes. The decision bundle covers the candidate,
  review, action and generation. JSON identities use sorted keys, compact UTF-8
  and integers. Any artifact edit requires fresh review, including editorial edits.
- PDLC-REQ-17 and 18. The fixture models one prior inventory and a current
  disposition per ID. All findings block until verified or dismissed by the
  current independent reviewer with evidence and reasons. No reclassification,
  split, merge or persistent history management is implemented.
- PDLC-REQ-32.1. Tests copy the sample into temporary directories. Helpers
  recompute synthetic bindings to isolate vetoes even with a matching approval.

The checker verifies structure and correspondence. A reviewer still judges
meaning, safety and completeness. Generation replay across different snapshots
is detectable only when the supplied generation changes. No trusted clock,
durable ledger, concurrency protection or live authority check exists.
Discovery can simulate advance or no-build. Skipped phases and build readiness
always fail here. Native execution and final Planning validation remain future work.

## Milestone 8.2 · Durable synthetic Discovery

The fixture command above stays read-only. The separate initiative commands
use a trusted local operator and write only under an explicitly selected
synthetic container. Do not use real project data. Tests in
`tests/pdlc/test_state.py` construct disposable examples and exercise recovery.

Use an existing native folder named `_bmad-output/initiative-synthetic-labels`
with a same-named Markdown document starting with YAML frontmatter whose
first field is `type: initiative`. The adapter only checks this restricted
header and path convention. It does not run native Close or create a container.

For a disposable example, copy the Discovery fixture to `_pdlc/input/` inside
that folder. Move the review object from case.json into a separate JSON file
at `reviews/discovery-2026-12-19.json`. Remove both review and approval keys
from the case. The original case generation is a fixture field. The event
count supplies the authoritative generation. The case initiative matches the
folder without the initiative- prefix. Use unique dated review names with
-r2, -r3 and so on for further rounds. Preserve earlier reports.

Example from the repository root in Bash, on that disposable copy only

```sh
gate() {
  python -B -m tools.pdlc "$@" --initiative _bmad-output/initiative-synthetic-labels --policy pdlc/policies/discovery.json
}
gate init --generation 0 --actor sample-owner --plan D1 --reason "Agreed synthetic scope"
gate submit --generation 1 --actor session-a --reason "Freeze Discovery"
gate record-review --generation 2 --actor session-b --report discovery-2026-12-19.json --reason "Independent assessment"
gate status
```

Each successful write increments generation once. Exit 0 means the operation
succeeded, even when a negative review was stored. Check state, errors,
blockers and eligible. Only an owner decision records authorization. After
inspecting the exact scope, use the displayed generation and bundle with
`advance` or `no-build`, for example

```sh
gate advance --generation 3 --actor sample-owner --bundle "$REVIEWED_BUNDLE" --reason "Accept synthetic handoff"
```

Supply the reviewed digest explicitly. Never automate the owner decision.
Advancement stops at the Requirements boundary. Closure never starts a build.

Other writes also require generation, actor and a reason. The owner can
`reject`, record a `disposition --finding ID` for a blocker, or `reopen` frozen
work. The producer must then `resubmit` and obtain fresh review. Only the
owner may `reassign --producer ALIAS` in draft or returned work. Update the
case and attestation accordingly. Use `suspend` and `resume` with the cause
and resolution recorded in the respective reasons. `abandon` ends active work
without approval. Every review pauses for owner direction.

### Recovery

Read `status` after any interruption. Only the checksummed record.json
is authoritative. A .pending- file cannot promote a decision. An existing
.lock blocks writes. Investigate the writer and reconcile the checkpoint
before an operator removes a confirmed orphan lock. Never break a lock by age.
On checksum failure, preserve the damaged files and recover the complete
reviewed record and matching evidence from a known good checkpoint. No
automatic repair, distributed locking or merge resolution is attempted.

Changed inputs suspend reliance on the saved approval. Restore immutable
reports exactly. For substantive candidate changes reopen and resubmit.
The native identity and agreed policy are pinned at initialization. Changing
either requires separate reconciliation. Preserve input revisions in reviewed
version control for forensic comparisons. Record events retain hashes and
review details, not copies of every artifact. Review synthetic contents and
paths before tracking any records. Actor names and reasons are assertions
on a trusted machine. They cannot prove human identity or semantic correctness.

## Milestone 8.3 · Native synthetic handoff

Use the [operator guide](../../pdlc/guides/owner.md) for new synthetic
initiatives. Select native mode at initialization. Existing 8.2 records
continue to simulate transitions and cannot supply native handoffs.
The shipped BMad scripts run through offline uv with their existing cached
requirements. The full test command above now exercises those scripts.
No agent, host session or provider is started by the CLI.

For the manual acceptance sequence, use the [Windows OpenCode walkthrough](../../pdlc/guides/windows-9.1.md).
