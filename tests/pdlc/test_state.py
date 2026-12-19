import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

from tools.pdlc import Invalid
from tools.pdlc.state import execute, Denied

HERE = Path(__file__).resolve().parent
POLICY = HERE.parents[1] / "pdlc/policies/discovery.json"


class Transactions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "_bmad-output/initiative-synthetic-labels"
        self.folder = self.root / "_pdlc"
        self.inputs = shutil.copytree(HERE / "discovery", self.folder / "input")
        (self.root / (self.root.name + ".md")).write_text("---\ntype: initiative\n---\n")
        self.record = self.folder / "record.json"
        self.report = self.root / "reviews/discovery-2026-12-19.json"
        self.report.parent.mkdir()
        self.path = self.inputs / "case.json"
        self.case = json.loads(self.path.read_bytes())
        self.review = self.case.pop("review")
        del self.case["approval"]
        self.path.write_text(json.dumps(self.case))
        self.report.write_text(json.dumps(self.review))
        self.generation = 0

    def call(self, op, **changes):
        actor = {"submit": "session-a", "resubmit": "session-a",
                 "record-review": "session-b"}.get(op, "sample-owner")
        args = Namespace(operation=op, actor=actor, reason="synthetic check", plan="D1",
                         report=self.report.name, bundle=None, initiative=self.root,
                         policy=POLICY, generation=self.generation)
        vars(args).update(changes)
        view = execute(args)
        self.generation = view["generation"]
        return view

    def reviewed(self):
        self.call("init")
        self.call("submit")
        return self.call("record-review")

    def test_restart_and_invalidation(self):
        view = self.reviewed()
        cmd = [sys.executable, "-B", "-m", "tools.pdlc", "status", "--initiative",
               str(self.root), "--policy", str(POLICY)]
        self.assertEqual(json.loads(subprocess.check_output(cmd)), view)
        self.assertTrue(view["eligible"])
        with self.assertRaises(Denied):
            self.call("advance", bundle="old")
        with self.assertRaises(Denied):
            self.call("no-build", bundle=view["bundle"])
        accepted = self.call("advance", bundle=view["bundle"])
        self.assertEqual(accepted["phase"], "Requirements")
        self.assertTrue(accepted["authorized"])
        before = self.record.read_bytes()
        (self.inputs / "decision.md").write_text("changed")
        stale = self.call("status")
        self.assertFalse(stale["authorized"])
        self.assertEqual(stale["state"], "invalidated")
        self.assertEqual(self.record.read_bytes(), before)
        self.call("reopen")
        self.call("resubmit")
        with self.assertRaises(Denied):
            self.call("record-review")

    def test_rejection_and_lineage(self):
        self.review["verdict"] = "rejected"
        self.review["findings"]["F-02"] = dict(status="open", impact="missing count")
        self.report.write_text(json.dumps(self.review))
        view = self.reviewed()
        self.assertEqual(view["state"], "blocked")
        with self.assertRaises(Denied):
            self.call("advance", bundle=view["bundle"])
        self.call("reject")
        self.call("resubmit")
        self.report = self.report.with_name("discovery-2026-12-19-r2.json")
        del self.review["findings"]["F-02"]
        self.review["verdict"] = "accepted"
        self.report.write_text(json.dumps(self.review))
        with self.assertRaisesRegex(Denied, "F-02"):
            self.call("record-review")

    def test_closure(self):
        self.case.update(action="no-build", closure=dict(rationale="minimal impact",
                         residual_obligations="none", reopen="volume doubles"))
        self.path.write_text(json.dumps(self.case))
        self.call("init")
        candidate = self.call("submit")["candidate"]
        self.review["candidate"] = candidate
        self.review["findings"]["F-01"]["candidate"] = candidate
        self.report.write_text(json.dumps(self.review))
        view = self.call("record-review")
        self.assertEqual(self.call("no-build", bundle=view["bundle"])["state"], "closed")

    def test_pause_and_replay(self):
        view = self.reviewed()
        self.call("suspend")
        with self.assertRaises(Denied):
            self.call("advance", bundle=view["bundle"])
        self.call("resume")
        with self.assertRaises(Denied):
            self.call("advance", bundle=view["bundle"])
        self.call("abandon")
        with self.assertRaises(Denied):
            self.call("reopen")

    def test_lost_update_and_lock(self):
        self.call("init")
        before = self.record.read_bytes()
        with self.assertRaises(Denied):
            self.call("submit", generation=0)
        with self.assertRaises(Denied):
            self.call("submit", actor="other")
        lock = self.folder / ".lock"
        lock.write_text("orphan")
        with self.assertRaises(FileExistsError):
            self.call("submit")
        self.assertEqual(lock.read_text(), "orphan")
        self.assertEqual(self.record.read_bytes(), before)

    def test_interruption(self):
        view = self.call("init")
        with patch("tools.pdlc.state.os.replace", side_effect=OSError):
            with self.assertRaises(OSError):
                self.call("submit")
        self.assertEqual(view, self.call("status"))
        self.assertEqual(self.call("submit")["generation"], 2)

    def test_corruption(self):
        self.call("init")
        self.record.write_bytes(self.record.read_bytes().replace(b"draft", b"advanced"))
        with self.assertRaises(Invalid):
            self.call("status")
        with self.assertRaises(Denied):
            self.call("init")

    def test_report_changed(self):
        view = self.reviewed()
        self.report.write_bytes(self.report.read_bytes() + b" ")
        self.assertFalse(self.call("status")["eligible"])
        with self.assertRaises(Denied):
            self.call("advance", bundle=view["bundle"])

    def test_reassignment(self):
        self.call("init")
        self.call("reassign", producer="replacement")
        with self.assertRaises(Denied):
            self.call("submit")
        self.case["producer"] = "replacement"
        self.path.write_text(json.dumps(self.case))
        self.call("submit", actor="replacement")

    def test_disposition_requires_new_verification(self):
        finding = self.review["findings"]["F-01"]
        finding["status"] = "open"
        self.report.write_text(json.dumps(self.review))
        self.reviewed()
        self.call("disposition", finding="F-01", reason="verify stop rule")
        self.call("resubmit")
        self.report = self.report.with_name("discovery-2026-12-19-r2.json")
        finding["status"] = "verified"
        self.report.write_text(json.dumps(self.review))
        self.assertTrue(self.call("record-review")["eligible"])
        events = json.loads(self.record.read_bytes())["events"]
        self.assertEqual(events[2]["review"]["findings"]["F-01"]["status"], "open")

    def test_cli_competing_writers(self):
        cmd = [sys.executable, "-B", "-m", "tools.pdlc", "init", "--initiative",
               str(self.root), "--policy", str(POLICY), "--actor", "sample-owner",
               "--plan", "D1", "--reason", "synthetic", "--generation", "0"]
        with subprocess.Popen(cmd, stdout=subprocess.PIPE) as a, \
                subprocess.Popen(cmd, stdout=subprocess.PIPE) as b:
            outputs = [json.loads(p.communicate(timeout=10)[0]) for p in (a, b)]
            self.assertEqual(sum(p.returncode == 0 for p in (a, b)), 1, outputs)
        self.assertEqual(self.call("status")["generation"], 1)

    def test_native_scope(self):
        self.reviewed()
        native = self.root / (self.root.name + ".md")
        native.write_bytes(native.read_bytes() + b"changed")
        self.assertEqual(self.call("status")["state"], "invalidated")
        with self.assertRaises(Invalid):
            self.call("init", initiative=self.root.parent / "initiative-pilot-native-bmad")

    def test_inventory_frozen_at_submission(self):
        self.call("init")
        self.call("submit")
        (self.inputs / "history.json").write_text("{}")
        self.assertIn("stale_submission", self.call("status")["errors"])
        with self.assertRaises(Denied):
            self.call("record-review")

    def test_renamed_replay(self):
        self.reviewed()
        self.call("reject")
        self.call("resubmit")
        self.report = self.report.with_name("discovery-2026-12-19-r2.json")
        self.report.write_text(json.dumps(self.review, indent=4))
        with self.assertRaisesRegex(Denied, "replayed"):
            self.call("record-review")

    def test_return_cannot_erase_unreviewed_inventory(self):
        self.call("init")
        self.call("submit")
        self.call("reject")
        (self.inputs / "history.json").write_text("{}")
        with self.assertRaisesRegex(Denied, "F-01"):
            self.call("resubmit")

    def test_resume_stale_submission_allows_return(self):
        self.reviewed()
        self.call("suspend")
        (self.inputs / "decision.md").write_text("Changed")
        self.assertEqual(self.call("resume")["state"], "invalidated")
        self.call("reopen")
        self.call("resubmit")

    def test_resume_disposition(self):
        self.review["findings"]["F-01"]["status"] = "open"
        self.report.write_text(json.dumps(self.review))
        self.reviewed()
        self.call("suspend")
        self.call("resume")
        self.assertEqual(self.call("disposition", finding="F-01")["state"], "returned")
