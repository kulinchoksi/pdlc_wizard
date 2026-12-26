import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import test_p6
from test_wizard import answer
from tools.pdlc import Invalid, assessment, b1, p7, r2, viewer, wizard

DESIGN = """# Stockroom design
## Proposed solution
Selection: reuse
DEC-1 reuse the console. CAP-1 show both quantities and an accessible mismatch alert.
| ID | Verification |
|---|---|
| CAP-2 | Retry the same exception. Expect one queued entry. |
| OKR-1 | Measure 99 of 100 confirmations within two seconds. |
## Integration and data flows
Console posts exception to queue. Audit every state change.
| State | Feedback |
|---|---|
| Failed | Retain form and announce retry. |
## Operational and security posture
Access INV-1 deny other rooms. Money INV-2 verify no payment or stock writes.
Privacy INV-3 expire audit events after 30 days.
Recovery OBL-1 stock operations lead rehearses restore before rollout.
"""


class Intake(unittest.TestCase):
    def test_options_decisions(self):
        for choice in ("reuse", "no-build", "monitor"):
            with self.subTest(choice=choice):
                t = test_p6.Options()
                try:
                    t.setUp()
                    if choice != "reuse":
                        text = test_p6.document("no-build")
                        if choice == "monitor":
                            text = text.replace("Disposition: close", "")
                        t.path.write_text(text, encoding="utf8")
                    with self.assertRaises(wizard.Pause):
                        t.run_case("IMPORT", "OBSERVED", "")
                    with self.assertRaisesRegex(Invalid, "owner-approved"):
                        p7.selected(t.log().reader(), 1)
                    t.run_case("SIGN")
                    before = wizard.snapshot(t.journal)
                    if choice == "reuse":
                        source, prior, _ = p7.intake("FACILITIES")
                        self.assertEqual(source["selection"], "reuse")
                        self.assertIn("CAP-1", p7.inventory(source))
                        t.path.write_text("changed")
                        with self.assertRaisesRegex(Invalid, "historical"):
                            prior.check()
                    else:
                        with self.assertRaisesRegex(Invalid, "No selected"):
                            p7.intake("FACILITIES")
                    self.assertEqual(before, wizard.snapshot(t.journal))
                finally:
                    t.doCleanups()

    def test_format_and_coverage(self):
        source = p7.stockroom()
        p7.validate(DESIGN, source)
        p7.validate(DESIGN.replace("Selection: reuse", "**Selection:** `Reuse`"), source)
        with self.assertRaises(Invalid):
            p7.validate(DESIGN + "Selection: build", source)
        with self.assertRaisesRegex(Invalid, "Describe safety"):
            p7.validate(DESIGN.split("Access INV")[0] +
                        "Access Money Privacy Recovery\n## Risks\nINV-1 INV-2 INV-3 OBL-1", source)
        p7.validate("\ufeff---\r\ntemplate: solution-design\r\n---\r\n" + DESIGN, source)
        for key in p7.inventory(source) + ["Access", "Money", "Privacy", "Recovery",
                                          "Selection: reuse", "Integration and data flows"]:
            with self.subTest(key=key), self.assertRaises(Invalid):
                p7.validate(DESIGN.replace(key, "other") + f"\n<!-- {key} -->\n", source)
        with self.assertRaises(Invalid):
            p7.validate("---\ntemplate: prd\n---\n" + DESIGN, source)


class Design(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=b1.ROOT / "_bmad-output")
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.enterContext(patch.object(p7, "ROOT", root))
        self.enterContext(patch.object(r2, "ROOT", root / "policy"))
        for stream in (p7.sys.stdin, p7.sys.stdout):
            self.enterContext(patch.object(stream, "isatty", return_value=True))
        self.base = root / "p7stockroom"
        self.base.mkdir()
        self.file = self.base / "design.md"
        self.file.write_bytes(DESIGN.encode())
        self.enterContext(patch.object(b1, "session_binary", self.fail))

    def run_case(self, *commands, agent=None, mode="", session=None):
        with patch("builtins.input", answer(*commands)), patch.object(wizard, "launch", agent or self.agent):
            p7.main("STOCKROOM", mode, session)

    def agent(self, role, packet):
        self.assertEqual(role, "review")
        self.assertIn("OBL-1", packet["documents"]["handoff.md"])
        result = test_p6.Options.agent(role, packet)
        result["narrative"] = "Simulated Design review"
        for row in result["safety"].values():
            row["evidence"] = "design.md"
        return result

    def test_browser_and_replay(self):
        def browser(page, validate, check):
            html = page("")
            self.assertIn("Synthetic Design", html)
            self.assertIn('href="#design"', html)
            self.assertIn("OBL-1", html)
            self.assertNotIn("Candidate ranking", html)
            phrase = re.search("APPROVE [a-f0-9]{10}", html)[0]
            check()
            return validate(dict(action=phrase, confirmation=phrase))
        with patch("tools.pdlc.owner.exchange", browser):
            self.run_case("FREEZE", "SIGN", "IMPORT", "OBSERVED", "BROWSER")
        prompt = next(self.base.glob("winston-*")).read_text(encoding="utf8")
        for marker in ("## Proposed solution", "## States and microcopy"):
            self.assertIn(marker, prompt)
        export = next(self.base.glob("approved-*"))
        self.assertEqual((export / "design.md").read_bytes(), DESIGN.encode())
        outcome = json.loads((export / "outcome.json").read_bytes())
        self.assertFalse(outcome["downstream_authorized"])
        self.assertEqual(outcome["upstream"], p7.PIN)
        with patch.object(viewer, "open_snapshot") as view:
            self.run_case(mode="VIEW", agent=self.fail)
            view.assert_called_once()
        with patch.object(p7, "FIXTURE", self.file), self.assertRaisesRegex(Invalid, "Changed"):
            self.run_case(agent=self.fail)
        self.file.write_text("changed")
        with self.assertRaisesRegex(Invalid, "historical"):
            self.run_case(agent=self.fail)

    def test_unsafe_and_revision(self):
        def unsafe(role, packet):
            report = self.agent(role, packet)
            report["safety"]["access"]["verdict"] = "fail"
            return report
        with self.assertRaises(wizard.Pause):
            self.run_case("FREEZE", "SIGN", "IMPORT", "OBSERVED", "RETURN", "Fix access", "", agent=unsafe)
        self.file.write_text(DESIGN + "\nVerify supervisor authorization on every request.")
        self.run_case("IMPORT", "OBSERVED", "RETURN", agent=unsafe)
        self.assertFalse(list(self.base.glob("approved-*")))
        self.assertTrue(list(self.base.glob("held-*")))

    def test_offline_recovery(self):
        session = self.base / "session"
        session.mkdir()
        def interrupt(role, packet):
            wizard.prepare(session, role, packet)
            self.assertIn("synthetic Design", (session / "AGENTS.md").read_text(encoding="utf8"))
            report = self.agent(role, packet)
            for identity in ("winston", "sally"):
                with self.assertRaisesRegex(Invalid, "shared reviewer"):
                    assessment.check(packet, assessment.normalize(dict(report, context=identity)), identity)
            b1.save(session / "review.md", report.pop("narrative").encode())
            b1.save(session / "report.json", report)
            raise wizard.Pause
        with self.assertRaises(wizard.Pause):
            self.run_case("FREEZE", "SIGN", "IMPORT", agent=interrupt)
        self.run_case("IMPORT", mode="RECOVER", session=session, agent=self.fail)
        self.run_case("OBSERVED", "SIGN", agent=self.fail)
        self.assertTrue(list(self.base.glob("approved-*")))
