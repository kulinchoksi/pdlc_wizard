---
type: review
phase: 1
phase_name: Discovery (analysis)
review_round: r4
review_scope: targeted confirmation of bounded external-evaluation corrections F1–F6, safety coverage and non-regression
artifact: ../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md
artifact_revision: sha256:1ABFCE3E91991D2EF9F59D99513912C5E733BF9E625C85C7305420DA143AD3E4
research_report: ../research-leave-management-alternatives/research-leave-management-alternatives.md
research_report_revision: sha256:AA8D980EE4195B723750C92F60C93B3C576B919C6B3023BD61E2F517F05968C0
claims_ledger: ../research-leave-management-alternatives/claims.md
claims_ledger_revision: sha256:37064262D9EC2492740AD96998E508AC34DFFED00A9385703D62352151BDA9D3
research_briefing: ../research-leave-management-alternatives/research-briefing.html
research_briefing_revision: sha256:6A5FD676238E9804E8E0737D440DF23C891F3D0E11A100B0F4CB39FD11D531E8
dispositions: phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md
dispositions_revision: sha256:F7D5BD2826ADAAE2063755978EE750BFE11106C971C9C79E8F108A2F5D2CCD9F
preserved_prior_reviews:
  - phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md (sha256:333DA8D6CB3CC231C7E3136E4EE5A348870CAC97D38A388BF07278CB6EE86BDC, 35053 bytes)
  - phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r2.md (sha256:3B8DD08BC8196260663FB10E82E9E38FB7756053F255CFC3839714D3926C3EFB, 12337 bytes)
  - phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r3.md (sha256:1929DD4D21B2A8E716DF07BA35F3D36DADE185587C77DE255CB4CCDF067015C8, 17126 bytes)
reviewed: 2026-12-16
reviewer: one fresh-context bmad-review subagent (applying native adversarial and edge-case-hunter lenses)
status: verified-closed — awaiting explicit pilot-owner approval before finalize or advancement
verdict: ready_for_discovery_approval
---

# Independent Discovery targeted confirmation r4 — Bounded corrections F1–F6

## Context and method

- **Trigger:** Direct pilot-owner and external-evaluator inspection of the five Discovery and research artifacts (external provisional manual assessment `84/100`, all four safety categories adequate at Discovery level, Discovery direction accepted in principle, formal Discovery approval withheld pending six bounded corrections `F1–F6`).
- **Scope constraints enforced:** No additional market research; no unrestricted review cycle; no expansion of the Opportunity with detailed trial, Requirements, or Design procedures; no shortening or structural rewriting of existing artifacts; append-only preservation of historical ledger entries (`claims.md` lines `1–57`); byte-for-byte preservation of prior `r1`, `r2`, and `r3` review records.
- **Independent reviewer:** One fresh-context subagent (`ses_d809623bfffezP8af29ZWlsx5Q`) read native `bmad-review` `lens-adversarial.md` and `lens-edge-case-hunter.md`, verified all artifact SHA-256 hashes and preserved review byte counts via shell, audited `F1–F6` across the Opportunity, research report, claims ledger, HTML briefing, and dispositions file, re-checked all four mandatory safety categories, and checked for material regressions.

## Final artifact hashes verified

| Artifact | Path | Bytes | SHA-256 |
|---|---|---|---|
| Opportunity (`status: draft`) | `../opportunity-pilot-leave-requests/opportunity-pilot-leave-requests.md` | `61,512` | `1ABFCE3E91991D2EF9F59D99513912C5E733BF9E625C85C7305420DA143AD3E4` |
| Research report (`status: complete` — provisional) | `../research-leave-management-alternatives/research-leave-management-alternatives.md` | `34,380` | `AA8D980EE4195B723750C92F60C93B3C576B919C6B3023BD61E2F517F05968C0` |
| Claims ledger (`56` entries) | `../research-leave-management-alternatives/claims.md` | `12,452` | `37064262D9EC2492740AD96998E508AC34DFFED00A9385703D62352151BDA9D3` |
| HTML briefing (refreshed) | `../research-leave-management-alternatives/research-briefing.html` | `64,170` | `6A5FD676238E9804E8E0737D440DF23C891F3D0E11A100B0F4CB39FD11D531E8` |
| Finding dispositions (`r1`–`r4`) | `phase-1-opportunity-pilot-leave-requests-dispositions-2026-12-16.md` | `38,749` | `F7D5BD2826ADAAE2063755978EE750BFE11106C971C9C79E8F108A2F5D2CCD9F` |
| Original `r1` review (unchanged) | `phase-1-opportunity-pilot-leave-requests-review-2026-12-16.md` | `35,053` | `333DA8D6CB3CC231C7E3136E4EE5A348870CAC97D38A388BF07278CB6EE86BDC` |
| Intermediate `r2` review (unchanged) | `phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r2.md` | `12,337` | `3B8DD08BC8196260663FB10E82E9E38FB7756053F255CFC3839714D3926C3EFB` |
| Confirmation `r3` review (unchanged) | `phase-1-opportunity-pilot-leave-requests-review-2026-12-16-r3.md` | `17,126` | `1929DD4D21B2A8E716DF07BA35F3D36DADE185587C77DE255CB4CCDF067015C8` |

## Independent verification of bounded corrections F1–F6

| ID | Target | Reviewer status | Independent verification summary |
|---|---|---|---|
| **F1** | Measurement consistency | `closed` | Opportunity (`Success measures` lines `309–312`, `338`, `341`, `343–359`, `407–413`; `Recommendation` lines `605–610`) explicitly separates **normalized administrative effort per request** (`1 − [follow-up total min/request ÷ baseline total min/request]`, governing the primary trial `≥40%` PASS / `<20%` FAIL / `20% to <40%` INCONCLUSIVE verdict) from **actual annualized total administrative hours** (`measured hours × 46 ÷ measured weeks`) and **staff-time value** (`annualized hours × €45`, governing the pre-trial `~100 h/yr` no-build threshold, steady-state cost target `€360 + H × 0.60 × €45`, validated no-build baseline `H × €45`, and later Options/break-even). Cost rules restrict algebraic equivalence to constant request volume, `€360` maintenance, and `€0` cash; no unapproved business assumptions were added. |
| **F2** | SLA zero-denominator / `N/A` outcome | `closed` | Opportunity (`Success measures` lines `340`, `402–419`; `Recommendation` lines `609–614`) scopes `N/A` strictly to zero-approval single-month snapshots and specifies that a zero-denominator or `N/A` 6-month SLA deciding window never satisfies or waives SLA, producing an `INCONCLUSIVE` SLA and overall trial classification unless sufficient alternative evidence (such as an explicitly agreed written observation extension by HR lead with Finance and budget owner) is established. |
| **F3** | Research cost table, bespoke ranking & incumbent alignment | `closed` | Research report (`Exec summary`, `Scope`, `Section 5`, `Section 6`), `research-briefing.html`, and Opportunity (`Alternatives`) add the Power Apps Premium scenario row (`$28,800 → €26,670` subscription, `€7,200` impl, `€3,000` integration, `€1,440` maint, `€9,000` residual → `€47,310` Year 1 / `€37,110` steady state) and `€26,670 ← $28,800` check; rank bespoke Year-1 cost (`€33,600`) third-highest behind Premium (`€47,310`) and AppSheet Core/per-app (`€33,970`); and consistently state that no leave module is currently used on the incumbent HR/payroll platform and module-upgrade availability/price remain unknown. |
| **F4** | Claims ledger scoping, source reconciliation & approval boundary | `closed` | `claims.md` preserves historical lines `1–57` intact and appends lines `58–64` via `recon_kit.py log`: reconciles ADP `src=[8]` (`.../products/adp-workforce-now.aspx`) and two-URL `src=[13]` (Zotrack `2026-01-24` + Peepel `2026-10-06`) plus `ref=[13]` secondary `unverified` claim; restricts the build-cost absence finding to the `20` retrieved references (`21` URLs) at `~120`-employee production scale (noting `[14]` lab and `[15]` BLS data); records the Premium/bespoke ranking alignment; and clarifies that `status=complete` and reviewer acceptance do not constitute explicit pilot-owner approval (mirrored in Research Scope and HTML briefing footer). |
| **F5** | Stakeholder wording | `closed` | Opportunity (`Problem`, `Who has it`), Research (`Scope`), and `research-briefing.html` (`Scope`) clarify that HR administration staff is the selected primary affected stakeholder, while existing line-manager and employee administrative effort is unmeasured rather than established to be absent, with secondary baseline/follow-up measures guarding against burden shifting. |
| **F6** | Staleness map consistency for `[13]` | `closed` | Research (`Section 11`) and `research-briefing.html` (`Section 11`) classify `[13]` solely as current within its 12-month secondary vendor-blog window (`2027-01-24` Zotrack; `2027-10-06` Peepel), leaving only `[14]` (`2026-10`), `[17]` (`2024-05`), `[19]` (`2026-04`), and `[12]` (`2017-02`) as past their freshness windows on `2026-12-16`. |

## Safety coverage, mechanical checks and regression verdict

- **Four mandatory safety categories:** `Data loss: adequate`, `Money: adequate`, `Personal data: adequate`, `Access control: adequate` — unchanged Discovery-appropriate depth (explicit synthetic-vs-real distinction, staged pre-baseline and pre-go-live gates, role accountability, decision constraints, and `11`-row Downstream obligations register; zero invented permission matrices, backup configurations, legal/retention rules, or budget policies).
- **Mechanical validations:**
  - `progress.py`: `10/10` settled, `0` open, `0` missing/extra headings (`next_phase: finalize`, not executed).
  - `spec_lint.py` (Opportunity + Research report): `0` findings across `2` files.
  - `recon_kit.py citations`: `ok: true` (`markers` `1..20`, `appendix_rows` `1..20`, `0` dangling/orphaned/duplicate).
  - `recon_kit.py tally`: `56` entries (`22` tracked claims: `13` unverified, `9` verified).
  - `recon_kit.py escape-sources`: `20` rows, `0` invalid URLs, `0` duplicates, clean UTF-8 embedded in `research-briefing.html`.
- **Material regressions:** `0` found (`material_regressions: []`).
- **Final `r4` verdict:** **`ready_for_discovery_approval`** (Discovery remains `status: draft`, unfinalized, not advanced to Requirements, and uncommitted pending explicit pilot-owner approval).
