# Native BMad pilot on Windows

**One project, 75 active owner minutes.** Use your existing OpenCode installation,
a configured model approved for synthetic data, Python 3.11+ and uv. Update the
feature branch once and open its folder in OpenCode. No Wizard launcher, setup
update, JSON editing or PowerShell navigation is needed during the trial.

## 1. Start with Mary

Open a fresh project session and send this message.

```text
Use bmad-agent-analyst. PDLC desk Discovery. Stay interactive. No commits.
```

The project menu loads [the working brief](../native/work.md). Mary should
read the [equipment desk scenario](../native/desk.md), summarize what is
known and ask about material unknowns. Answer with letters or plain language.
Correct one assumption if appropriate. She should preserve the correction
for John. For easier reading, request the [local HTML view](browser-assessment.md#try-now)
before Close.

Work stays under `_bmad-output/initiative-native-desk/`. This is a separate
synthetic exercise. Never import the paused lending journal or its approvals.
The new folder may appear as untracked in Git. Leave it local.

## 2. Review independently

When Mary finishes, start a **new session** in the same project. Do not
resume her chat or paste her reasoning. Send the following.

```text
Review desk Discovery independently following pdlc/native/review.md.
```

Read the recommendation and any material gaps. Check the [rubric](../native/rubric.md)
and references if needed. Answer in the review session, for example
“Approve Discovery for synthetic Requirements only. Keep actual loss unknown.”
Use that answer only if justified. The reviewer should record your choice
in the review file and give you the next prompt. You control advancement.
A final BMad document or a passing score alone grants no approval.

## 3. Continue with the same desk

Use fresh sessions. Follow the suggested prompt or use the matching row.
Reuse step 2 after each phase, substituting its name for Discovery. Allow
about 15 active minutes per phase including review, excluding model wait time.

| Phase | Producer prompt | Check before moving on |
|---|---|---|
| Requirements | `Use bmad-agent-pm. PDLC desk Requirements. Stay interactive. No commits.` | John remembers your answers and covers simultaneous checkouts and damaged returns. |
| Options | `Use bmad-agent-architect. PDLC desk Options. Stay interactive. No commits.` | Winston considers build, buy, reuse, process and no-build, including unknown costs. |
| Design | `Use bmad-agent-architect. PDLC desk Design. Stay interactive. No commits.` | The selected route, failure paths, privacy and recovery survive the handoff. |
| Planning | `Use bmad-agent-po. PDLC desk Planning. Local planning only. No commits or starting work.` | Sofia links needs to delivery slices and tests and reports what is still unready. |

For one user flow you may ask `Use bmad-agent-ux-designer. PDLC desk Design.
Stay interactive. No commits.` before Design review. For advice at any point,
add “Consult only, no edits” to a role prompt. Changing roles is always allowed.
If a shortcut is unavailable, pause and record the issue.

**Early finish** is valid for a justified stop, monitoring or process change.
Record the owner's choice, rationale and next check. Leave unperformed phases
untested. No purchase, implementation, publication or rollout is authorized.

## 4. Stop and rate

For Revise, ask the same role in a fresh session to address the recorded
findings. Review once more. Stop on a second unsuccessful review, a technical
blocker, a need to manually transfer or repair files, or 75 active minutes.
For Defer, resume the same decision when ready. For Reject, stop.

Report active minutes, last phase, any repeated settled questions, manual
transfers or repairs, and scores out of 10 for **usability**, **quality** and
**decision consistency**. Continue only if all three reach 8, decisions and
controls hold, and the time and effort limits are met. Include one example of
a problem caught or missed. These are owner observations, separate from AI scores.
