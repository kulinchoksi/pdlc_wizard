"""B1 offline role swaps on the installed native bridge. No live approvals."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.pdlc import b1 as b, Invalid, decode, state


class Manual(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "_bmad-output" / b.CASE.name
        self.root.parent.mkdir()
        b.create(self.root, "Detect duplicate synthetic labels")
        b.save(self.root / "sources/plan.md", b"Count duplicates per hundred.")
        b.gate(self.root, "init", 0)
        self.inputs = self.root / "_pdlc/input"
        fixture = Path(__file__).parent / "discovery"
        original = decode((fixture / "opportunity.json").read_bytes())
        self.result = decode((fixture / "case.json").read_bytes())["review"]
        index = {k: k.title() for k in original}
        b.save(self.inputs / "opportunity.json", index)
        b.save(self.inputs / "baseline.md", b"Ten duplicates per hundred.")
        b.save(self.inputs / "decision.md", b"DEC-1 five superseded by DEC-2 two per hundred.")
        b.save(self.inputs / "handoff.md", b"DEC-2 replaces DEC-1\nOBL-1 | John | repeat count | Options")
        folder = self.root / "opportunity-b1-demo"
        folder.mkdir()
        body = "".join(f"## {v}\n{original[k]}\n" for k, v in index.items())
        b.save(folder / (folder.name + ".md"), ("---\ntemplate: opportunity\nstatus: final\n"
               "sources:\n  - ../sources/plan.md\n  - ../sources/idea.md\n---\n" + body).encode())
        self.view = b.gate(self.root, "submit", 1, b.AUTHOR)
        self.data = b.packet(self.root, self.view)
        for key in ("attestation", "history"):
            del self.result[key]
        self.result.update(context=self.data["reviewer"], candidate=self.view["candidate"], findings={})
        for item in self.result["safety"].values():
            item.setdefault("justification", "Fixture assessment only")
        b.save(self.base / "findings.md", b"Independent synthetic findings")

    def stage(self):
        b.save(self.base / "result.json", self.result)
        with patch.object(b, "show"), patch("builtins.input", return_value="OBSERVED"):
            return b.record(self.root, self.view, self.base, self.data)

    def test_restart_and_revision(self):
        self.assertNotIn("private", json.dumps(self.data))
        self.assertEqual(set(self.data["documents"]), {"sources/idea.md", "sources/plan.md",
                         "opportunity-b1-demo/opportunity-b1-demo.md"})
        ready = self.stage()
        self.assertTrue(ready["eligible"])
        for actor in (b.AUTHOR, self.data["reviewer"]):
            with self.assertRaises(state.Denied):
                b.gate(self.root, "advance", 3, actor, bundle=ready["bundle"])
        with patch.object(b, "show"), patch("builtins.input", return_value="ADVANCE wrong"):
            with self.assertRaises(Invalid):
                b.decide(self.root, ready)
        with patch.object(b, "show"), patch("builtins.input", return_value="ADVANCE "+ready["bundle"][:10]):
            b.decide(self.root, ready)
        code = ("import sys,json; from tools.pdlc.b1 import handoff,Path; "
                "print(json.dumps(handoff(Path(sys.argv[1]))))")
        resumed = json.loads(subprocess.check_output([sys.executable, "-B", "-c", code, str(self.root)]))
        self.assertEqual(resumed["approved"]["discovery_bundle"], ready["bundle"])
        self.assertIn("DEC-2 two", resumed["documents"]["_pdlc/input/decision.md"])
        self.assertIn("OBL-1", resumed["approved"]["obligations"])
        (self.root / "sources/idea.md").write_text("changed")
        with self.assertRaises(state.Denied):
            b.handoff(self.root)

    def test_resume_review_without_relaunch(self):
        with tempfile.TemporaryDirectory(prefix="b1-review-") as tmp:
            folder = Path(tmp)
            b.save(folder / "AGENTS.md", b.INSTRUCTIONS.encode())
            lens = b.ROOT / ".agents/skills/bmad-review/references/lens-edge-case-hunter.md"
            b.save(folder / "lens.md", lens.read_bytes())
            b.save(self.root / "_pdlc/review-folder", folder.name.encode())
            b.save(folder / "packet.json", self.data)
            b.save(folder / "result.json", self.result)
            b.save(folder / "findings.md", b"Original findings")
            b.save(self.root / "_pdlc/review-receipt.json",
                   [state.fingerprint(v) for v in b.review_files(folder, self.data).values()])
            with patch.object(b, "interactive") as launch, patch.object(b, "show"):
                with patch("builtins.input", return_value=""):
                    with self.assertRaises(Invalid):
                        b.review(self.root, self.view)
                self.assertEqual(b.gate(self.root), self.view)
                (folder / "findings.md").write_bytes(b"Replacement")
                with self.assertRaisesRegex(Invalid, "changed after session"):
                    b.review(self.root, self.view)
                (folder / "findings.md").write_bytes(b"Original findings")
                with patch("builtins.input", return_value="OBSERVED"):
                    self.assertEqual(b.review(self.root, self.view)["state"], "reviewed")
                launch.assert_not_called()

    def test_agent_cannot_change_record_unnoticed(self):
        def edit(*args, **kwargs):
            (self.root / "_pdlc/record.json").write_bytes(b"{}")

        with patch.object(b, "CASE", self.root), patch.object(b, "executable", return_value="fake"), \
                patch.object(b, "confirm"), patch.object(b.subprocess, "run", side_effect=edit):
            with self.assertRaisesRegex(Invalid, "gate inputs changed"):
                b.interactive(self.root, "Mary")

    def test_owner_checkpoint_and_john_restart(self):
        self.stage()
        with patch.object(b, "CASE", self.root), patch.object(b, "show"), \
                patch.object(sys.stdin, "isatty", return_value=True), \
                patch.object(sys.stdout, "isatty", return_value=True), \
                patch.object(b, "interactive") as launch, \
                patch("builtins.input", return_value="ADVANCE " + b.gate(self.root)["bundle"][:10]):
            self.assertEqual(b.main(), 0)
            launch.assert_not_called()
            self.assertEqual(b.main(), 0)
            launch.assert_called_once_with(b.ROOT, "John pdlc/B1.md")

    def test_unfinished_session_cannot_import_outputs(self):
        with tempfile.TemporaryDirectory(prefix="b1-review-") as tmp:
            b.save(self.root / "_pdlc/review-folder", Path(tmp).name.encode())
            with self.assertRaisesRegex(Invalid, "no completed review"):
                b.review(self.root, self.view)

    def test_owner_return(self):
        ready = self.stage()
        with patch.object(b, "show"), patch("builtins.input", return_value="RETURN"):
            self.assertEqual(b.decide(self.root, ready)["state"], "returned")
        with self.assertRaises(state.Denied):
            b.handoff(self.root)

    def test_self_review(self):
        self.result["context"] = b.AUTHOR
        with self.assertRaises(Invalid):
            self.stage()

    def test_missing_report(self):
        with self.assertRaises(Invalid):
            b.record(self.root, self.view, self.base, self.data)
        self.assertEqual(b.gate(self.root), self.view)

    def test_leak(self):
        self.result["extra"] = (self.root / "_pdlc/private").read_text()
        with self.assertRaises(Invalid):
            self.stage()

    def test_rejected(self):
        self.result["verdict"] = "rejected"
        self.assertEqual(self.stage()["state"], "blocked")

    def test_changed_packet(self):
        (self.inputs / "decision.md").write_text("silently changed")
        with self.assertRaises(Invalid):
            self.stage()


class Compatibility(unittest.TestCase):
    def test_native_contract(self):
        b.check_install()
        with tempfile.TemporaryDirectory() as tmp:
            merged = Path(tmp) / "merged.md"
            subprocess.check_output([sys.executable, "-B", "_bmad/scripts/list_templates.py",
                                     ".agents/skills/bmod-method/doc-templates", "--template",
                                     "opportunity", "--merge", str(merged)], cwd=b.ROOT)
            progress = json.loads(subprocess.check_output([sys.executable, "-B",
                ".agents/skills/bmad-facilitate/scripts/progress.py", str(merged), str(merged)], cwd=b.ROOT))
            self.assertEqual((progress["total"], progress["next_phase"]), (10, "finalize"))
        with patch.object(b, "LOCK", "unknown"):
            with self.assertRaises(Invalid):
                b.check_install()
