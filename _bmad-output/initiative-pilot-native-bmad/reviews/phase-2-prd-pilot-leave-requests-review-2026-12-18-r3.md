---
type: review
phase: 2
phase_name: Requirements
review_round: r3
review_scope: Final bounded independent confirmation and regression review of the revised Initiative PRD (v1.7.0) after R2 remediation
artifact: ../prd-pilot-leave-requests/prd-pilot-leave-requests.md
artifact_revision: sha256:F358DC076F58D963AF045BEA4567060029F03F7433F49B5E70A6531522C934C5
r2_review: phase-2-prd-pilot-leave-requests-review-2026-12-18-r2.md
r2_review_sha256: 10C2FD63B83AF7003CA4D0EEC4B257B878F82617C3784D2D8BA34B3EDCAC3B2C
r2_dispositions: phase-2-prd-pilot-leave-requests-dispositions-2026-12-18-r2.md
r2_dispositions_sha256: EA20EC26974FB949D69466874CD39E298A1437831BFCDA68C6ABC159776FDE30
sources:
  - ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
  - ../phase-1-to-2-requirements-handoff-2026-12-16.md
  - phase-1-discovery-approval-2026-12-16.md
reviewed: 2026-12-18
reviewer: single fresh-context independent reviewer (bounded pass; no subagents, recursive reviews or external research)
status: complete — independent R3 confirmation review only; verdict is not authorization to advance, finalize or implement
verdict: REQUIRES_TARGETED_REMEDIATION
external_score: 90.5/100
---

# Phase 2 — Final Bounded Independent Confirmation, Round 3

**Target:** `prd-pilot-leave-requests.md` (Initiative PRD, `status: draft`, `version: 1.7.0`, 57,608 bytes, 346 lines, 8,100 total words).

## 1. Fingerprints, scope, and mechanisms executed

| Artifact | Expected SHA-256 | Pre-review | Post-review |
|---|---|---|---|
| Revised PRD (`prd-pilot-leave-requests.md`) | `F358DC076F58D963AF045BEA4567060029F03F7433F49B5E70A6531522C934C5` | Match | Unchanged |
| R2 Review (`phase-2-prd-pilot-leave-requests-review-2026-12-18-r2.md`) | `10C2FD63B83AF7003CA4D0EEC4B257B878F82617C3784D2D8BA34B3EDCAC3B2C` | Match | Unchanged |
| R2 Dispositions (`phase-2-prd-pilot-leave-requests-dispositions-2026-12-18-r2.md`) | `EA20EC26974FB949D69466874CD39E298A1437831BFCDA68C6ABC159776FDE30` | Match | Unchanged |

- **Scope & constraints:** Single bounded verification pass without subagents, recursive reviews, external research, PRD/disposition edits, dependency installs, BMad customizations, epic creation, Options work, commits, or pushes.
- **Native mechanisms executed:** `bmad-review` customization resolution (`resolve_customization.py --key workflow`), primary-reviewer application of `adversarial`, `edge-case-hunter`, `structure`, and `prose` lenses (`verification-gap` skipped for `docs`), `progress.py`, `spec_lint.py --fail-on-findings`, and `tickets.py status`.

## 2. R2-A through R2-I and bounded correction verification

| Item | R3 Status | Verified PRD / disposition evidence |
|---|---|---|
| **R2-A** (SLA timestamps vs open-overdue miss) | **Verified closed** | Lines 91, 104, `INV-53` (line 188), `CAP-2` (line 256): decided timestamp required only where a decision has occurred; open overdue requests count as misses using evaluation timestamp and open status. |
| **R2-B** (`INV-48`/`49`/`51` vs 3-month checkpoint) | **Verified closed** | `INV-48` (line 183), `INV-49` (line 184), `INV-50` (line 185), `INV-51` (line 186) scoped to 6-month deciding assessment (and annual review for `INV-50`); 3-month adverse checkpoints route to `INV-57` (line 192) and line 129 without final classification. |
| **R2-C** (Guardrail SLA vs `OQ-16`) | **Verified closed** | `OKR-4` (line 78), line 82, line 98, line 104, line 108, `OQ-16` (line 127), `INV-34` (line 169), `INV-42` (line 177): guardrail provides no improvement credit, `<95%` remains `FAIL`, `≥95%` or approved zero-denominator alternative evidence satisfies guardrail, overall `PASS` requires `OKR-1`/`5`/`6` + guardrail + no counter-metric/safety block. *(Minor normal-mode PASS-cell note tracked in C4.)* |
| **R2-D** (`INV-21` segregation & self-approval) | **Verified closed** | `INV-21` (line 156), `UJ-3` (line 49), line 303, `OQ-3` (line 318): compensating-control loophole removed (`0` matches); self-approval unconditionally prohibited; no individual may waive segregation. |
| **R2-E** (`INV-71` category-endangerment stop) | **Verified closed** | `INV-71` (line 206), line 125, `OQ-17` (line 335): all four safety categories explicitly trigger mandatory stop. *(Minor wording note in C1.)* |
| **R2-F** (`INV-73` access-review independence) | **Verified closed** | Line 123, `INV-73` (line 208), `CAP-1` (line 255), line 303, `OQ-3` (line 318): operational review (`IT/tenant owner` + `HR lead`) separated from independent verification (`Finance or internal audit`, never its own access activity); implementation/logging removed from `Verifying role`. |
| **R2-G** (Uncertainty boundary-touch & `INV-78`) | **Verified closed** | Line 93, lines 102–106, line 112, `INV-56` (line 191), `INV-78` (line 213), `CAP-4` (line 258), `OQ-7` (line 322): closed-interval outcome-region rule deterministically classifies `[15%,20%]`, `[20%,25%]`, `[35%,40%]` as `INCONCLUSIVE` and `[40%,45%]` as `PASS`, applies across SLA/cost/counter-metrics/no-build, and mandates plausible-interval reporting (`INV-78`). |
| **R2-H** (Adoption decline & comparative evidence) | **Verified closed** | `OKR-3` (line 72), line 94, line 106, `INV-33` (line 168), `INV-52` (line 187), `OQ-7` (line 322): `decline tolerance` removed (`0` matches); any 3-to-6-month decline blocks `PASS`; `HR lead` with `Finance` approves `INV-52`/`OQ-7` thresholds before baseline; alternative comparative evidence requires a pre-established rule, must establish comparison, and never overrides a measured decline. |
| **R2-I** (R2 disposition provenance) | **Verified closed** | R2 Dispositions §1 accurately records `INV-1..72` original, `INV-73` (`F-06`) and `INV-74..77` (`F-30`) added in R1 remediation, `INV-78` (`R2-G`) added in R2 remediation, and R1 `R-01..R-07` vs R2 §4 scenario scope; prior evidence preserved byte-for-byte. |
| **Additional bounded corrections** | **Verified closed** | `F-20` `OKRs` `Epics` aligned (`OKR-3: E01, E02, E03`; `OKR-4: E01, E03`; `OKR-5: E01, E03`) and stale `OKR-5` note removed; Finance validator vs `INV-65` decision-maker separation clarified (`UJ-4`, lines 110, 129, `INV-54`); pre-breach cap halt vs cap-exceeded safety lapse distinguished (`INV-11`, lines 125, 305); `INV-16/18` dual-owner overlap removed and `INV-74`/`37` added to Safety table. |

## 3. Additional confirmation checks (C1–C5) and findings

### C1–C5 assessment summary

| Check | Result | Assessment |
|---|---|---|
| **C1 — `INV-71`** | **Consistent (Minor phrasing compression)** | `INV-71` (line 206) compresses `"prevents safe continuation from being demonstrated"` to `"prevents safe continuation"`, while line 125 and `OQ-17` (line 335) both explicitly state `"prevents safe continuation from being demonstrated"` and cite `INV-71`. Uncertain exposure preventing proof of safety triggers a mandatory stop under the governing `OQ-17` rule and line 125. |
| **C2 — `INV-72`** | **Consistent (Minor phrasing compression)** | `INV-72` (line 207) reads `"affected windows remain inconclusive"` without repeating `"unless evidenced unaffected"`, whereas line 125 explicitly states `"leaving affected windows inconclusive unless evidenced unaffected (INV-72)"`. A window evidenced unaffected by `INV-77` impact assessment is logically not affected; no contradiction. |
| **C3 — `INV-51`** | **Consistent (Minor phrasing compression)** | `INV-51` (line 186) compresses `"an effort-transfer or adoption block"` before `"FAIL only on valid evidence breaching an approved hard-FAIL threshold, otherwise inconclusive"`. Lines 98, 106 (explicit `Counter-metric guard` `PASS` cell, citing `INV-51` in the `FAIL` cell), and `OQ-16` (line 127) make the governing rule explicit: satisfactory adoption and unchanged employee/manager effort pass cleanly and do not trigger `INV-51` or block `PASS`. |
| **C4 — Zero-denominator SLA** | **Reconciled (Minor normal-mode table gap)** | Line 93's `"never PASS (INV-9, INV-34)"` governs the primary numerical SLA measurement (`0/0` has no passing numerical attainment), while `INV-34` (line 169), line 104 `INCONCLUSIVE` (`"without approved alternative evidence (both modes)"`), line 108, and `OQ-16` (line 127) govern the subsequent compliance determination (allowing `PASS` on explicitly approved written alternative evidence without overriding a measured miss or suppressing a separate `FAIL`). *Minor clarity gap:* line 104's `PASS` cell and line 98's normal branch omit `"(or approved alternative evidence)"` (present in Discovery line 335 and line 98's guardrail branch). |
| **C5 — Authorization expiry** | **Major regression (`R3-A`)** | `INV-40` (plan-derived end date), `INV-41` (pre-expiry written extension), `§Gate sequencing` line 304 (`"authorization and end date in force"`), and line 125 (`INV-40/41` mandatory stop) are preserved. **However**, compressing line 125 in `v1.7.0` deleted two previously approved `R1 F-11` requirements (verified resolved in `R2 review` line 65): (1) explicit prohibition of activity beyond expiry without **reauthorization** (`0` `reauthoriz*` / `expir*` authorization matches in `v1.7.0`), and (2) treatment of **incomplete required measurements / pre-report expiry** as `INCONCLUSIVE` routed to `INV-65` within 10 working days (preserving independent mandatory `FAIL` precedence). |

### Findings

#### Major (1 — Regression)

1. **`R3-A` (C5) — Compression of line 125 removed post-expiry reauthorization and pre-report incomplete-measurement handling** *(Major regression against `R1 F-11` / `v1.6.0`)*
   - **Governing references:** `INV-39`–`INV-41` (lines 174–176), `INV-65` (line 200), `OQ-11` (line 326), `OQ-16` (line 127), `§Safety prerequisites and response` (line 125), `§Gate sequencing` (`Trial execution`, line 304); `R1` `F-11` and `R2 review` §2 (line 65).
   - **Counterexample:** A baseline extension (`INV-44`), SLA restart (`INV-61`/`INV-68`), or seasonal repeat (`INV-62`) causes the trial to reach its `INV-40` authorized end date before the six-month deciding measurement finishes, and no pre-expiry written extension (`INV-41`) is confirmed. Line 304 and line 125 stop trial execution, leaving two gaps: (a) `v1.7.0` no longer specifies whether/under whose authority (`INV-39` panel vs `INV-41` subset) post-expiry **reauthorization** is permitted to resume activity; and (b) because the six-month report is never completed, `INV-65` (`"within 10 working days of the six-month report"`) has no trigger, and unlike cap exhaustion (line 125: `"unavailable funding blocking required measurement records that limitation inconclusive unless an independent mandatory FAIL governs"`), nothing records incomplete required measurements after expiry as `INCONCLUSIVE` (without suppressing a separate `FAIL`) and routes them to a 10-working-day `INV-65` decision.
   - **Impact:** Unauthorized relaxation of previously resolved `F-11` requirements; Scenario 11 (`C5` / §4) stalls without an `INV-65` decision or post-expiry reauthorization boundary.
   - **Minimum viable correction:** Restore two sentences in line 125 (and cite `authorization expiry` alongside unavailable-funding limitations in `OQ-16` line 127): state that (1) no activity continues beyond the authorized end date without written reauthorization by the `INV-39` signatories (`HR lead, Finance and budget owner`), and (2) if authorization expires before required measurements or the six-month report are complete without extension or reauthorization, incomplete measurements are recorded `INCONCLUSIVE` (without suppressing any separately evidenced mandatory `FAIL`) and the `HR lead` with `Finance` and the `budget owner` record an `INV-65` decision within 10 working days of expiry.

#### Minor (non-blocking)

- **Compressed invariant wording (`C1`, `C2`, `C3`):** `INV-71` (`"prevents safe continuation"` vs line 125 / `OQ-17` `"from being demonstrated"`), `INV-72` (`"affected windows remain inconclusive"` vs line 125 `"unless evidenced unaffected"`), and `INV-51` (`"otherwise inconclusive"` missing explicit `"when a counter-metric blocks PASS"` antecedent vs lines 98, 106, 127). All three are governed explicitly and consistently in the same PRD; optionally align wording if `R3-A` is edited.
- **Zero-denominator normal-mode `PASS` cell (`C4`):** Line 104 `PASS` cell and line 98 normal branch omit `"(or approved alternative evidence)"` when a zero-denominator window relies on non-numerical written alternative evidence rather than extending observation to obtain approvals.
- **Line 125 citation typo:** `"independent mandatory stops (INV-31, INV-35, INV-40/41)"` cites `INV-35` (`Change log`, whereas `INV-75` pauses measurement and `INV-71` is the safety stop).
- **Residual R2 Minors:** `INV-59` re-run timing when a mandatory `INV-25` `FAIL` is already established; `INV-26` final-month reconciliation signing deadline; `UJ-3` single-row phrasing across segregated roles (`INV-21`, `INV-24`).

## 4. Scenario confirmation (7 R2 scenarios + 5 R3 scenarios)

*(Reasoning over `v1.7.0` text; conflicts/ambiguities only highlighted in detail.)*

| # | Scenario | Outcome under `v1.7.0` | Conflict / ambiguity status |
|---|---|---|---|
| 1 | 6-month effort `<20%` + zero-denominator SLA (normal & guardrail) | **FAIL** (`INV-49`), retaining SLA `INCONCLUSIVE` (`INV-34`, `OQ-16`); `INV-65`, `INV-8`/`74`. | Resolved (`R2-C` closed cleanly). |
| 2 | Unauthorized adjustment (`INV-25`) + invalid effort measurement | **FAIL** (`INV-25`), retaining effort `INCONCLUSIVE` (`OQ-16`, `INV-60`). | Minor only (`INV-59` re-run vs known `FAIL`). |
| 3 | Approved hard FAIL exists; valid evidence does not breach it | No block if compliant; **INCONCLUSIVE** (`INV-51`, `OQ-16`) if counter-metric blocks without hard-FAIL breach. | Resolved (`R2-H`, `R2-B`, C3). |
| 4 | Safety lapse with uncertain exposure; safe continuation not demonstrated | Suspend (`INV-69`), contain/preserve (`INV-70`), notify (`INV-76`), assess (`INV-77`), **stop trial** (`INV-71`, line 125, `OQ-17`), read-only/reconcile (`INV-8`/`74`), 10-day `INV-65`, gated `INV-72`. | Minor C1/C2 wording compression only. |
| 5 | Authorized budget cap reached before measurement completion | Halts further spend/time without written revised cap (`INV-10`/`11`, line 125, line 305); if unraised and blocking measurement → **INCONCLUSIVE** unless mandatory `FAIL` (`OQ-16`); exceeding cap = money safety lapse (`INV-69`). | Resolved. |
| 6 | 4 weeks, 25 h, 4 corrections before no-build gate | $287.5\text{ h/yr}$ ($>100$) and $3.83\text{/mo}$ ($\ge 3$) → **proceed** (once `INV-28` & `E02` gated). | None. |
| 7 | Baseline 100 req, 2,500 min; Follow-up 100 req, 1,400 + 500 min | $25.0 \to 19.0\text{ min/req} = \mathbf{24\%}$ reduction → **INCONCLUSIVE** (line 88, line 102, `INV-65`). | None. |
| 8 | All primary criteria pass, no counter-metric block, no hard-FAIL breach | **PASS** (`OQ-16` step 6, line 98, line 106); `INV-65` adoption/monitoring/Options decision (authorizes no purchase/build). | None (`INV-51` does not block compliant runs per C3). |
| 9 | Contained incident with verified absence of measurement impact | Suspend (`INV-69`), contain (`INV-70`), notify (`INV-76`), assess (`INV-77`); no `INV-71` stop; gated resumption (`INV-72`); window **evidenced unaffected** remains valid (line 125). | Minor C2 wording compression in `INV-72` (resolved by line 125). |
| 10 | Uncertain safety exposure where safe continuation cannot be demonstrated | Mandatory **stop trial** (`INV-71` via line 125 & `OQ-17`), `INV-8`/`74`, 10-day `INV-65`, gated `INV-72`. | Minor C1 wording compression in `INV-71` (resolved by line 125 & `OQ-17`). |
| 11 | Authorization expiry before required measurement completion, no extension | Execution stops at end date (line 304, line 125 `INV-40/41`), **but post-expiry reauthorization and incomplete-measurement `INCONCLUSIVE` / `INV-65` routing are undefined.** | **Major conflict / gap (`R3-A` / C5).** |
| 12 | Zero-denominator SLA with approved alternative evidence (normal & guardrail) | Measurement `N/A` (line 93); compliance exception applies under `INV-34`, line 104 `INCONCLUSIVE` (`both modes`), line 108, `OQ-16` → **PASS** if OKR-1/5/6 pass & no blocks. | Minor C4 normal-mode `PASS` cell omission (line 104 / line 98). |

## 5. Independent scoring (R2 vs R3)

### External pilot rubric (not a native score)

| Dimension | Max | R2 | R3 | Delta | R3 scoring basis |
|---|---:|---:|---:|---:|---|
| Discovery fidelity and traceability | 15 | 13.0 | **14.0** | +1.0 | Closed `R2-H`, `R2-F`, `R2-D`, `F-20`, `R2-I`, Finance separation; `−0.5` `R3-A`/C5 removed `F-11` rules; `−0.5` minor C1/C4 drift. |
| Requirements completeness | 15 | 13.0 | **13.5** | +0.5 | Closed `R2-E`, `R2-F`, `INV-78`, pre-breach cap halt; `−1.0` `R3-A`/C5 missing post-expiry reauthorization & incomplete-measurement route; `−0.5` minor residual edge deadlines. |
| Measurability and testability | 15 | 12.5 | **14.5** | +2.0 | Closed `R2-A`, `R2-G`, `R2-H`; `−0.5` minor `C4` normal-mode `PASS`-cell gap & `C1`–`C3` compressed phrasing. |
| Internal consistency and decision logic | 15 | 12.0 | **13.5** | +1.5 | Closed `R2-B`, `R2-C`, `R2-D`, `R2-H`; `−1.0` `R3-A`/C5 `INV-65`/expiry gap; `−0.5` minor `C1`–`C4` & line 125 `INV-35` citation. |
| Safety and risk coverage | 20 | 15.5 | **19.0** | +3.5 | Closed `R2-D`, `R2-E`, `R2-F`, pre-breach cap halt & Safety-table alignment (`4/4` adequate); `−0.5` `R3-A`/C5 reauthorization boundary; `−0.5` minor `C1`/`C2` phrasing. |
| Solution neutrality and scope discipline | 10 | 9.0 | **9.0** | 0.0 | Neutral process-only framing, `OQ-9`/`10` deferred; `−1.0` retained for `CAP-1` `"controlled record"` / `(operational)` labels. |
| Handoff readiness | 5 | 3.0 | **4.0** | +1.0 | `R2-A`–`R2-I` & `F-20` closed; `−0.5` 1 Major regression (`R3-A`); `−0.5` open downstream `OQ-12`/`13`/`15`. |
| Documentation proportionality | 5 | 2.5 | **3.0** | +0.5 | Reduced to 8,100 words with stale note removed; `−2.0` 57.6 KB / 346-line size with multi-place restatement that induced `R3-A` compression loss. |
| **Total** | **100** | **80.5** | **90.5** | **+10.0** | |

### Native qualitative rubric & template completeness (separate)

- **`rubric-planning.md` (`Strong / Adequate / Thin / Broken`):**
  - *Decision-ready:* **Adequate** (`OQ-16`/`17`, constants, intervals, guardrail SLA settled; held from Strong by `R3-A`).
  - *Earned:* **Strong** (Discovery-grounded, synthetic tags intact, stale editorial note removed).
  - *Testable:* **Adequate** (`R2-A`/`R2-G` resolved; held from Strong by `R3-A` expiry path and minor `C1`–`C4` phrasing).
  - *Honest scope:* **Strong** (non-goals, `INV-37`, `OQ-16`/`17` pilot-owner provenance, and `OQ-1`–`OQ-15` boundaries explicit).
  - *Usable downstream:* **Adequate** (`F-20` fixed, `E01`–`E03` clean, `4/4` safety adequate; held from Strong by `R3-A` and document length vs `template-prd.md`).
- **Native template completeness:** **Partial** (`progress.py`: `9/9` sections open; `OQ-12` Good/Excellent bands unset and `OQ-13` child epics unauthorized).

## 6. Mandatory safety assessment (4/4 Adequate)

| Category | Coverage | Notes / non-blocking observations | Downstream operational evidence | Blocks approval? |
|---|---|---|---|---|
| Data loss and recovery | **Adequate** | `R2-E` (`INV-71`), `INV-74` added to row, `INV-16`/`18` overlap removed. Minor C2 compression in `INV-72` reconciled by line 125. | `OQ-4` backup/restore/snapshot/rollback; `OQ-8` custody/retention. | No |
| Money and financial exposure | **Adequate** | `INV-10`/`11`, `INV-38..41`, pre-breach cap halt & inconclusive rule, `INV-48`/`50` complete. *(Trial-timebox expiry classification gap `R3-A` does not permit unapproved spend.)* | `OQ-5` budget approval, cap, actuals; `OQ-11` authorization & decision note. | No |
| Personal data | **Adequate** | `R2-E` (`INV-71`), `INV-37` added to row, `INV-13..19`, `INV-66` complete. | `OQ-1` legal sign-off, lawful basis, minimization, retention, SAR; `OQ-8` custody. | No |
| Access control | **Adequate** | `R2-D` (`INV-21` unconditional self-approval ban), `R2-F` (`INV-73`/`OQ-3`/Safety table independent Finance/audit verification), `R2-E` (`INV-71`) all closed. | `OQ-3` role model, permission matrix, access tests, operational review & independent verification records. | No |

## 7. Mechanical validation

- **`progress.py`:** `uv run .agents/skills/bmad-facilitate/scripts/progress.py --project-root . <prd> .agents/skills/bmod-method/doc-templates/template-prd.md` → exit `0` (`total: 9`, `settled: 0`, `missing: []`, `extra: []`).
- **`spec_lint.py --fail-on-findings`:** Exit `0`, `0` findings (advisory phrasing lint only).
- **`tickets.py --project-root . status`:** Exit `0`, `initiative-pilot-native-bmad`, `0` tickets, `has_spec: false`, PRD listed in `unadopted_runs` (`draft`).
- **Read-only Python integrity checks:** `57,608` bytes, `346` lines, `8,100` total words; `78` contiguous unique `INV-1..INV-78` (`0` out-of-range); `17` contiguous `OQ-1..OQ-17` (`0` out-of-range); `5/5` YAML `sources:`, `2/2` relative links, and `9/9` internal anchors resolve; `0` malformed table rows; `0` occurrences of `compensating control`, `decline tolerance`, or `No artificial OKR-5`.

## 8. Final verdict and minimum remaining correction

**Verdict: `REQUIRES_TARGETED_REMEDIATION`.**

Although the external score rose from **80.5/100 to 90.5/100 (+10.0)**, all **four mandatory safety categories are Adequate (`4/4`)**, and all eight R2 Major findings (`R2-A`–`R2-H`) plus `R2-I` and `F-20` are closed, **one unresolved Major regression (`R3-A` / C5)** remains because line 125 compression silently removed previously resolved `R1 F-11` requirements (post-expiry reauthorization and incomplete-measurement expiry classification / `INV-65` routing).

**Minimum remaining correction (1 surgical edit):**
- In `§Safety prerequisites and response` (line 125) and `OQ-16` (line 127), restore the deleted `F-11` authorization-expiry rules: (1) no activity continues beyond the authorized `INV-40` end date without written reauthorization by the `INV-39` signatories (`HR lead, Finance and budget owner`), and (2) if authorization expires before required measurements or the six-month report are complete without an `INV-41` extension or reauthorization, incomplete measurements are recorded `INCONCLUSIVE` (without suppressing any separately evidenced mandatory `FAIL`) and the `HR lead` with `Finance` and the `budget owner` record a written `INV-65` decision within 10 working days of expiry. *(Optional non-blocking hygiene while editing: align `INV-71`/`INV-72`/`INV-51` wording under C1–C3, add `"(or approved alternative evidence)"` to line 104 `PASS` under C4, and fix the `INV-35` stop citation in line 125.)*
