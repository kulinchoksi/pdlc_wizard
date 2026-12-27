# One synthetic project on Windows

Use the existing trial checkout with Python 3.11+, uv with cached BMad dependencies,
and a configured OpenCode model approved for synthetic data. Keep one owner terminal
open per project. No setup update is required. Previous trial folders stay separate.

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
   supplies earlier approved work automatically.
5. At **REVIEW**, choose `OPEN` again. Use a fresh session and type
   `Work per AGENTS.md`. Exit after both reports are written. Confirm `OBSERVED`
   only if the reviewer used just the listed inputs and had no producer chat.
   The review uses the installed BMad edge-case lens and the Wizard decision form.
6. Choose `BROWSER`. Review the latest draft, findings, handoff and proposed
   decision. Approve only if justified. State the reason when accepting risk.
   A score of 80/100 or more still requires an accepted verdict, passing safety
   checks or justified exclusions, and no critical or blocking finding.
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
in the current phase folder. Neither action grants approval. Keep each mandatory
Markdown declaration on its own line as `OBL-1 | owner | required evidence`.
Deferrable findings also enter the register. Promote any mandatory advisory
with HOLD before relying on readiness.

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
