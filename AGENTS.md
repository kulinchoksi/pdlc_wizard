<!-- bmad:context -->
<!-- Verified 2026-12-15 against the initial baseline commit. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## pdlc_wizard

A customized BMad v7.2.1 installation that turns rough product ideas into validated, build-ready specifications. Python 3.11+ runs through `uv`; no application code exists yet. Planning artifacts go to the git-ignored `_bmad-output/`; installed skills live in `.agents/skills/`.

## Policy

- Never edit `.agents/skills/**/customize.toml`, `.agents/skills/**/bmod.toml`, or `_bmad/config.toml` — setup overwrites them on update. Put every override in `_bmad/custom/`.
- Never commit `*.user.toml` — it is the personal layer and `_bmad/custom/.gitignore` already excludes it.
- Never run `bmad setup`, a BMad update, or `npx skills update` without explicit approval — each rewrites `_bmad/` and `.agents/skills/`.
- Never push. This repository has no remote.

## Where things are

- Entry router and installer: `.agents/skills/bmad/SKILL.md`.
- Lifecycle routing, altitudes, and role map: `.agents/skills/bmod-method/help/` (`routing.toml`, `altitudes.md`, `planning-skills.md`).
- Overrides, cross-skill rules, and local knowledge: `_bmad/custom/`.
- Version pin for every installed skill: `skills-lock.json`.

## Running and verifying

- Answer "which skill or template" questions from `uv run _bmad/scripts/knowledge.py --digest --project-root .` instead of guessing.
- Check ticket tree state with `uv run _bmad/method/scripts/tickets.py --project-root . status`; check coverage with the same script's `trace <container>`.
- Check spec phrasing with `uv run _bmad/method/scripts/spec_lint.py "<file>"` — advisory, exits 0 unless `--fail-on-findings` is passed.
- `uv` is required; every script declares `requires-python = ">=3.11"` in its inline metadata.

## Conventions that differ from defaults

- Write requirement lines in EARS form with one `shall` per sentence — `spec_lint.py` flags multiple `shall` and passive `shall be …` phrasing.
- Preserve upstream IDs (`INIT-`, `CAP-`, `E0X-REQ-`, `INV-`, `OKR-`) verbatim; never renumber them.
- Prefer a sparse override in `_bmad/custom/` over editing a shipped default; a value not exposed there needs a Toolsmith change, not an edit.

## Known pitfalls

- `_bmad/scripts/*.py` are byte-identical copies of their skill scripts — edit the skill copy, never the `_bmad/` copy.
- `__pycache__/` appears under `.agents/skills/bmad/scripts/` after a run — it is git-ignored; do not commit it.
- `_bmad/render/` is a regenerated snapshot directory and is git-ignored — rendered workflow text is not source.
<!-- /bmad:context -->
