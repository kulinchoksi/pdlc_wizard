# PDLC Wizard

Use BMad specialists in OpenCode to investigate a need, compare alternatives
and plan delivery. The [native Windows pilot](pdlc/guides/native.md) starts
with a synthetic equipment desk and an interactive conversation with Mary.

```text
Use bmad-agent-analyst. PDLC desk Discovery. Stay interactive. No commits.
```

`PDLC` is this project's opt-in BMad menu item. The native pilot uses fresh
human-directed reviews. It has no automatic gate or implementation authority.

Already tested Discovery? [Start the short Stockroom Design trial with
Winston](pdlc/guides/u3.md). Use `Winston PDLC stockroom status` in a fresh
chat to check the latest decision without editing files.

Already approved Stockroom Planning? Run the [read-only U8–U9 check](pdlc/guides/u8-u9.md)
with `Sofia PDLC stockroom readiness`. See the [customization register](pdlc/guides/customizations.md)
for native extensions and upgrade checks.

For the [OpenCode Desktop knowledge trial](pdlc/guides/u6-knowledge.md), use
the existing Stockroom checkout. The PDLC menu reuses BMad team topics and
cites the original synthetic sources. No additional service is required.

For designs needing several views, Winston can add an [optional Structurizr
model](pdlc/guides/u7-architecture.md). Keep Mermaid for simpler changes.
The local viewer is independent of OpenCode Desktop.

## Earlier trials

The previous [scripted workflow](pdlc/guides/project.md) and its evidence are
preserved for regression and inspection. Keep the lending pilot paused.

Open a saved S4 trial with `.\Review.cmd` for offline reading and revision comparison.
For the stockroom planning and readiness trial, see [P8](pdlc/guides/p8.md).
For the synthetic Solution Design trial, see [P7](pdlc/guides/p7.md).
For the synthetic Options decision, see [P6](pdlc/guides/p6.md).
For the approved B1 Discovery to native PRD trial, see [P4](pdlc/guides/p4.md).
For the synthetic Requirements trial, run `.\Wizard.cmd` from PowerShell.
See the [Windows guide](pdlc/guides/wizard.md) for manual role changes,
review evidence and limits. The full lifecycle remains a product goal.

## Status

| Item | Value |
|---|---|
| BMad | 7.2.1 (core-tools, method, creative, founder, toolsmith) |
| TEA | 4.10.3 (partner module) |
| Installed skills | 37 `bmad-*` skills + 4 `bmod-*` module records |
| Pinned to | `bmad-code-org/BMAD-METHOD` @ `466d382` |
| Customizations | Separate PDLC scripts and guides |
| Application code | Python 3.11+ under `tools/pdlc/` |

## Layout

```text
.agents/skills/     Installed BMad skills (setup-owned; do not edit)
_bmad/              Runtime config, scripts, and the custom override layer
_bmad/custom/       Overrides: <skill>.toml, rules.toml, knowledge/, facilitate-templates/
_bmad-output/       Planning artifacts, tracked selectively (see _bmad-output/README.md)
skills-lock.json    Skill versions and content hashes
AGENTS.md           Repository instructions for AI agents
```

## Requirements

- [uv](https://docs.astral.sh/uv/) — every BMad script runs through `uv run` and declares `requires-python = ">=3.11"` in its inline metadata.
- Python 3.11 or newer (provisioned by `uv`).
- Git.

## Using it

Address BMad directly in your agent session:

```text
hey bmad
```

or `/bmad`. BMad routes to the right skill, reports installation state, and can list modules, switch the active initiative, or run setup and updates.

Useful read-only checks:

```powershell
# Installation state and routing digest
uv run _bmad/scripts/knowledge.py --digest --project-root .

# Ticket tree state
uv run _bmad/method/scripts/tickets.py --project-root . status

# Advisory EARS / ASD-STE100 lint on a spec or ticket
uv run _bmad/method/scripts/spec_lint.py "<path>"
```

## Customizing

All customization lives in `_bmad/custom/` so updates never overwrite it:

| Surface | File |
|---|---|
| Per-skill override | `_bmad/custom/<skill>.toml` (team), `<skill>.user.toml` (personal) |
| Cross-skill rules | `_bmad/custom/rules.toml`, `rules.user.toml` |
| Central settings | `_bmad/custom/config.toml`, `config.user.toml` |
| Document templates | `_bmad/custom/facilitate-templates/` |
| Local knowledge | `_bmad/custom/knowledge/*.md` |

`*.user.toml` is git-ignored by `_bmad/custom/.gitignore`.

Ask BMad to customize for you (`bmad-customize`), or use `bmad-toolsmith` when a change is not exposed as an override.

## Notes

- `_bmad/render/` holds regenerated workflow snapshots and is git-ignored.
- `_bmad-output/` is tracked selectively: canonical containers, tickets, plans, decision records, retrospectives and review evidence are versioned; caches, disposable evaluations and personal settings are ignored. See `_bmad-output/README.md`.
- BMad METHOD is developed upstream at `bmad-code-org/BMAD-METHOD`; consult that repository for licensing and release notes.
