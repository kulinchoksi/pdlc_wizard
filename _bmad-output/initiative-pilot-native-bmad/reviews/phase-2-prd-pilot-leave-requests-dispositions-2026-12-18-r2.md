---
type: disposition-record
phase: 2
phase_name: Requirements
review_round: r2
artifact: ../prd-pilot-leave-requests/prd-pilot-leave-requests.md
r2_review: phase-2-prd-pilot-leave-requests-review-2026-12-18-r2.md
r2_review_sha256: 10C2FD63B83AF7003CA4D0EEC4B257B878F82617C3784D2D8BA34B3EDCAC3B2C
r2_verdict: REQUIRES_TARGETED_REMEDIATION
r2_score: 80.5/100
revised: 2026-12-18
pre_r2_prd_sha256: EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3
revised_prd_sha256: F358DC076F58D963AF045BEA4567060029F03F7433F49B5E70A6531522C934C5
status: author remediation record only — pending independent verification; not finalization, approval or authorization
---

# Phase 2 PRD Pilot — R2 Targeted Remediation Dispositions (2026-12-18)

## 1. Fingerprints, scope and corrected historical facts

| Artifact | SHA-256 | Baseline / Status |
|---|---|---|
| Original R1 PRD (`prd-pilot-leave-requests.md`) | `C65BD3EFE61E243ADE37115BC2C7F2E3D40EA8641081D3136A80292047B3784C` | 44,790 B, 313 lines, 72 invariants (`INV-1..72`) |
| Pre-R2 PRD (`v1.6.0`, post-R1 remediation) | `EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3` | 56,745 B, 345 lines, 8,213 total words (8,178 body words), 77 invariants |
| Revised PRD (`v1.7.0`, post-R2 remediation) | `F358DC076F58D963AF045BEA4567060029F03F7433F49B5E70A6531522C934C5` | 57,608 B, 346 lines, 8,100 total words (8,065 body words), 78 invariants |
| R1 Review (`phase-2-prd-pilot-leave-requests-review-2026-12-18.md`) | `32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B` | Preserved byte-for-byte |
| R1 Dispositions (`phase-2-prd-pilot-leave-requests-dispositions-2026-12-18.md`) | `19C2A464477F742FD811D118008352D9E7032179512A5153AB9CAB0640CD3AD0` | Preserved byte-for-byte |
| R2 Review (`phase-2-prd-pilot-leave-requests-review-2026-12-18-r2.md`) | `10C2FD63B83AF7003CA4D0EEC4B257B878F82617C3784D2D8BA34B3EDCAC3B2C` | Preserved byte-for-byte |

**Scope and method:** Bounded remediation of `prd-pilot-leave-requests.md` as John (`bmad-agent-pm`) per pilot-owner R2 remediation directions (`status: draft` retained). Direct targeted edits rather than a `bmad-facilitate` interactive run (disclosed process deviation). No independent re-review, new score, Options advance, epic/ticket creation, BMad customization, dependency install, commit, or push was performed. All existing review and disposition files were preserved byte-for-byte.

**Corrected historical facts (addressing R2-I):**
- The original R1 PRD contained `INV-1..72` (72 invariants), not `INV-1..73`.
- `INV-73` (Access review) was newly introduced during R1 remediation (`F-06`), alongside `INV-74..77` added during R1 remediation (`F-30`). (`INV-78` was added during R2 remediation to enforce plausible-interval uncertainty reporting under `R2-G`.)
- Previous R1 author disposition scenarios (`R-01..R-07`) were author-created checks and differed from the seven explicitly requested scenarios in R2 §4.

## 2. Dispositions for R2-A through R2-I

| ID | Severity | Author status | PRD locations updated | Resolution summary (pending independent verification) |
|---|---|---|---|---|
| **R2-A** | Major | Remediated | `§Measurement definitions` (`Counting unit and timestamps`), `§Decision model` (`SLA`), `INV-53`, `CAP-2` | Every eligible counted request requires a received timestamp, and a decided timestamp only where decided; open overdue requests count as SLA misses using evaluation timestamp and open status (not missing evidence); missing required timestamps remain evidence defects. |
| **R2-B** | Major | Remediated | `INV-48`, `INV-49`, `INV-50`, `INV-51`, `INV-57`, `§Cost boundaries`, `§Safety response`, `OQ-16`, `§Decision record` | Scoped `INV-48`, `INV-49` and `INV-51` explicitly to the six-month deciding assessment; three-month adverse checkpoints trigger `INV-57` early-intervention decisions without classifying final trial performance; safety violations, unauthorized spend, cap breaches and independent mandatory stops (`INV-31`, `INV-35`, `INV-40/41`) remain immediately enforceable at every stage; annual review (`INV-50`) preserved separately. |
| **R2-C** | Major | Remediated | `OKR-4`, `§OKRs` note, `§Decision model` preamble & `SLA` row, `§SLA remediation`, `OQ-16`, `INV-34`, `INV-42` | In guardrail mode (`INV-42`), SLA provides no improvement credit, `<95%` remains `FAIL`, `≥95%` satisfies the guardrail, insufficient evidence (including zero-denominator/N/A) blocks `PASS` unless approved alternative evidence establishes compliance without overriding a measured miss, and overall `PASS` requires `OKR-1`, `OKR-5`, `OKR-6` plus satisfied guardrail and no counter-metric/safety block. Four-criterion mode preserved; `OQ-16` precedence applies in both modes. |
| **R2-D** | Major | Remediated | `INV-21`, `UJ-3`, `§Gate sequencing` (`Controlled-record go-live`), `OQ-3` | Removed compensating-control exception; self-approval is unconditionally prohibited; recording, approval and reconciliation separation and `INV-24` approver independence preserved; no HR lead or other individual may waive segregation; unmet segregation blocks the applicable activity pending an explicitly authorized future requirements decision. |
| **R2-E** | Major | Remediated | `INV-71`, `§Safety prerequisites and response`, `OQ-17` | Aligned stop triggers across all three locations: entire trial stops when a lapse is systemic, uncontainable, endangers personal data, financial assets, authoritative records or access-control integrity, or prevents safe continuation from being demonstrated. Preserved immediate suspension/containment/preservation/escalation/assessment/resumption (`INV-69..72`, `INV-76..77`) and unconditional synthetic-only boundary (`INV-37`). |
| **R2-F** | Major | Remediated | `INV-73`, `§Safety table` (`Access control`), `OQ-3`, `CAP-1`, `§Gate sequencing` | Distinguished four responsibilities: HR lead authorizes grants/changes; IT/tenant owner implements, logs and revokes; IT/tenant owner and HR lead run operational reviews; Finance or internal audit independently verifies review evidence and remediation without verifying its own access activity. Removed implementation/logging from `Verifying role`; retained downstream frequency and organizational assignments in `OQ-3`. |
| **R2-G** | Major | Remediated | `§Measurement definitions` (`Uncertainty and zero denominators`), `§Decision model` table & `Baseline and no-build`, `OQ-16`, `INV-56`, `INV-78` (new), `CAP-4`, `OQ-7` | Added `INV-78` requiring closed plausible-interval uncertainty reporting without inventing ranges, methods or targets. Defined closed-interval outcome-region rule (`INV-56`): PASS/clear only when entire valid interval lies in passing region, FAIL when entire interval lies in failure region, INCONCLUSIVE otherwise (`[15%,20%]`, `[20%,25%]`, `[35%,40%]` = INCONCLUSIVE; `[40%,45%]` = PASS). Applied equivalent outcome-region principle across SLA, cost, counter-metrics and no-build while preserving `OQ-16` mandatory FAIL precedence. |
| **R2-H** | Major | Remediated | `OKR-3`, `§Measurement definitions` (`Adoption and effort transfer`), `§Decision model` (`Counter-metric guard`), `INV-33`, `INV-51`, `INV-52`, `E01`, `OQ-7` | Removed unauthorized `decline tolerance`; decline from 3 to 6 months or below-minimum adoption blocks PASS; adoption minimum and measurement method approved before baseline by HR lead with Finance under applicable authorizations; missing comparative evidence blocks PASS unless adequate alternative evidence explicitly approved under a pre-established rule establishes the required comparison without overriding a measured decline; hard FAIL only on valid evidence breaching an approved hard-FAIL threshold. |
| **R2-I** | Minor | Remediated | This R2 disposition record (`§1`, `§3`, `§4`) | Preserved R1 disposition and R1/R2 review records byte-for-byte; corrected historical invariant provenance (`INV-1..72` original, `INV-73` added in R1 remediation, `INV-74..77` added in R1 remediation, `INV-78` added in R2 remediation) and R2 §4 scenario scope. |

## 3. Additional bounded corrections

- **OKR-table `Epics` alignment & stale note (`F-20`):** Updated `§OKRs` `Epics` to `OKR-3: E01, E02, E03`, `OKR-4: E01, E03`, and `OKR-5: E01, E03` (matching `CAP-1..4` and `E01..E03` unions); removed stale `"No artificial OKR-5 mapping remains."` from `§Capabilities Matrix`.
- **Finance validation vs decision authority:** Clarified in `INV-54`, `UJ-4`, `§Cost boundaries`, and `§Decision record` that Finance's independent validation role is distinct from individuals exercising final decision authority and no person may validate their own decision.
- **Budget-cap boundary:** Updated `INV-11`, `§Safety response`, `OQ-16`, and `§Gate sequencing` (`Spending`) to distinguish reaching the cap (halts further expenditure or committed staff time pending prior written approval of a revised cap; unavailable funding blocking required measurement is recorded inconclusive unless an independent mandatory FAIL governs) from exceeding it (money safety lapse under `INV-69`).
- **Safety-table & minor alignments:** Removed `INV-16` and `INV-18` dual-owner overlap from `Data loss and recovery` (retained in `Personal data`), added `INV-74` to `Data loss and recovery` and `INV-37` to `Personal data`; clarified `UJ-3` role separation (`INV-21`, `INV-24`), `INV-25` citation of `INV-24`, `INV-72` `"any written extension"`, and `§Measurement definitions` eligible-request scope and scheduled monthly reconciliation (`INV-26`).

## 4. Validation summary

**Mechanical checks executed (post-edit):**
- `uv run _bmad/method/scripts/spec_lint.py "_bmad-output/initiative-pilot-native-bmad/prd-pilot-leave-requests/prd-pilot-leave-requests.md" --fail-on-findings` → `0` findings, exit `0`.
- `uv run .agents/skills/bmad-facilitate/scripts/progress.py --project-root . <prd> template-prd.md` → `total: 9`, `settled: 0`, `missing: []`, `extra: []`, exit `0`.
- `uv run _bmad/method/scripts/tickets.py --project-root . status` → exit `0`, `0` tickets, PRD listed in `unadopted_runs` (`draft`).
- Read-only Python integrity checks: `78` unique contiguous `INV-1..INV-78`, `0` out-of-range references, `17` `OQ-1..OQ-17`, `11/11` links and `5/5` YAML sources resolved, `0` table column mismatches, `0` trailing whitespace lines, `0` stale `compensating control` / `decline tolerance` hits; net word reduction (`8,213` → `8,100` total words).
- Existing R1 review, R1 disposition, R2 review, shipped BMad files, and unrelated working-tree files verified unchanged.

**Scenario and interval validation (reasoning over revised PRD text; not executable tests):**
- **R2 §4 Scenarios 1–7:** All seven scenarios trace deterministically under the revised rules without the R2 conflicts (Scenario 1 resolves cleanly in both normal and guardrail SLA modes; Scenario 4 aligns `INV-71` and `INV-72`; Scenario 5 resolves pre-breach cap-reached halt and unavailable-funding inconclusive rule; Scenarios 6 and 7 match exact arithmetic `287.5 h/yr`, `3.83/mo`, and `24%` reduction → `INCONCLUSIVE`).
- **R2-A..R2-H targeted cases & R2-G intervals:** `[15%,20%]` → `INCONCLUSIVE`, `[20%,25%]` → `INCONCLUSIVE`, `[35%,40%]` → `INCONCLUSIVE`, `[40%,45%]` → `PASS`; SLA, cost, and counter-metric intervals follow the same closed-interval outcome-region principle; R2-A..R2-H edge cases verified by rule inspection.

**Remaining limitations:** Author remediation pending fresh independent verification; `OQ-12` Good/Excellent bands unset; `OQ-13` child epics unauthorized; `OQ-1..OQ-11` remain downstream obligations/gates; no executable test suite or CI exists.
