"""U10 compatibility probes. No agent responses or owner decisions are simulated."""
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

from test_native_first import NATIVE, ROOT, SCRIPTS, TICKETS, resolve, run


GUIDES = ROOT / "pdlc/guides"
SHORTCUT = ROOT / ".opencode/commands/pdlc.md"


def read(path):
    return path.read_text(encoding="utf8")


OWNER = ROOT / "portable/skills/product-compass/owner.md"


class PMGuide(unittest.TestCase):
    def test_shortcut_and_plain_text_use_the_same_native_menu(self):
        header, meta, body = read(SHORTCUT).split("---", 2)
        self.assertFalse(header.strip())
        self.assertIn("agent: plan", meta.splitlines())
        self.assertEqual(body.count("$ARGUMENTS"), 1)
        self.assertNotRegex(body, r"[!`@]")  # No shell or file interpolation
        for text in (body, read(GUIDES / "pm.md"), read(ROOT / "README.md")):
            self.assertIn("Use bmad-agent-analyst. PDLC guide. Read-only.", " ".join(text.split()))
        agent = resolve("bmad-agent-analyst", "--key", "agent")["agent"]
        action, = (item for item in agent["menu"] if item["code"] == "PDLC")
        self.assertIn("PDLC guide is read-only", action["prompt"])
        self.assertIn("pdlc/native/work.md", action["prompt"])
        self.assertIn("pdlc/native/work.md", body)

    def test_routing_checkpoint_replay(self):
        # Re-evaluate the fallback if a future module changes its native route.
        digest = run(SCRIPTS / "knowledge.py", "--project-root", ROOT, "--digest")
        self.assertRegex(digest, r"Refined/ready stories exist .*bmad-build")
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            folder = project / "_bmad-output/initiative-native-stockroom"
            (folder / "tickets").mkdir(parents=True)
            (folder / (folder.name + ".md")).write_text(
                "---\ntype: initiative\ntitle: Stockroom\n---\n## Notes\nSee review.\n",
                encoding="utf8")
            (folder / "tickets/tickets.toml").write_text(
                '[[entry]]\nid = 1\ntype = "story"\ntitle = "Submit"\n'
                'description = "Record exception"\nverify = "Retry returns original ID"\n',
                encoding="utf8")
            report = folder / "reviews/planning-r1.md"
            report.parent.mkdir()
            for state in ("Pending", "Revise", "Approved Planning only. Implementation on hold."):
                with self.subTest(state=state):
                    report.write_text(state, encoding="utf8")
                    response = run(TICKETS, "--project-root", project, "--no-workspace",
                                   "next", folder)
                    self.assertEqual([t["id"] for t in json.loads(response)["ready_to_start"]], [1])
                    self.assertEqual(read(report), state)

    def test_explicit_checkout_cannot_borrow_neighbor_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            right, wrong = parent / "original", parent / "second"
            for project in (right, wrong):
                (project / "_bmad").mkdir(parents=True)
            relative = Path("_bmad-output/initiative-native-desk")
            folder = right / relative
            folder.mkdir(parents=True)
            (folder / (folder.name + ".md")).write_text(
                "---\ntype: initiative\ntitle: Desk\n---\n## Notes\nValidation pending.\n",
                encoding="utf8")
            before = {p: p.read_bytes() for p in parent.rglob("*") if p.is_file()}
            for project in (wrong, right):
                result = subprocess.run(
                    ["uv", "run", "--offline", TICKETS, "--project-root", project,
                     "--no-workspace", "status", project / relative],
                    cwd=project, capture_output=True, encoding="utf8", timeout=30)
                if project == wrong:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("not a folder", result.stdout + result.stderr)
                    self.assertFalse((wrong / relative).exists())
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(json.loads(result.stdout)["container_type"], "initiative")
            self.assertEqual(before, {p: p.read_bytes() for p in parent.rglob("*") if p.is_file()})

    def test_recovery_and_independence_instructions(self):
        # Text regressions complement the unaided Desktop exercise.
        for name, expected in {
            "work": ["throughout a guide chat", "Never forward this chat", "what if"],
            "status": ["150 words", "planned, execution unverified", "Interrupted draft",
                       "Interrupted Notes update", "fresh independent chat",
                       "Never scan sibling", "Planning ends here"],
            "review": ["fresh session", "workspace check first", "Never infer consent"],
        }.items():
            guidance = " ".join(read(NATIVE / (name + ".md")).split())
            for phrase in expected:
                self.assertIn(phrase, guidance, name)

    def test_pm_material_has_no_shell_steps_and_links_resolve(self):
        for name in ("pm.md", "u10.md"):
            content = read(GUIDES / name)
            self.assertNotRegex(content, r"(?i)```(powershell|bash|sh)|\b(uv run|git pull|podman run)\b")
            for link in re.findall(r"\]\(([^)]+)\)", content):
                self.assertTrue((GUIDES / link).is_file(), link)
        self.assertIn("F-6", read(NATIVE / "handoff.md"))
        self.assertIn("handoff.md#stockroom-retry-f-6", read(NATIVE / "architecture.md"))

    def test_owner_summary_reaches_specialists_and_separate_review(self):
        # Project prompts share the presentation rules without changing personas.
        for role in ("analyst", "pm", "architect", "ux-designer", "po"):
            with self.subTest(role=role):
                menu = resolve("bmad-agent-" + role, "--key", "agent")["agent"]["menu"]
                action, = (item for item in menu if item["code"] == "PDLC")
                self.assertIn("pdlc/native/work.md", action["prompt"])
        for path in (SHORTCUT, NATIVE / "work.md", NATIVE / "review.md"):
            text = " ".join(read(path).split())
            self.assertIn("owner summary", text)
            self.assertIn("pdlc/native/status.md", text)
        self.assertIn(OWNER.relative_to(ROOT).as_posix(), read(NATIVE / "status.md"))
        summary = " ".join(read(OWNER).split())
        for phrase in ("Omit internal IDs by default", "Keep exact IDs", "each prerequisite",
                       "direction of the effect", "descriptive clickable links",
                       "verify the passage", "searchable phrase"):
            self.assertIn(phrase, summary)
        self.assertIn("preserve native findings verbatim", read(NATIVE / "review.md"))

    def test_owner_language_after_drafting_and_review(self):
        anchor = f"(../../{OWNER.relative_to(ROOT).as_posix()}#before-sending-any-owner-message)"
        status = " ".join(read(OWNER).split())
        self.assertIn("## Before sending any owner message", status)
        for phrase in ("revisions, review, decision prompts and follow-ups",
                       "Preserve thresholds, units, exceptions and uncertainty",
                       "question titles, option labels and descriptions",
                       "without its links", "Never imply other issues are settled"):
            self.assertIn(phrase, status)
        for route, boundary in (("work", "After drafting or revising"),
                                ("review", "After native review")):
            before, after = read(NATIVE / (route + ".md")).split(boundary)
            self.assertIn(anchor, before)
            self.assertIn(anchor, after)
        self.assertIn("separate clarification from authorization", after)

    def test_change_follow_up_uses_native_impact_before_routing(self):
        # Both the guide and the register should point to the installed workflow.
        register = read(GUIDES / "customizations.md")
        guidance = " ".join(read(NATIVE / "status.md").split())
        route = guidance.split("## Route the owner")[1]
        reference = r"\]\(([^)]+/replan\.md)\)"
        path, = re.findall(reference, route)
        registered, = re.findall(reference, register)
        self.assertTrue((GUIDES / registered).samefile(NATIVE / path))
        replan = read(NATIVE / path)
        self.assertLess(replan.index("Upstream companions need updating first"),
                        replan.index("Update requirements"))
        for phrase in ("earliest affected decision", "native REPLAN", "Design before Planning",
                       "upstream commitments still hold", "conditional route only"):
            self.assertIn(phrase, route)
        self.assertIn("Selecting a meaning only clarifies the question", read(OWNER))
        self.assertIn("Route the owner", read(NATIVE / "work.md"))

    def test_owner_examples_and_sources(self):
        # Check the published examples only. Live responses need the Desktop trial.
        trial = read(GUIDES / "u10.md").split("## Communication check U10.7")[1]
        for question in ("What if we stopped checking inventory in Stockroom?",
                         "Resume Desk. What did I approve and what is still on hold?",
                         "Review stockroom Planning independently"):
            self.assertIn(question, trial)
        examples = trial.split("</summary>")[1].split("Pass when")[0]
        self.assertNotRegex(examples, r"\b(?:[A-Z]+\d*-\d+|Gate \d+|trusted-read|"
                                      r"done-when|deduplication|read-path|latency target)\b|→")
        answers = [" ".join(item.split()) for item in examples.strip().split("\n- ")]
        self.assertEqual(len(answers), 3)
        for answer in answers:
            self.assertLessEqual(len(answer.split()), 150)
        self.assertIn("outdated or altered quantities slip through", answers[0])
        self.assertIn("due before rollout", answers[0])
        self.assertIn("who independently checks permissions", answers[1])
        self.assertIn("explicit owner permission", answers[1])
        self.assertIn("Neither exercise may begin", answers[1])
        self.assertIn("Write access alone does not prove", answers[2])
        self.assertIn("the assumed change", read(NATIVE / "review.md"))
        self.assertIn("source and code for each open question in Desk", trial)
        label, path = re.search(r"\[([^\]]+)\]\(([^)]+)\)", answers[2]).groups()
        self.assertIn("changing stock", label)
        self.assertIn("shall never change inventory", read(GUIDES / path))
