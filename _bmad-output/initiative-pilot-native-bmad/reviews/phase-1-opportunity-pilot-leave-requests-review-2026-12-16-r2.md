---
type: review
phase: 1
phase_name: Discovery (analysis)
review_round: r2
artifact: ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
artifact_revision: sha256:886756095DEE0ABF271A86C95BF38AD997E0260FEF6815AEFA605B55A1F1908F
original_review: phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md
dispositions: phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md
reviewed: 2026-12-16
reviewers: two fresh-context bmad-review subagents (adversarial; edge-case-hunter)
status: conditional — r2 new findings corrected in a subsequent revision; r3 confirmation pending
verdict: conditional
---

# Independent Discovery re-review r2 — Opportunity remediation verification

## Scope and method

- **Artifact reviewed:** `../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md`
  at SHA-256 `886756095DEE0ABF271A86C95BF38AD997E0260FEF6815AEFA605B55A1F1908F`. Both reviewers
  independently verified that hash with a shell hash command.
- **Original review preserved:** `phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md`
  remains unchanged at 35,053 bytes.
- **Dispositions checked:** `phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md`
  covers CR-1..4, MJ-1..13, OP-1..7 and the rejected A5 tolerance; both reviewers checked the
  artifacts against the unchanged original review and research report, not only the dispositions.
- **Reviewers:** two new fresh-context subagents, neither of which had seen the remediation chat.
  They ran native `bmad-review` lenses `adversarial` and `edge-case-hunter`; neither edited files,
  invoked skills or spawned subagents.
- **Native limitations:** `bmad-review` emits findings without severity/ranking and has no
  closure-verification or safety-assessment script. This report records the invoking workflow's
  synthesis and the two reviewers' independent closure and safety verdicts. No custom skill,
  script, lens or quality gate was added; no finalize, advancement, commit or push occurred.

## Reviewer verdicts at revision 88675609...

| Reviewer | Verdict | CR-1..4 | MJ-1..13 | New findings |
|---|---|---|---|---|
| Adversarial | conditional | all closed | all closed | 15 (targeted corrections; no re-architecture) |
| Edge-case-hunter | conditional | all closed | MJ-1 and MJ-5 partially closed; other 11 closed | 8 (boundary rules, no safety gaps) |

Both reviewers independently concluded the document is substantively suitable for the pilot
owner's finalize decision, but not yet clean because of targeted new issues introduced or exposed
by the expanded remediation. All 27 original edge findings (E1–E27) were verified handled. All
OP-1..7 and the A5-rejection were verified closed. No reviewer found any authorization implied,
invented legal/retention/budget rule, or custom mechanism.

## Safety-category assessment (independent reviewer results)

| Category | Adversarial | Edge-case-hunter | Residual dependencies |
|---|---|---|---|
| Data loss | adequate objectives/roles/register; gap: missing cut-over/opening-balance reconciliation | adequate | Backup config/restore test, rollback runbook, cut-over opening-balance reconciliation and sign-off before any real data (IT/tenant owner + HR lead). |
| Money | adequate; noted unbounded failure/rollback cost and tension with Why-us wording | adequate | Actual budget cap and approval threshold, written approval and cost tracking (budget owner + Finance); failure/rollback spend needs explicit approval. |
| Personal data | adequate; noted missing baseline-window gate and leave-type granularity rule | adequate | Written lawful-basis, retention/deletion, special-category granularity/coarsening, consultation determination before baseline/real data (data-protection/legal owner). |
| Access control | adequate; noted validator independence from decision-maker | adequate | Role model, permission matrix, JML revocation workflow, access review/logging and pre-baseline access test (IT/tenant owner + HR lead). |

## Mandatory closure verification

| ID | Adversarial | Edge-case-hunter | Consolidated note |
|---|---|---|---|
| CR-1 | closed | closed | Personal data risk/objectives/roles/dependencies/register present; r2 new findings on baseline gate and granularity corrected in next revision. |
| CR-2 | closed | closed | Access control role model, segregation, revocation and logging present; permission matrix deferred. |
| CR-3 | closed | closed | Data loss controls present; r2 new finding on cut-over/opening balances corrected in next revision. |
| CR-4 | closed | closed | Money/cash authority and Premium exposure present; actual budget policy stays dependency. |
| MJ-1 | closed | partially closed | Condition break-even and 50% assumption added; edge found low-code/incumbent/bespoke rows missing 50% label corrected in next revision. |
| MJ-2 | closed | closed | Formula bound to validated baseline, precedence and year-one handling present. |
| MJ-3 | closed | closed | SLA approval, baseline, denominator, aggregation and change restart present; r2 boundary rules corrected next revision. |
| MJ-4 | closed | closed | Independent validation, periodic work, seasonality/uncertainty present; r2 refinements corrected next revision. |
| MJ-5 | closed | partially closed | Window/missing/stabilization/outcome rules present; edge found contradiction when only the 3-month checkpoint is missing corrected next revision. |
| MJ-6 | closed | closed | 12% tagged synthetic, correction defined, arithmetic checked. |
| MJ-7 | closed | closed | Annualization and four-case truth table present; edge found extended-baseline divisor error corrected next revision. |
| MJ-8 | closed | closed | Multiple bases, Premium low-code, pass-through control-effort assumption, outsourced note present. |
| MJ-9 | closed | closed | Why-now assumption tagged; baseline confirmation stated. |
| MJ-10 | closed | closed | Zero-unexplained-adjustments retained, defined, adjudicator and missed reconciliation fail stated. |
| MJ-11 | closed | closed | Authorization reframed as request, roles/record/decision gate stated; timing detail added next revision. |
| MJ-12 | closed | closed | Role-based stakeholder rights present. |
| MJ-13 | closed | closed | Custodian, storage, retention dependency and inconclusive-on-loss stated. |

**Optional findings and rejection:** OP-1..OP-7 verified closed by adversarial; A5-rejection verified
closed (zero unexplained adjustments retained, no tolerance). Edge-case review found all 27
original edge cases handled.

**Arithmetic independently rechecked (both reviewers):** 960 requests; 400 h; 8.7 h/week; 0.25
FTE; €18,000; 960×12%=115.2/yr≈10/month; 46/4 annualization; cost target €7,110/€11,160/€16,560 at
250/400/600 h; 0/20/40% process-only €18,360/€14,760/€11,160; ≈2% no-build match; dedicated
€12,030–€14,250 steady and €15,630–€17,850 year one; break-even 54.8/58.5/67.2% at 40% and
34.8/38.5/47.2% at 20% (400 h premise); low-code €10,440/€20,640; AppSheet/per-app €23,770/€33,970;
Premium €37,110/€47,310 (≈€26,670 subscription); bespoke €12,600/€33,600; BambooHR
€23,870/€32,870; subscription/steady multiples 2.8–5.1× and 1.7–2.0×; ≈30-employee crossing.

## R2 new findings (raw, before post-r2 corrections)

### Adversarial new findings (15)

1. **SLA denominator tension** — metric says "decided" but overdue-open requests count as misses; denominator undefined. Guard: define numerator/denominator as window-end count once; monthly snapshots informational; zero denominator N/A.
2. **Break-even percentages not transferable** — 55–67% and ≈35–47% depend on absolute baseline; at 600 h they are ≈49.9–58.1% and ≈29.9–38.1%. Guard: state 400 h premise only and re-derive from validated H.
3. **Bespoke ranking stale** — "second-highest year-one cost" ignores Premium low-code ≈€47,310. Guard: third-highest once Premium included.
4. **PASS path undefined** — only FAIL/inconclusive have owners/next steps. Guard: on PASS HR lead with Finance and budget owner record adopt/continue/Options within 10 working days; no purchase authorized.
5. **Effort-transfer trigger cannot block PASS** — material increase or falling adoption only triggers investigation. Guard: treat as at best inconclusive/not PASS, with owner and deadline.
6. **Process change restart asymmetry** — changes at 3 months logged not restarted; SLA restart leaves aggregate undefined. Guard: restart affected window or defer; extend/inconclusive if SLA restart shorter than six months.
7. **Baseline real-data gate** — baseline log holds real request data but prerequisites only stated for "trial". Guard: state prerequisites before baseline starts.
8. **Cut-over/opening balance missing** — ongoing backup/restore controls but no one-time conversion control. Guard: reconcile opening balances to source, sign off, retain pre-conversion snapshot.
9. **Validator independence** — HR lead may validate and also decide PASS/FAIL. Guard: validator must not decide that window's verdict; Finance validates when HR lead decides.
10. **Cost criterion algebraically restates hours** — cost PASS/FAIL equals hours result under €0 cash/€360 maintenance. Guard: state redundancy and require actual maintenance/cash recorded against assumptions.
11. **Double-count risk** — "reconciliation" in both per-request and periodic logs. Guard: define boundary, validator checks totals/no duplicates.
12. **Time-box undefined** — "time-boxed" trial ending at 6-month window has no duration/end date. Guard: state ≈8–9 months and end date; re-run extension needs written confirmation.
13. **Baseline representativeness** — annualization assumes representative four weeks; follow-up has seasonality rule but baseline does not. Guard: normal working weeks or representativeness adjustment.
14. **Special-category leave granularity** — minimisation permits leave type with no granularity/coarsening rule. Guard: minimum granularity, coarsen/restrict special-category types.
15. **SLA baseline-already-met branch dangling** — "reassess SLA" has no owner/deadline/effect. Guard: HR lead reassesses before baseline; tighten or record guardrail metric; failure still fails.

### Edge-case-hunter new findings (8)

1. **Extended baseline annualization** — up to 8-week baseline still divided by 4. Guard: use `46 ÷ measured weeks`.
2. **Missing 3-month checkpoint** — unqualified "missing window" rule contradicts 6-month-decides. Guard: checkpoint missing = investigation only; only missing/invalid 6-month window is overall inconclusive.
3. **Request volume differs between windows** — aggregation formula ambiguous. Guard: fixed formula using per-request minutes with periodic work normalized to request count.
4. **Annual/periodic tasks skew one window** — periodic work may land in only one window. Guard: record separately and annualize/compare by category; annual-only task cannot alone decide a four-week window.
5. **SLA counting across monthly boundaries** — open-past-SLA request later decided or withdrawn. Guard: count once at window end by status; monthly snapshots never summed.
6. **SLA restart shorter than 6 months** — criterion could be partial or unevaluable. Guard: restarted window <6 months = inconclusive or extend trial.
7. **Low-code 50% assumption missing** — €10,440 vs €11,160 compares 50% with 40%. Guard: label assumption; at 40% low-code ≈€12,240 and not cheaper.
8. **Adoption baseline undefined** — new route does not exist at baseline. Guard: baseline adoption N/A; measure at 3 months; decline to 6 months or below minimum not a PASS.

## Post-r2 remediation and next step

The 23 r2 new findings (including the MJ-1 and MJ-5 residual boundary gaps) were corrected in
revision `63D87DBEB1B6C1DA80FB8D7079B1B8095DBC24DC4517103F8BDAEC21448F443E`; per-finding
dispositions with locations, supporting evidence and residual obligations are recorded in
`phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md`. A fresh-context r3
confirmation review of that final revision is recorded separately as
`phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r3.md`. Discovery remains unfinalized
and no trial, purchase, build, commit or push is authorized.
