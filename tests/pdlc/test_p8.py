import json
import re
import unittest
from unittest.mock import patch

import test_p7
from test_wizard import answer
from tools.pdlc import Invalid, assessment, b1, p8, viewer, wizard


STORIES = '''
[[entry]]
id = 2
type = "story"
title = "Report discrepancies"
description = "Reuse the stock console for a single submission."
after = [1]
covers = ["CAP-1", "CAP-2", "DEC-1", "F-1", "OKR-1", "F-6"]
verify = "Return the original ID on repeat within the response objective."
test = "Drop the dedup response, resolve and retry. Expect one exception."

[[entry]]
id = 3
type = "story"
title = "Resolve with scoped permissions"
description = "Supervisors resolve exceptions without financial or inventory writes."
after = [2]
covers = ["INV-1", "INV-2", "INV-3", "OBL-1"]
verify = "Deny wrong rooms and verify audit retention and restore before rollout."
test = "Restore the audit store then resolve in another room. Expect rejection."
'''


class Planning(unittest.TestCase):
    def setUp(self):
        design = test_p7.Design()
        self.addCleanup(design.doCleanups)
        design.setUp()
        self.design = design
        self.enterContext(patch.object(p8, "ROOT", design.base.parent / "p8"))
        self.base = p8.ROOT / p8.CASE
        self.path = self.base / p8.SLUG / "tickets/tickets.toml"

    def approve_design(self):
        def reviewer(role, packet):
            report = self.design.agent(role, packet)
            report["risk"] = "Interface confirmations outstanding"
            report["findings"]["F-6"] = dict(status="advisory", evidence="design.md",
                                             impact="Lost response can create duplicate")
            return report
        self.design.run_case("FREEZE", "SIGN", "IMPORT", "OBSERVED", "SIGN",
                             "Console team must resolve F-6 before implementation", agent=reviewer)

    def run_case(self, *commands, agent=None, mode="", session=None):
        with patch("builtins.input", answer(*commands)), patch.object(wizard, "launch", agent or self.agent):
            p8.main(mode, session)

    def prepare(self):
        self.approve_design()
        with self.assertRaises(wizard.Pause):
            self.run_case("FREEZE", "SIGN", "")
        self.assertEqual(self.path.read_bytes(), p8.seed().encode())
        self.path.write_bytes((p8.seed() + STORIES).encode())

    def agent(self, role, packet):
        report = self.design.agent(role, packet)
        self.assertIn("Console team must resolve F-6", packet["documents"]["handoff.md"])
        self.assertIn("F-6", packet["documents"]["tickets.toml"])
        report["narrative"] = "Simulated independent planning review"
        for row in report["safety"].values():
            row["evidence"] = "plan.md"
        with self.assertRaisesRegex(Invalid, "shared reviewer"):
            assessment.check(packet, assessment.normalize(dict(report, context="sofia")), "sofia")
        return report

    def test_gate_and_trace(self):
        self.approve_design()
        src, _ = p8.intake()
        raw = p8.seed() + STORIES
        self.assertIn("Implementation HOLD", p8.plan(src, raw.encode()))
        for text in ("", p8.seed(), STORIES, raw.replace("F-6", "F-66"),
                     raw.replace("hitl = true", "hitl = false"), raw.replace('"OKR-1", "F-6"', '"OKR-1"'),
                     raw.replace('"CAP-2", ', ""), raw.replace('"OBL-1"', '"INV-1"'),
                     raw.replace("test =", "missing ="), raw.replace("verify =", "missing ="),
                     raw.replace("after = [2]", "after = []"),
                     raw.replace("after = [2]", "after = [9]"),
                     raw.replace("after = [1]", "after = [3]"),
                     raw.replace("id = 3", "id = 2")):
            with self.subTest(text=text), self.assertRaises(Invalid):
                p8.plan(src, text.encode())

    def test_unapproved_and_stale(self):
        with self.assertRaises(wizard.Pause):
            self.design.run_case("FREEZE", "SIGN", "IMPORT", "OBSERVED", "")
        with self.assertRaisesRegex(Invalid, "Owner-approved"):
            p8.intake()
        self.design.run_case("SIGN")
        self.design.file.write_text("changed")
        with self.assertRaisesRegex(Invalid, "historical"):
            p8.intake()

    def test_browser_hold(self):
        self.prepare()
        def browser(page, validate, check):
            html = page("")
            self.assertIn("Planning · Implementation HOLD", html)
            self.assertIn("F-6", html)
            self.assertIn('href="#plan"', html)
            phrase = re.search("APPROVE [a-f0-9]{10}", html)[0]
            check()
            return validate(dict(action=phrase, confirmation=phrase))
        with patch("tools.pdlc.owner.exchange", browser):
            self.run_case("IMPORT", "OBSERVED", "BROWSER")
        export = next(self.base.glob("approved-*"))
        receipt = json.loads((export / "readiness.json").read_bytes())
        self.assertEqual(receipt["status"], "HOLD")
        self.assertIn("F-6", receipt["prerequisites"])
        self.assertIn("OBL-1", receipt["followups"])
        self.assertFalse(receipt["implementation_authorized"])
        self.assertFalse(receipt["rollout_authorized"])
        self.assertEqual((export / "tickets.toml").read_bytes(), self.path.read_bytes())
        with patch.object(viewer, "open_snapshot") as view:
            self.run_case(agent=self.fail, mode="VIEW")
            view.assert_called_once()
        self.path.write_bytes(self.path.read_bytes() + b"\n")
        with self.assertRaisesRegex(Invalid, "historical"):
            self.run_case(agent=self.fail)

    def test_change_during_review(self):
        self.prepare()
        def changed(role, packet):
            self.path.write_text("changed")
            return self.agent(role, packet)
        with self.assertRaisesRegex(Invalid, "historical"):
            self.run_case("IMPORT", agent=changed)
        self.assertFalse(list(self.base.glob("approved-*")))

    def test_review_recovery(self):
        self.prepare()
        folder = self.base / "session"
        folder.mkdir()
        def interrupt(role, packet):
            wizard.prepare(folder, role, packet)
            self.assertIn("synthetic Planning", (folder / "AGENTS.md").read_text(encoding="utf8"))
            report = self.agent(role, packet)
            b1.save(folder / "review.md", report.pop("narrative").encode())
            b1.save(folder / "report.json", report)
            raise wizard.Pause
        with self.assertRaises(wizard.Pause):
            self.run_case("IMPORT", agent=interrupt)
        self.run_case("IMPORT", mode="RECOVER", session=folder, agent=self.fail)
        self.run_case("OBSERVED", "SIGN", agent=self.fail)
        self.assertTrue(list(self.base.glob("approved-*/readiness.json")))

    def test_unsafe_review_and_revision_limit(self):
        self.prepare()
        def unsafe(role, packet):
            report = self.agent(role, packet)
            report["safety"]["privacy"]["verdict"] = "fail"
            return report
        with self.assertRaises(wizard.Pause):
            self.run_case("IMPORT", "OBSERVED", "RETURN", "Improve privacy test", "", agent=unsafe)
        self.path.write_bytes(self.path.read_bytes().replace(b"Restore the audit", b"Check retention and restore the audit"))
        self.run_case("IMPORT", "OBSERVED", agent=unsafe)
        self.assertFalse(list(self.base.glob("approved-*")))
        self.assertTrue(list(self.base.glob("held-*/HOLD.md")))
