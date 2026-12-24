# S4 | One synthetic Windows trial

**Target** — a useful expense reimbursement Requirements package in at most
15 active owner minutes, with at most one revision. Use a fresh ID. Leave
`leave1`, the old wizard evidence and B2 untouched.

## Read an existing S4 case offline (P1 and P2)

1. In the original Windows checkout, double-click `Review.cmd` or run
   `.\Review.cmd`. If several cases exist, choose the saved ID. During a
   Wizard decision you can also type `VIEW` and return to the same prompt.
2. Check the case and owner status at the top. **Latest** means the most
   recent saved draft. The rubric version and review round are separate.
   A challenge can produce a second review of the same draft.
3. Start with **Changes** for added, removed and updated passages in both
   documents. Expand long comparisons as needed. Counts refer to changed
   blocks of lines. Moved text may appear as a removal and an addition.
4. **Findings** puts blockers first. Evidence links jump to the section when
   a finding ID identifies one section, otherwise to the cited document.
   Read the latest **Requirements** and **Handoff** directly. **History**
   keeps the brief, owner responses and earlier versions available.

This is a read-only snapshot. Reopen it with `Review.cmd` after changes.
No server, model, new review, or approval is involved. The original
`_bmad-output/r2` and `_bmad-output/wizard-s` case folders must be intact.
The viewer replays the local journal and rubric checks. It displays the
recorded decision without certifying the exported files. Keep the generated
HTML under the ignored `_bmad-output/wizard-s/views` private. It includes
earlier content. If the browser does not open automatically, open the
printed path in a browser that permits local HTML.

The viewer handles common Markdown headings, tables, bullets, code and bold
text. Complex Markdown can appear literally. External links, remote assets,
scripts and embedded HTML are disabled. Original Markdown remains authoritative.

## Run once

Use the existing checkout, Python 3.11+, uv, installed BMad and interactive
OpenCode. Use only an approved provider and synthetic information. Check that
project and personal BMad role settings, inline review guidance and template
extensions are suitable to share with that provider. Provider charges may apply.

1. Start `.\Wizard.cmd` in PowerShell. Enter `expense1` and `Requirements`.
   Enter the example brief below as one line. A vertical bar separates
   independently traceable source statements.
2. Type `OPEN` at the owner prompt. In fresh OpenCode type
   `Propose per AGENTS.md`. Exit when the proposal is ready. Use `DETAILS`
   to inspect the rubric. Edit if needed. Use `FREEZE` and the displayed
   approval phrase only if satisfied. This approves the rubric alone.
3. Expect separate DRAFT and REVIEW launches. Each time enter `OPEN`,
   type `Work per AGENTS.md` in a **fresh** session and exit after completion.
   Never continue a previous role's session. No manual document transfer.
   Confirm `OBSERVED` only after independent review with the listed inputs.
4. Use `READ` to inspect requirements and handoff, and `DETAILS` for the
   readable review. Check the tests and actual business rules yourself.
   Choose a decision below. Stop on a hold, unexpected interruption or time
   limit. Preserve evidence and report the message. No JSON editing or retry.

> Employees submit expense claims with amount, currency and receipt. | Only an assigned manager can approve or reject. Nobody may approve their own claim. | A retried payment must never reimburse the same claim twice. | Only authorized staff may see receipts. Use synthetic information only.

## Decide

- `RETURN` with a reason requests revision. Answer up to five essential
  questions using A, B, numbered choices such as `1A 2B`, or `CUSTOM`.
  `DEFER` on a blocking question pauses the decision until it can be answered.
  Technical corrections go to the PM. The next reviewer receives the prior
  findings and changed passages without previous grades or producer chat.
- `CHALLENGE` with an objection asks for independent reassessment of the same
  text. A return, challenge or automatic source-link repair consumes the single
  extra round. A second failed assessment escalates to the owner.
- `REJECT` ends the case. Enter at a decision menu pauses. Restart with the
  same case ID to resume previously saved steps. No silent rubric changes.
- Approve only when satisfied. Missing evidence, unresolved critical or
  blocking issues, rejected review, unsafe findings or a score below 80
  prevent approval. Advisory suggestions do not block. A deferred item must
  name an owner and date. Deferred items and residual risks require the
  displayed `ACCEPT-RISK` phrase and a rationale. This never overrides a
  mandatory condition. Approval covers synthetic Requirements only.

## Evidence and exit

The printed output folder contains the approved Markdown documents, review,
sources, receipt and any deferred follow-ups. A final unsuccessful review
writes a separate unapproved snapshot. Retain the ignored local folders
`_bmad-output/r2` and `_bmad-output/wizard-s`. Separate session directories
are not sandboxes. Local checks cannot authenticate people or prevent wholesale
replacement of evidence. An interrupted unsaved role may need a fresh launch.

Report active minutes, missing critical rules, decision consistency, technical
interruptions, usefulness and usability out of 10. Target both ratings at
least 8, no lost decisions, no manual context transfer and no troubleshooting.
Record critical omission detection only if a known omission was actually
presented to the reviewer. Otherwise mark it unmeasured. Stop for the investment
decision after this trial.
