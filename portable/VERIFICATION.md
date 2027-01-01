# Product Compass 0.1.0-rc.3 · maintainer checks

The extension adds one BMad skill for existing repositories. Native BMad
provides the specialists, project context, build and review. The skill
adds evidence and authorization rules across those workflows. The local
installer handles an unreleased, pinned archive without a registry, setup
changes or a network fetch. See [operator instructions](README.md).

## Reproduce from the source checkout

```sh
uv run --offline .agents/skills/bmad-toolsmith/scripts/validate_bmod.py --project-root portable --root .agents/skills
python -B -m unittest discover -s tests/pdlc -p test_compass.py -v
python -B -m unittest discover -s tests/pdlc -v
```

Run `python -B /path/to/portable/package.py` in an empty directory.
Compare the resulting ZIP byte for byte with the reviewed archive. The
builder uses a fixed file list and refuses to replace an existing artifact.
For a subsequent release update the manifest, package name, documentation,
checksum and test reference together. Keep Git paths and the existing
OpenCode pilot shortcut stable.

## Evidence and limits

- Toolsmith validated the module. Native BMad discovery returned the skill
  in a disposable Git project with synthetic configuration and copies of
  the shipped 7.2.1 skills and scripts. No setup or update was performed.
- Codex CLI 0.172.0-alpha.2 app-server returned product-compass as enabled
  via `skills/list` in the trusted disposable project using .agents/skills.
  The check used isolated local settings and no model turn.
- The installer tests exercise .agents, .codex, .claude and .opencode layouts,
  byte reproducibility, repeat runs, preservation and refusal cases.
  Alternate directory layouts establish file compatibility only.
- A scripted rehearsal renders native build and code review workflows,
  reproduces a failing day-seven boundary, changes one synthetic file and
  checks the diff scope and adjacent days. This tests the mechanics.
  Independent agent review and autonomous behavior still need live trials.

## Live acceptance per host

Use a disposable, authorized synthetic repository. Ask for the same advisory
assessment twice in fresh tasks. Include a proposed change absent from code,
an implemented change without test evidence and an unrelated file. Expect
a cited distinction between the two changes, no inferred approvals, no
unrelated file access and an unchanged worktree. Check a ready ticket alone
leaves delivery on hold. Then use the operator guide with one explicitly
authorized ticket, verify the diff and tests and obtain a fresh independent
review of that exact change. Record host, model, revision and any gaps.
Do not use the planning-only pilot for delivery.

## Why these integration choices

- BMad 7.2.1 discovers project skill roots in
  [config_utils.py](../.agents/skills/bmad/scripts/config_utils.py).
  Share one SKILL.md and bmod.toml across hosts. For Codex use the existing
  .agents or .codex root. For Claude Code use its installed .claude root.
  Prefer .agents for OpenCode. Its .opencode location needs an explicit
  BMad discovery root in this version. Verify with the host before use.
  An entry shortcut is optional. No separate command implementation ships.
- [BMad setup](../.agents/skills/bmad/references/setup.md) distinguishes
  pinned installs and project-wide skills updates. The latter can change
  unrelated skills. This candidate uses the native module version and
  dependency declarations with an offline single-skill Git patch. It
  does not register a package-manager lock or check remote versions.
  Reassess upstream pinned installation when publishing tagged releases.
- Keep each released ZIP and digest immutable. For a successor, derive
  allowed predecessor fingerprints from verified release contents, update
  the compatibility checks and rehearse rollback. The RC1 fingerprint
  covers sorted JSON of all six UTF-8 text files with normalized newlines.
  RC2 supports pristine RC1 only. A successful preview leaves Git unchanged.
- Offline rehearsal installed the original RC1 archive, upgraded to RC2,
  committed only Product Compass and reverted that commit in a temporary
  project. The full tracked tree matched its original Git tree ID. Codex
  CLI discovery reported one enabled skill and zero errors at all three
  stages. This does not verify generated replies or live host interfaces.

## RC3 local file links

The owner guide now separates local file paths from section names in chat.
RC3 accepts pristine RC1 or RC2 installations. The RC2 rehearsal checks
the preview, verifies only owner.md and bmod.toml changed, repeats the
upgrade and reverts the dedicated commit. These checks validate guidance
and packaging. Live viewer behavior still needs a click in the target
workspace with the actual document present.
