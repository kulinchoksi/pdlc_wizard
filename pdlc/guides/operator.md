# Desktop preparation for the synthetic pilot

Prepare this once, outside the PM trial. Use the approved checkout with
the [repository prerequisites](../../README.md#requirements), its installed
BMad skills and an approved OpenCode Desktop model. Follow [repository
governance](../../AGENTS.md). No new dependencies or external services are
required. Keep project access scoped, use synthetic data and leave sharing
off. A fresh chat separates conversations, without enforcing file isolation.

## Native project context

When onboarding a repository or after its conventions change, start a
separate Plan chat in the verified checkout. Use this prompt.

```text
Use bmad-project-context to audit the current repository instructions.
Read only. Report stale guidance and cite evidence. No setup or edits.
```

For an existing managed block use refresh only in a separately approved
session. For existing unmanaged instructions use adopt, or setup for a
new repository without instructions. Review every proposed write and keep
permanent governance outside the managed block. If setup is missing,
stop for operator approval. Keep project instructions short and store
domain references in the [team library](u6-knowledge.md#maintaining-the-library).
An audit cannot certify an implementation or approve a phase.

## Verify the pilot checkout

1. Confirm the actual project directory, branch and expected revision.
   Preserve local and untracked evidence. The Desk and Stockroom exercises
   require their existing Windows initiative files and review reports.
   Verify them directly in that checkout. A clean Git status is insufficient.
2. From the project root check the native menu and routing below. The
   specialist menu should include PDLC once. On an unavailable dependency,
   stop and obtain setup approval before installation or refresh.
3. Reopen the same directory in Desktop. Verify the [project command](https://github.com/anomalyco/opencode/blob/v2.6.7/services/site/src/docs/content/commands.mdx) appears
   as `/pdlc` and runs in Plan mode. Check for a same-named personal command.
   If unavailable or ambiguous, use the [PM guide's plain-text entry](pm.md).
   Confirm the read-only answer matches the intended folder and decision.
   Keep all approval and writing steps out of that chat.

```powershell
Get-Location
git status --short --branch
git log -1 --oneline
uv run --offline _bmad/scripts/resolve_customization.py --project-root . --skill .agents/skills/bmad-agent-analyst --key agent
uv run --offline _bmad/scripts/knowledge.py --project-root . --digest
```

Native routes can recommend implementation for ready tickets. The project
menu applies the narrower owner scope. Preserve personal settings and avoid
changing active initiatives as a recovery shortcut. If the owner decision is
missing, restore access to its original evidence or leave the step on hold.

Optional architecture viewing is an [operator task](u7-architecture.md).
Only prepare it for requested multi-view exercises. Routine PM use needs
neither a terminal nor a running viewer.
