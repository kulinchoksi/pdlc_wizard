---
type: phase-handoff
from_phase: 1
from_phase_name: Discovery (analysis)
to_phase: 2
to_phase_name: Requirements
initiative: initiative-pilot-native-bmad
handoff_date: 2026-12-16
status: ready-for-requirements-intake
---

# Phase 1 → Phase 2 Requirements Handoff (Synthetic Pilot)

## 1. Canonical Input Artifacts (Read by Reference — Do Not Duplicate)

| Artifact | Status & Authority | Path & Verified SHA-256 |
|---|---|---|
| Finalized Opportunity | `status: final`; explicitly approved Discovery direction | [`opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md`](opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md) (`CDCBE8657762303C6C18AE6F8F2441F15184539C55E445E70C36E6DE91CC458E`) |
| Discovery Approval & Pilot Record | Explicit pilot-owner approval + `90/100` provisional external score + `4/4` safety `adequate` | [`reviews/phase-1-discovery-approval-2026-12-16.md`](reviews/phase-1-discovery-approval-2026-12-16.md) |
| Research Report | `status: complete`; approved as **provisional, evidence-bounded** supporting evidence (vendor claims unverified) | [`research-leave-management-alternatives/research-leave-management-alternatives.md`](research-leave-management-alternatives/research-leave-management-alternatives.md) (`AA8D980EE4195B723750C92F60C93B3C576B919C6B3023BD61E2F517F05968C0`) |
| Claims Ledger | `56` entries (`22` tracked claims: `13` unverified, `9` verified); append-only evidence base | [`research-leave-management-alternatives/claims.md`](research-leave-management-alternatives/claims.md) (`37064262D9EC2492740AD96998E508AC34DFFED00A9385703D62352151BDA9D3`) |
| Review & Disposition Chain | Independent `r1`–`r4` reviews + consolidated dispositions (`6/6` bounded corrections closed) | [`reviews/phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r4.md`](reviews/phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r4.md) (`4366740C42A8221212296D8B9BF5220A4AC97F2D81489A99D268259E603DF2D1`) |

## 2. Settled Discovery Direction & Non-Goals

- **Provisional Discovery direction:** Request written authorization to validate the `4`-to-`8`-week baseline and pilot a time-boxed (`≈8–9` month end-to-end) controlled process-only leave-administration change first; **no-go on purchasing or building software now**.
- **Settled scope boundaries & non-goals:**
  - Internal-only synthetic pilot (`120` employees, `960` requests/yr, `400 h/yr` HR premise); no external product release or revenue metric (`Getting to market` settled out and stripped at finalization).
  - Selected primary affected stakeholder is HR administration staff; existing manager and employee administrative effort is unmeasured rather than established absent and must not increase through burden shifting.
  - Zero real employee data, confidential records, or live services may enter pilot artifacts or unapproved baseline logs.
  - **Approval constraints:** Discovery approval authorizes finalization and this Requirements handoff only. It does **not** independently validate vendor claims or authorize real-data processing, software purchasing, custom development, process implementation, or spending money.

## 3. Preserved Standing Assumptions (Unmeasured / Synthetic Until Validated)

All `[ASSUMPTION]` items in [`opportunity-pilot-leave-requests.md`](opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md) carry forward untrusted as facts until verified:

- Synthetic baseline inputs (`120` employees, `8` requests/employee/yr, `25` min/request, `400 h/yr`, `46` working weeks, `1,600` FTE h/yr, `€45/h` fully loaded staff-time cost = `€18,000` staff-time value — **not** cash savings).
- `12%` diagnostic correction rate (`≈115/yr`, `≈10/mo`) and operational definition of `correction`.
- Why-now headcount growth and `~100 h/yr` + `<3 corrections/mo` threshold crossing (`~30`-employee implication).
- Model cost rates (`€600/person-day`, `20%` annual maintenance, `€1 = US$1.08` synthetic FX, `40%` process-only reduction with control work inside `240 h` residual, `50%` software reduction, `€1,800 + €360/yr` non-budget estimate).
- Operating rules tagged as assumptions (`10`-working-day decision turnaround, `1`-working-day leaver revocation, role titles/authorities, and synthetic trial measurement definitions).
- Unverified external facts: incumbent leave-module availability/quote (currently unused), Microsoft 365 Power Apps entitlement for `120` users, vendor setup/migration fees, and IT capacity.

## 4. Preserved Downstream Obligations (`11 / 11` from Discovery Register)

Requirements (and subsequent Design/trial planning/Options) must explicitly carry and bind all `11` rows from [`opportunity-pilot-leave-requests.md#downstream-obligations-register`](opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md#downstream-obligations-register):

1. **Personal-data lawful basis, minimization, special-category leave-type granularity/coarsening, retention/deletion, subject access, redaction, consultation** — due Requirements, before baseline or any real data (Data-protection/legal owner with HR lead; evidence: written sign-off or assessment).
2. **Cut-over and opening-balance reconciliation to source, pre-conversion snapshot and sign-off** — due Design/trial plan, before controlled-record go-live after baseline validation (HR process owner with HR lead; IT/tenant owner; evidence: reconciled opening balances and signed cut-over check).
3. **Access role model, permission matrix, revocation workflow, access logging** — due Requirements/Design: measurement-log access before baseline; controlled-record access before trial go-live (IT/tenant owner with HR lead; evidence: approved role model and pre-baseline / pre-trial access tests).
4. **Backup, restore test, version-history retention, year-end snapshot, rollback runbook** — due Requirements/Design: evidence-storage backup/restore before baseline; controlled-record backup/restore and rollback runbook before trial go-live (IT/tenant owner with HR lead; evidence: documented restore tests and runbook).
5. **Cash/staff-time authority, trial cap, budget tracking** — due Trial plan, before baseline or any spend (Budget owner with Finance; evidence: written approval and actual cost record).
6. **SLA text, maximum working-day duration and approval** (plus post-baseline/pre-trial tighten-or-guardrail reassessment if baseline `≥95%`) — due before baseline (HR lead; evidence: signed SLA).
7. **Independent re-time sample, uncertainty/seasonality method, secondary effort/adoption measures, component diagnostics** — due Trial plan (HR process owner with Finance/independent validator; evidence: signed measurement procedure and sample results).
8. **Evidence custody, storage location and retention period** — due Requirements/trial plan, before baseline or any real data (HR lead with data-protection/legal owner; evidence: custody and retention record).
9. **Incumbent leave-module quote, Microsoft 365/Power Apps entitlement, vendor setup/migration quotes, IT capacity** — due Options/Requirements, before any software decision (Budget owner, HR lead, IT/tenant owner; evidence: written quotes, license confirmation, named IT time).
10. **Outsourced/managed leave services evaluation** — due Options (HR lead with budget owner; evidence: Options assessment).
11. **Trial authorization and end-of-trial decision record** (`≈8–9` month time-box, governing distinction between normalized per-request efficiency and actual annualized hours/staff-time value, zero-denominator SLA `INCONCLUSIVE` rule, and non-`PASS` effort-transfer block) — due before trial and at `6`-month report (HR lead with Finance and budget owner; evidence: written authorization and decision note).

## 5. Native BMad Phase 2 Routing & Next Action

- **Native Requirements specialist:** **John — Product Manager** (`bmad-agent-pm`), per `docs/pdlc-wizard.md`, `routing.toml`, and `bmad-agent-pm/SKILL.md`.
- **Applicable native workflow:** **`bmad-facilitate`** (invoked by `bmad-agent-pm` in `create` mode from a **fresh chat** per `routing.toml` and `bmad` Close-time lookup rules, targeting container `initiative-pilot-native-bmad`).
- **Recommended native artifact template:**
  - **Primary (container-aligned):** **`prd` ("Initiative PRD")** — matches the active `initiative-pilot-native-bmad` container (`tickets.py status`: `container_type: initiative`, `has_spec: false`) to establish `OKR-N`, binary `INV-N` invariants (covering safety, traceability, zero-unexplained-adjustments, non-transfer of effort, and budget/approval gates), `CAP-N` Capabilities Matrix, and the Epic map (`forbid_id_prefixes: [FR, REQ]` at Initiative altitude; atomic EARS `E0X-REQ-xx` clauses then refine in child `prd-epic` runs).
  - **Scoped alternative:** **`prd-epic` ("Epic PRD")** if you explicitly choose to treat the controlled process-only leave capability as a single standalone capability (`REQ-NN` / `E0X-REQ-xx` in EARS syntax directly, skipping multi-epic spine overhead), or **`srs`** only if treated as a formal regulated/contracted baseline. (`experiment` may optionally accompany trial operationalization later.)
- **Proposed next action:** Start a **fresh chat** and invoke **John (`bmad-agent-pm`)** referencing this handoff and `opportunity-pilot-leave-requests.md` (`status: final`) to confirm the Phase 2 Requirements scope/template (`Initiative PRD` vs. single-capability `Epic PRD`) before drafting Requirements.
