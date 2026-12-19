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
