import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.pdlc import Invalid, b1, digest, r2
from test_b2 import result


def criteria(topic="privacy"):
    return {k: dict(weight=20, guidance="Check evidence for " + k)
            for k in (*r2.COMMON, topic)}


def answers(*entries):
    values = iter(entries)
    return lambda prompt: prompt.split("Type ")[1].split(" >")[0] if prompt.startswith("Type ") else next(values)


class Rubric(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.context = dict(case="hr", phase="Requirements", brief="Synthetic leave requests")
        b1.save(self.root / "context.json", self.context)

    def freeze(self, *commands):
        prior = r2.latest(self.root, self.context)
        with patch("builtins.input", answers(*commands, "FREEZE")):
            r2.edit(self.root, self.context, criteria(), prior)
        return digest(r2.latest(self.root, self.context))

    def test_weights(self):
        for weight in [False, 0, 21, -1, 20.0, "20"]:
            rows = criteria()
            rows["privacy"]["weight"] = weight
            with self.assertRaises(Invalid):
                r2.validate(rows)
        for key in ("privacy", "traceability"):
            rows = criteria()
            del rows[key]
            with self.assertRaises(Invalid):
                r2.validate(rows, False)

    def test_no_implicit_approval(self):
        with patch("builtins.input", side_effect=["FREEZE", "APPROVE"]):
            r2.edit(self.root, self.context, criteria(), None)
        self.assertIsNone(r2.latest(self.root, self.context))
        with self.assertRaises(Invalid):
            r2.packet(self.root, self.context, {"a": "b"}, {}, None)

    def test_revise(self):
        first = self.freeze()
        path = self.root / "approved-000001.json"
        original = path.read_bytes()
        second = self.freeze("ADD payroll", "20", "Verify payroll evidence", "REMOVE privacy",
                             "EDIT payroll", "25", "", "FREEZE", "EDIT consistency", "15", "")
        latest = r2.latest(self.root, self.context)
        self.assertEqual(latest["previous"], first)
        self.assertEqual(latest["criteria"]["payroll"]["weight"], 25)
        self.assertNotEqual(first, second)
        self.assertEqual(path.read_bytes(), original)
        with self.assertRaises(Invalid):
            r2.packet(self.root, self.context, {"a": "b"}, {}, first)
        path.write_bytes(original.replace(b"privacy", b"secrets"))
        with self.assertRaises(Invalid):
            r2.latest(self.root, self.context)

    def test_r1_binding(self):
        pin = self.freeze()
        args = (self.root, self.context, {"DEC-3": "synthetic"}, {}, pin)
        report = result(r2.packet(*args), "fresh")
        for key in ("arithmetic", "counterexample", "scenarios", "summary"):
            del report[key]

        def check(producer="writer"):
            return r2.assess(*args, report, "fresh", producer)

        self.assertEqual(check(), [])
        with self.assertRaises(Invalid):
            check("fresh")
        report["safety"]["privacy"]["verdict"] = "fail"
        self.assertTrue(check())
        report["safety"]["privacy"]["verdict"] = "pass"
        report["scores"]["privacy"]["points"] = 0
        report["total"] = 8000
        self.assertFalse(check())
        report["scores"]["consistency"]["points"] -= 1
        report["total"] -= 1
        self.assertTrue(check())
        with patch.dict(args[2], {"DEC-3": "changed"}), self.assertRaises(Invalid):
            check()
        args = (*args[:-1], self.freeze("EDIT privacy", "", "Updated guidance"))
        with self.assertRaises(Invalid):
            check()

    def test_two_agent_proposals_and_resume(self):
        make = tempfile.mkdtemp
        def simulate(*args, cwd, **kwargs):
            data = json.loads((cwd / "context.json").read_bytes())
            b1.save(cwd / "proposal.json", criteria(data["brief"]))

        with patch.object(r2, "ROOT", self.root), patch.object(sys.stdin, "isatty", return_value=True), \
                patch.object(sys.stdout, "isatty", return_value=True), patch.object(b1, "prepare_session"), \
                patch.object(r2.subprocess, "run", simulate), patch.object(r2.tempfile, "mkdtemp",
                side_effect=lambda **kw: make(dir=self.root)):
            for topic in ("payroll", "refunds"):
                with patch("builtins.input", answers(topic, "Discovery", topic, "FREEZE")):
                    r2.main()
                with patch("builtins.input", answers(topic, "")):
                    r2.main()
                folder = self.root / ("case-" + topic)
                record = r2.latest(folder, json.loads((folder / "context.json").read_bytes()))
                self.assertIn(topic, record["criteria"])

    def test_unchanged_revision_keeps_review_current(self):
        pin = self.freeze()
        self.assertEqual(pin, self.freeze())
        self.assertEqual(r2.latest(self.root, self.context)["version"], 1)

    def test_missing_latest_receipt_prevents_rollback(self):
        old = self.freeze()
        self.freeze("EDIT privacy", "", "Changed guidance")
        (self.root / "approved-000002.json").rename(self.root / "parked")
        with self.assertRaisesRegex(Invalid, "Missing approval"):
            r2.packet(self.root, self.context, {"doc": "text"}, {}, old)

    def test_pin_detects_rewritten_receipt(self):
        self.freeze()
        path = self.root / "approved-000001.json"
        data = json.loads(path.read_bytes())
        data["record"]["criteria"]["privacy"]["guidance"] = "Changed"
        data["checksum"] = digest(data["record"])
        path.write_text(json.dumps(data))
        with self.assertRaisesRegex(Invalid, "version pin"):
            r2.latest(self.root, self.context)

    def test_legacy_receipt_and_context_change(self):
        pin = self.freeze()
        legacy = self.root / "legacy"
        legacy.mkdir()
        b1.save(legacy / "context.json", self.context)
        record = r2.latest(self.root, self.context)
        b1.save(legacy / "approved-000001.json", dict(record=record, checksum=pin))
        self.assertEqual(r2.latest(legacy, self.context), record)
        with self.assertRaisesRegex(Invalid, "Context changed"):
            r2.latest(legacy, dict(self.context, phase="Discovery"))

    def test_guidance_limits_and_details(self):
        rows = criteria()
        for bad in ("  \n", "x\x1b[2J", "x\rhidden\x00", "x" * 16385, None):
            rows["privacy"]["guidance"] = bad
            with self.assertRaises(Invalid):
                r2.validate(rows)
        rows["privacy"]["guidance"] = "Long " + "x" * 501 + "\r\nFull credit"
        with patch("builtins.print") as display:
            r2.show(rows)
            self.assertNotIn("Full credit", str(display.call_args_list))
            r2.show_details("DETAILS privacy", rows)
            self.assertIn("Full credit", str(display.call_args_list))

    def test_offline_import(self):
        case = self.root / "case-hr"
        case.mkdir()
        b1.save(case / "context.json", self.context)
        rows = criteria()
        rows["privacy"]["guidance"] = "x" * 506
        raw = json.dumps(rows, indent=2).encode()
        b1.save(self.root / "proposal.json", raw)
        with patch.object(r2, "ROOT", self.root), patch.object(r2, "propose") as launch, \
                patch.object(sys.stdin, "isatty", return_value=True), \
                patch.object(sys.stdout, "isatty", return_value=True):
            with self.assertRaisesRegex(Invalid, "No local proposal"):
                r2.main("hr")
            with patch("builtins.input", answers("DETAILS", "")):
                r2.main("hr", self.root)
            self.assertIsNone(r2.latest(case, self.context))
            with patch("builtins.input", answers("FREEZE")):
                r2.main("hr")
            self.assertEqual(r2.latest(case, self.context)["criteria"], rows)
            self.assertEqual((case / "proposal.json").read_bytes(), raw)
            with self.assertRaisesRegex(Invalid, "Already frozen"):
                r2.main("hr", self.root)
            launch.assert_not_called()

    def test_wrong_case_and_conflict(self):
        case = self.root / "case-hr"
        case.mkdir()
        b1.save(case / "context.json", self.context)
        b1.save(self.root / "proposal.json", criteria())
        with self.assertRaisesRegex(Invalid, "does not match"):
            r2.recover(self.root, dict(self.context, phase="Discovery"))
        b1.save(case / "proposal.json", criteria("finance"))
        with patch.object(r2, "ROOT", self.root), patch.object(sys.stdin, "isatty", return_value=True), \
                patch.object(sys.stdout, "isatty", return_value=True), self.assertRaisesRegex(Invalid, "conflicting"):
            r2.main("hr", self.root)
        self.assertEqual(json.loads((case / "proposal.json").read_bytes()), criteria("finance"))
