"""P4 integration with disposable approved Discovery and real native inventory."""
import unittest
from unittest.mock import patch

import test_b1
import test_viewer
from test_r2 import criteria, answers
from test_wizard import answer
from tools.pdlc import Invalid, b1, b2, digest, p4, r2, state, viewer, wizard


BODY = """## Scope
DEC-1 superseded by DEC-2
OBL-1 | John | repeat count | Options
## Capabilities Matrix
CAP-1 Count duplicates
## Examples
TEST-1 | CAP-1 | Ten duplicate entries return ten.
"""


class Coverage(unittest.TestCase):
    def test_heading_independent(self):
        packet = dict(sources=["sources/idea.md"], ids=["DEC-1", "DEC-2", "OBL-1"],
                      obligations={"OBL-1": ["John", "repeat count", "Options"]})
        refs = ["../sources/idea.md"]
        p4.validate(BODY, refs, packet)
        p4.validate(BODY.replace("TEST-1", "AC-42").replace("Examples", "Journeys"), refs, packet)
        for old, new in [("DEC-2", "DEC-20"), ("John", "Mary"), ("OBL-1", "OBL-2"),
                         ("TEST-1", ""), ("Ten duplicate entries return ten.", ""),
                         ("CAP-1 Count", "CAP-2 Count")]:
            with self.subTest(old=old), self.assertRaises(Invalid):
                p4.validate(BODY.replace(old, new), refs, packet)
        with self.assertRaises(Invalid):
            p4.validate(BODY, [], packet)


class Pipeline(unittest.TestCase):
    def setUp(self):
        t = self.t = test_b1.Manual()
        self.addCleanup(t.doCleanups)
        t.setUp()
        self.enterContext(patch.object(b1, "CASE", t.root))
        self.enterContext(patch.object(b1, "ROOT", t.base))
        self.enterContext(patch.object(p4, "ROOT", t.base / "p4"))
        self.enterContext(patch.object(r2, "ROOT", t.base / "r2"))
        self.enterContext(patch.object(wizard, "ROOT", t.base / "wizard"))
        self.doc = t.root / p4.PRD
        self.doc.parent.mkdir()
        self.folder = p4.ROOT / ("case-" + p4.CASE)
        self.rubric = r2.ROOT / self.folder.name

    def approve(self):
        ready = self.t.stage()
        b1.gate(self.t.root, "advance", ready["generation"], bundle=ready["bundle"])
        self.data, self.watched = p4.intake(self.t.root)
        self.context = dict(case=p4.CASE, phase="Requirements", brief="Detect duplicate synthetic labels")
        self.folder.mkdir(parents=True)
        self.rubric.mkdir(parents=True)
        b1.save(self.rubric / "context.json", self.context)
        with patch("builtins.input", answers("FREEZE")):
            r2.edit(self.rubric, self.context, criteria(), None)
        self.pin = digest(r2.latest(self.rubric, self.context))

    def journal(self):
        return p4.NativeJournal(self.folder, self.rubric, self.context, self.pin,
                                self.data, self.watched)

    def write(self, body):
        refs = "".join("  - ../" + s + "\n" for s in self.data["approved"]["sources"])
        self.doc.write_text("---\ntemplate: prd\nstatus: draft\nsources:\n" + refs +
                            "---\n" + body, encoding="utf-8")

    def test_authority(self):
        with self.assertRaises(state.Denied):
            p4.intake(self.t.root)
        self.approve()
        with patch.object(b2, "BUNDLE", self.data["approved"]["discovery_bundle"]):
            with self.assertRaisesRegex(Invalid, "DEC-3"):
                p4.intake(self.t.root)
        (self.t.root / "sources/idea.md").write_bytes(b"changed")
        with self.assertRaises((Invalid, state.Denied)):
            p4.intake(self.t.root)

    def test_native_review_and_replay(self):
        self.approve()
        self.write(BODY)
        def review(role, packet):
            self.assertEqual(role, "review")
            self.assertIn("sources/plan.md", packet["documents"])
            self.assertNotIn("feedback", packet)
            return test_viewer.Viewer.agent(role, packet)

        def browser(page, validate, check):
            self.assertIn("Native PRD", page(""))
            check()
            return validate(dict(action="RETURN", reason="Clarify", choice0="A"))

        with patch.object(wizard, "launch", review), patch("tools.pdlc.owner.exchange", browser):
            with patch("builtins.input", answer("IMPORT", "OBSERVED", "BROWSER", "")):
                with self.assertRaises(wizard.Pause):
                    wizard.run(self.journal())
            self.write(BODY + "\nD1 One\n")
            with patch("builtins.input", answer("IMPORT", "OBSERVED", "SIGN")):
                self.assertIn("Approved", wizard.run(self.journal()))
        self.assertEqual(self.watched, p4.watch(self.t.root))
        self.assertEqual(p4.intake(self.t.root)[0], self.data)
        with patch.object(wizard, "launch", self.fail), patch.object(p4, "author", self.fail):
            saved, version = viewer.replay_log(self.journal().reader(), 1)
            with patch.object(viewer.webbrowser, "open"), patch.object(viewer.os, "startfile", create=True):
                snapshot = viewer.open_snapshot(saved, version)
            self.assertEqual(snapshot.parent, p4.ROOT / "views")
            html = snapshot.read_text(encoding="utf-8")
            self.assertIn("Owner approved", html)
            self.assertIn("Latest · v2", html)
            self.assertIn("Generated handoff index", html)
            self.assertIn("Approved Discovery evidence", html)
            self.assertIn("Count duplicates per hundred.", html)
            self.write(BODY + "\nEdited\n")
            with self.assertRaisesRegex(Invalid, "historical"):
                wizard.run(self.journal())
            with self.assertRaises(Invalid):
                viewer.replay_log(self.journal().reader(), 1)

    def test_stale_before_observation(self):
        self.approve()
        self.write(BODY)
        def change(role, packet):
            self.write(BODY + "unexpected edit")
            return test_viewer.Viewer.agent(role, packet)
        with patch.object(wizard, "launch", change), patch("builtins.input", answer("IMPORT")):
            with self.assertRaisesRegex(Invalid, "historical"):
                wizard.run(self.journal())
        self.assertFalse(list(self.folder.glob("*review.json")))
