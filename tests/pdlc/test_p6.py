import unittest
from unittest.mock import patch

import test_p4
from test_wizard import answer, review
from tools.pdlc import Invalid, p6, wizard


class Checkpoint(unittest.TestCase):
    def test_before_options(self):
        t = test_p4.Pipeline()
        self.addCleanup(t.doCleanups)
        t.setUp()
        t.approve()
        t.write(test_p4.BODY)
        with self.assertRaises(Invalid):
            p6.requirements()
        with patch.object(wizard, "launch", lambda role, packet: review(packet)), \
                patch("builtins.input", answer("IMPORT", "OBSERVED", "SIGN")):
            wizard.run(t.journal())
        before = wizard.snapshot(t.folder)
        with patch.object(wizard, "launch", self.fail):
            source, _ = p6.requirements()
            with self.assertRaisesRegex(Invalid, "OBL-1"):
                p6.eligible(source)
            self.assertEqual(wizard.snapshot(t.folder), before)
            t.write(test_p4.BODY + "Changed")
            with self.assertRaisesRegex(Invalid, "historical"):
                p6.requirements()


def document(choice="reuse"):
    return f"""---
template: tech-evaluation
status: draft
---
## Decision scope and disqualifiers
{p6.WEIGHTS} Keep the manual fallback.
## Candidates
Compare the existing desk process and alternatives.
## Evaluation matrix
| Path | Status | Fit | Safety | Cost | Reversibility | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| build | exclude | - | - | - | - | No budget evidence |
| buy | exclude | - | - | - | - | Unknown access |
| reuse | compare | 4 | 4 | 3 | 5 | Existing board |
| process | compare | 3 | 5 | 2 | 5 | Additional labor |
| no-build | compare | 5 | 5 | 5 | 5 | 99% timely |
## TCO and lock-in
Reuse cost unknown. Paper sheets remain the fallback.
## Recommendation
Choice: {choice}
{"Disposition: close" if choice == "no-build" else ""}
Reason: Preserve paper fallback and verify monthly.
"""


class Options(unittest.TestCase):
    def setUp(self):
        import tempfile
        from pathlib import Path
        from test_r2 import answers
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name)
        self.enterContext(patch.object(p6, "ROOT", base))
        self.enterContext(patch.object(p6.b1, "ROOT", base))
        self.enterContext(patch.object(p6.r2, "ROOT", base / "r2"))
        self.folder = base / "p6facilities"
        self.folder.mkdir()
        self.journal = self.folder / "journal"
        self.journal.mkdir()
        self.path = self.folder / "evaluation.md"
        self.path.write_text(document(), encoding="utf-8")
        self.policy = base / "r2/case-p6facilities"
        self.policy.mkdir(parents=True)
        self.context = dict(case="p6facilities", phase="Options",
                            brief="Meeting room readiness. Simulated approved Requirements fixture only.")
        p6.b1.save(self.policy / "context.json", self.context)
        with patch("builtins.input", answers("FREEZE")):
            p6.r2.edit(self.policy, self.context, p6.rubric(), None)
        self.pin = p6.digest(p6.r2.latest(self.policy, self.context))
        self.enterContext(patch.object(p6, "evaluation_template", return_value="Synthetic template"))

    def log(self):
        return p6.OptionsJournal(self.journal, self.policy, self.context, self.pin, p6.facilities())

    @staticmethod
    def agent(role, packet):
        from tools.pdlc import assessment
        form = assessment.form(packet)
        safety = review(packet)["safety"]
        for row in safety.values():
            row["evidence"] = "evaluation.md"
        return dict(form, scores=packet["policy"]["dimensions"], safety=safety,
                    narrative="Simulated Options review", verdict="accepted")

    def run_case(self, *steps, agent=None):
        with patch("builtins.input", answer(*steps)), patch.object(wizard, "launch", agent or self.agent):
            return wizard.run(self.log())

    def test_selection(self):
        self.assertIn("Select reuse", self.run_case("IMPORT", "OBSERVED", "SIGN"))
        self.assertIn("Select reuse", self.run_case(agent=self.fail))
        self.path.write_text(document("no-build"), encoding="utf-8")
        with self.assertRaisesRegex(Invalid, "historical"):
            self.run_case(agent=self.fail)

    def test_no_build_browser(self):
        self.path.write_text(document("no-build"), encoding="utf-8")
        def browser(page, validate, check):
            import re
            html = page("")
            self.assertIn("Close without a build", html)
            self.assertIn("Synthetic Options", html)
            self.assertIn('href="#evaluation"', html)
            self.assertNotIn("Only synthetic Requirements", html)
            phrase = re.search("APPROVE [a-f0-9]{10}", html)[0]
            check()
            return validate(dict(action=phrase, confirmation=phrase))
        with patch("tools.pdlc.owner.exchange", browser):
            result = self.run_case("IMPORT", "OBSERVED", "BROWSER")
        self.assertIn("Close without a build", result)
        export = next(self.folder.glob("approved-*/outcome.json"))
        self.assertFalse(p6.json.loads(export.read_text())["downstream_authorized"])
        self.assertIn("Close without a build", self.run_case(agent=self.fail))

    def test_invalid(self):
        for body in [document("buy"), document("other"), document().replace("reuse |", "build |"),
                     document().replace("process |", "other |"), document().replace("Reason:", ""),
                     document().replace("compare | 4", "compare | 8"), document()+"Choice: no-build"]:
            with self.assertRaises(Invalid):
                p6.recommendation(body)

    def test_high_score_safety(self):
        def unsafe(role, packet):
            result = self.agent(role, packet)
            result["safety"]["privacy"]["verdict"] = "fail"
            return result
        with self.assertRaises(wizard.Pause):
            self.run_case("IMPORT", "OBSERVED", "APPROVE bogus", "", agent=unsafe)
        html = p6.viewer.page(*p6.viewer.replay_log(self.log().reader(), 1))
        self.assertIn("unsafe privacy", html)
        self.assertNotIn("Owner approved", html)
        self.assertFalse(list(self.folder.glob("approved-*")))

    def test_revision(self):
        with self.assertRaises(wizard.Pause):
            self.run_case("IMPORT", "OBSERVED", "RETURN", "Prefer current process", "")
        self.path.write_text(document("no-build"), encoding="utf-8")
        self.assertIn("Close without a build", self.run_case("IMPORT", "OBSERVED", "SIGN"))
        html = p6.viewer.page(*p6.viewer.replay_log(self.log().reader(), 1))
        self.assertIn("Superseded · Evaluation", html)
        self.assertIn("Choice: no-build", html)

    def test_change_during_review(self):
        def edit(role, packet):
            self.path.write_text(document("no-build"), encoding="utf-8")
            return self.agent(role, packet)
        with self.assertRaisesRegex(Invalid, "historical"):
            self.run_case("IMPORT", agent=edit)
        self.assertFalse(list(self.journal.glob("*review.json")))

    def test_fixture_pin(self):
        with patch.object(p6, "FIXTURE", self.path), self.assertRaises(Invalid):
            self.log()

    def test_recovery(self):
        from tools.pdlc import recovery
        from pathlib import Path
        from tempfile import TemporaryDirectory
        def interrupt(role, packet):
            wizard.prepare(session, role, packet)
            self.assertIn("synthetic Options", (session / "AGENTS.md").read_text(encoding="utf8"))
            result = self.agent(role, packet)
            p6.b1.save(session / "review.md", result.pop("narrative").encode())
            p6.b1.save(session / "report.json", result)
            raise wizard.Pause
        original = wizard.bmad_bridge.resolve
        def resolve(*args):
            with patch.object(p6.b1, "ROOT", Path(__file__).resolve().parents[2]):
                return original(*args)
        with TemporaryDirectory() as tmp, patch.object(wizard.bmad_bridge, "resolve", resolve):
            session = Path(tmp)
            with self.assertRaises(wizard.Pause):
                self.run_case("IMPORT", agent=interrupt)
            with patch("builtins.input", answer("IMPORT")), patch.object(wizard, "launch", self.fail):
                recovery.recover(self.log().reader(), session)
            self.assertIn("Select reuse", self.run_case("OBSERVED", "SIGN", agent=self.fail))

    def test_facilities_import(self):
        # Supplied Windows tables and recommendation with scaffolding for omitted sections.
        from pathlib import Path
        text = Path(__file__).with_name("facilities-evaluation.md").read_text(encoding="utf8")
        self.assertEqual(p6.recommendation(text), ("no-build", {
            "build": 150, "buy": None, "reuse": 240, "process": 390, "no-build": 460}))
        raw = text.replace("\n", "\r\n").encode("utf-8-sig")
        self.path.write_bytes(raw)

        def stop_before_review(role, packet):
            self.assertEqual(role, "review")
            self.assertEqual(packet["documents"]["evaluation.md"].encode(), raw)
            self.assertIn("initiative remains open", packet["documents"]["handoff.md"])
            raise wizard.Pause

        with patch.object(p6.b1, "session_binary", self.fail), self.assertRaises(wizard.Pause):
            self.run_case("IMPORT", agent=stop_before_review)
        self.assertEqual(self.path.read_bytes(), raw)
        self.assertFalse(list(self.folder.glob("approved-*")))
        self.assertIn("initiative remains open", self.run_case("OBSERVED", "SIGN"))
        html = p6.viewer.page(*p6.viewer.replay_log(self.log().reader(), 1))
        self.assertIn("initiative remains open", html)
        self.assertNotIn("Close without a build", html)
        export = next(self.folder.glob("approved-*"))
        outcome = p6.json.loads((export / "outcome.json").read_text())
        self.assertFalse(outcome["downstream_authorized"])
        self.assertIn("monitoring", outcome["outcome"])
        self.assertEqual(self.path.read_bytes(), raw)

    def test_ambiguous_import(self):
        text = document("no-build")
        header = next(line for line in text.splitlines() if line.startswith("| Path"))
        for bad in (text.replace("tech-evaluation", "prd"), text.replace("---\n", "", 1),
                    text.replace(header, header + "\n" + header),
                    text.replace("Fit | Safety", "Safety | Fit"),
                    text.replace("Disposition: close", "Disposition: close\nDisposition: monitor"),
                    text.replace("Disposition: close", "Disposition: maybe"),
                    text.replace("Choice: no-build", "Choice: reuse"),
                    text.replace("## Candidates", "## Unknown"),
                    text.replace("| build | exclude", "| build | compare")):
            with self.subTest(bad=bad), self.assertRaises(Invalid):
                p6.recommendation(bad)

    def test_closure_requires_visible_recommendation_disposition(self):
        text = document("no-build").replace("Disposition: close", "")
        for variant in (text, text.replace("status: draft", "Disposition: close"),
                        text + "<!-- Disposition: close -->", text + "Disposition: monitor"):
            self.assertIn("initiative remains open", p6.evaluate_options(variant)[2])
        self.assertEqual(p6.evaluate_options(text + "Disposition: close")[2], "Close without a build")
