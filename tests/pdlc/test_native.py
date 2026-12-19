"""Exercise the installed BMad scripts offline on disposable native folders."""

import json
import subprocess
import unittest
from unittest.mock import patch
from pathlib import Path

import test_state
from tools.pdlc import EXIT_FIELDS, Invalid, native
from tools.pdlc.state import Denied


class Native(unittest.TestCase):
    def setUp(self):
        self.t = t = test_state.Transactions()
        self.addCleanup(t.doCleanups)
        t.setUp()
        self.call = t.call
        self.raw = t.report.with_suffix(".md")
        self.raw.write_text("# Fresh review\nF-01 Stop rule confirmed.")
        sources = t.root / "sources"
        sources.mkdir()
        (sources / "plan.md").write_text("Mary checks duplicates. John owns Requirements.")
        self.source = sources / "sample.md"
        self.source.write_text("Generated shelf labels only.")
        self.index = {key: key.title() for key in EXIT_FIELDS.split()}
        original = json.loads((t.inputs / "opportunity.json").read_bytes())
        (t.inputs / "opportunity.json").write_text(json.dumps(self.index))
        (t.inputs / "handoff.md").write_text("OBL-1 | John | second sample | Options")
        self.call("init", native="labels", plan="sources/plan.md")
        self.doc = self.write_run("opportunity", "final", ["sources/plan.md", "sources/sample.md"],
                                  "".join(f"## {title}\n{original[key]}\n" for key, title
                                          in self.index.items()) + "OBL-1 repeat the count.\n")

    def write_run(self, kind, status, refs, body):
        name = kind + "-labels"
        path = self.t.root / name / (name + ".md")
        path.parent.mkdir(exist_ok=True)
        path.write_text(f"---\ntemplate: {kind}\nstatus: {status}\nsources:\n"
                        + "".join(f"  - ../{ref}\n" for ref in refs) + "---\n" + body)
        return path

    def accept(self, action="advance"):
        view = self.call("submit")
        review = self.t.review
        review["candidate"] = view["candidate"]
        review["findings"]["F-01"]["candidate"] = view["candidate"]
        self.t.report.write_text(json.dumps(review))
        ready = self.call("record-review")
        return self.call(action, bundle=ready["bundle"])

    def test_handoff_and_draft_prd(self):
        with self.assertRaises(Denied):
            self.call("requirements", check_prd=False)
        self.accept()
        packet = self.call("requirements", check_prd=False)["handoff"]
        self.assertEqual(packet["specialist"], "bmad-agent-pm")
        body = ("## Capabilities Matrix\nCAP-1 Detect duplicates\n## Invariants\n"
                "INV-1 The clerk shall preserve originals.\n## Acceptance criteria\n"
                "CAP-1 Ten duplicates detected.\n## Deferred decisions and risks\n"
                "OBL-1 | John | second sample | Options\n")
        path = self.write_run("prd", "draft", packet["sources"], body)
        before = path.read_bytes()
        checked = self.call("requirements", check_prd=True)["handoff"]
        self.assertEqual(checked["status"], "draft")
        self.assertFalse(checked["requirements_approved"])
        self.assertEqual(path.read_bytes(), before)
        real_run = native.run

        def edit_during_check(script, *args):
            result = real_run(script, *args)
            if script == "spec_lint.py":
                path.write_bytes(before + b" ")
            return result

        with patch.object(native, "run", side_effect=edit_during_check):
            with self.assertRaisesRegex(Invalid, "changed during lint"):
                self.call("requirements", check_prd=True)
        path.write_bytes(before.replace(b"John |", b" |"))
        with self.assertRaisesRegex(Invalid, "owner"):
            self.call("requirements", check_prd=True)
        path.write_bytes(before.replace(b"CAP-1 Ten", b"CAP-2 Ten"))
        with self.assertRaisesRegex(Invalid, "acceptance"):
            self.call("requirements", check_prd=True)
        path.write_bytes(before.replace(b"OBL-1", b"OBL-2"))
        with self.assertRaisesRegex(Invalid, "OBL-1"):
            self.call("requirements", check_prd=True)
        path.write_bytes(before.replace(b"../sources/sample.md", b"../sources/unknown.md"))
        with self.assertRaisesRegex(Invalid, "citations"):
            self.call("requirements", check_prd=True)

    def test_raw_review_bound(self):
        self.accept()
        self.raw.write_text("Replaced assessment")
        with self.assertRaises(Denied):
            self.call("requirements", check_prd=False)

    def test_missing_native_check(self):
        with unittest.mock.patch("tools.pdlc.native.subprocess.run", side_effect=FileNotFoundError):
            with self.assertRaises(OSError):
                self.call("submit")
        self.assertEqual(self.call("status")["generation"], 1)

    def test_source_change_invalidates_handoff(self):
        self.accept()
        self.source.write_text("New evidence")
        self.assertEqual(self.call("status")["state"], "invalidated")
        with self.assertRaises(Denied):
            self.call("requirements", check_prd=False)

    def test_missing_and_draft(self):
        self.doc.write_text(self.doc.read_text().replace("status: final", "status: draft"))
        with self.assertRaisesRegex(Denied, "draft"):
            self.call("submit")
        self.doc.write_text(self.doc.read_text().replace("status: draft", "status: final"))
        self.source.unlink()
        with self.assertRaisesRegex(Denied, "sample.md"):
            self.call("submit")

    def test_broken_index_and_ids(self):
        original = self.doc.read_text()
        self.doc.write_text(original.replace("## Users", "## Unknown"))
        with self.assertRaisesRegex(Denied, "users"):
            self.call("submit")
        self.doc.write_text(original.replace("OBL-1", "OBL-9"))
        with self.assertRaisesRegex(Denied, "OBL-9"):
            self.call("submit")

    def test_inherited_completion(self):
        project = Path(__file__).resolve().parents[2]
        extra = self.t.root / "extension.md"
        extra.write_text("---\nextends: prd\n---\n## Acceptance criteria\nObservable checks.\n")
        out = self.t.root / "merged.md"
        result = subprocess.check_output([
            "uv", "run", "--offline", "_bmad/scripts/list_templates.py", str(extra),
            "--project-root", ".", "--root", ".agents/skills", "--template", "prd",
            "--merge", str(out)], cwd=project)
        self.assertFalse(json.loads(result)["templates"][0]["removed"])
        text = out.read_text(encoding="utf-8")
        self.assertIn("three bands", text)
        self.assertIn("Observable checks.", text)

    def test_unperformed_review_cannot_change_state(self):
        submitted = self.call("submit")
        review = self.t.review
        review["candidate"] = submitted["candidate"]
        for status, context, error, message in [
            ("interrupted", "session-b", Invalid, "incomplete"),
            ("complete", "session-a", Denied, "independence"),
        ]:
            review.update(status=status, context=context)
            self.t.report.write_text(json.dumps(review))
            with self.assertRaisesRegex(error, message):
                self.call("record-review", actor=context)
            self.assertEqual(self.call("status"), submitted)

    def test_native_closure_stops_handoff(self):
        self.t.case.update(action="no-build", closure=dict(
            rationale="Target met", residual_obligations="Monitor", reopen="Target missed"))
        self.t.path.write_text(json.dumps(self.t.case))
        result = self.accept("no-build")
        self.assertEqual(result["state"], "closed")
        with self.assertRaises(Denied):
            self.call("requirements", check_prd=False)

    def test_example_and_comment_cannot_supply_trace(self):
        self.doc.write_text(self.doc.read_text() + "INV-2.1 and DEC-5 are required.")
        (self.t.inputs / "handoff.md").write_text(
            "OBL-1 | John | second sample | Options\nINV-2.2\n<!-- INV-2.1 -->\n~~~\nDEC-5\n~~~")
        errors = self.call("status")["native"]["errors"]
        for key in ("INV-2.1", "DEC-5"):
            self.assertIn("missing handoff ID " + key, errors)
