---
type: review
phase: 2
phase_name: Requirements
review_round: r2
review_scope: Independent targeted verification and regression review of the revised Initiative PRD after R1 remediation
artifact: ../prd-pilot-leave-requests/prd-pilot-leave-requests.md
artifact_revision: sha256:EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3
r1_review: phase-2-prd-pilot-leave-requests-review-2026-12-18.md
r1_review_sha256: 32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B
r1_dispositions: phase-2-prd-pilot-leave-requests-dispositions-2026-12-18.md
r1_dispositions_sha256: 19C2A464477F742FD811D118008352D9E7032179512A5153AB9CAB0640CD3AD0
sources:
  - ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
  - ../phase-1-to-2-requirements-handoff-2026-12-16.md
  - phase-1-discovery-approval-2026-12-16.md
reviewed: 2026-12-18
reviewer: one primary fresh-context reviewer plus one fresh-context adversarial/edge-case subagent (ses_d7a7323afffeXZ6dRp6aIVlHOV)
status: complete — independent R2 review only; verdict is not authorization to advance, finalize or implement
verdict: REQUIRES_TARGETED_REMEDIATION
external_score: 80.5/100
---

# Phase 2 — Independent Requirements Review, Round 2

**Target:** `prd-pilot-leave-requests.md` (Initiative PRD, `status: draft`, `version: 1.6.0`, 56,745 bytes, 345 lines, 8,213 words).

## 1. Fingerprints and review scope

| Artifact | Expected SHA-256 | Pre-review | Post-review |
|---|---|---|---|
| Revised PRD (`prd-pilot-leave-requests.md`) | `EF2617693B1B2646EEADD6265E046CA4BCD661E8CF4F08361B93A255E2EA3EC3` | Match | Unchanged |
| R1 Review (`phase-2-prd-pilot-leave-requests-review-2026-12-18.md`) | `32301F617735948433AEDB66A34C13644066A56D050AB35AEBA184FA42F7616B` | Match | Unchanged |
| R1 Dispositions (`phase-2-prd-pilot-leave-requests-dispositions-2026-12-18.md`) | `19C2A464477F742FD811D118008352D9E7032179512A5153AB9CAB0640CD3AD0` | Match | Unchanged |

- **Scope & constraints:** Bounded verification and regression review following R1 remediation. `OQ-16` and `OQ-17` are recognized as subsequent pilot-owner decisions. No PRD, Discovery, or disposition edits; no dependency installs, BMad customizations, epic creation, Options work, commits, or pushes.
- **Native mechanisms executed:** `bmad-review` customization resolution (`resolve_customization.py --key workflow`), one fresh-context adversarial + edge-case subagent (`ses_d7a7323afffeXZ6dRp6aIVlHOV`), primary reviewer editorial (`structure`/`prose`) check, `progress.py`, `spec_lint.py --fail-on-findings`, and `tickets.py status`.

## 2. R1 disposition verification

### Mandatory corrections A–E

| Correction | R2 Verification | Evidence / residual gap |
|---|---|---|
| A — zero denominator cannot override separate valid mandatory FAIL | **Verified resolved** | `INV-34` (line 169), `OQ-16` (line 127), Decision table (line 104). |
| B — invalid 6-month re-run cannot suppress separate mandatory FAIL | **Verified resolved** | `INV-60` (line 195), `OQ-16` (line 127). |
| C — safety stop includes inability to demonstrate safe continuation | **Verified resolved** *(for this clause)* | `INV-71` (line 206) and line 125 include `"safe continuation cannot be demonstrated"` (missing category-endangerment clause tracked under **R2-E**). |
| D — read-only/reconciliation cannot block containment, recovery or evidence | **Verified resolved** | `INV-8` (line 143), `INV-74` (line 209), line 125. |
| E — hard FAIL only on valid evidence establishing breach | **Verified resolved** | `INV-51` (line 186), Decision table guard row (line 106), `OQ-16` (line 127). |

### R1 Major findings (F-01 to F-13)

| R1 ID | R2 Status | Independent verification summary |
|---|---|---|
| F-01 | **Partially resolved** | Periodic-work normalization (`OKR-1`, line 88), zero denominators (line 93), and mandatory plausible-range reporting (line 93) added; **boundary-touch semantics remain undefined (`R2-G`)**, and no invariant mandates reporting uncertainty ranges. |
| F-02 | **Partially resolved** | Annualization (`46 ÷ weeks`, `€45`), correction definition, SLA counting categories, receipt clock, and window anchors restored (lines 89–92, `INV-53`); **counted-request decided-timestamp requirement contradicts open-overdue miss rule (`R2-A`)**. |
| F-03 | **Verified resolved** | Alternative evidence restricted to zero-denominator/N/A 6-month windows with HR lead + Finance + budget-owner agreement, bounded duration, and never overrides measured `<95%` (`OKR-4`, lines 104, 108, `INV-34`, `OQ-7`). |
| F-04 | **Verified resolved** | `INV-42`, `INV-47`, `INV-50`, and lines 108, 110, 112 require recorded reassessment outcomes/owners/deadlines (guardrail interaction with `OQ-16` tracked under **R2-C**). |
| F-05 | **Partially resolved** | Safety prerequisite table, `INV-8`/`INV-74` qualification, affected-window rule, and 10-day safety-stop disposition added (lines 114–125, `INV-69`–`INV-72`, `INV-76`–`INV-77`); **`INV-71` omits category-endangerment stop trigger (`R2-E`)** and **access-review verifier conflicts (`R2-F`)**. |
| F-06 | **Partially resolved** | `INV-20` adds HR lead grant approval; `INV-73` adds periodic access review; **operational review (`IT + HR lead`) conflicts with Safety table (`Finance or internal audit reviews`) (`R2-F`)**. |
| F-07 | **Introduced regression** | `"Unexplained"`, `INV-24` distinct approver, zero-adjustment/missing-log `INCONCLUSIVE`, and unrecovered final-month reconciliation added; **remediating `INV-21` added `"or document an HR-lead-approved compensating control"` after `"exclude self-approval"`, weakening segregation and allowing self-approval (`R2-D`)**. |
| F-08 | **Verified resolved** | `§Scope` `Synthetic boundary` (line 57) and `INV-37` (line 172) cleanly separate synthetic repository artifacts from hypothetical future operational trial records (`INV-13`, `INV-66`). |
| F-09 | **Verified resolved** | `INV-28` (line 163), `INV-54` (line 189), and `INV-18` (line 153) restore independent baseline validation and validator independence (`Finance` validator vs `INV-65` co-decision clarification noted as Minor). |
| F-10 | **Verified resolved** | Cap breach/unapproved spend defined as money safety lapse (`INV-10`, `INV-11`, lines 125, 304); annual review defined (`OKR-5`, `INV-50`, lines 110, 305). Pre-breach cap-reached clarity noted in Scenario 5. |
| F-11 | **Verified resolved** | `INV-40` derives end date from plan; `INV-41` requires written extension before end date; line 125 defines post-expiry reauthorization and pre-report expiry (`INCONCLUSIVE` under `INV-65`). |
| F-12 | **Verified resolved** | `§Problem and users` (line 38) and `UJ-3` (line 49) serve HR administration staff (`E02`). |
| F-13 | **Introduced regression** | Route definition, `CAP-1`/`E02` mapping, and `INV-33` citation added; **unbounded/unauthorized `decline tolerance` and `"pre-approved comparative evidence"` loophole introduced, relaxing Discovery and conflicting with `OKR-3` (`R2-H`)**. |

**R1 Major closure counts (13):** 6 Verified resolved (`F-03, F-04, F-08, F-09, F-10, F-11, F-12` — **7**), 4 Partially resolved (`F-01, F-02, F-05, F-06`), 2 Introduced regression (`F-07, F-13`), 0 Unresolved-untouched, 0 Rejected with evidence. *(7 Verified resolved + 4 Partially resolved + 2 Introduced regression = 13.)*

### R1 Minor findings (F-14 to F-31, grouped)

- **Verified resolved (15):** `F-14` (9 vs 11 obligations, lines 40, 55, 297), `F-15` (`CAP-2` citations, line 255), `F-16` (`UJ-2`/`UJ-3` recorder, lines 48–49), `F-17` (`INV-19` HR lead export approval, line 154), `F-18` (`E01` done-when + authoritative gate table, line 270), `F-19` (`E02` go-live vs `E03` first reconciliation, lines 279, 288, 290), `F-21` (`No-build stop` gate row, line 306), `F-22` (component diagnostics in `CAP-4`, `E03`, `OQ-7`, risks), `F-23` (4 mandatory criteria + 5th counter-metric guard row, lines 82, 98, 106), `F-25` (platform pause `INV-75` + seasonal repeat line 129), `F-26` (6-month report owner/deadline/missed-deadline & classification authority, line 129), `F-27` (`INV-27` proposer + `INV-68` pre-start coverage, minor phrasing note), `F-28` (`INV-30` denominator, `INV-55` mismatch consequence, `INV-43`/`INV-44`/`OQ-7` rules), `F-29` (`OKR-5` variables & cost boundaries, lines 79, 110), `F-31` (`UJ-4` signatories aligned with `INV-65`, line 50).
- **Partially resolved / regression (3):**
  - `F-20` (**Introduced regression — Minor**): `CAP-1..CAP-4` and `Epic map` unions match (`E01: OKR-1..5`, `E02: OKR-3, OKR-6`, `E03: OKR-1..6`), **but** the `OKRs` table `Epics` column (lines 72, 78–79) still reads `OKR-3: E02, E03`, `OKR-4: E03`, and `OKR-5: E02, E03`, contradicting the Epic map and Capabilities Matrix (and line 250 retains `"No artificial OKR-5 mapping remains."`).
  - `F-24` (**Introduced regression — Major via `R2-B`**): 3-month early-stop decision added at line 129 and `INV-57`, but `INV-48` and `INV-49` remain unscoped by window (`R2-B`).
  - `F-30` (**Introduced regression — Major via `R2-D`**): Compound invariants split cleanly (`INV-8/74`, `INV-35/75`, `INV-70/76/77`), but `INV-21` compensating-control clause weakens self-approval protection (`R2-D`).

## 3. Targeted consistency checks (R2-A through R2-I) and findings

### Major findings (8)

1. **R2-A — SLA timestamp requirement contradicts open-overdue miss rule** *(Major; partial F-02)*
   - **Evidence:** Line 91 requires `"Every counted request carries a received and a decided timestamp"` while simultaneously counting `"open beyond the SLA at window end is a miss in the denominator"`. `CAP-2` (line 255) repeats `"Every counted request carries received and decision timestamps"`, and Decision table (line 104) makes `"missing timestamps"` `INCONCLUSIVE`.
   - **Impact:** Any window with an open overdue request lacks a decided timestamp on a counted request, triggering `INCONCLUSIVE` / failing `CAP-2` instead of counting the SLA miss.

2. **R2-B — Unscoped `INV-48` and `INV-49` conflict with 3-month early-stop continuation** *(Major regression; F-24)*
   - **Evidence:** `INV-48` (line 183) mandates `"record FAIL and stop"` whenever validated steady-state cost exceeds the no-build baseline, and `INV-49` (line 184) mandates `"record FAIL over any cost PASS"` whenever valid effort is `<20%`. Neither is scoped to the 6-month deciding window. Meanwhile `INV-57` (line 192), `INV-58` (line 193), and `Decision record` (line 129) require a valid adverse 3-month checkpoint (`<20%` effort or `cost > baseline`) to open an early-stop decision (`continue, adjust or stop`) **without classifying the trial**.
   - **Impact:** A valid adverse 3-month checkpoint simultaneously mandates `FAIL` (and `stop`) and forbids classifying the trial while permitting `continue` or `adjust`.

3. **R2-C — Guardrail SLA treatment conflicts with `OQ-16` and PASS/INCONCLUSIVE logic** *(Major)*
   - **Evidence:** Line 98 defines PASS as `"the four mandatory criteria — normalized effort (OKR-1), SLA attainment (OKR-4, unless recorded as a guardrail under INV-42), steady-state cost (OKR-5) and adjustment integrity (OKR-6) — satisfied"`, while `OQ-16` step (6) (line 127) still requires `"all four criteria satisfied"` with no guardrail branch. Line 104 `PASS` cell (`"≥95%..., unless recorded as a guardrail under INV-42"`) can be misread as waiving `<95%` for guardrails (contradicting lines 108, 112: `"<95% remains FAIL"`), and zero-denominator handling (`INV-34`, step 5) is unspecified when OKR-4 is in guardrail mode.
   - **Impact:** Guardrail SLA at ≥95% alongside OKR-1/5/6 PASS conflicts with `OQ-16` step (6); zero-denominator guardrail SLA classification is ambiguous.

4. **R2-D — `INV-21` disjunction permits self-approval via compensating control** *(Major regression; F-07/F-30)*
   - **Evidence:** `INV-21` (line 156) reads `"separate recording, approval and reconciliation across roles or people, exclude self-approval, or document an HR-lead-approved compensating control fixed before baseline."` Placing `"or document..."` after `"exclude self-approval"` allows a compensating control to waive both segregation and the self-approval ban, contradicting `INV-24` (line 159), `UJ-3` (line 49), and Discovery (`"no self-approval"`, lines 311–313). Discovery provides no authority for waiving self-approval, and letting the `HR lead` (who signs reconciliations under `INV-26`) unilaterally approve an HR segregation exception lacks independent oversight.
   - **Impact:** Weakens access-control / anti-fraud segregation and introduces a self-approval path.

5. **R2-E — `INV-71` omits category-endangerment stop condition** *(Major)*
   - **Evidence:** Both `OQ-17` (line 334: `"risks personal data, assets, records or access control"`) and line 125 (`"or one endangering personal data, financial assets, authoritative records or access control"`) require stopping the entire trial on category endangerment. `INV-71` (line 206) lists only `"systemic or uncontainable, or safe continuation cannot be demonstrated"`.
   - **Impact:** A localized/containable safety lapse endangering personal data, financial assets, authoritative records, or access control fails to trigger the binding invariant `INV-71`.

6. **R2-F — Access-review responsibility conflicts between `INV-73` and Safety table** *(Major; partial F-06)*
   - **Evidence:** Safety table row `Access control` (line 123) sets `Verifying role: IT/tenant owner implements and logs; Finance or internal audit reviews` (matching Discovery line 521). `INV-73` (line 208) and `OQ-3` (line 317) assign periodic access review to `IT/tenant owner` with `HR lead` — the access implementer and granter (`INV-20`) — with no Finance/internal-audit verification requirement and no distinction between operational review and independent verification.
   - **Impact:** Allows self-review of access grants and logs by HR/IT without independent Finance/internal-audit verification.

7. **R2-G — Uncertainty boundary-touch rules are undefined** *(Major; partial F-01)*
   - **Evidence:** Line 93 and `INV-56` (line 191) trigger on `"spans a decision boundary"`. Despite the disposition record claiming `"boundary-touch rules are explicit"`, `"touch"` never appears in the PRD. Closed intervals touching a boundary (`15–20%`, `35–40%`, `40–45%`) are non-deterministic: under strict crossing (`low < B < high`), `[15%, 20%]` and `[35%, 40%]` fail to trigger `INV-56` despite spanning two outcome regions (`FAIL`/`INCONCLUSIVE` and `INCONCLUSIVE`/`PASS`), whereas a naive endpoint-touch rule would wrongly force `[40%, 45%]` (wholly inside `PASS`) to `INCONCLUSIVE`. Additionally, no invariant enforces plausible-range reporting (line 93), and SLA/cost/counter-metric decision cells omit uncertainty handling.
   - **Impact:** Boundary-touching intervals produce ambiguous or inconsistent outcomes across criteria.

8. **R2-H — Adoption `decline tolerance` and `"pre-approved comparative evidence"` relax Discovery** *(Major regression; partial F-13)*
   - **Evidence:** Discovery (line 361) states `"falling adoption between the 3- and 6-month windows (or below the trial-plan minimum), blocks PASS"`. `OKR-3` (line 72), line 94, `INV-33` (line 168), `INV-52` (line 187), and `OQ-7` (line 321) introduce an unbounded `"decline tolerance"` with no pilot-owner decision record (unlike `OQ-16`/`OQ-17`) and assign `OQ-7` ownership to `HR process owner, Finance, independent validator` (without `HR lead` or `budget owner` approval). Additionally, `INV-33` adds `"or lacks pre-approved comparative evidence"` (and `OQ-7` adds `"pre-established rule for approving alternative comparative evidence"`), which could waive missing 3-month adoption and contradicts `OKR-3` (`"missing three-month adoption blocks PASS (INV-33)"`).
   - **Impact:** Allows an unauthorized/unbounded adoption decline tolerance and a bypass of the 3-month adoption requirement.

### Minor findings (including R2-I)

- **R2-I — Remediation evidence integrity** *(Minor — disposition record defects)*:
  1. Dispositions lines 26 and 75 state `"Original invariant IDs INV-1..INV-73 were preserved; INV-74..INV-77 were added"`, contradicting R1 review (`72 invariants`, `INV-69–INV-72`) and Dispositions line 20 (`"72 invariants"`). `INV-73` (`Access review`) was newly added for `F-06`.
  2. Dispositions `R-01..R-07` are author-created checks and do not correspond to the seven R2 scenarios in §4 (only `R-05`/Scenario 5 and `R-01`/Scenario 7 overlap loosely; Scenarios 1, 2, 3, 4, 6 and Scenario 7's arithmetic are absent).
  3. Dispositions line 46 inaccurately claims `"boundary-touch rules are explicit"`, `R-04` overlooks the `INV-73`/Safety-table conflict, and `R-06` overlooks `INV-48`/`INV-49`.
- **F-20 partial regression (Minor):** `OKRs` table `Epics` column (`OKR-3: E02, E03`; `OKR-4: E03`; `OKR-5: E02, E03`) mismatches `Capabilities Matrix` and `Epic map` (`E01` moves `OKR-1..5`; `E02` moves `OKR-3, OKR-6`); line 250 keeps the stale note `"No artificial OKR-5 mapping remains."`
- **Finance validator vs decision-maker conflict (Minor, partial F-09):** `INV-54` bars the validator from being `"window decision-maker"`, while `INV-65` and lines 108/110/112/129 make `Finance` a co-decision-maker; if Finance is validator, it must be a distinct person/unit outside the decision panel.
- **Residual alignment/edge Minors:** `INV-16`/`INV-18` assigned to two category owners (`Data loss` and `Personal data`) and `INV-37`/`INV-74` missing from Safety table rows; `INV-25` does not explicitly cross-reference `INV-24` segregation failure and final-month reconciliation lacks a signing deadline; `UJ-3` puts recording and reconciliation on one `HR administrator` persona; `INV-68` merges pre-start and post-start SLA changes; line 94 `"reconciliation performed) at window end"` conflicts with monthly cadence (`INV-26`) and leaves `"eligible requests"` undefined; `INV-45`/`INV-60` lack reassessment deadlines/outcomes; overdue 6-month report stalls `INV-65` clock; `INV-72` requires `"and extension"` vs line 125 `"any written extension"`; Scenario 5 pre-breach cap exhaustion lacks an explicit rule.

## 4. Independent verification of the seven required scenarios

*(Reasoning over the revised PRD text; not executable tests or deterministic validation.)*

| # | Scenario | Expected classification / intervention | Actual PRD-implied classification | Governing references | Unresolved ambiguity |
|---|---|---|---|---|---|
| 1 | Validated 6-month effort reduction `<20%` + zero-denominator SLA | **FAIL** (retaining SLA `INCONCLUSIVE`), followed by `INV-65` 10-day decision and `INV-8`/`INV-74` stop controls | **FAIL** (retaining SLA `INCONCLUSIVE`), `INV-65` decision, `INV-8`/`INV-74` | `OKR-1`, line 102, `INV-49`, `INV-34`, `OQ-16` (line 127), `INV-65`, `INV-8`, `INV-74` | Minor: if SLA was in guardrail mode (`INV-42`), `INV-34` vs guardrail status is ambiguous (`R2-C`), though `<20%` still forces overall `FAIL`; `INV-8` read-only timing if `INV-65` later chooses `"adjust"`. |
| 2 | Independently verified unauthorized adjustment + invalid effort measurement | **FAIL** (`INV-25` unexplained adjustment) retaining effort `INCONCLUSIVE`; invalid effort cannot suppress valid mandatory `FAIL` | **FAIL** (retaining effort `INCONCLUSIVE`) | `OKR-6`, line 103, `INV-24`, `INV-25`, `INV-9`/`30`/`55`/`59`/`60`, `OQ-16` (line 127) | Minor: `INV-59` requires re-running an invalid 6-month window within 4 weeks without stating whether a known mandatory `FAIL` (`INV-25`) bypasses waiting for the effort re-run. |
| 3 | Approved hard FAIL threshold exists, but valid evidence does not establish its breach | Not `FAIL`: if no material increase / within adoption rules → no block; if blocking (`INV-32`/`33`) or evidence missing/inconclusive → **INCONCLUSIVE** (`INV-51`), 10-day decision | Same: **no block** if compliant; **INCONCLUSIVE** (blocks `PASS`) if blocking/missing without valid proof of hard-FAIL breach | `OKR-2`/`3`, line 106, `INV-32`, `INV-33`, `INV-51`, `INV-52`, `INV-56`, `OQ-16` | `R2-H`: `INV-33`'s `"lacks pre-approved comparative evidence"` could weaken missing 3-month adoption block; `INV-51` is unscoped by window at 3 months (`R2-B` analog). |
| 4 | Safety lapse with uncertain exposure; safe continuation cannot be demonstrated | Suspend (`INV-69`), contain/preserve (`INV-70`), notify (`INV-76`), assess (`INV-77`), **stop trial** (`INV-71`), read-only/reconcile where safe (`INV-8`/`74`), 10-day disposition (`INV-65`), gated resumption (`INV-72`), affected window inconclusive unless evidenced unaffected | Same: immediate suspension, containment, notification, assessment, **full trial stop** (`INV-71`), safe read-only/reconcile, 10-day `INV-65` disposition, gated `INV-72` resumption | `INV-8`, `INV-65`, `INV-69`–`INV-72`, `INV-74`, `INV-76`, `INV-77`, line 125, `OQ-17` | `INV-72` requires `"and extension"` unconditionally (vs line 125 `"any written extension"`); resumption vs permanent stop under `INV-65` could be clearer. *(R2-E category-endangerment gap does not block this scenario because safe continuation cannot be demonstrated.)* |
| 5 | Authorized budget cap reached before measurement completion | No further cash/HR/IT spend without written budget-owner approval (`INV-10`); pre-breach pause/reauthorization or `INCONCLUSIVE` closure if cap is not raised | Further spend/committed time blocked by `INV-10`; any excess breaches `INV-11` → money safety lapse (`INV-69`), stopping new commitments until written approval + revised cap | `INV-10`, `INV-11`, `INV-39`, `INV-69`, lines 125, 304 | **Gap:** `INV-11`/lines 125 & 304 govern *breach/unapproved spend*, not reaching 100% of cap before measurement ends; no explicit outcome is defined if the budget owner declines to raise the cap before the 6-month report. |
| 6 | 4 measured weeks, 25 admin hours, 4 corrections; annualize before 100-hour no-build rule | Annualize: $25 \times \frac{46}{4} = \mathbf{287.5\text{ h/yr}}$ ($>100$); $4 \times \frac{46}{4} \div 12 = \mathbf{3.83\text{/mo}}$ ($\ge 3$). Neither no-build condition met → **no-build cleared; trial may proceed** (once validated & gated) | Same: annualization formulas give `287.5 h/yr` and `3.83/mo`; neither `INV-31` nor `INV-47` triggers → **eligible to proceed** (after `INV-28` & `E02` gates) | Line 89 (`Annualization`), line 90 (`Correction`), line 112, `INV-28`, `INV-31`, `INV-47` | None on central numbers; if window request count were below trial-plan minimum (`INV-44`/`OQ-7`) or uncertainty spanned `3/mo` (`3` corrections = `2.875/mo`), extension/uncertainty handling applies. |
| 7 | Baseline: 100 req, 2,500 min. Follow-up: 100 req, 1,400 direct min + 500 periodic min | Baseline $= \frac{2,500}{100} = 25.0\text{ min/req}$. Follow-up $= \frac{1,400 + 500}{100} = 19.0\text{ min/req}$. Reduction $= 1 - \frac{19.0}{25.0} = \mathbf{24\%}$ ($20\%$ to $<40\%$) → **INCONCLUSIVE** (reassess within 10 working days) | Same: `Effort units` includes periodic work (`19.0 min/req`), giving **24% reduction** → **INCONCLUSIVE** (`20% to <40%`), preventing the `44%` (`14/25`) false PASS | `OKR-1`, line 88 (`Effort units`), line 102, `INV-55`, `INV-65` | Line 88 states annual-only tasks are reported separately and `"cannot decide a four-week window alone"` without specifying whether annual-only work is excluded or normalized in `total minutes per request` (no issue assuming recurring periodic work). |

## 5. Independent scoring (R1 vs R2)

### External pilot rubric (not a native score)

| Dimension | Max | R1 | R2 | Delta | R2 deduction evidence |
|---|---:|---:|---:|---:|---|
| Discovery fidelity and traceability | 15 | 11 | **13** | +2.0 | `−0.5` `R2-H` (adoption decline tolerance / comparative-evidence loophole); `−0.5` `R2-F` (Finance/audit access review omitted from `INV-73`/`OQ-3`); `−0.5` `R2-D` (`INV-21` self-approval disjunct); `−0.5` `F-20` `OKRs` table `Epics` mismatch & `INV-54`/`65` Finance tension. |
| Requirements completeness | 15 | 10 | **13** | +3.0 | `−0.5` `R2-E` (`INV-71` missing category-endangerment stop); `−0.5` `R2-F` (independent access-review verifier missing in `INV-73`); `−0.5` missing plausible-range invariant & `INV-32` comparative-evidence rule; `−0.5` pre-breach cap halt & residual edge deadlines. |
| Measurability and testability | 15 | 11 | **12.5** | +1.5 | `−1.0` `R2-A` (decided timestamp vs open-overdue miss contradiction); `−1.0` `R2-G` (boundary-touch undefined on `15–20%`, `35–40%`, `40–45%`, & non-effort table cells); `−0.5` `R2-H` adoption tolerance / `"reconciliation performed) at window end"`. |
| Internal consistency and decision logic | 15 | 10 | **12** | +2.0 | `−1.0` `R2-B` (`INV-48`/`49` vs `INV-57`/`58`/Decision record); `−1.0` `R2-C` (guardrail SLA vs `OQ-16` & PASS cell); `−0.5` `R2-D` (`INV-21` vs `INV-24`/`UJ-3`); `−0.5` `R2-H` (`INV-33` vs `OKR-3`) & `INV-68`/`INV-8` wording. |
| Safety and risk coverage | 20 | 13.5 | **15.5** | +2.0 | `−1.5` `R2-D` (`INV-21` self-approval regression); `−1.5` `R2-F` (`INV-73` self-review vs Safety table); `−1.0` `R2-E` (`INV-71` omission & category-row overlaps); `−0.5` Scenario 5 pre-breach cap exhaustion rule. |
| Solution neutrality and scope discipline | 10 | 9 | **9** | 0.0 | Neutral process-only framing, no software choice, `OQ-9`/`OQ-10` deferred; `−1` retained for `CAP-1` `"controlled record"` / `(operational)` labels. |
| Handoff readiness | 5 | 2.5 | **3** | +0.5 | `E01` provisional logical first slice (not penalized); `−1.5` 8 unresolved Majors & `R2-I`/`F-20` table drift; `−0.5` open `OQ-12`/`13`/`15` downstream items. |
| Documentation proportionality | 5 | 3 | **2.5** | −0.5 | Expanded +26.7% to 56,745 B / 345 lines / 8,213 words; multi-place restatement of rules caused drifts (`R2-A/C/E/F`, `F-20`), plus stale editorial note at line 250. |
| **Total** | **100** | **70** | **80.5** | **+10.5** | |

### Native qualitative rubric & template completeness (separate)

- **Native `rubric-planning.md` (`Strong / Adequate / Thin / Broken`):**
  - *Decision-ready:* **Adequate** (up from Thin; `OQ-16`/`OQ-17`, constants, and reassessment outcomes added, held back by `R2-B`, `R2-C`, `R2-H`).
  - *Earned:* **Adequate** (Discovery fidelity restored except `R2-D`/`F`/`H`).
  - *Testable:* **Thin** (`R2-A` timestamp contradiction and `R2-G` boundary-touch ambiguity prevent clean testing).
  - *Honest scope:* **Adequate** (held back from Strong by undisclosed `decline tolerance` in `R2-H` and `INV-21` authority in `R2-D`).
  - *Usable downstream:* **Adequate** (up from Thin; `E01`–`E03` seams/gates cleaner, held back by `F-20` table drift and 8 Major items).
- **Native template completeness:** **Partial** (`progress.py`: 9/9 sections present and open; `OQ-12` Good/Excellent bands unset and `OQ-13` first epic provisional/unauthorized, neither invented).

## 6. Mandatory safety assessment

| Category | Coverage | Missing / contradictory requirements controls | Legitimate downstream operational evidence | Blocks approval? |
|---|---|---|---|---|
| Data loss and recovery | **Adequate** | `INV-71` omits `"endangers ... authoritative records"` (`R2-E`); `INV-16`/`18` overlap two category owners; `INV-74` missing from table row. | `OQ-4` backup plan, restore tests, snapshot test, rollback runbook; `OQ-8` custody/retention. | No (close `R2-E` `INV-71`). |
| Money and financial exposure | **Adequate** | Scenario 5 pre-breach cap-reached halt/inconclusive rule not explicit (`INV-10` blocks spend); annual-review cost-above-baseline relies on `reassess`. | `OQ-5` written budget approval, cap, actuals; `OQ-11` trial authorization & decision note. | No. |
| Personal data | **Adequate** | `INV-71` omits `"endangers personal data"` (`R2-E`); `INV-37` omitted from Safety table `Personal data` row; `INV-16`/`18` dual owners. | `OQ-1` legal sign-off, lawful basis, permitted fields, retention, subject access; `OQ-8` custody. | No (close `R2-E` `INV-71`). |
| Access control | **Partial** | **`R2-D`** (`INV-21` disjunct permits self-approval via compensating control); **`R2-F`** (`INV-73`/`OQ-3` self-review by IT/HR vs Safety table Finance/audit verification); **`R2-E`** (`INV-71` omits access-control endangerment). | `OQ-3` role model, permission matrix, access tests, access-review records. | **Yes** — close `R2-D`, `R2-F`, `R2-E`. |

## 7. Mechanical validation

- **`.agents/skills/bmad-facilitate/scripts/progress.py`:** **Present** (162 lines; R1's claim of absence was inaccurate). Ran `uv run .agents/skills/bmad-facilitate/scripts/progress.py --project-root . <prd> .agents/skills/bmod-method/doc-templates/template-prd.md` → exit `0` (`total: 9`, `settled: 0`, `missing: []`, `extra: []`).
- **`spec_lint.py --fail-on-findings`:** Exit `0`, `0` findings (advisory phrasing lint only; does not detect logic or safety contradictions).
- **`tickets.py --project-root . status`:** Exit `0`, container `initiative-pilot-native-bmad`, `0` tickets, `has_spec: false`, PRD listed as `unadopted_runs` (`draft`).
- **Reference/ID check (read-only Python):** `77` unique `INV-1`..`INV-77`, `17` `OQ-1`..`OQ-17`, `11/11` relative/anchor links and `5/5` YAML `sources:` resolve (`0` broken).
- **Native limitations:** No native numerical rubric, no deterministic gate enforcement, and no cross-artifact/cross-section semantic validator.

## 8. Verdict and minimum remaining corrections

**Verdict: `REQUIRES_TARGETED_REMEDIATION`.**

Although the external score improved from **70/100 to 80.5/100 (+10.5)**, advancement is blocked because: (1) **Access control** remains **Partial** (`3/4` adequate); (2) **8 Major findings (`R2-A`–`R2-H`)** remain open, including two regressions (`R2-B`, `R2-D`) and one unauthorized Discovery relaxation (`R2-H`); and (3) authorization/assumption boundaries for `INV-21` and `decline tolerance` are not explicit.

**Minimum remaining corrections (no new epics, capabilities, or invented thresholds):**

1. **`R2-A` (lines 91, 104, 255):** State that every *decided* counted request carries both received and decided timestamps, while an open-beyond-SLA request at window end carries a received timestamp and open status as a denominator miss (not triggering `"missing timestamps"`).
2. **`R2-B` (`INV-48`, `INV-49`):** Scope `INV-48` and `INV-49` to the six-month deciding assessment (or trial classification), leaving three-month adverse checkpoints to `INV-57` early-stop decisions without trial classification.
3. **`R2-C` (lines 98, 104, 127, `INV-34`):** Align `OQ-16` and the SLA row so guardrail mode (`INV-42`) excludes SLA from improvement/PASS credit while requiring PASS on the remaining three mandatory criteria (and specifying zero-denominator guardrail handling and `<95%` FAIL).
4. **`R2-D` (`INV-21`):** Make `"exclude self-approval"` unconditional (not inside the `"or"` clause), preserve `INV-24` role distinction, and remove unilateral `HR lead` authority to waive segregation without Finance/internal-audit or pilot-owner authorization.
5. **`R2-E` (`INV-71`):** Add `"or endangers personal data, financial assets, authoritative records or access control"` to `INV-71` to match `OQ-17` and line 125.
6. **`R2-F` (`INV-73`, line 123, `OQ-3`):** Differentiate operational access review (`IT/tenant owner` + `HR lead`) from independent verification (`Finance or internal audit` in `Safety table` / `INV-73` / `OQ-3`), and remove `"IT/tenant owner implements and logs"` from the `Verifying role` column.
7. **`R2-G` (line 93, `INV-56`, lines 104–106):** Define boundary-touch semantics deterministically for closed intervals (e.g., an interval triggers `INV-56` iff its values span more than one outcome region — making `[15%, 20%]` and `[35%, 40%]` inconclusive while `[40%, 45%]` remains PASS), add an invariant requiring plausible-range reporting, and reflect uncertainty in SLA/cost/counter-metric rows.
8. **`R2-H` (`OKR-3`, `INV-33`, `INV-52`, `OQ-7`):** Remove or explicitly record pilot-owner authority/bounds for `decline tolerance`, require `HR lead` (with `Finance`) approval of `INV-52`/`OQ-7` thresholds, and resolve `INV-33`'s `"pre-approved comparative evidence"` conflict with `OKR-3` (`"missing three-month adoption blocks PASS"`).
9. **Targeted Minor/Integrity fixes:** Fix `OKRs` table `Epics` column (`OKR-3: E01, E02, E03`; `OKR-4: E01, E03`; `OKR-5: E01, E03`) and remove line 250 editorial note (`F-20`); clarify `Finance` validator vs `INV-65` signatory separation (`INV-54`); correct the disposition ledger (`INV-1..72` original, `INV-73` added for `F-06`, `INV-74..77` added for `F-30`, and `R-01..R-07` vs §4 scope per `R2-I`); and clarify Scenario 5 pre-breach cap exhaustion (`INV-11`) and `INV-16/18/37/74` Safety-table alignment.
