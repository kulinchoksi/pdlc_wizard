# Native PDLC customization register

Scope is the current synthetic workflow. Baseline for U10 is BMad 7.2.1
and TEA 4.10.3. See the repository pin in [README](../../README.md).
The historical scripted pilots are separate and remain available for regression.

| Project file | Native mechanism and reason | Upgrade check |
|---|---|---|
| [Desktop shortcut](../../.opencode/commands/pdlc.md) | OpenCode [project command](https://opencode.ai/docs/commands/) opens the same read-only menu in Plan. No shell expansion, orchestration or separate state. | Check discovery, agent selection, argument handling and the [plain-text fallback](pm.md). |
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

## Routing checkpoint · U10

The installed BMad advisor uses the module digest. In 7.2.1 a ready story
routes to `bmad-build`. A disposable replay returned story 1 from native
`next` with both a pending review and a Planning-only approval. Keep BMad's
specialists, ticket tools and review lenses. Use the existing PDLC menu for
owner routing. It reads the actual decision before giving a handoff.
The optional Desktop command only selects the guide. Native menu resolution
and a ticket replay cannot establish live Desktop behavior. Repeat the
[unaided check](u10.md) after changes.

## PM communication · U10.7

[Native advisor guidance](../../.agents/skills/bmad/references/help.md) and
[Sofia's workflow](../../.agents/skills/bmad-agent-po/workflow.md) already
use plain descriptions and clickable references. The guide and independent
review do not both run through those workflows. The [owner summary](../native/status.md#owner-summary)
applies their convention across PDLC sessions. The Desktop shortcut reinforces
it. Knowledge citations, question labels and review chat follow the same
rule. Keep each specialist's own voice and the original evidence intact.
For follow-ups the same summary separates current prerequisites from
later obligations and confirmed rules from possible consequences. Before
suggesting a phase, the guide uses [Sofia's native impact assessment](../../.agents/skills/bmad-agent-po/references/replan.md)
to check earlier decisions. A clarification grants no permission to edit.
No persona overrides or installed-file edits. After an upgrade repeat the
[three PM checks](u10.md#communication-check-u107) including a link follow-up.

## Knowledge maintenance · U10.8

[Onboarding](operator.md#native-project-context) uses the installed
[bmad-project-context](../../.agents/skills/bmad-project-context/SKILL.md).
Native search reads team topics but does not reconcile approvals with
their sources. [Maintenance](../native/maintenance.md) adds that comparison
to the existing menu on resume, with a separate confirmed local topic
edit. [Selective lookup](../native/knowledge.md) and [model reconciliation](../native/architecture.md#reconcile-a-changed-decision)
separate proposals, approved intent, inspected code and observed results.
No new runtime, background sync, index or core changes.

After upgrades, check the native audit, a fresh topic lookup and a
changed source between preview and confirmation. Verify proposals remain
outside search, an unchanged topic is skipped and reviewers cannot edit
knowledge. Test a changed interface against its earlier model and confirm
the guide routes it to Design without modifying the DSL.

## Deferred work

- Revisit stronger access isolation and provider controls before company
  data or multi-user deployment. Keep enterprise use on hold.
- Reconsider other execution hosts if a second environment is needed.
  Retain the portable text prompt. Defer a custom portal and HTML improvements.
- Revisit diagram spacing and agent-generated multi-service models if
  complexity warrants it. Keep model validation separate from business review.
- Keep deterministic enforcement deferred. Reassess only on demonstrated
  failures that guidance and independent review cannot address safely.
- A later end-to-end trial requires separate approval.

## Maintenance

Before an approved upgrade run the compatibility suite below. Repeat after
the upgrade in a disposable checkout, then run the [Stockroom check](u8-u9.md).
Use the full suite before release.

```text
python -B -m unittest discover -s tests/pdlc -p test_native_first.py -v
python -B -m unittest discover -s tests/pdlc -p test_knowledge.py -v
python -B -m unittest discover -s tests/pdlc -p test_architecture.py -v
python -B -m unittest discover -s tests/pdlc -p test_pm_guide.py -v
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

## Direct specialist and reviewer replies · U11.5

The menu and guide shortcut alone did not keep revision summaries and
review questions readable. The existing [team rule](../../_bmad/custom/rules.toml)
appends one PDLC-only reminder through BMad's `agent.persistent_facts`
for the five menu roles. Direct requests load it with the persona. The
[author workflow](../native/work.md) and [independent reviewer](../native/review.md)
both return to the [same owner check](../../portable/skills/product-compass/owner.md#before-sending-any-owner-message)
after native work. The reviewer needs no producer persona, custom lens or
change to native findings. No host command or model-specific setting is required.

On upgrade resolve all five roles and render Sofia. Verify the fact occurs
once, the shipped style and menu survive and the reviewer can operate
independently. Repeat the [owner checks](u11-communication.md)
in the current phase. To withdraw this reminder, remove only the
`persistent_facts` entry and its `[rules.agent]` header, keeping the menu.

## Release maintenance · U11.6

The [owner communication rules](../../portable/skills/product-compass/owner.md)
are the single source for the pilot, portable skill, specialist handoffs
and reviews. Use local links from the pilot so the release never needs the
pilot repository at runtime. Pilot-specific limits, review storage and
the synthetic Planning stop stay local. Portable delivery still requires
separate authorization. Installing a release does not update other projects.

Use the [upgrade procedure](../../portable/README.md#check-and-upgrade-one-project)
and [compatibility checks](../../portable/VERIFICATION.md) for each checkout.

## Flexible phase entry · U11.7

BMad's specialists, project context audit, facilitation, native ticket
status, SPEC, TICKETS, VALIDATE and independent review supply the work.
Native file presence alone cannot determine whether an external decision
authorizes Design or belongs to a training case. Apply the shared
[entry guidance](../../portable/skills/product-compass/entry.md) in
Advisory, Planning, review and pilot resume. The portable skill supports
real projects within local policy. This repository's PDLC menu stays
synthetic. Keep the [exercise brief](../fixtures/accesstraining.md) out of
the portable archive and ordinary Access inputs.

### Separate Design exercise

After stopping the original pilot, use a fresh author session in the same
checkout. Use Build in OpenCode for authorized document work. Send once:

```text
Winston PDLC accesstraining Design. TRAINING ONLY.
I adopt pdlc/fixtures/accesstraining.md and authorize local Design
drafting in this separate exercise. Stop for independent review.
```

Use a fresh reviewer with the exact training name. Check the simulated
route against the exercise brief and policy. Challenge a lost reply,
concurrent grants and the four-hour boundary. With explicit training
approval for Planning, resume with Sofia in another fresh session.
Log this as assisted phase practice, separately from the original U11
result. Keep the earlier Access hold intact. See the
[release checks](../../portable/VERIFICATION.md) for other entry paths.
