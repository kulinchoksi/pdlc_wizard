"""Offline Simplified MVP contract and legacy compatibility."""
from copy import deepcopy
import unittest

from tools.pdlc import Invalid, assessment as a
from test_wizard import review, clean
from test_b2 import packet


class Contract(unittest.TestCase):
    def setUp(self):
        self.packet = dict(packet(), history={}, reviewer="fresh", documents=clean({"S1": "Submit"}))
        self.raw = a.form(self.packet)
        self.raw.update(narrative="Scope reviewed\nMultiple lines accepted", verdict="accepted",
                        safety=review(self.packet)["safety"], scores=self.packet["policy"]["dimensions"].copy())

    def check(self, **updates):
        return a.check(self.packet, a.normalize(dict(self.raw, **updates)), "fresh")

    def test_scores_and_verdict(self):
        self.assertEqual(self.check(), [])
        self.assertTrue(self.check(verdict="rejected"))
        self.raw["scores"]["coverage"] = 500
        self.assertFalse(self.check())
        self.raw["scores"]["coverage"] = 499
        self.assertTrue(self.check())

    def test_incomplete_stale_or_ambiguous(self):
        for bad in [dict(context="john"), dict(candidate="old"), dict(narrative=" "),
                    dict(scores={}), dict(safety={}), dict(version=3), dict(total=10000),
                    dict(risk="One", optional_risk="Two"), dict(blockers=[])]:
            with self.subTest(bad=bad), self.assertRaises(Invalid):
                self.check(**bad)

    def test_safety_and_evidence(self):
        item = self.raw["safety"]["privacy"]
        for verdict in ("fail", "na", None):
            item["verdict"] = verdict
            self.assertTrue(self.check())
        item.update(verdict="na", accepted=True)
        self.assertFalse(self.check())
        item["evidence"] = ["handoff.md", "missing.md"]
        self.assertTrue(self.check())

    def test_findings(self):
        for status in ("critical", "blocking", "advisory", "deferrable"):
            item = dict(status=status, impact="Risk", evidence="handoff.md")
            self.raw["findings"]["F"] = item
            if status == "deferrable":
                for due in (None, "later", "2028-02-30"):
                    with self.assertRaises(Invalid):
                        self.check(findings={"F": dict(item, owner="HR", due=due)})
                item.update(owner="HR", due="2030-01-01")
            self.assertEqual(bool(self.check()), status in ("critical", "blocking"))
        self.packet["history"] = {"F": "Risk"}
        with self.assertRaises(Invalid):
            self.check(findings={})
        with self.assertRaises(Invalid):
            self.check(findings={"F": dict(item, impact="Reduced")})

    def test_legacy_nonmutation(self):
        for score in (7710, 9170):
            old = review(self.packet, True)
            old.update(total=score, optional_risk="Later concern")
            old["scores"]["coverage"]["points"] -= 10000 - score
            before = deepcopy(old)
            view = a.normalize(old)
            issues = a.check(self.packet, view, "fresh")
            self.assertIn("review rejected", issues)
            self.assertEqual(view["risk"], "Later concern")
            self.assertEqual(view["total"], score)
            self.assertEqual(old, before)
