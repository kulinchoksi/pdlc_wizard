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

## P3 browser decisions

At a pending owner decision in `Wizard.cmd`, after confirming reviewer
independence, enter `BROWSER`. This also works at a pending clarification.
Use **Decide** to return to the form after reading the evidence.

- **Return** requests the one revision. Answer each question using the
  recommendation, alternative, custom response or deferral. Give a reason
  for an alternative or custom answer. Deferring saves answers through that
  question and pauses. Reopen the same case and enter BROWSER to resume.
- **Challenge** requests a new assessment of unchanged text. **Reject**
  ends the case. Give a reason for either action.
- If eligible, select approval and type the displayed phrase exactly.
  Risk acceptance also requires a reason and follow-up owner.
- Submit once and check the terminal for the saved result or next role.
  The browser confirms submission only. If interrupted, restart the same
  case and check which steps were saved. Unsaved fields may need re-entry.

The form runs inside the Wizard process on a random IPv4 loopback port.
Keep the URL private. It closes on submission, Pause or after 15 minutes.
Closing the tab alone leaves the terminal waiting. Press Ctrl+C there to
pause. If local connections are restricted, use the terminal choices.
Use one trusted local owner session. This does not authenticate a person.
The read-only `Review.cmd` remains available for completed cases.
A saved final outcome cannot be reopened for approval through this form.

## Using BMad manually outside the trial

`Work per AGENTS.md` and `Propose per AGENTS.md` are plain-language prompts
for the isolated trial folders. The Wizard supplies selected BMad material
through the installed resolvers. Mary guides the rubric, John and the
merged PRD template guide drafting, and the reviewer gets review guidance
and the edge-case lens. Full agent menus and activation hooks are omitted.
Native review does not write the Wizard's owner decision journal, so the
browser form lives in the separate PDLC scripts.

For a project with these BMad skills installed, start OpenCode in its
project root. Use one fresh session per role. Example prompts follow.
Replace the bracketed paths with actual files and use approved data only.

1. “Use bmad-agent-analyst (Mary) to facilitate Discovery for [brief].
   Capture the opportunity, decisions, assumptions and open questions.”
2. After reviewing Discovery, start a new session. “Use bmad-agent-pm
   (John). Read [approved opportunity] and [handoff]. Summarize inherited
   decisions and gaps before facilitating the PRD.”
3. In a fresh independent session with only approved review inputs,
   “Use bmad-review to review [PRD] against [sources and criteria].
   Report evidence, blocking gaps and optional improvements. Do not edit.”

These are skill requests, not guaranteed slash commands. Verify the host
loaded the intended skill. Native sessions do not automatically enforce the
Wizard gate. The P3 Wizard remains a synthetic Requirements trial.
