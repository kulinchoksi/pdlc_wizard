# One synthetic project on Windows

Use the existing trial checkout with Python 3.11+, uv with cached BMad dependencies,
and a configured OpenCode model approved for synthetic data. Keep one owner terminal
open per project. No setup update is required. Previous trial folders stay separate.

## Resume a returned Requirements draft

If the old Wizard stopped on historical OBL references after John wrote the
revision, keep the file and the journal in place. In the same checkout run
`.\PDLC.cmd lending NEXT`. At the **producer** prompt enter `IMPORT` to read
the existing requirements.md. At **REVIEW** use `OPEN` for a fresh reviewer.
Continue at step 5 below. This uses the remaining review round. If the phase
or prompt differs, pause and inspect `.\PDLC.cmd lending STATUS`.

## One bounded pilot

Allow **75 active owner minutes total**. Stop on a technical blocker, a second
unsuccessful review in any phase or the time limit. Keep the evidence and record
where you stopped. Do not troubleshoot during the pilot.

1. Start PowerShell in the repository.

   ```powershell
   git pull --ff-only origin feature/pdlc-gate-8-1
   .\PDLC.cmd lending
   ```

2. Enter this synthetic idea. Press Enter at the optional file prompt.

   > Our equipment desk loses track of loans and returns. Staff need to know
   > what is available, prevent double loans and handle late or damaged returns.
   > Protect borrower information. Assess the current process and existing tools
   > before proposing a purchase or build. Synthetic data only.

3. Choose `NEXT`. Check the editable starting rubric with `DETAILS`. Adjust it if
   needed. Use `FREEZE` and enter the displayed approval phrase to approve the
   criteria for this phase. No separate rubric model call is required.
4. Choose `OPEN` and use the printed BMad role prompt in the new project session.
   Answer essential questions. Exit after the document is written. The Wizard
   supplies earlier approved work automatically. In Options, enter the path
   Winston recommended before review. Use build, buy, reuse, process, monitor
   or close. The last two mean no-build. Check the displayed choice against
   the evaluation before signing.
5. At **REVIEW**, choose `OPEN` again. Use a fresh session and type
   `Work per AGENTS.md`. Exit after both reports are written. Confirm `OBSERVED`
   only if the reviewer used just the listed inputs and had no producer chat.
   The review uses the installed BMad edge-case lens and the Wizard decision form.
   Check the list of mandatory Requirements IDs before signing. The reviewer
   supplies the list and the Wizard checks native ticket coverage against it.
6. Choose `BROWSER`. Review the latest draft, findings, handoff and proposed
   decision. Approve only if justified. State the reason when accepting risk.
   A score of 80/100 or more still requires an accepted verdict, passing safety
   checks or justified exclusions, and no critical or blocking finding.
   For new synthetic reviews only, if the score is the sole failing check,
   the owner can explicitly choose `OVERRIDE` with the displayed code and a
   written reason. The original grade remains recorded. Rejection, failed
   safety, missing evidence or a blocker prevents override.
   Use `RETURN` or `CHALLENGE` at most once per phase. A challenge uses the
   same second review allowance. Use a fresh reviewer again.
7. Repeat from `NEXT` until the terminal decision. Check `STATUS`. Record active
   minutes, usability, quality, decision consistency and your recommendation.

| Phase | Suggested role | Output |
|---|---|---|
| Discovery | Mary | Opportunity |
| Requirements | John | PRD with stable IDs |
| Options | Winston | Build, buy, reuse, process and no-build comparison |
| Design | Winston with Sally's UX guidance | Solution design for the selected option |
| Planning | Sofia | Native story breakdown with acceptance checks and tests |

**Continue only if** all ratings reach 8/10 within the limit, context and decisions
survive without manual document transfer or repeated answered questions, and the
outcome matches the evidence. Check mandatory IDs against stories, failure cases,
and named follow-ups. A justified early stop is valid. It leaves later phases
untested in the live pilot. Never force a build to exercise those phases.

## Resume and inspect

Use `.\PDLC.cmd lending` again or run a single command such as
`.\PDLC.cmd lending VIEW Requirements`. Use `.\PDLC.cmd` to list local projects.
Choose a fresh ID for a different idea. Optional UTF-8 Markdown and text sources
are copied into the original project record. Later external edits are ignored.

| Command | Effect |
|---|---|
| `STATUS` | Recheck current approvals, open obligations and next phase. |
| `VIEW Discovery` | Open a read-only copy. Substitute any recorded phase. |
| `CONSULT Sally` | Ask a separate question without advancing. Mary, John, Winston and Sofia are also available. |
| `HOLD` | Make a follow-up mandatory with a new OBL-number, owner, action and evidence requirement. Include the finding ID. |
| `RESOLVE` | Supply the displayed ID, source and actual evidence. A fresh reviewer must verify it and the owner must approve. |
| `REOPEN Requirements` | Record an owner change and supersede this phase and all later approvals. Preserve historical files. |
| `EXPORT` | Recreate or verify the terminal snapshot including readiness.json. |

HOLD and RESOLVE start a new version at the current phase, or the last approved
phase for a terminal outcome. Use NEXT after confirmation. REUSE, when offered,
copies a prior approved draft for fresh review. IMPORT reads an existing file
in the current phase folder. Neither action grants approval.

## What controls the gate

The reviewer checks the meaning of BMad documents, including missing requirements,
the selected option, trade-offs and safety. New Markdown is passed intact to
review. Its wording cannot open or close an obligation. Old journal entries
replay under their original rules to preserve the exact approved handoff.

The Wizard binds the register and proposed route in `gate.json` to the review
packet, frozen rubric and draft. New mandatory follow-ups belong in structured
deferrable findings with an owner and due date. Check these before approving.
Use HOLD to register an additional mandatory item. Choose a required phase or
leave it blank for final readiness. For an existing duty use RESOLVE with proof.
A phase checkpoint requires evidence before NEXT and independent verification
plus owner approval to clear it. A due date alone never clears a hold.
Advisories stay advisory. A historical reference never cancels a registered duty.

For a pre-consolidation PRD without a structured ID list, native checks cover
the ticket tree's own declared links. The reviewer and owner must check the
full scope against that PRD. No software execution is authorized.

For an interrupted review with complete saved outputs, pause and use
`.\PDLC.cmd lending RECOVER "C:\path to the printed review folder"` from PowerShell.
Check the evidence before confirming IMPORT, then resume with NEXT.
Do not edit a journal or use REOPEN to bypass a failed pilot.

## Interpret the result

- **READY** means all five synthetic phases are approved, native ticket checks
  passed and no recorded obligation remains. It grants no execution authority.
- **HOLD** means unresolved terminal obligations, rejection or an exhausted
  review. An in-progress project lists open items as it goes.
- **MONITOR** ends the trial for a process change or monitored no-build.
  **CLOSED** requires an explicit no-build closure. Neither starts Design.

Local evidence lives under `_bmad-output/projects/project-lending/`. Keep it
private and backed up. Check STATUS before relying on any historical snapshot.
Local checksums detect changes. They cannot authenticate people, prove session
isolation or establish the truth of evidence. Reviewers and owners judge semantic
coverage. The Wizard checks recorded decisions, declared links and gate rules.
