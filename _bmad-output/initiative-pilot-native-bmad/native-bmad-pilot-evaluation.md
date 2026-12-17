---
type: pilot-evaluation
initiative: initiative-pilot-native-bmad
scope: Phase 1 (Discovery) and Phase 2 (Requirements)
evaluated_date: 2026-12-18
bmad_version: 7.2.1
status: complete
---

# Native BMad Pilot Evaluation Record

**Boundary statement:** The native pilot intentionally concludes after Requirements to inform PDLC Wizard customization. Options, Design and Planning have not been evaluated. This is a pilot evaluation decision, not abandonment of the original five-phase product objective.

## 1. Evidence Scope, Review Progression & Artifact Growth

This evaluation uses verified artifacts from **Phase 1 (Discovery)** and **Phase 2 (Requirements)** of `initiative-pilot-native-bmad`. Native BMad v7.2.1 provides no deterministic enforcement of numerical quality (`≥80/100`) or safety-category gates; those operated via explicit instructions and external verification.

| Phase & Round | Artifact & State | Measured Size | External Score | Safety Coverage | Findings & Disposition |
|---|---|---|---|---|---|
| **P1 R1** | Opportunity (`52297CD1...`, `draft`) | — *(pre-remediation)* | — *(qualitative only)* | Unaddressed (`CR-1..4`) | `4` Crit, `13` Maj, `7` Opt (`A5` tolerance rejected) |
| **P1 R2** | Opportunity (`88675609...`, `draft`) | — *(intermediate)* | — | Verified in R3 | `23` boundary findings (`A2-01..15`, `E2-01..08`) |
| **P1 R3** | Opportunity (`706B2C97...`, `draft`) | `57,536` B | `92/100` *(manual)* | `4/4` adequate | `0` open; `5/5` `rubric-planning.md` `Strong` |
| **P1 R4** | Opportunity (`1ABFCE3E...` → `CDCBE865...`, `final`) | `61,512` → `61,300` B (`627` L, `8,924` W) | `90/100` *(external)* | `4/4` adequate | `F1–F6` closed; finalized (`Getting to market` stripped) |
| **P2 R1** | PRD (`C65BD3EF...`, `draft`) | `44,790` B (`313` L, `5,754` body W) | `70/100` *(manual)* | `2/4` adequate | `0` Crit, `13` Maj (`F-01..13`), `18` Min (`F-14..31`) |
| **P2 R2** | PRD (`EF261769...`, `draft`) | `56,745` B (`345` L, `7,403` body / `8,213` total W) | `80.5/100` *(external)* | `3/4` adequate | `0` Crit, `8` Maj (`R2-A..H`) + `R2-I`, `F-20` regression |
| **P2 R3** | PRD (`F358DC07...`, `draft`) | `57,608` B (`346` L, `8,100` total W) | `90.5/100` *(external)* | `4/4` adequate | `0` Crit, `1` Maj regression (`R3-A`/C5), `C1–C4` min |
| **P2 R3-A** | PRD (`5D10467F...`, `draft` preserved) | `59,277` B (`346` L, `8,322` total W) | *None assigned* | `4/4` adequate *(preserved)* | `R3-A` externally verified; `draft` per `OQ-12`/`13` |

*Measurement note:* Word counts distinguish body words (P2 R1/R2) and total words (P1 Final, P2 R2/R3/R3-A) as recorded in review/disposition files and on disk.

## 2. Evaluation of Original PDLC Wizard Objectives

| Objective | Demonstrated native functionality | Behavior via explicit instructions | External / manual intervention | Observed limitations | Candidate customization | Supporting artifacts |
|---|---|---|---|---|---|---|
| **1. Specialist agent separation** | Mary (`bmad-agent-analyst`), John (`bmad-agent-pm`), `routing.toml`, template altitudes | Phase isolation, no early coding, Discovery-to-Requirements continuity | Fresh sessions per phase; role/handoff enforcement | Native routing cannot block out-of-band calls or cross-altitude leakage | PDLC orchestrator binding phase to specialist | `phase-1-to-2-requirements-handoff-2026-12-16.md` |
| **2. Focused MCQ interaction** | `bmad-facilitate` structured elicitation and option framing | Restricting intake to MCQs with recommendations | User-driven selection and challenge loops | No batch validator; agents default to prose if unprompted | Interaction rule in PDLC facilitation override/skill | `docs/pdlc-wizard.md`; `bmad-facilitate` |
| **3. Five-question restriction** | None natively | `AGENTS.md` rule enforced `≤5` questions/batch | Prompt-level adherence | No mechanical counter checking batch size | Skill rule + `bmad-eval` check | `AGENTS.md` |
| **4. Shorthand response handling** | Standard LLM comprehension of `1B 2A 3C` | `AGENTS.md` authorized shorthand and alternatives | User supplied shorthand/overrides | `bmad-facilitate` lacks formalized shorthand grammar | Standard PDLC facilitation convention | `AGENTS.md` |
| **5. Assumption challenging** | `[ASSUMPTION: ...]` tags; `bmad-review` `adversarial` lens | Challenging synthetic sizing, rework double-count, `decline tolerance` | Owner rejected `A5` tolerance; enforced synthetic tags | Agents introduced ungrounded tolerances/controls during remediation | Anti-invention lens + pre-established threshold rule | `phase-1-...dispositions...md`; `phase-2-...r2.md` |
| **6. Buy/reuse/build/no-build evaluation** | `template-opportunity` `Alternatives` + `bmad-deep-recon` | Preserving `no-build` (`INV-31`), process-only slice, `OQ-9`/`10` split | External check caught Premium/bespoke ranking errors | Options phase unrun; cross-artifact cost consistency was manual | Options workflow + cross-artifact arithmetic checks | `opportunity-pilot-leave-requests.md`; `research-...md` |
| **7. Shared project state** | `_bmad-output/` containers, `sources:`, `tickets.py`, `progress.py` | Tracking `reviews/`, dispositions, handoffs, SHA-256 chains | Manual `reviews/` index and `_bmad-output/README.md` edits | No machine-readable gate state; `bmad-review` `report_path` is static | Lifecycle state schema + per-run review pathing | `_bmad-output/README.md`; `tickets.py` |
| **8. Fresh-session recovery** | Disk artifacts and `<!-- open -->` markers enable stateless reload | Explicit handoff file (`phase-1-to-2-...md`) | User-supplied SHA-256 checkpoints and context prompts | `active_initiative` is personal (`*.user.toml`); `progress.py` tracks sections only | State loader restoring phase, gates, settled decisions | `phase-1-to-2-requirements-handoff-2026-12-16.md` |
| **9. Independent review** | `bmad-review` fresh-context subagents (`adversarial`, `edge-case-hunter`, `structure`, `prose`) | Blind subagents, hash checks, no self-edits | External orchestration and multi-round triage (`r1`–`r4`, `R1`–`R3`) | Unranked findings only; `verification-gap` is code-only | PDLC review wrapper with severity + structured output | `reviews/phase-1-...r4.md`; `reviews/phase-2-...r3.md` |
| **10. Numerical quality scoring** | None (`rubric-planning.md` uses qualitative bands only) | `≥80/100` gate applied via review instructions | Manual/external scoring (`70 → 80.5 → 90.5`; `92/100`, `90/100`) | No calibrated native scorer; manual evaluator variance | Published phase-specific scoring rubric | `phase-1-...r3.md`; `phase-2-...r3.md` |
| **11. Mandatory safety controls** | None natively across the 4 PDLC categories | Explicit instructions mandated all 4 categories | Manual gating and external audit (`2/4 → 3/4 → 4/4`) | Templates lack mandatory safety checklists or blocking gates | 4-category safety lens + deterministic preconditions | `phase-2-...review...md`; `prd-pilot-leave-requests.md` |
| **12. Phase advancement enforcement** | `progress.py` checks `<!-- open -->`; `finalize.md` checks blocking OQs | Locking finalization and Options behind explicit approval | Refused native PRD `final` due to `OQ-12`/`13`; external approval files | No deterministic validator blocking on hashes, safety, or `<80` score | Python transition validator bound to SHA-256 + gates | `phase-1-discovery-approval...md`; `phase-2-requirements-approval...md` |
| **13. Finding lifecycle & remediation reliability** | None natively (no disposition tracking or closure script) | Disposition tables mapping finding IDs to lines/IDs | Direct edits replaced `bmad-facilitate` interactive run | Direct remediation caused regressions (`R2-D`, `R2-H`, `R3-A`); `spec_lint.py` is phrasing-only | Structured finding ledger + closure checklist | `phase-2-...dispositions...md`; `spec_lint.py` |
| **14. Regression detection** | Re-review subagents caught `R2-D`, `R2-H`, `F-20`, `R3-A` when prompted | Targeted checks (`C1`–`C5`, `R2-A`–`R2-I`, scenarios) | External scenarios and diff audits caught compression loss (`R3-A`) | Unscoped prose compression dropped prior `F-11` rules (`R3-A`) | Scenario regression matrix + rule diff guard | `phase-2-...review...r3.md` |
| **15. Documentation proportionality** | `template-opportunity` (2–3 pp) and `template-prd` ("stays thin") | Preserving all rules without losing edge cases | Manual size tracking; brevity-vs-precision tension | Remediation bloated Opportunity (`61.3` KB) and PRD (`59.3` KB); compression caused `R3-A` | Companion/rule-factoring + single-source placement | `template-prd.md`; `phase-2-...review...r3.md` |
| **16. Manual intervention** | — | Explicit approvals, remediation scopes, stop gates | High effort: 7 review rounds, scenario checks, diff checks | Native flow cannot self-converge to `≥80/100` + `4/4` safety | Automated pre-review checks + tighter templates | `reviews/` chain (P1 + P2) |
| **17. Model and session continuity** | Subagents run in isolated child contexts | SHA-256 checks before and after every pass | Manual recovery from P1 R3 quota abort; diff verification | Provider quota aborts silent subagents; long contexts risk compression loss | Resumable checkpoint state + diff-scoped review | `phase-1-...r3.md`; `phase-1-discovery-approval...md` |

## 3. Conclusions & Next Milestone Direction

- **Execution-verified facts:** Native BMad v7.2.1 delivers strong persona/altitude framing, stateless file persistence, fresh-context `bmad-review` subagent isolation, `progress.py` section tracking, and advisory `spec_lint.py` checks. It does **not** enforce numerical thresholds, four-category safety gates, finding-closure ledgers, or deterministic hash-bound phase transitions, and `template-prd.md`'s three-band OKR and chosen-first-epic `done when` rules blocked native PRD finalization under `OQ-12`/`OQ-13`.
- **Documented external decisions:** Phase 1 (`90/100`, `4/4` safety, `status: final`) and Phase 2 (`90.5/100` pre-correction + verified `R3-A` fix, `4/4` safety, `status: draft` preserved) required external scoring, scenario checks, and separate approval records.
- **Proposed improvements (next milestone):** Customization architecture should evaluate: (1) machine-readable lifecycle state and deterministic SHA-256 transition validation, (2) a `bmad-review` wrapper adding severity ranking, mandatory four-category safety gates, and disposition tracking, (3) sparse template overrides for deferred OKR bands and provisional epic maps, and (4) proportionality controls preventing bloat and compression regressions.
