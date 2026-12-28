"""Offline U7.1 regression cases for the native BMad handoff. No runtime required."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from test_native_first import NATIVE, ROOT, TICKETS, run


MODEL = ROOT / "pdlc/fixtures/stockroom/structurizr/workspace.dsl"
INITIATIVE = "_bmad-output/initiative-native-stockroom"


def revision(path):
    return subprocess.check_output(["git", "hash-object", "--", path], cwd=ROOT,
                                   encoding="utf8").strip()


class ArchitectureCompanion(unittest.TestCase):
    def test_model_and_source_revisions_are_cited(self):
        guide = (ROOT / "pdlc/guides/u7-architecture.md").read_text(encoding="utf8")
        source = ROOT / "pdlc/fixtures/stockroom.md"
        for path in (MODEL, source):
            self.assertIn(revision(path), guide)
        model = MODEL.read_text(encoding="utf8")
        for key in ("StockroomContext", "StockroomContainers"):
            self.assertIn(key, guide)
            self.assertEqual(model.count(f'"{key}"'), 1)
        for rule in ("DEC-1", "CAP-1", "CAP-2", "INV-1", "INV-2", "INV-3"):
            self.assertIn(rule, source.read_text(encoding="utf8"))
            self.assertIn(rule, model)
        self.assertIn('api -> inventory "INV-2 | Reads the current quantity only"', model)
        self.assertIn('api -> store "F-6', model)

    def test_only_dsl_is_tracked_in_viewer_folder(self):
        for file in ("workspace.dsl", "workspace.json", "structurizr.properties",
                     ".structurizr/logs/local.log", "export/diagram.svg"):
            path = f"{INITIATIVE}/structurizr/{file}"
            ignored = subprocess.run(["git", "check-ignore", "--no-index", "-q", path], cwd=ROOT)
            self.assertEqual(ignored.returncode, 1 if file == "workspace.dsl" else 0, path)

    def test_native_trace_detects_missing_context_but_not_semantic_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            root = project / INITIATIVE
            (root / "tickets").mkdir(parents=True)
            (root / (root.name + ".md")).write_text(
                "---\ntype: initiative\ntitle: Stockroom\n---\n## Capabilities\n"
                "- CAP-1: Display discrepancy\n", encoding="utf8")
            model = root / "structurizr/workspace.dsl"
            context = "{project-root}/" + model.relative_to(project).as_posix()
            ticket = root / "tickets/tickets.toml"
            plain = ('[[entry]]\nid = 1\ntype = "story"\ntitle = "Display"\n'
                     'description = "Display discrepancy"\ncovers = ["CAP-1"]\n'
                     'verify = "Compare quantities without changing inventory"\n')

            def trace():
                return json.loads(run(TICKETS, "--project-root", project, "--no-workspace",
                                      "trace", root))

            ticket.write_text(plain, encoding="utf8")
            self.assertTrue(trace()["clean"])  # Simple route without a model
            ticket.write_text(plain + f'context = ["{context}"]\n', encoding="utf8")
            missing = trace()
            self.assertFalse(missing["clean"])
            self.assertIn(context, json.dumps(missing["missing_context"]))
            model.parent.mkdir()
            model.write_bytes(MODEL.read_bytes())
            baseline = trace()
            self.assertTrue(baseline["clean"])
            original = revision(model)
            # Both changes pass native path checks. Reviewers must check meaning and view keys.
            for old, new in (("Reads the current quantity only", "Writes inventory balances"),
                             ("StockroomContainers", "RenamedView")):
                model.write_text(MODEL.read_text(encoding="utf8").replace(old, new),
                                 encoding="utf8")
                self.assertNotEqual(revision(model), original)
                self.assertEqual(trace(), baseline)

    def test_native_entry_points_reach_the_same_instructions(self):
        for name in ("work", "handoff", "review", "status"):
            self.assertIn("pdlc/native/architecture.md",
                          (NATIVE / (name + ".md")).read_text(encoding="utf8"))
        rules = " ".join((NATIVE / "architecture.md").read_text(encoding="utf8").split()).replace("**", "")
        for phrase in ("Mermaid", "explicit owner request", "git hash-object",
                       "before invoking `bmad-facilitate`",
                       "before disposition", "Hold the affected decision", "Never execute"):
            self.assertIn(phrase, rules)
