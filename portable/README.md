# Product Compass · 0.1.0-rc.4

A standalone BMad skill for a Git project. The same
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
   for TARGET. Use the existing BMad skill root. The installer detects one project root among
   `.agents/skills`, `.claude/skills`, `.codex/skills` and `.opencode/skills`.
   Prefer the shared .agents location where supported. For multiple roots
   pass e.g. `--skills .claude/skills` throughout. Use only one installation.
   Linked paths require manual review. Verify discovery on each host.

   ```sh
   python install.py TARGET
   python install.py TARGET --apply
   ```

   Run the second command only after reviewing the preview and obtaining
   permission to install. It creates one new directory with eight files.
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

## Choose a starting phase

Use the same [entry check](skills/product-compass/entry.md) on each host.
Start in Advisory mode with one request. Follow the resulting handoff
in a fresh task for authorized writing.

- New product — “Use Product Compass. We want faster expense approvals.
  Which decision do we need first?”
- Existing project — “Use Product Compass. Assess direct Design entry for
  refunds using our approved requirements, decision log and current code.
  Show the baseline for confirmation and ask only about material gaps.”
- Training — “Use Product Compass. Assess starting Planning in a new
  synthetic training initiative refundtraining using the named synthetic
  requirements, selected route and design I supplied. Training only.”
- Resume — “Use Product Compass. Resume refundtraining from its own
  decisions and show the next permitted action.”

## Check and upgrade one project

RC4 includes flexible phase entry and links local files directly and puts section names outside chat links.
It shares the pilot's owner communication guidance for Product Compass
sessions. Invoke Product Compass when handing off to another specialist.
Existing standalone BMad personas and project policy are unchanged.

Compare the installed product-compass/bmod.toml version with a reviewed
release from the source repository. No background checks. Fetch a pinned
commit into a separate checkout and verify the ZIP against its SHA-256
there. Run the installer from that checkout's portable folder or the
verified extracted ZIP. Use a clean integration branch with RC1, RC2 or RC3 committed.
Never run setup or update all BMad skills for this upgrade.

```sh
python install.py TARGET --upgrade
python install.py TARGET --upgrade --apply
```

The first command checks the exact RC1, RC2 or RC3 contents (allowing line endings),
native requirements and Git patch applicability. Review the paths. Only
run the second with explicit permission. Current RC4 returns no changes.
Unknown versions, local changes or extra files require reconciliation.
Keep team overrides outside the installed folder. Run the discovery check
above, repeat the preview, check project tests and inspect git status
including entry.md. With approval commit only the skill directory
including new files in one dedicated commit. Record the source revision
and checksum in the message. No project records or decisions migrate.

## Rollback and removal

From a clean branch verify the upgrade commit touches only that skill.
With explicit permission run `git revert --no-edit UPGRADE_COMMIT` using
its actual hash. Stop on conflict. Confirm the previous manifest version,
run discovery and project checks again. An RC4 upgrade preview should
again recognize the old version. For a fresh installation revert the dedicated install
commit to remove it. Preserve any subsequent local changes separately.
The module source names the upstream repository. Until published on the
default branch use the pinned release and avoid automatic updates.
