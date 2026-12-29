# Owner review standard

Use the same criteria before drafting and during review. Adapt examples to
the domain. Record any agreed variation in initiative Notes before scoring.

| Criterion | Points | What earns full credit |
|---|---:|---|
| Phase result | 25 | The phase question below is answered with evidence, alternatives and explicit limits. |
| Coverage | 20 | Material user outcomes, exclusions and failure cases are accounted for. |
| Continuity | 15 | Sources, stable IDs, prior decisions, obligations and changes agree. |
| Verification | 20 | Success and failure can be distinguished with observable checks. |
| Safety | 20 | Each applicable control is supported at this phase, including named later checks. |

Award zero for absent or contradicted support, partial credit in proportion to
the verified coverage, full credit for the stated standard. Give a short reason
for each deduction. The total is an advisory sum out of 100.

| Phase | Decision and example of a consequential challenge |
|---|---|
| Discovery | Is the problem worth pursuing? Can the baseline or a no-action test disprove it? |
| Requirements | Is every necessary behavior testable? Try simultaneous requests, incorrect permissions and exact time boundaries. |
| Options | Does the choice follow from the agreed criteria? Check all five paths, exclusions, cost assumptions and a credible no-build alternative. |
| Design | Can interfaces, UX and controls honor the selected path under failure, retry or conflicting updates? |
| Planning | Can the first slice deliver a verifiable outcome? Trace mandatory needs to acceptance and tests, exposing gaps and dependencies. |

Assess **recovery**, **money**, **privacy** and **access** separately, five
points each. Cite evidence and explain pass, fail or justified non-applicability.
An unknown mandatory control for the current decision is a hold. A later test
can be deferred only if safe now, with owner, deadline or checkpoint and proof
needed. Never treat missing future evidence as a demonstrated control.

Recommend approval only at **80/100 or higher**, with current evidence,
no material blocker, all four safety checks satisfied or justified as
inapplicable. Advancement requires independent acceptance and an explicit
owner decision. The pilot has no automated enforcement.

## Presenting choices during consultation, drafting and review

For multiple-choice questions, prefer the host's native interactive question
tool when available. Write the question and each option in plain language
so the owner can choose without looking up a code. Put supporting links
in nearby chat if the tool shows only text. Offer only eligible choices
and allow a custom answer.
When evidence supports a recommendation, label it and briefly explain why.
If the tool is unavailable or cannot express the choices, use numbered
questions with lettered options in chat. Never preselect approval. Leave
cancelled, skipped or unanswered questions undecided.
