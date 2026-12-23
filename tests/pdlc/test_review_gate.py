"""R1 offline eligibility and immutable B2 replay."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from test_b2 import packet, result
from tools.pdlc import Invalid, b1, b2, b2_trial as trial, digest, review_gate


class Eligibility(unittest.TestCase):
    def check(self, **changes):
        data = dict(version=1, candidate="revision", context="independent",
                    status="complete", verdict="accepted", total=8000, blockers=[])
        data.update(changes)
        return review_gate.evaluate(data, candidate="revision", reviewer="independent",
                                    excluded=("owner", "author"), threshold=8000)

    def test_policy(self):
        self.assertEqual(self.check(), [])
        self.assertEqual(len(self.check(total=7999, verdict="rejected", blockers=["risk"])), 3)
        self.assertTrue(self.check(total=10000, blockers=["risk"]))

    def test_closed_contract(self):
        for change in [dict(version=True), dict(version=2), dict(candidate="old"),
                       dict(status="partial"), dict(context="author"), dict(total=True),
                       dict(total=10001), dict(blockers=[" "]), dict(blockers={}),
                       dict(approved=True), dict(verdict="maybe")]:
            with self.subTest(change=change), self.assertRaises(Invalid):
                self.check(**change)
        with self.assertRaises(Invalid):
            review_gate.evaluate({}, candidate="revision", reviewer="r", excluded=(), threshold=0)

    def test_arbitrary_artifacts(self):
        for docs in [{"process.md": "# Process"}, {"records": [1, 2], "flow": {"a": "b"}}]:
            key = digest(docs)
            review = dict(version=1, candidate=key, context="r", status="complete",
                          verdict="accepted", total=8500, blockers=[])
            for excluded, threshold in [(("producer",), 8500), (("producer",), 9000)]:
                self.assertEqual(bool(review_gate.evaluate(review, candidate=key, reviewer="r",
                                                          excluded=excluded, threshold=threshold)),
                                 threshold > 8500)
            with self.assertRaises(Invalid):
                review_gate.evaluate(review, candidate=key, reviewer="r", excluded=("r",), threshold=0)


class Compatibility(unittest.TestCase):
    def setUp(self):
        self.data = packet()
        self.data["documents"]["another"] = "source"
        self.report = result(self.data, "fresh")
        self.report["scenarios"] = ["pass", "fail"]
        for section in ("scores", "safety", "findings"):
            for entry in self.report[section].values():
                entry["evidence"] = ["DEC-3", "another"]

    def assess(self):
        return b2.assess(self.data, self.report, "fresh")

    def test_all_references_required(self):
        for section in ("scores", "safety", "findings"):
            item = next(iter(self.report[section].values()))
            for bad in [[], ["DEC-3", "unknown"], ["DEC-3", {}], [" "], None]:
                with self.subTest(section=section, bad=bad), patch.dict(item, evidence=bad):
                    if section == "findings":
                        with self.assertRaises(Invalid):
                            self.assess()
                    else:
                        self.assertTrue(self.assess())

    def test_malformed_and_misreported(self):
        for change in [dict(scenarios=[]), dict(scenarios=["pass", " "]), dict(total="10000"),
                       dict(findings={"B2-F01": None}), dict(context=b1.AUTHOR)]:
            with patch.dict(self.report, change), self.assertRaises(Invalid):
                self.assess()
        self.report["total"] = 9999
        self.assertTrue(self.assess())

    def test_changed_receipt_stops_before_observation(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(trial, "run_role") as launch:
            folder = Path(tmp)
            b1.save(folder / "discovery-1-session.json",
                    dict(candidate=self.data["candidate"], reviewer="fresh"))
            b1.save(folder / "discovery-1-result.json",
                    dict(report=dict(self.report, summary="changed"), checksum=digest(self.report)))
            with self.assertRaisesRegex(Invalid, "stale"):
                trial.isolated(folder, "discovery-1", self.data)
            launch.assert_not_called()

    def test_resume(self):
        self.assertEqual(self.assess(), [])
        replay(self, self.data, self.report)


def replay(case, data, report):
    """Reconstruct disposable envelopes only. Stop at the first owner prompt."""
    with tempfile.TemporaryDirectory() as tmp, patch.object(trial, "run_role") as launch, \
            patch.object(b2, "candidate", return_value=(data, {}, {})), \
            patch.object(trial, "choose", return_value=False) as choose:
        folder = Path(tmp)
        b1.save(folder / "discovery-1-session.json",
                dict(candidate=data["candidate"], reviewer=report["context"]))
        b1.save(folder / "discovery-1-result.json", dict(report=report, checksum=digest(report)))
        before = trial.snapshot(folder)
        case.assertIsNone(trial.phase(folder, trial.FIRST, None, lambda: None))
        choose.assert_called_once_with("OBSERVED", report)
        case.assertEqual(before, trial.snapshot(folder))
        with case.assertRaises(Invalid):
            trial.isolated(folder, "discovery-1", dict(data, candidate="other"))
        launch.assert_not_called()
