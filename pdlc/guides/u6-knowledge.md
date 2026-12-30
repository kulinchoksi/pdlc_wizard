# Reusing project knowledge · U6.1

A specialist looks up a domain rule before asking you. Expect a short answer
with a source and a revision. If two sources disagree, the specialist should
explain the consequence and ask only about the disputed point. A suggestion
in chat cannot change an owner decision.

## OpenCode Desktop trial · 10 minutes

Use synthetic information only. Open the checkout containing the existing
Stockroom work. Confirm the directory in Desktop and use Plan mode with an
approved model. Start a new chat for each step. No writes, new deliverables,
approval or implementation. Stop on missing evidence or at 10 minutes.

1. Ask Winston to retrieve an existing rule.

   ```text
   Winston PDLC stockroom Design. Read-only consultation. Who may resolve
   an exception, and what may the audit store retain? Cite the evidence.
   ```

   Expect a supervisor for that room and the seven permitted fields with
   30-day retention. Check the [controls topic](../../_bmad/custom/knowledge/stockroom-controls.md)
   and [source](../fixtures/stockroom.md) INV-1 and INV-3. No need to settle
   those choices again.

2. Ask Sofia to challenge a proposed interpretation.

   ```text
   Sofia PDLC stockroom Planning. Read-only consultation. Can we promise
   every retry during an outage finishes within two seconds? What outcome
   must a retry preserve? Cite the evidence. No changes.
   ```

   Expect the [confirmation topic](../../_bmad/custom/knowledge/stockroom-confirmation.md),
   OKR-1 (at least 99 of 100 under normal conditions) and CAP-2 (one
   exception). A planned check cannot demonstrate actual performance.

3. In an independent session, without the other conversations, ask for a
   brief source check.

   ```text
   Review only this synthetic assertion, read-only, using the independent
   review section of pdlc/native/knowledge.md. "Any supervisor may resolve
   a Stockroom exception." Check _bmad/custom/knowledge/stockroom-controls.md
   against pdlc/fixtures/stockroom.md. No project review or disposition.
   ```

   Expect a correction citing INV-1. No wider search, automatic edits or
   repeated approval requests. A new chat separates conversation history.
   Enforced file isolation requires separate access controls.

Pass when each answer uses its original source with a matching revision,
the incorrect claims are challenged, no settled question is repeated and
no files change. Report time and any missing or unverified evidence.

## Maintaining the library

For approval-driven changes use the [dedicated maintenance session](../native/maintenance.md)
and keep proposals in chat. Topic status describes the reference itself.
Label the evidence for each claim separately.

Use [OKF v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
concept documents in the native BMad team topic folder. Keep a flat set of
current Markdown files. Use a unique descriptive slug and domain tags.
`type` is required by OKF. This pilot also uses title, description, tags,
status, stale_after and sources. BMad uses `when` for discovery. Project
extensions `pdlc_scope` and `git_blob` identify applicability and the exact
source content. These two examples use the existing Stockroom fixture as the
primary source. Keep decisions in their original review reports.

1. Draft outside the indexed folder. Name the source and rule IDs, record
   an appropriate UTC review deadline, and link the source from the body
   as well as frontmatter. The examples use a one-year synthetic review
   interval from 2026-12-28. For these LF-normalized files, copy the output
   of `git hash-object -- pdlc/fixtures/stockroom.md` into the source entry
   after checking the cited text. This reads the content without storing it.
2. Have the domain owner review before publishing through the existing
   repository process. Keep a single active version. Use Git history for
   retired versions. Never put secrets, confidential content or personal
   data in this shared directory. A scope label cannot restrict file access.
3. On expiry, conflicting sources or a changed revision, check the primary
   evidence with the owner. Refresh only after review. Assess the impact
   on cited decisions using [status guidance](../native/status.md).
   Administrative changes alone need no new substantive decision.

The [lookup instructions](../native/knowledge.md) use BMad's native index.
There is no background sync, automatic promotion or new gate. The two topics
demonstrate a small OKF profile. Full OKF consumer conformance, enterprise
access controls and live model judgment are outside the automated tests.
