# Independent synthetic review

The operator opens a clean session and verifies separation from the producer.
Use `bmad-review` on the selected documents with the approved plan, rubric,
sources, prior inventory and current candidate digest. Exclude the author's
self-rating. Keep the raw unranked findings in a unique dated Markdown
report under reviews. Use the same basename as the JSON report with a .md extension. Both are bound to the decision. Use a revision suffix for each subsequent round.
Inline author lenses are preparatory only. If independence is uncertain,
the review is unavailable or the run stops early, leave the gate pending.

Check the exact files listed by status and [the specialist contract](specialists.md).
Trace each heading index entry to substantive content. Recompute quantities
and reconcile triggers, costs, units, thresholds, responsibilities, authority,
assumptions and no-action conditions across files. Check for deleted meaning
even when IDs survive. Require explicit approval evidence for any changed
permission, tolerance, exception or signatory. Verify that each citation
supports the claim. Block contradictions and unresolved mandatory questions.

Use [the example review object](../../tests/pdlc/discovery/case.json) for
the schema only. Save the review object alone as a new dated JSON report
beside the raw findings. Never copy sample assertions or approval values.

- Record the candidate from submitted status, the agreed policy digest as
  rubric, the fresh reviewer context, complete status and accepted or rejected
  verdict. Retain rejection reasons in the findings and dimension rationales.
- Have the operator supply [the attestation shape](../../tests/pdlc/discovery/attestation.json)
  under _pdlc/input. Reference the observed clean session and raw report.
  Use lowercase SHA-256 over exact bytes of attestation.json and history.json
  for the respective fields. On Windows use
  `(Get-FileHash -Algorithm SHA256 <file>).Hash.ToLowerInvariant()`.
  Preserve earlier observations separately when preparing a new round.
- Score all seven dimensions in integer hundredths. Cite a companion key
  from opportunity.json, baseline.md, decision.md or handoff.md for each
  reason. The index points to the native document. Never round up to 8000.
- Check recovery, money, privacy and access separately. Require current
  evidence even for justified N/A. A future control is an open obligation.
- Preserve each finding ID and impact across rounds. Record new concerns
  as open. For verified or independently dismissed items, cite the current
  candidate, verifier, evidence and reason. Do not accept producer claims
  alone. Keep disputed items blocking. Recheck changed evidence on every round.

Return the unique report basename to the operator. The reviewer never runs
an owner decision. A passing structural PRD check cannot establish consistency,
resolve deferrals, or authorize the next phase.
