# BMad planning store

Canonical planning artifacts for this repository. The native BMad layout is preserved:
`program-*`, `initiative-*` and `epic-*` containers, `tickets/`, `backlog/`, `.archive/`,
plus `raw/`, `notes/` and `test-artifacts/`.

## Version-control policy

Tracked: container documents, `tickets/tickets.toml`, story files and plans, decision
records, retrospectives, `deferred-work.md`, review evidence, `backlog/`, `.archive/`,
`sources/`, `notes/` and `test-artifacts/` report Markdown.

For the optional native architecture companion, track only the reviewed
`initiative-native-*/structurizr/workspace.dsl`. Run viewers on disposable
copies outside the checkout. Keep generated layouts, logs and settings local.

Ignored: `raw/` source materials (including `raw/` folders inside containers),
`.eval-results/`, `test-artifacts/**/evals/`, `test-artifacts/evaluate/`,
`test-artifacts/teaching-progress/`, `test-artifacts/tea-academy/`,
`**/structurizr/export/` and archives of generated output. Anything not allowlisted at
the store root is ignored until the policy is extended deliberately.

The rules live in the repository root `.gitignore`.

## Source materials, notes and sanitization

Raw source materials are machine-local by default. They frequently hold voice
recordings, personal data or unapproved third-party content, so `raw/` and every nested
`raw/` folder are ignored.

- Approved synthetic or sanitized originals go in a container's `sources/` folder, which
  is tracked, or in `raw/approved/` when the native raw location must be kept.
- Knowledge notes in `notes/` and `sources/` must be sanitized and explicitly approved
  before they are committed: remove personal data, credentials, confidential business
  detail and unapproved third-party text, and cite the approved source.
- When in doubt, leave the material untracked and record only a sanitized summary with
  provenance. The repository policy forbids confidential data in artifacts.

## Containers

| Container | Purpose | State |
|---|---|---|
| `initiative-pilot-native-bmad/` | Milestone 6 native BMad pilot (synthetic data) | Phase 1 finalized; Phase 2 PRD externally approved (`draft` per `OQ-12`/`OQ-13`); pilot evaluated through Requirements |
| `initiative-pdlc-wizard/` | PDLC Wizard initiative | not created yet |

## Active initiative and resuming after a clone

The active container is personal machine state, stored natively as `core.active_initiative`
in `_bmad/custom/config.user.toml`, which stays git-ignored by design. A fresh clone
therefore starts with no active initiative; the artifacts themselves are fully versioned
and safe.

- With exactly one top-level container, `tickets.py status` resolves it automatically.
- With two or more, restore the selection locally: add
  `active_initiative = "<container>"` under `[core]` in `_bmad/custom/config.user.toml`,
  or pass the container explicitly:
  `uv run _bmad/method/scripts/tickets.py --project-root . status <container>`.
- Do not add a tracked team-level pointer. It would diverge from native BMad behaviour
  and be shadowed by the personal value anyway.

## Independent review evidence

Each initiative keeps its gate review evidence under `reviews/`, one file per reviewed
phase and artifact:

```text
reviews/phase-<n>-<artifact>-review-<YYYY-MM-DD>.md
reviews/phase-<n>-<artifact>-review-<YYYY-MM-DD>-r2.md   # re-review after remediation
```

Names must be unique; never overwrite an earlier report. Each report carries the phase,
artifact reference and revision, rubric score, the four safety categories with evidence,
findings, verdict and reviewer context. The native `bmad-review` workflow presents
findings in chat unless a report path is supplied, and its configured `report_path` is a
single static path, so the invoking workflow must pass or write the per-run file above.
Built work additionally keeps its `## Review Triage Log` in `story-<slug>-plan.md`.

## Archiving a container

Archiving moves a closed container to `.archive/`; it is not a plain folder move because
artifact references are path-based. Before the move:

1. Run `uv run _bmad/method/scripts/tickets.py --project-root . trace <container>` and
   resolve or record every finding.
2. Search for the container path in `sources:`, `companions:`, `context:` and
   `references:` frontmatter and in Markdown links (`git grep -n "<container>"`). Update
   each reference, or record why an archived reference is intentionally frozen.
3. Confirm every review report and decision record link resolves.
4. Move the folder with `git mv` in one rename-only commit so history follows, and keep
   the folder name unchanged.
5. Re-run `tickets.py status`; archived folders are not treated as active containers.

## Conventions

- Do not copy canonical specifications into `docs/`; link to them here instead.
- Pilot artifacts carry `pilot-` in the container slug and "Pilot" in their titles.
- System-wide ADRs live in `docs/decisions/`; epic-scope ADRs sit beside their epic.
