# Product Compass · 0.1.0-rc.1

A standalone BMad skill for an existing Git project. The same
[brownfield assessment](skills/product-compass/brownfield.md) serves all
hosts. The release adds no provider, service, dependency installer or
background worker. No sample data, approvals or application code ship.

## Installation for an operator

Use a trusted release archive outside the **target** repository. Verify the
archive against the digest from the reviewed release commit before extracting.
Review install.py. Use an authorized workspace, repository and model. Limit
file access and networking to what the task needs. Keep secrets and
sensitive records out. Instructions cannot enforce access controls.

1. Start on a dedicated branch in a clean checkout. Inspect the target's
   governance and skill directories. Python 3.11+, Git, uv and a working
   project-local BMad 7.2.1 Core Tools and Method installation are required.
   Use BMad's own status check. For missing components, get setup approval
   first. Have the native BMad installer add only the missing modules at
   the tested version, then run its normal project setup separately.
   Do not copy a different project's configuration or downgrade an existing
   install. If a compatible version is unavailable, stop.
2. From the extracted folder run the preview. Substitute the checkout root
   for TARGET. Use the existing BMad skill root. The default is
   `.agents/skills`. Pass `--skills .claude/skills` or
   `--skills .opencode/skills` on both calls if BMad lives there.

   ```sh
   python install.py TARGET
   python install.py TARGET --apply
   ```

   Run the second command only after reviewing the preview and obtaining
   permission to install. It creates one new directory with six files.
   Existing settings, team rules and AGENTS.md stay intact. A repeat is a
   no-op. Conflicts or partial copies require inspection before proceeding.
3. From the target root run the following using the selected skill root.
   Verify Product Compass appears alongside the existing specialists.
   Check Git shows only the intended new directory. Run the preview again.
   Preserve the skill in a dedicated reviewed commit if authorized, so new
   environments can see it. Keep project records and local changes separate.

   ```sh
   uv run _bmad/scripts/knowledge.py --project-root . --root .agents/skills --digest
   ```

## First use

Start a fresh task in the target checkout. Use the same text on Codex Web,
OpenCode or Claude Code. If discovery differs, give the actual path to
[SKILL.md](skills/product-compass/SKILL.md) and ask the host to follow it.
No slash command is required. Check the host can access the installed
skills and run the project's tools. Do not assume shared session memory.

> Use Product Compass in Advisory mode. Assess this existing project.
> Show what was proposed, approved, implemented and verified. Identify
> the smallest safe next milestone with evidence. No edits.

On Codex Web, authorize only the intended repository. Configure its
environment for the same dependency versions and project test commands.
Use the branch with the installed skill. If the host needs network access
for dependencies, follow approved setup policy before running tasks.
Never grant production credentials. Confirm the branch and revision in each
fresh task. Uncommitted artifacts may be unavailable across tasks.

- **Planning** — “Use Product Compass Planning for [project]. Prepare the
  missing requirements in [path] using [approved sources]. Stop for review.”
- **Review** — In a fresh task, “Use Product Compass for independent
  read-only review of [revision and paths] against [criteria]. Report
  findings and holds. No changes.” Record any owner decision separately.
- **Delivery** — Only after explicit authorization, “Use Product Compass
  Delivery. I authorize [ticket] on [branch] per [review and owner decision].
  Limit edits to [paths]. Implement and run [tests] autonomously. Stop
  with a reviewable diff. No commit, push, merge or deployment.”
- **Code review** — In a separate task with access to the exact change,
  “Use Product Compass independent code review on [base and candidate]
  against [ticket and test results]. No fixes.” If the host cannot provide
  independent reviewers, report the limitation and leave review pending.

## Upgrade and removal

Keep the install in its own Git commit. Compare the current directory with
the old archive first, including untracked files. Save any local edits and
resolve collisions manually. On a clean branch with explicit removal approval,
revert only that installation commit through normal Git review. For an
upgrade, preview and apply the new archive after removal, then verify the
digest and project tests before merging. No other project files need removal.
The module source names the upstream repository for discovery. Until released
on its default branch, use the pinned archive and avoid automatic updates.

This candidate uses BMad's team topic format, native review and one-ticket
build. A live host trial and company security approval remain separate.
