# Architecture decision records (system-wide)

One file per decision, named `adr-<decision-slug>.md`, recording the context, the
decision, why it was chosen, and the governed `REQ` / `INV` IDs. `bmad-retrospective`
proposes these when a decision is hard to reverse, surprising without context, and the
result of a real trade-off. Epic-scope decisions stay beside their epic in
`_bmad-output/`.

A changed decision gets a new record that supersedes the earlier one; the earlier
record is not rewritten beyond its status.

Specifications do not belong here. Canonical specifications, tickets and planning
evidence live in `_bmad-output/`; `docs/` holds vision, repository policy and
decision records only.
