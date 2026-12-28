# Native PDLC customization register

Scope is the current synthetic workflow. Baseline for U8–U9 is BMad 7.2.1
and TEA 4.10.3. See the repository pin in [README](../../README.md).
The historical scripted pilots are separate and remain available for regression.

| Project file | Native mechanism and reason | Upgrade check |
|---|---|---|
| [Team menu](../../_bmad/custom/rules.toml) | Append one PDLC entry to Mary, John, Winston, Sally and Sofia. Native role menus alone lack the project boundaries. | Resolve each menu once and compare shipped entries. |
| [Work](../native/work.md) and [status](../native/status.md) | Use native Notes, sources, Finalize, REPLAN and tickets. A final document or ready ticket cannot show consent for a changed decision. | Replay a hypothetical reversal, stale approval and interrupted Notes sync. |
| [Rubric](../native/rubric.md) and [review](../native/review.md) | Keep native review lenses and separate the human disposition, score and safety judgments. | Check lens resolution, exclusions, explicit ratification, score and owner boundaries. |
| [Sofia team checks](../../_bmad/custom/bmad-agent-po.toml) | Append Ticket, Set and Tree checks through workflow.checks. Native trace sees declared IDs and cannot infer omitted source needs or same-ID semantic drift. | Render VALIDATE with the installed renderer. Verify native checks remain and project checks appear once each. |
| [Handoff](../native/handoff.md) | Reuse Sally's templates and TEA risk, coverage and non-functional guidance. Match depth to risk and distinguish readiness from execution. | Merge all three UX templates, inspect checklist headings and confirm output scope. |
| [Desk](../native/desk.md) and [Stockroom](../fixtures/stockroom.md) | Synthetic inputs. Stockroom simulates upstream approval for Design only. | Keep owner decisions separate from fixtures. |
| [Knowledge guidance](../native/knowledge.md) and [Stockroom topics](../../_bmad/custom/knowledge/) | Native team topics and knowledge.py search. Read the original OKF Markdown and primary evidence because previews omit lifecycle and source metadata. Reviewers check only cited inputs. | Check all five roles, source revisions, stale results and the [Desktop trial](u6-knowledge.md). |
| [Architecture guidance](../native/architecture.md) and [synthetic model](../fixtures/stockroom/structurizr/workspace.dsl) | Opt-in Winston step before facilitation. The native template limits outputs, so the DSL is a linked source. Native ticket context checks paths only. Keep view keys, model revision and semantic comparison in existing handoffs. | Verify trace with changed and missing models, inspect both views and rerun the [Podman trial](u7-architecture.md) before changing the image pin. |

The team override renders whenever Sofia is loaded in this project. Its
instructions apply only to synthetic PDLC initiative paths. This scope is
instructional. The menu, review policy and change holds do not enforce OS
permissions, reviewer independence or hard transition locks. Keep standalone
workflows intact. Do not use for confidential work.

## Maintenance

Before an approved upgrade run the compatibility suite below. Repeat after
the upgrade in a disposable checkout, then run the [Stockroom check](u8-u9.md).
Use the full suite before release.

```text
python -B -m unittest discover -s tests/pdlc -p test_native_first.py -v
python -B -m unittest discover -s tests/pdlc -p test_knowledge.py -v
python -B -m unittest discover -s tests/pdlc -p test_architecture.py -v
python -B -m unittest discover -s tests/pdlc -v
```

If a check fails, inspect the pinned skill's customization surface and rendered
references. Adjust only the affected project files. If native behavior now
covers the gap, retire the corresponding override after replaying its cases.
Roll back the project changes together via normal reviewed Git history.
Preserve pilot records and personal configuration. Never patch installed
skills or generated render snapshots.

The automated replay uses disposable native tickets and synthetic examples.
It demonstrates trace limitations and verifies the prompts and hooks installed
to address them. A model's judgment and a PM's ability to operate unaided
require live acceptance.
