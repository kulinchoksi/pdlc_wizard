# Digest — incumbent HR/payroll leave add-on path (round 1, assistant 2)

Session: ses_d82583184ffd23duotleNB97ZX · returned 2026-12-16 · dimension: adding leave to an existing HR/payroll system
All sources are vendor pricing or product pages retrieved 2026-12-16; undated beyond a 2026
copyright footer. Every price is a vendor claim; the only derived number is arithmetic.

| # | Claim | Source | Confidence | Class |
|---|---|---|---|---|
| 1 | BambooHR includes Time-Off Management (requests, accruals, approvals, calendar, unlimited custom policies) in base **Core**, not as a paid add-on | bamboohr.com/pricing | high | vendor-claim |
| 2 | BambooHR Core **$10.25 USD/employee/mo** (Pro $17.50, Elite $25.00); plan cards show rounded $10/$17/$25 — page is internally inconsistent | bamboohr.com/pricing | medium | vendor-claim |
| 3 | BambooHR charges flat below 25 employees; above 25 strictly per-employee | bamboohr.com/pricing | high | vendor-claim |
| 4 | At 120 employees BambooHR Core ≈ $1,230/mo ≈ **$14,760/yr** before discounts (arithmetic, not a quote) | derived | low | estimate |
| 5 | BambooHR Time & Attendance (shifts, breaks, overtime, kiosk) is a separate add-on from time off | bamboohr.com/pricing | high | vendor-claim |
| 6 | BambooHR Payroll and Benefits Admin are add-ons; 15% bundle discount | bamboohr.com/pricing | high | vendor-claim |
| 7 | BambooHR advertises "Additional 30 Days of Implementation for Elite Features" and 2 admin-training sessions/yr in Elite; no base implementation duration published | bamboohr.com/pricing | medium | vendor-claim |
| 8 | Factorial sells à la carte modules on a Core base, quoted per selection | factorialhr.com/pricing | high | vendor-claim |
| 9 | Factorial headline "$8 per month, per user" is a starting price only; no per-module price published, including Time Off | factorialhr.com/pricing | high | vendor-claim |
| 10 | Factorial Time Off is a purchasable module, not base | factorialhr.com/pricing | high | vendor-claim |
| 11 | SAP HCM is modular and publishes no price, quote only | sap.com/products/hcm/pricing.html | high | vendor-claim |
| 12 | SAP names Base and Premium HCM plans without contents or prices | sap.com/products/hcm/pricing.html | medium | vendor-claim |
| 13 | ADP Workforce Now sold as Select / Plus / Premium packages, no published prices | adp.com | high | vendor-claim |
| 14 | ADP time-tracking/attendance first appears at Premium | adp.com | high | vendor-claim |
| 15 | ADP declines to state implementation duration: "varies depending on an organization's size and complexity" | adp.com | high | vendor-claim |
| 16 | ADP describes a dedicated implementation team and a separate post-go-live optimisation service | adp.com | medium | vendor-claim |

## Structural finding (assistant's deduction, not a vendor statement)

None of the four vendors exposes leave as a bolt-on to somebody else's HR/payroll system. Leave is
either in the vendor's own base tier (BambooHR Core) or a module of its own suite (Factorial, SAP,
ADP). So "extend the incumbent" is really either (a) a tier/module upgrade inside the same platform
— cheap, or (b) adding a second HRIS alongside a payroll system that has no leave — which is closer
to buying a dedicated tool than to extending anything. This distinction drives the buy-vs-build
framing.

## Leads

- Personio: pricing page returned HTTP 429 three times — tier structure unverified.
- Sage HR: pricing URL returned 404 — unverified.
- Microsoft Dynamics 365 Human Resources: most likely to publish a public per-user price including
  leave/absence; not attempted within budget.
- HiBob, Workday: expected quote-only, not attempted.
- Vendor implementation docs as a class may document migration work even where no duration is published.
- Question for round 2: is leave balance history importable, and does leave feed payroll directly or via report?

## Not found

- Personio pricing; Sage HR pricing; HiBob/Workday/SAP module-level pricing.
- Any published dollar price for a leave module or implementation from Factorial, SAP or ADP.
- Any published implementation duration for a ~120-employee organization.
- Publicly priced data migration, configuration, payroll integration or admin training.
- Evidence on accrual-balance history migration.
- Publication dates: all undated beyond a 2026 copyright footer.
