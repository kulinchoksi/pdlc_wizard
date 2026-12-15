# PDLC Wizard — Repository agent instructions

## Permanent project policies

These instructions are maintained outside the BMad-managed context block so that they survive a normal context refresh. Read `docs/pdlc-wizard.md` before proposing product scope or design changes. That document describes intended product behaviour, not capabilities already implemented.

- Preserve all shipped BMad skill files and setup-managed files, including `.agents/skills/` installed content, `_bmad/config.toml` and setup-managed scripts. Never modify them directly. Use supported overrides in `_bmad/custom/` or separate custom skills, modules and scripts. Do not place custom code in setup-owned paths.
- Obtain explicit approval before running `bmad setup`, BMad updates, `npx skills update`, installing dependencies, introducing infrastructure or paid services, or performing destructive operations (including file deletion, destructive Git commands and irreversible state changes).
- Never push to a remote repository without explicit approval. Never commit `*.user.toml`, credentials, secrets or personal configuration.
- Use synthetic data for development and initial testing. Never put confidential business or personal data in tickets, fixtures or artifacts, or transmit it to unapproved external services.
- Reuse a shipped BMad skill or supported override before writing custom code. State why the native mechanism is insufficient before proposing a new capability. Prefer sparse, upgrade-safe customizations and use Toolsmith when the required behaviour is not exposed through an override.
- Label material claims as verified facts, assumptions or proposed decisions. Distinguish reported, inspected and execution-verified capabilities. Do not report installation, integration, implementation or validation as successful without evidence appropriate to the claim.
- Disclose blockers, limitations, risks and decisions made without explicit user guidance in the response, not only in a file.
- Ask at most five multiple-choice questions per batch. Accept shorthand answers such as `1B 2A 3C` and allow alternative answers and clarification.
- Write normative requirements in EARS form where applicable, with one `shall` per sentence. Preserve upstream IDs (`INIT-`, `CAP-`, `E0X-REQ-`, `INV-`, `OKR-`) verbatim; never renumber them.
- Review version-control rules before creating persistent planning artifacts. Prefer selectively tracking canonical BMad artifacts over duplicating specifications in `docs/`. Exclude personal settings, secrets, caches and disposable outputs.
- Keep permanent project policies outside the managed context markers. If a refresh proposes changing them, obtain explicit approval first.

<!-- bmad:context -->
<!-- Verified 2026-12-16 against b55e869. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## pdlc_wizard

A BMad v7.2.1 installation being extended into PDLC Wizard: rough product ideas in, validated build-ready specifications out. At the reported baseline, no application code or PDLC customizations exist and shipped skills are unmodified. Python 3.11+ runs through `uv`; planning artifacts live in `_bmad-output/`, tracked by the allowlist in `.gitignore`.

## Where things are

- Entry router and installer: `.agents/skills/bmad/SKILL.md`.
- Lifecycle routing, altitudes and role map: `.agents/skills/bmod-method/help/` (`routing.toml`, `altitudes.md`, `planning-skills.md`).
- Overrides, cross-skill rules and local knowledge: `_bmad/custom/`.
- Version pin for installed skills: `skills-lock.json`.
- Product vision and high-level requirements: `docs/pdlc-wizard.md`.
- Planning store policy, container index and archive rules: `_bmad-output/README.md`.

## Running and verifying

- Answer which-skill or which-template questions from `uv run _bmad/scripts/knowledge.py --digest --project-root .` instead of guessing.
- Check ticket tree state with `uv run _bmad/method/scripts/tickets.py --project-root . status`. At the reported baseline it exits 1 with `no active initiative` until `core.active_initiative` is set in `_bmad/custom/config.user.toml` or an initiative folder is supplied.
- Check spec phrasing with `uv run _bmad/method/scripts/spec_lint.py "<file>"`. This is advisory; it exits 0 unless `--fail-on-findings` is passed and does not establish substantive completeness or safety.
- `uv` is required by the installed BMad workflows; their inspected scripts declare `requires-python = ">=3.11"`.
- No CI or test suite was reported at the baseline. Repository policies are instructions, not mechanically enforced controls.

## Known pitfalls

- `_bmad/scripts/*.py` are setup-managed copies of shipped skill scripts. Neither copy is a customization surface.
- `_bmad/custom/.gitignore` excludes `*.user.toml`; verify applicable ignore rules for any new personal configuration paths.
- `_bmad/render/` is a regenerated snapshot directory and is Git-ignored. Rendered workflow text is not source.
- `_bmad-output/` is tracked by allowlist: an output shape not named in the root `.gitignore` is ignored silently, so extend the rules deliberately when a new artifact type appears.
- `uv run` may print package installation messages to stderr, which PowerShell can render as an error record under `2>&1`. Check the actual exit code and output before declaring failure or success.

<!-- /bmad:context -->
