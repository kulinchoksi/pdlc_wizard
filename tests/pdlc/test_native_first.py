"""Offline compatibility checks for the opt-in menu. No model or owner simulation."""
import json
from pathlib import Path
import re
import subprocess
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".agents/skills"
SCRIPTS = ROOT / "_bmad/scripts"
NATIVE = ROOT / "pdlc/native"
TICKETS = ROOT / "_bmad/method/scripts/tickets.py"
ROLES = {"analyst": "Mary", "pm": "John", "architect": "Winston",
         "ux-designer": "Sally", "po": "Sofia"}


def run(script, *args):
    result = subprocess.run(["uv", "run", "--offline", script, *args], cwd=ROOT,
                            timeout=30, capture_output=True, encoding="utf-8")
    if result.returncode:
        raise AssertionError(result.stderr or result.stdout)
    return result.stdout


def resolve(skill, *args):
    return json.loads(run(SCRIPTS / "resolve_customization.py", "--project-root", ROOT,
                          "--skill", SKILLS / skill, *args))


class NativeFirst(unittest.TestCase):
    def test_sparse_team_menu(self):
        rules = tomllib.loads((ROOT / "_bmad/custom/rules.toml").read_text(encoding="utf8"))
        rule, = [item for item in rules["rules"] if item["id"] == "pdlc-native"]
        self.assertEqual(set(rule["match"]), {"bmad-agent-" + role for role in ROLES})
        self.assertEqual(set(rule["agent"]), {"menu", "persistent_facts"})
        for role, name in ROLES.items():
            skill = "bmad-agent-" + role
            with self.subTest(role=role):
                check = resolve(skill, "--check")
                self.assertTrue(check["ok"], check)
                self.assertEqual(check["warnings"], [])
                agent = resolve(skill, "--key", "agent")["agent"]
                self.assertEqual(agent["name"], name)
                shipped = tomllib.loads((SKILLS / skill / "customize.toml").read_text(encoding="utf8"))
                # Direct specialist starts also load the rule, even without menu selection.
                fact, = rule["agent"]["persistent_facts"]
                self.assertTrue(fact.startswith("Only in PDLC sessions"))
                for phrase in ("pdlc/native/work.md", "pdlc/native/status.md",
                               "plain language", "internal codes", "Link evidence by meaning"):
                    self.assertIn(phrase, fact)
                self.assertEqual(agent["persistent_facts"],
                                 shipped["agent"]["persistent_facts"] + [fact])
                self.assertEqual(agent["communication_style"], shipped["agent"]["communication_style"])
                if role != "po":
                    self.assertIn("{agent.persistent_facts}", (SKILLS / skill / "SKILL.md")
                                  .read_text(encoding="utf8"))
                for item in shipped["agent"]["menu"]:
                    self.assertIn(item, agent["menu"])
                item, = [m for m in agent["menu"] if m["code"] == "PDLC"]
                self.assertIn("{project-root}/pdlc/native/work.md", item["prompt"])
        rendered = run(SCRIPTS / "render_skill.py", "--project-root", ROOT,
                       "--skill", SKILLS / "bmad-agent-po", "--require-version", "2")
        self.assertIn("code: PDLC", rendered)
        self.assertIn("pdlc/native/work.md", rendered.replace(chr(92), "/"))
        self.assertIn("code: TICKETS", rendered)
        self.assertEqual(rendered.count("Only in PDLC sessions"), 1)

    def test_sofia_checks_render_in_native_sections(self):
        rendered = run(SCRIPTS / "render_skill.py", "--project-root", ROOT,
                       "--skill", SKILLS / "bmad-agent-po", "--require-version", "2")
        match = re.search(r"`([^`\n]*validate\.md)`", rendered)
        self.assertIsNotNone(match)
        checks = Path(match[1]).with_name("validate-checks.md").read_text(encoding="utf8")
        config = tomllib.loads((ROOT / "_bmad/custom/bmad-agent-po.toml").read_text(encoding="utf8"))
        self.assertEqual(set(config), {"workflow"})
        self.assertEqual(set(config["workflow"]), {"checks"})
        additions = config["workflow"]["checks"]
        self.assertEqual(set(additions), {"ticket", "set", "tree"})
        for section, items in additions.items():
            body = checks.split("## " + section.title() + "\n", 1)[1].split("\n## ", 1)[0]
            for item in items:
                self.assertTrue(item.startswith("Only under _bmad-output/initiative-native-*/"))
                self.assertIn(item, body)
                self.assertEqual(checks.count(item), 1)
            self.assertGreater(body.count("- "), len(items))

    def test_native_documents(self):
        routes = [("analyst", "opportunity"), ("pm", "prd"), ("architect", "decision-record"),
                  ("architect", "solution-design"), ("ux-designer", "ux-quick"),
                  ("ux-designer", "ux-system"), ("ux-designer", "ux-epic")]
        work = (NATIVE / "work.md").read_text(encoding="utf8")
        with tempfile.TemporaryDirectory() as tmp:
            for role, template in routes:
                with self.subTest(template=template):
                    agent = "bmad-agent-" + role
                    target = Path(tmp) / (template + ".md")
                    info = json.loads(run(SCRIPTS / "list_templates.py", "--project-root", ROOT,
                                          "--root", SKILLS, "--libraries-of", SKILLS / "bmad-facilitate",
                                          "--libraries-of", SKILLS / agent, "--agent", agent,
                                          "--template", template, "--merge", target))
                    row, = info["templates"]
                    self.assertEqual(row["id"], template)
                    self.assertFalse(row["order_problems"])
                    self.assertIn(template, work + (NATIVE / "handoff.md").read_text(encoding="utf8"))
                    self.assertIn("template: " + template, target.read_text(encoding="utf8"))
            # Check a partial native run stays open without changing a pilot file.
            doc = Path(tmp) / "draft.md"
            doc.write_text("# Test\n## Problem\n<!-- open -->\n", encoding="utf8")
            progress = json.loads(run(SKILLS / "bmad-facilitate/scripts/progress.py",
                                      "--project-root", ROOT, doc, Path(tmp) / "opportunity.md"))
            self.assertTrue(progress["open"])
            self.assertNotIn("next_phase", progress)

    def test_review_and_guidance(self):
        review = (NATIVE / "review.md").read_text(encoding="utf8")
        lenses = resolve("bmad-review", "--key", "workflow.lenses")["workflow.lenses"]
        active = {row["code"] for row in lenses if row["instruction"]}
        for lens in ("structure", "edge-case-hunter"):
            self.assertIn(lens, active)
            self.assertIn(lens, review)
        rubric = (NATIVE / "rubric.md").read_text(encoding="utf8")
        self.assertEqual(sum(map(int, re.findall(r"^\| [^|]+ \| (\d+) \|", rubric, re.M))), 100)
        for dimension in ("recovery", "money", "privacy", "access"):
            self.assertIn("**" + dimension + "**", rubric)
        for phase in ("Discovery", "Requirements", "Options", "Design", "Planning"):
            self.assertIn("| " + phase + " |", rubric)
        for name in ("work.md", "review.md", "desk.md", "rubric.md", "status.md", "handoff.md"):
            body = (NATIVE / name).read_text(encoding="utf8")
            self.assertNotRegex(body, r"(?i)tools\.pdlc|\.cmd\b|report\.json|packet\.json")
            for link in re.findall(r"pdlc/(?:native|fixtures)/[a-z-]+\.md", body):
                self.assertTrue((ROOT / link).is_file(), link)

    def test_shared_owner_guidance(self):
        for path in ("work.md", "review.md"):
            guide = (NATIVE / path).read_text(encoding="utf8")
            for ref in ("native/status.md", "native/rubric.md", "native/handoff.md", "fixtures/stockroom.md"):
                self.assertIn("pdlc/" + ref, guide)
            for hold in ("OBL-1", "F-6"):
                self.assertIn(hold, guide)
        rubric = " ".join((NATIVE / "rubric.md").read_text(encoding="utf8").split())
        for phrase in ("native interactive question tool", "custom answer",
                       "lettered options", "Never preselect approval"):
            self.assertIn(phrase, rubric)
        status = " ".join((NATIVE / "status.md").read_text(encoding="utf8").split())
        for phrase in ("matching review first", "relative Markdown link",
                       "Skip an identical decision", "read-only mode make no writes",
                       "stop before Design", "Planning ends here"):
            self.assertIn(phrase, status)

    def test_stockroom_decision_link_preserves_native_status(self):
        # A native final run can exist before the owner answers. Exercise
        # the same tree with a missing Notes reference and then a linked one.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "initiative-native-stockroom"
            folder = root / "solution-design-stockroom"
            folder.mkdir(parents=True)
            initiative = root / (root.name + ".md")
            initiative.write_text("---\ntype: initiative\ntitle: Stockroom\n---\n"
                                  "## Notes\n- Simulated reuse DEC-1. OBL-1 open.\n", encoding="utf8")
            draft = folder / (folder.name + ".md")
            draft.write_text("---\ntemplate: solution-design\nstatus: final\n---\n"
                             "# Design\nF-6 pending verification.\n", encoding="utf8")
            def status():
                return json.loads(run(TICKETS, "--no-workspace", "status", root))

            before = status()
            self.assertEqual(before["unadopted_runs"][0]["status"], "final")
            report = root / "reviews/design-r2.md"
            report.parent.mkdir()
            report.write_text("Synthetic owner approved Design only. OBL-1 open.", encoding="utf8")
            self.assertEqual(status(), before)
            protected = {p: p.read_bytes() for p in (draft, report)}
            with initiative.open("a", encoding="utf8") as out:
                out.write("- 2026-12-28 [Design round 2 v2](reviews/design-r2.md) "
                          "approved for planning only. OBL-1 open.\n")
            self.assertEqual(status(), before)
            self.assertEqual(before["tickets"], [])
            self.assertEqual(protected, {p: p.read_bytes() for p in protected})

    def test_ticket_trace_exposes_missing_need(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "initiative-native-desk"
            (folder / "tickets").mkdir(parents=True)
            (folder / (folder.name + ".md")).write_text(
                "---\ntype: initiative\ntitle: Test\n---\n## Capabilities\n"
                "- CAP-1: Record loan\n- CAP-2: Return item\n", encoding="utf8")
            board = folder / "tickets/tickets.toml"
            for count in (1, 2):
                board.write_text("".join(
                    f'[[epic]]\nid = {i}\nslug = "epic-{i}"\ntitle = "Flow {i}"\n'
                    f'description = "Desk flow {i}"\ncovers = ["CAP-{i}"]\n'
                    for i in range(1, count + 1)), encoding="utf8")
                status = json.loads(run(TICKETS, "--no-workspace", "status", folder))
                self.assertEqual(status["container_type"], "initiative")
                trace = json.loads(run(TICKETS, "--no-workspace", "trace", folder))
                self.assertEqual(trace["uncovered_ids"], ["CAP-2"] if count == 1 else [])

    def test_native_planning_resources(self):
        menu = resolve("bmad-agent-po", "--key", "agent")["agent"]["menu"]
        actions = {m["code"]: m for m in menu}
        for action in ("SPEC", "TICKETS", "VALIDATE", "REPLAN"):
            self.assertIn(action, actions)
        self.assertIn("replan.md", actions["REPLAN"]["prompt"])
        tea = SKILLS / "bmad-tea-test-design"
        checklist = (tea / "checklist.md").read_text(encoding="utf8")
        for heading in ("Step 2: Risk Assessment", "Step 2A: NFR Planning",
                        "Step 3: Coverage Design"):
            self.assertIn(heading, checklist)
        self.assertIn("{test_artifacts}/test-design/", (tea / "SKILL.md").read_text(encoding="utf8"))
        guide = (NATIVE / "handoff.md").read_text(encoding="utf8")
        self.assertIn((tea / "checklist.md").relative_to(ROOT).as_posix(), guide)
        self.assertIn("Do not run Create", guide)

    def test_change_and_readiness_instructions(self):
        # These are guardrails against prompt drift, not live agent tests.
        for name, required in {
            "status": ("Ask before editing", "generic approval cannot", "affected approvals stale",
                       "Leave unrelated approvals intact", "versions are unchanged"),
            "work": ("Sofia PDLC <name> readiness", "evidence read-only", "before owner consent"),
            "review": ("Hold unconfirmed reversals", "custom answer", "explicit ratification"),
            "handoff": ("missing mandatory checks", "exact boundaries", "Ready for handoff",
                        "always on hold", "Planned tests are not executed evidence",
                        "No user-facing change", "first feasible slice")
        }.items():
            content = " ".join((NATIVE / (name + ".md")).read_text(encoding="utf8").split())
            for phrase in required:
                self.assertIn(phrase, content, name)

    def test_stockroom_trace_limits_and_read_only_order(self):
        # Replay CAP-1 read-path drift and an omitted CAP-2 on a disposable
        # native board. Same-ID changes evade trace even with a ready story.
        fixture = (ROOT / "pdlc/fixtures/stockroom.md").read_text(encoding="utf8")
        expected = set(re.findall(r"^- (CAP-\d+) ", fixture, re.M))
        self.assertEqual(expected, {"CAP-1", "CAP-2"})
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "initiative-native-stockroom"
            (root / "tickets").mkdir(parents=True)
            doc = root / (root.name + ".md")
            board = root / "tickets/tickets.toml"
            def snapshot():
                return {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}

            def inspect(command):
                before = snapshot()
                result = json.loads(run(TICKETS, "--no-workspace", command, root))
                self.assertEqual(snapshot(), before)
                return result

            heading = "---\ntype: initiative\ntitle: Stockroom\n---\n## Capabilities\n"
            doc.write_text(heading + "- CAP-1: Display discrepancy\n", encoding="utf8")
            first = ('[[entry]]\nid = 1\ntype = "story"\ntitle = "Display"\n'
                     'description = "Console only"\ncovers = ["CAP-1"]\n'
                     'verify = "Compare counted and recorded quantities"\n')
            board.write_text(first, encoding="utf8")
            partial = inspect("trace")
            self.assertTrue(partial["clean"])
            self.assertEqual(expected.difference(partial["declared_ids"]), {"CAP-2"})
            doc.write_text(doc.read_text(encoding="utf8") + "- CAP-2: Safe retry\n"
                           "## Notes\n- Owner chose console only. No execution.\n", encoding="utf8")
            self.assertEqual(inspect("trace")["uncovered_ids"], ["CAP-2"])
            both = first + ('[[entry]]\nid = 2\ntype = "story"\ntitle = "Retry"\n'
                            'description = "Safe retry"\ncovers = ["CAP-2"]\nafter = [1]\n'
                            'verify = "Retry key B after resolution returns original ID"\n')
            board.write_text(both, encoding="utf8")
            baseline = inspect("trace")
            self.assertTrue(baseline["clean"])
            board.write_text(both.replace("Console only", "Read Inventory DB")
                             .replace("Retry key B after resolution returns original ID", "Submit once"),
                             encoding="utf8")
            self.assertEqual(inspect("trace"), baseline)
            order = inspect("next")
            self.assertEqual([row["id"] for row in order["ready_to_start"]], [1])
            self.assertEqual(order["blocked"][0]["waiting_on"], [1])
