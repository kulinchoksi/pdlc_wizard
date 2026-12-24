# Pre-P4 assessment and proposed plan

**Decision requested** — approve a single synthetic Discovery-to-Requirements integration using an existing approved Discovery case. Keep full Discovery automation, later phases, production data and framework upgrades out of scope.

## Evidence at 0c4783d

- Offline execution resolved Mary and John, merged the installed PRD template and loaded the edge-case lens through `tools/pdlc/bmad_bridge.py`. Native tickets status found the pilot Opportunity final and PRD draft. The pilot evaluation records separate external acceptance. Document status alone cannot prove owner approval.
- Inspection of `tools/pdlc/native.py` and `b1.py` found an existing approved handoff with source paths, IDs, obligations and bundle identity. It explicitly withholds Requirements approval. Its older PRD check requires an Acceptance criteria heading absent from the merged template and an exact source list. Reuse the verified input path. Keep legacy checks intact for old cases.
- `wizard.py` currently asks for separate requirements.md and handoff.md with repeated source tags. Its isolated session uses selected BMad material. It does not activate John's full workflow. `viewer.py` assumes these two filenames. `bmad-review/SKILL.md` permits sequential review in the same context. Retain separate reviewer inputs and operator confirmation. Neither proves identity.
- Five offline assessment tests passed. No live agent, Windows P3 acceptance or semantic completeness test was performed here.

## P4 proposal · 8–10 engineering hours maximum

| Work | Hours | Acceptance |
|---|---:|---|
| Verify Discovery intake | 2 | Select one native initiative with an existing valid Wizard Discovery approval. Reuse the handoff reader. Missing approval or changed sources hold formal progression. Offer a manual Mary or John prompt and paths. Any agent remains available. |
| Read John's native PRD | 2–3 | Use a fresh native PM session manually. Keep one editable PRD. Generate review snapshots and the handoff index from approved paths, IDs and obligations. No copied brief or separately authored shadow PRD. Check required citations and capability-to-test references independent of heading layout. Flag unsupported formats for review. |
| Connect existing controls | 2–3 | Reuse the frozen Requirements rubric, isolated review, safety checks and P1–P3 UI. Show role, source version and next decision. Bind approval to upstream bundle, PRD and rubric. Recheck at submission and subsequent use. Changed evidence makes old approval historical. |
| Regression and handoff | 2 | Replay valid, stale, missing-ID, lost-obligation, missing acceptance evidence, blocked, revised and approved cases offline. Verify old journals still open, upstream files stay unchanged and no managed files change. |

**Checkpoint after two hours** — if no compatible approved intake can be demonstrated with disposable synthetic evidence, stop and report the gap. Never infer approval from the historical pilot or edit its files. Use native paths and supported extensions outside managed files. Avoid new services, agents or dependencies.

**One Windows trial after implementation** — start with a compatible synthetic approval, use John, a separate reviewer and the P3 browser form. Include one clarification if warranted. Target at most 15 active owner minutes, at least 8/10 each for usability, requirements quality and continuity, no manual context copying, no lost decisions or obligations, and correct hold/approval. A correct hold proves enforcement only. Require a successful handoff and eligible owner decision for GO. Stop at one revision, the time cap or a mismatch. Reassess before further investment. If no suitable case exists, report the trial blocked. No automatic P5.

## P4 implementation record

Owner approval covered the bounded P4 plan above. The disposable B1 replay
passed the intake checkpoint. The implementation selects the synthetic B1
initiative in the current checkout. For the original label case, the B2-F01
conflict requires the recorded DEC-3 owner decision verified by the existing
B2 reader. The proposed amendment and reviewer score alone have no authority.

The native PRD is the only editable P4 document. A fresh project session
receives an explicit John skill prompt. The reviewer receives approved
evidence, a snapshot, generated index and rubric in a separate folder.
The owner still confirms session isolation. P4 uses the existing gate and
browser. The legacy B2 validator and historical journals remain separate.

Offline checks used the native inventory on disposable synthetic artifacts,
scripted role outputs and Chromium browser decisions. They do not establish
live agent activation, semantic quality or Windows usability. The remaining
acceptance procedure is in `pdlc/guides/p4.md`. No P5 work is authorized.
