---
type: approval-record
phase: 2
phase_name: Requirements
initiative: initiative-pilot-native-bmad
decision: approved
native_finalization_status: withheld_draft_preserved
approved_by: Pilot owner (explicit user approval)
approved_date: 2026-12-18
approved_draft_prd: ../prd-pilot-leave-requests/prd-pilot-leave-requests.md
approved_draft_prd_sha256: 5D10467F8323B8326779D590D3E9DBCBE4305485C87E11E622CE9368840096C2
r1_review_sha256: 32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B
r1_dispositions_sha256: 19C2A464477F742FD811D118008352D9E7032179512A5153AB9CAB0640CD3AD0
r2_review_sha256: 10C2FD63B83AF7003CA4D0EEC4B257B878F82617C3784D2D8BA34B3EDCAC3B2C
r2_dispositions_sha256: EA20EC26974FB949D69466874CD39E298A1437831BFCDA68C6ABC159776FDE30
r3_review_sha256: 4EB1689270452444C300FB61D57B3AC90D37DB3EF2BA3147CFC4AF0FF16C82F2
external_score_progression: "70/100 (R1) -> 80.5/100 (R2) -> 90.5/100 (R3 pre-correction; no new score assigned post-R3-A)"
safety_coverage_progression: "2/4 adequate (R1) -> 3/4 adequate (R2) -> 4/4 adequate (R3)"
---

# Phase 2 — Requirements Approval Record (Synthetic Pilot)

## 1. Explicit Pilot-Owner Approval & Authorization Boundaries

On `2026-12-18`, the pilot owner explicitly approved the corrected Initiative PRD ([`prd-pilot-leave-requests.md`](../prd-pilot-leave-requests/prd-pilot-leave-requests.md), `version: 1.7.0`, `status: draft`, SHA-256 `5D10467F8323B8326779D590D3E9DBCBE4305485C87E11E622CE9368840096C2`) as the **Requirements baseline** for the synthetic native BMad pilot (`initiative-pilot-native-bmad`).

**Authorization boundaries:**

- **Authorized:** Approval of the synthetic Requirements baseline and conclusion of the native BMad pilot evaluation after Phase 2 Requirements.
- **Not authorized:** Real-data processing (`INV-13`, `INV-37`, `INV-66`), financial expenditure or committed staff time (`INV-10`, `INV-39`), purchasing, software implementation, process implementation, child epic or ticket creation (`OQ-13`), or advancement to Phase 3 Options.

## 2. Artifact Integrity & Native Finalization Status

- **Approved draft fingerprint (pre- and post-check):** `5D10467F8323B8326779D590D3E9DBCBE4305485C87E11E622CE9368840096C2` (`59,277` bytes, `346` lines, `8,322` words, `status: draft`).
- **Finalized artifact fingerprint:** Not applicable — **native finalization (`status: final`) did not proceed**, and the approved draft was preserved byte-for-byte with `0` changes.
- **Exact unmet native template conditions disclosed:**
  1. `template-prd.md` (`done when` and `## OKRs`) requires all three OKR bands (`Passable`, `Good`, `Excellent`) to be populated so a delivery can be graded from the table alone. In the approved PRD, `Good` and `Excellent` remain unset (`—`) across `OKR-1` to `OKR-6` because Discovery fixed one bar per criterion and forbade inventing targets (`OQ-12`: *"Blocks: Native template completion and final grading only"*).
  2. `template-prd.md` (`done when` and `## Epic map`) requires an agreed epic map with the first epic chosen. In the approved PRD, `E01`–`E03` ownership and first-slice selection remain provisional and formal epic creation remains unauthorized (`OQ-13`).
  3. Under `bmad-facilitate` (`SKILL.md` section-closure rule and `references/finalize.md` Close rule: *"Set `updated` and `status: final` ... unless a blocking open question keeps `status: draft`"*), setting `status: final` or stripping the nine `<!-- open -->` markers (`progress.py`: `total: 9`, `settled: 0`, `place: 1`) without resolving `OQ-12` and `OQ-13` would bypass template completion rules. External pilot approval is therefore recorded separately here while preserving the approved draft intact.

## 3. Independent Review, Remediation & Verification Chain

All referenced Phase 1 Discovery and Phase 2 review/disposition artifacts were verified unchanged by SHA-256:

| Artifact | Path | Verified SHA-256 | Role in progression |
|---|---|---|---|
| R1 Review | [`phase-2-prd-pilot-leave-requests-review-2026-12-18.md`](phase-2-prd-pilot-leave-requests-review-2026-12-18.md) | `32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B` | `70/100`; `2/4` safety adequate; `0` Critical, `13` Major (`F-01`–`F-13`), `18` Minor (`F-14`–`F-31`) |
| R1 Dispositions | [`phase-2-prd-pilot-leave-requests-dispositions-2026-12-18.md`](phase-2-prd-pilot-leave-requests-dispositions-2026-12-18.md) | `19C2A464477F742FD811D118008352D9E7032179512A5153AB9CAB0640CD3AD0` | Remediated PRD to `v1.6.0` (`EF261769...`) |
| R2 Review | [`phase-2-prd-pilot-leave-requests-review-2026-12-18-r2.md`](phase-2-prd-pilot-leave-requests-review-2026-12-18-r2.md) | `10C2FD63B83AF7003CA4D0EEC4B257B878F82617C3784D2D8BA34B3EDCAC3B2C` | `80.5/100`; `3/4` safety adequate; `0` Critical, `8` Major (`R2-A`–`R2-H`) + `R2-I` |
| R2 Dispositions | [`phase-2-prd-pilot-leave-requests-dispositions-2026-12-18-r2.md`](phase-2-prd-pilot-leave-requests-dispositions-2026-12-18-r2.md) | `EA20EC26974FB949D69466874CD39E298A1437831BFCDA68C6ABC159776FDE30` | Remediated PRD to `v1.7.0` (`F358DC07...`) |
| R3 Review | [`phase-2-prd-pilot-leave-requests-review-2026-12-18-r3.md`](phase-2-prd-pilot-leave-requests-review-2026-12-18-r3.md) | `4EB1689270452444C300FB61D57B3AC90D37DB3EF2BA3147CFC4AF0FF16C82F2` | `90.5/100`; `4/4` safety adequate; `0` Critical, `1` Major regression (`R3-A` / C5) |

- **External score progression:** `70/100` (R1) → `80.5/100` (R2) → `90.5/100` (R3, pre-correction revision `F358DC07...`). No new numerical score was assigned after the bounded `R3-A` correction.
- **Safety coverage progression:** `2/4` adequate (R1) → `3/4` adequate (R2) → `4/4` adequate (R3; Data loss and recovery, Money and financial exposure, Personal data, and Access control all adequate).
- **R3-A / C5 correction & external verification:** Bounded authorization-expiry edits in `§Safety prerequisites and response`, `§Precedence and outcomes (OQ-16)`, `§Decision record`, and `INV-65` moved the PRD from `F358DC07...` to `5D10467F...`. Targeted external verification independently reconstructed the revised PRD from the unified diff, confirmed the exact SHA-256 `5D10467F8323B8326779D590D3E9DBCBE4305485C87E11E622CE9368840096C2`, and accepted `R3-A` / C5 as verified resolved (`spec_lint.py --fail-on-findings`: `0` findings).
- **Seven expiry scenarios confirmed (reasoning against corrected PRD):**
  - **A** (expiry before measurement completion, no extension): ceases at end date (`INV-40`/`41`), incomplete measurement evidence recorded `INCONCLUSIVE` (`OQ-16`), 10-working-day written disposition required (`INV-65`), resumption requires `INV-39` reauthorization.
  - **B** (expiry with separate mandatory failure): incomplete measurement evidence recorded `INCONCLUSIVE` without suppressing separately evidenced mandatory `FAIL` (`OQ-16`).
  - **C** (written extension approved before expiry): continues under `INV-41` up to extended end date; expiry cessation/disposition not triggered.
  - **D** (expiry before 6-month report with administrative closure required): expiry does not block reporting, reconciliation (`INV-8`, `INV-74`), or administrative closure; 10-working-day `INV-65` disposition remains required even without a 6-month report.
  - **E** (resumption after expiry without written reauthorization): prohibited; requires written `INV-39` reauthorization (`HR lead`, `Finance`, `budget owner`).
  - **F** (required safety containment after expiry): unaffected; expiry does not prevent safety intervention, containment, evidence preservation, escalation, impact assessment, or safe reconciliation (`INV-69`–`INV-72`, `INV-74`, `INV-76`, `INV-77`).
  - **G** (written reauthorization after expiry): prospective only; does not retrospectively validate incomplete evidence or permit activity during the expired period.

## 4. Accepted Limitations, Preserved Decisions & Downstream Obligations

- **Accepted minor `C1`–`C4` limitations (non-blocking for this pilot):** compressed phrasing in `INV-71` (`C1`), `INV-72` (`C2`), and `INV-51` (`C3`) already governed explicitly by `§Safety prerequisites and response`, `OQ-16`, and `OQ-17`; and omitted `"(or approved alternative evidence)"` note in the normal-mode SLA `PASS` cell (`C4`), governed by `INV-34` and `OQ-16`.
- **Preserved native template limitations:** `OQ-12` (unset `Good`/`Excellent` bands) and `OQ-13` (provisional epic ownership/selection; child epics unauthorized).
- **Preserved requirements & decisions:** all `78` invariants (`INV-1`–`INV-78`), `4` capabilities (`CAP-1`–`CAP-4`), `4` user journeys (`UJ-1`–`UJ-4`), `6` OKRs (`OKR-1`–`OKR-6`), `4` cumulative safety categories, and pilot-owner decisions `OQ-16` and `OQ-17`.
- **Outstanding downstream obligations (`OQ-1`–`OQ-15`):** all nine trial-binding obligations (`OQ-1`–`OQ-8`, `OQ-11`), two definitive-Options obligations (`OQ-9`, `OQ-10`), and four template/design/optional items (`OQ-12`–`OQ-15`) remain open with their owners, stages, required evidence, and blocked activities intact in [`prd-pilot-leave-requests.md#deferred-decisions-and-risks`](../prd-pilot-leave-requests/prd-pilot-leave-requests.md#deferred-decisions-and-risks).
