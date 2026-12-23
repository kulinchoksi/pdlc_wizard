# One Windows trial | Synthetic Requirements

Use Python 3.11+, the existing interactive OpenCode installation and a provider
you have approved for synthetic material. Allow 15 active minutes. Stop and
keep the evidence on a hold or unexpected behaviour. No case reset is needed.

1. From the updated checkout run `.\Wizard.cmd`. Enter `leave1` to reuse
   the accepted version 2 Requirements rubric and brief. Confirm the displayed
   case before opening a session. This reads the R2 case and leaves B2 paused.
2. At each DRAFT or REVIEW launch type `OPEN` in the owner terminal. In a
   **fresh** OpenCode session type `Work per AGENTS.md`. Exit after the role
   finishes. Do not resume a session, paste earlier messages or share producer
   context with the reviewer. The launcher supplies each role's files.
3. Enter `OBSERVED` only if the reviewer worked independently with the listed
   inputs. If unsure, stop. Use `READ` to see both deliverables and sources,
   and `DETAILS` for scoring evidence, risks and any questions.
4. If revision is needed, choose `RETURN` and explain why. Answer the guided
   questions with A, B, a batch such as `1A 2B`, `CUSTOM`, or `DEFER` with a
   follow-up owner and condition. The next draft receives the prior documents,
   findings and answers. A technical return can have no business questions.
   Use `CHALLENGE` for an independent reassessment of the same text with your
   stated objection. `REJECT` ends the trial with a reason.
5. If satisfied and eligible, enter the displayed approval phrase. An explicit
   nonblocking risk requires the separate `ACCEPT-RISK` phrase and a rationale
   with follow-up owner. Do not accept a risk you cannot own. A failed safety
   check, open finding, rejected review or score below 80 blocks either route.
   The launcher prints the approved folder with requirements, handoff, sources
   and a decision receipt. Approval covers synthetic Requirements only.

Enter at a decision menu pauses. Reopen the same ID to continue. A saved
review is reused. A role that produced no saved output may need a fresh launch.
Two additional rounds are allowed in total, including challenges and automatic
returns for missing source links. Every new role launch is manual. On a hold,
stop and report the displayed message. Keep both the trial and session folders.

For acceptance, report active minutes, whether decisions reached both files,
any missing business requirement, manual copying or interruption, and whether
the handoff is usable. No JSON inspection or deliberate failures are needed.

## Optional new synthetic case

Choose an unused lowercase case ID. Use phase `Requirements`. Enter the brief
in one line. Separate distinct mandatory sources with a vertical bar to check
each citation independently. For example

> Submit a leave request | Only assigned managers decide | Protect leave reasons | Prevent overlapping approvals

Follow the [rubric guide](r2.md) inside the launcher. Use the proposal prompt
shown there, inspect guidance, and freeze the rubric before drafting.
Weights accept either 15 or 15%. An existing frozen case skips proposal.
Use a separate ID for a different brief. Changing the rubric invalidates a
started trial. Preserve that trial for inspection.

## Boundaries

The launcher reads the shipped PM defaults and review lens. It does not run
the complete native BMad lifecycle. Manual sessions run in separate working
directories, not an OS sandbox. Use only trusted local tools. Session IDs and
owner observations do not authenticate people or establish model diversity.
The proposal and review can incur provider costs. No automatic network retry
or automatic phase transition is performed.

Keep the ignored local `_bmad-output/wizard` and `_bmad-output/r2` evidence.
The journal binds saved steps to earlier inputs, rubric and decisions. It
detects accidental edits, but cannot prevent wholesale replacement or rollback
by a local writer. An approved export is a snapshot. Reopen the case to verify
currency. A new rubric or changed evidence requires reassessment.
