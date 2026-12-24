"""Replay saved Wizard trials offline, including interrupted and terminal checkpoints."""
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from tools.pdlc import Invalid, assessment, r2, reading, viewer as v, wizard as w
import test_wizard as fixtures


class Viewer(unittest.TestCase):
    def setUp(self):
        t = self.t = fixtures.Trial()
        t.setUp()
        self.addCleanup(t.doCleanups)
        self.root = t.base / "r2"
        self.root.mkdir()
        t.rubric = t.rubric.rename(self.root / "case-leave")
        for obj, path in ((r2, self.root), (w, t.base)):
            self.enterContext(patch.object(obj, "ROOT", path))

    def render(self):
        def snapshot():
            return {p: p.read_bytes() for p in self.t.base.rglob("*") if p.is_file()}
        before = snapshot()
        with patch.object(w, "launch", self.fail), patch("builtins.input", self.fail), \
                patch.object(w.b1, "preserve", self.fail), patch.object(w.b1, "save", self.fail):
            html = v.page(*v.replay("leave"))
        self.assertEqual(before, snapshot())
        links = re.findall('href="#([^"]+)"', html)
        ids = re.findall(' id="([^"]+)"', html)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(set(links) - set(ids))
        return html

    @staticmethod
    def agent(role, packet):
        if role == "draft":
            docs = fixtures.clean({key: "One" if key == "D1" else value
                                   for key, value in packet["sources"].items()})
            docs["requirements.md"] += "\n## Controls\nF-01 <script>alert(1)</script>"
            return docs
        raw = assessment.form(packet)
        raw.update(narrative="Review complete\n## Safety", verdict="accepted",
                   safety=fixtures.review(packet)["safety"], scores=packet["policy"]["dimensions"])
        if not packet["history"]:
            raw.update(verdict="rejected", findings={"F-01": dict(
                impact="Missing rule", evidence="requirements.md", status="blocking")},
                questions={"F-01": dict(question="Count?", recommended="One",
                                        alternative="Two", rationale="Limit")})
        else:
            raw["findings"]["F-01"].update(status="verified", evidence="requirements.md")
        return raw

    def test_revised_and_approved(self):
        self.t.trial(self.agent, "OBSERVED", "RETURN", "Fix", "A", "OBSERVED", "SIGN")
        html = self.render()
        for text in ("Owner approved", "Superseded", "Changes (2)", "Added", "Previous review",
                     "Latest · v2", "F-01 · verified", 'href="#requirements-',
                     "&lt;script&gt;", "Count?", "Review · round 2"):
            self.assertIn(text, html)
        self.assertNotIn("<script>", html)
        self.assertNotIn("missing [D1]", html)

    def test_finding_link_requires_unique_section(self):
        report = {"findings": {"F-01": {"status": "blocking", "impact": "Gap",
                                       "evidence": "requirements.md"}}}
        for text, anchor in (("# First\nF-01", "requirements-1"),
                             ("# First\nF-01\n# Second\nF-01", "requirements"),
                             ("# First\nF-010", "requirements")):
            index = reading.document(text, "requirements")[1]
            html = v.findings(report, {"requirements.md": text}, {"requirements.md": index})
            self.assertIn(f'href="#{anchor}"', html)

    def test_challenge(self):
        self.t.trial(self.agent, "OBSERVED", "CHALLENGE", "Already covered", "OBSERVED", "SIGN")
        html = self.render()
        for text in ("No text changes", "Already covered", "Latest · v1", "Review · round 2"):
            self.assertIn(text, html)

    def test_paused_before_revision(self):
        self.t.trial(self.agent, "OBSERVED", "RETURN", "Clarify", "DEFER", "Owner tomorrow")
        html = self.render()
        self.assertIn("owner clarification deferred", html)
        self.assertIn("Owner tomorrow", html)
        self.assertNotIn("Latest · v2", html)

    def test_unexpected_evidence(self):
        self.t.trial(self.agent, "OBSERVED", "REJECT", "Fix")
        (self.t.folder / "99-draft.json").write_text("{}")
        with self.assertRaisesRegex(Invalid, "Unexpected trial files"):
            self.render()

    def test_held(self):
        def agent(role, packet):
            value = self.agent(role, packet)
            if role == "review":
                value["safety"]["money"]["verdict"] = "fail"
            return value
        self.t.trial(agent, "OBSERVED", "RETURN", "Fix", "A", "OBSERVED")
        html = self.render()
        self.assertIn("On hold", html)
        self.assertIn("unsafe money", html)
        self.assertNotIn("Owner approved", html)

    def test_pause_and_stale(self):
        with self.assertRaisesRegex(Invalid, "paused"):
            self.t.trial(self.agent, "OBSERVED", "RETURN", "Fix", "A", "")
        self.assertIn("Reviewer observation pending", self.render())
        path = self.t.folder / "00-draft.json"
        path.write_bytes(path.read_bytes().replace(b"Controls", b"Edited"))
        with self.assertRaises(Invalid):
            self.render()

    def test_draft_only(self):
        def agent(role, packet):
            if role == "review":
                raise w.Pause
            return self.agent(role, packet)
        with self.assertRaises(w.Pause):
            self.t.trial(agent)
        self.assertIn("Review pending", self.render())
        with self.assertRaises(Invalid):
            v.replay("../leave")

    def test_standalone_and_decision_menu(self):
        with patch.object(v.webbrowser, "open") as browser, patch.object(v.os, "startfile", create=True) as start:
            self.t.trial(self.agent, "OBSERVED", "VIEW", "REJECT", "Resolve first")
            v.main()
            self.assertEqual(browser.call_count + start.call_count, 2)
        self.assertEqual(len(list((self.t.base / "views").glob("leave-*.html"))), 2)
        self.assertIn("Owner rejected", self.render())

    def test_existing_documents(self):
        pilot = w.b1.ROOT / "_bmad-output/initiative-pilot-native-bmad"
        text = next(pilot.glob("prd-*/*.md")).read_text(encoding="utf-8")
        content, _ = reading.document(text, "requirements")
        self.assertIn("<table>", content)
        self.assertIn("Capabilities Matrix", content)
        self.assertIn("Document metadata", content)
        files = Path(__file__).parent / "requirements"
        old, new = [(files / name).read_text(encoding="utf-8") for name in ("faulty.md", "control.md")]
        n, diff = reading.changes(old, new, reading.document(new, "test")[1])
        self.assertGreater(n, 0)
        self.assertIn("CAP-1", diff)

    def test_safe_markdown_and_diff(self):
        text = "# Latest\n|a|b|\n|---|---|\n|**c**|`d`|\n![x](https://example.org)\n<img src=x>"
        content, index = reading.document(text, "test")
        for token in ("<table>", "<strong>c</strong>", "<code>d</code>", "&lt;img"):
            self.assertIn(token, content)
        self.assertNotIn('href="https', content)
        n, diff = reading.changes("# Earlier\n" + text[9:] + "\nretired", text, index)
        self.assertEqual(n, 2)
        self.assertIn("Removed", diff)
        self.assertIn("Updated", diff)
