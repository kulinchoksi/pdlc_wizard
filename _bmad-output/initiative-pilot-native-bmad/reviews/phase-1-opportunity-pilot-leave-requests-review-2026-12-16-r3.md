---
type: review
phase: 1
phase_name: Discovery (analysis)
review_round: r3
artifact: ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
artifact_revision: sha256:706B2C978AABC74C4C0131BAE730BDB554671D4899836B5859D1D9F86CDD66E3
prior_revisions_in_chain:
  - sha256:52297CD18E8DE733B36D058CE2306758790CD02E376692D39D34553150169AD9 (r1 reviewed baseline)
  - sha256:886756095DEE0ABF271A86C95BF38AD997E0260FEF6815AEFA605B55A1F1908F (r2 reviewed remediation)
  - sha256:63D87DBEB1B6C1DA80FB8D7079B1B8095DBC24DC4517103F8BDAEC21448F443E (post-r2 pre-quota)
  - sha256:265C28C65FD836CB083B06EDDDD6F502B1F9B3B315ADEAC58DDC6BDAA7594C23 (r3 initial pass)
original_review: phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md
r2_review: phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r2.md
dispositions: phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md
reviewed: 2026-12-16
reviewers: two fresh-context bmad-review subagents (adversarial; edge-case-hunter)
status: closed-at-discovery-level — awaiting explicit user approval before finalize or advancement
verdict: ready_for_discovery_approval
---

# Independent Discovery re-review r3 — Final remediation confirmation

## Scope, chain of custody and method

- **Artifact reviewed:** [`opportunity-pilot-leave-requests.md`](../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md) (`status: draft`, 57,536 bytes), verified by both independent reviewers via shell hash at SHA-256 `706B2C978AABC74C4C0131BAE730BDB554671D4899836B5859D1D9F86CDD66E3`.
- **Preserved prior review records:**
  - Original r1 review [`phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md`](phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md) preserved byte-for-byte unchanged at `35,053` bytes (SHA-256 `333DA8D6CB3CC231C7E3136E4EE5A348870CAC97D38A388BF07278CB6EE86BDC`), verified by both reviewers.
  - Intermediate r2 re-review [`phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r2.md`](phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r2.md) preserved byte-for-byte unchanged at `12,337` bytes (SHA-256 `3B8DD08BC8196260663FB10E82E9E38FB7756053F255CFC3839714D3926C3EFB`).
  - Dispositions record [`phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md`](phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md) maps all 24 consolidated r1 items (`CR-1..4`, `MJ-1..13`, `OP-1..7`) plus the retained `A5` tolerance rejection and all 23 r2 findings (`A2-01..15`, `E2-01..08`).
- **Recovery and verification sequence:**
  - Earlier r3 subagent launches at revision `63D87DBE...` terminated immediately on a provider quota limit without producing output.
  - On resume, repository inspection caught four small consistency/formatting items before launching fresh reviewers (separating pre-baseline measurement-log prerequisites from post-baseline controlled-record cut-over prerequisites, unifying non-PASS effort-transfer handling and decision owners, repairing a wrapped Markdown table row in `SLA attainment`, and normalizing `modelled` → `modeled`), yielding `265C28C6...`.
  - Two fresh-context `bmad-review` subagents (`adversarial` and `edge-case-hunter`) independently reviewed `265C28C6...` against the lens instructions, original r1 review, r2 review, dispositions, research report, and claims ledger. `adversarial` returned `ready_for_discovery_approval` with `0` new findings; `edge-case-hunter` verified all `CR-1..4`, `MJ-1..13`, `E1..27`, `E2-01..08`, and all four safety categories (`adequate`), and flagged two narrow boundary omissions on the `SLA attainment` row (requests still open within SLA duration at window end, and post-baseline/pre-trial timing plus baseline timestamp re-scoring when baseline attainment already meets `95%`).
  - Both phrases were corrected in `706B2C978AABC74C4C0131BAE730BDB554671D4899836B5859D1D9F86CDD66E3`, and both reviewers re-verified the updated file and hash, returning unanimous `ready_for_discovery_approval` with `0` open findings.
- **Lenses run and native limitations disclosed:**
  -Substantive lenses `adversarial` and `edge-case-hunter` were run in fresh child contexts. `verification-gap` is code-only and inapplicable to a planning artifact; editorial lenses (`structure`, `prose`) were not run as separate subagents, though `progress.py` (`10/10` settled, `0` open, `0` missing/extra headings) and `spec_lint.py` (`0` findings) were executed.
  - Native `bmad-review` emits unranked findings and has no built-in closure-verification script, safety-category gate, or numeric scorer. Closure triage, `rubric-planning.md` qualitative ratings, and the separate manual provisional `/100` score below are performed transparently in Markdown without custom skills, scripts, gates, or BMad modifications.

## Final reviewer verdicts at SHA-256 `706B2C978AABC74C4C0131BAE730BDB554671D4899836B5859D1D9F86CDD66E3`

| Reviewer lens | Hash verified | CR-1..4 | MJ-1..13 | OP-1..7 + A5-rejection | R2 findings (A2-01..15, E2-01..08) | Safety categories (4/4) | Open / new findings | Verdict |
|---|---|---|---|---|---|---|---|---|
| `adversarial` | `706B2C97...` | 4/4 closed | 13/13 closed | 8/8 closed | 23/23 closed | 4/4 adequate | 0 | `ready_for_discovery_approval` |
| `edge-case-hunter` | `706B2C97...` | 4/4 closed | 13/13 closed | (E1..27: 27/27 handled) | 23/23 closed | 4/4 adequate | 0 | `ready_for_discovery_approval` |

## Independent assessment of the four mandatory safety categories

Both reviewers independently confirmed that the synthetic Discovery artifact itself contains no real employee data, personal records, or live service, while the real-world process it proposes is governed at Discovery-appropriate depth (risks, preliminary control objectives, roles, decision constraints, unresolved dependencies, and downstream phase/role/evidence) without inventing permission matrices, backup configurations, retention schedules, legal determinations, or financial approval policies.

| Safety category | Adversarial | Edge-case-hunter | Discovery-level controls verified in artifact | Residual dependencies & downstream obligations |
|---|---|---|---|---|
| **Data loss** | `adequate` | `adequate` | Identifies single-record concentration and evidence-loss risks; requires version/change history, verified backup with tested restore, year-end balance snapshot, opening-balance cut-over reconciliation to source spreadsheet with HR lead sign-off and retained pre-conversion snapshot, documented rollback to verified copy with read-only lock and balance reconciliation, named custodian (HR lead accountable; HR process owner maintains) in access-controlled HR storage, inconclusive-on-loss rule, and two-stage gating (measurement-log backup/restore before baseline; controlled-record cut-over/restore/rollback before trial go-live). | Managed storage/backup capability and retention period are unresolved; IT/tenant owner + HR lead must evidence measurement-storage restore test before baseline and signed opening-balance reconciliation + controlled-record restore test + rollback runbook in Requirements/Design/trial plan before go-live. |
| **Money** | `adequate` | `adequate` | Separates `€18,000` staff-time value from cash; tags `€1,800` implementation + `€360/yr` maintenance as synthetic estimates rather than approved budget; surfaces Power Apps Premium (`≈ €26,670/yr` subscription; `≈ €37,110` steady / `≈ €47,310` year 1) as unbudgeted and vendor setup/migration fees as unpublished; blocks baseline/trial spend or committed HR/IT time without written budget-owner approval and a written cap; requires written HR lead + budget-owner confirmation for extensions; Finance validates actuals. | Actual organizational budget envelope and approval thresholds are unknown; budget owner + Finance must issue written cap/authorization before baseline or spend and track actuals in the trial plan/Requirements. |
| **Personal data** | `adequate` | `adequate` | Notes zero real employee data in pilot artifacts; identifies health/family/special-category exposure in real leave records; gates baseline measurement logs and trial processing on written data-protection/legal confirmation of lawful basis, consultation, retention/deletion, subject-access route, and redaction; mandates field minimization, minimum leave-type granularity with coarsening or separate restriction of special-category leave, exclusion of diagnoses/medical/supporting documents from the shared record, redacted audit samples, no export outside HR, and no unapproved vendor access. | Applicable jurisdiction, lawful basis, employee-representative/works-council consultation, permitted granularity, and retention/deletion periods are legally undetermined; data-protection/legal owner + HR lead must provide written sign-off in Requirements before baseline or any real data. |
| **Access control** | `adequate` | `adequate` | Addresses multi-editor failure, self-approval, and leaver visibility via least-privilege role objectives (owner edit; approver read/approve; employee own records; auditor/validator read-only redacted), strict segregation of duties across recorder/approver/reconciler plus validator independence from window verdict owner, shared-credential ban, `1`-working-day leaver revocation (`[ASSUMPTION: proposed operating rule]`), access logging, and two-stage pre-baseline / pre-go-live access tests. | Current M365/HR/payroll permission capabilities are unknown; IT/tenant owner + HR lead must define the concrete role model, permission matrix, joiner/mover/leaver revocation workflow, and access logging in Requirements/Design and evidence pre-baseline and pre-go-live access tests. |

## Mandatory and optional closure summary

- **Critical (`CR-1..CR-4`):** `4 / 4` verified closed by both lenses at Discovery depth, with staged pre-baseline and pre-go-live preconditions and explicit downstream register rows.
- **Major (`MJ-1..MJ-13`):** `13 / 13` verified closed by both lenses (including full closure of the r2 partial items `MJ-1` and `MJ-5` via 50% software-row labeling, `400 h` break-even scoping with general formula `x = r + S ÷ (€45 × H)`, and `3`-month checkpoint vs. `6`-month deciding-window rules).
- **Optional (`OP-1..OP-7`) and rejected `A5` tolerance:** `7 / 7` optional improvements verified closed (`€18,360 / €14,760 / €11,160` downside range and `≈2%` no-build match; component-attribution activity split and bundle limitation; unpriced outsourced/managed option recorded for Options plus accept-and-monitor framing; manager/employee effort and adoption non-PASS gate; synthetic FX `€1 = US$1.08`, `2027-03-07` / `2027-03-16` staleness dates, and `2026-01-02` `$5` SKU end-of-sale; in-document derivations linked to research section 5; zero-adjustment reconciliation and sample verification). Rejection of bounded tolerance for unexplained adjustments (`A5`) is preserved intact.
- **R2 findings (`A2-01..A2-15`, `E2-01..E2-08`) and original edge cases (`E1..E27`):** All `23 / 23` r2 findings and `27 / 27` original edge cases verified closed/handled at final hash `706B2C97...`.

## Native rubric assessment (`rubric-planning.md`)

**Verdict (two sentences):** The remediated Opportunity states a clear, evidence-bounded provisional thesis — request written authorization to validate the baseline and run a time-boxed controlled process-only trial before considering any software — with traceable synthetic math, exhaustive measurement gates, and Discovery-appropriate safety constraints. All mandatory findings from prior review rounds are closed without inventing legal, technical, or financial policies, making the draft **ready for the pilot owner's decision on whether to finalize Discovery** (explicit user approval remains required).

**The three downstream watch-items that matter most (not Discovery defects):**

1. **Pre-baseline safety and governance gates:** Obtain written data-protection/legal sign-off, measurement-storage access and restore verification, signed SLA working-day duration, and written budget-owner cash/staff-time cap before logging a single real leave request in the baseline window.
2. **Baseline validation and threshold gate:** Execute the 4-to-8-week normal-period baseline with independent re-timing (`≥30` requests, `≤10%` discrepancy) and apply the 4-case no-build truth table (`~100 h/yr` and `<3 corrections/mo`) and `€360 + H × 0.60 × €45` target formula before implementing any process change.
3. **Trial-plan operationalization and external facts:** Instantiate the exact uncertainty calculation, "material" manager/employee effort-transfer threshold, and pre-go-live opening-balance cut-over check in the trial plan, and resolve incumbent leave-module pricing and Microsoft 365 Power Apps entitlement before any later Options comparison.

| Dimension (`rubric-planning.md`) | Native rating | Basis |
|---|---|---|
| 1. Decision-ready | **Strong** | Clear provisional thesis (request written authorization for an `≈8–9` month time-boxed process-only trial; no-go on software now); explicit decision owners and `10`-working-day deadlines across PASS, FAIL, and inconclusive outcomes; conditional break-even formulas and downside range stated. |
| 2. Earned | **Strong** | Zero persona, novelty, or boilerplate theater; prior `48 h` rework double-count transparently corrected; vendor list prices separated from synthetic effort/maintenance assumptions with in-document formulas, FX rate (`€1 = US$1.08`), and staleness dates. |
| 3. Testable | **Strong** | Every trial criterion and pre-trial gate has explicit measurement windows, annualization (`46 ÷ measured weeks`), single like-for-like formula, exhaustive `5`-way SLA window-end request partition, independent re-timing, zero-adjustment verification, cost-precedence rules, and non-PASS effort-transfer protection. (`Opportunity` keeps natural prose per `rubric-planning.md`; normative EARS requirements belong to Phase 2 Requirements.) |
| 4. Honest scope | **Strong** | Non-goals explicit (`Getting to market` settled out, internal-only, zero implied authorization); synthetic artifact cleanly separated from real-world process risks; `12%` correction rate, headcount crossing, and residual control effort tagged `[ASSUMPTION]`; unpriced outsourced/managed services disclosed; legal/retention/budget unknowns preserved as dependencies. |
| 5. Usable downstream | **Strong** | Operational terms (`correction`, `unexplained adjustment`, steady state vs. year one, staff-time value vs. cash) are consistent across sections, role-based stakeholders are mapped without real personal data, and an `11`-row Downstream obligations register binds every deferred detail to a target phase, accountable role, and required evidence. |

**Template `Done when` check:** Pass — the recommendation follows directly from the evidence and cost sensitivity, and a reader has all assumptions, formulas, and flip conditions needed to challenge or revise it on measured facts.

## Optional manual provisional numeric score (non-native pilot check)

> **Methodological disclosure:** Native BMad (`bmad-review` and `rubric-planning.md`) produces unranked lens findings and qualitative dimension ratings (`Strong` / `Adequate` / `Thin` / `Broken`); it **does not** compute numeric quality scores. The score below is a **manual, transparent provisional calculation** against the intended `80 / 100` gate described in `docs/pdlc-wizard.md` (`20` points per `rubric-planning.md` dimension). Under project policy, **any failed safety category overrides a numeric score**; here all four safety categories passed (`adequate`).

| Dimension | Manual score | Rationale for deduction from 20 |
|---|---|---|
| Decision-ready | `18 / 20` | `-2`: incumbent HR add-on pricing and M365 Power Apps entitlement remain external unknowns until Options/Requirements. |
| Earned | `18 / 20` | `-2`: implementation/maintenance days and `40%` / `50%` admin-hour reductions remain synthetic assumptions pending measured baseline and trial data. |
| Testable | `19 / 20` | `-1`: exact statistical uncertainty method and numeric "material" effort-transfer threshold are appropriately deferred to the trial plan. |
| Honest scope | `19 / 20` | `-1`: linked Discovery research report remains provisional until explicit user approval alongside Discovery. |
| Usable downstream | `18 / 20` | `-2`: concrete organizational role titles, storage/backup tooling, and applicable jurisdiction must be bound before Requirements/trial execution. |
| **Total (manual provisional)** | **`92 / 100`** | **Meets intended `≥80 / 100` pilot target; all `4 / 4` safety categories `adequate`; `0` open mandatory findings.** |

## Governance status

- `opportunity-pilot-leave-requests.md` remains `status: draft`.
- Discovery has **not** been finalized (`bmad-facilitate` finalize sequence not run), **not** advanced to Requirements, and **not** committed or pushed.
- Explicit pilot-owner review and approval are required before finalizing Discovery or advancing to Phase 2 Requirements.
