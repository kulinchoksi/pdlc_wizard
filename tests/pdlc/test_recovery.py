"""Synthetic replay of the interrupted Windows review."""
import unittest
import sys
import json
from test_r2 import criteria
from unittest.mock import patch
from pathlib import Path
import tempfile

import test_p4
from tools.pdlc import Invalid, b1, r2, recovery, wizard


class Recovery(unittest.TestCase):
    def test_new_proposal_only(self):
        discovery = {"DEC-3": "Two excess per 100 inputs"}
        with tempfile.TemporaryDirectory() as tmp, patch.object(r2, "ROOT", Path(tmp)), \
                patch.object(sys.stdin, "isatty", return_value=True), \
                patch.object(sys.stdout, "isatty", return_value=True), \
                patch.object(r2, "propose", return_value=json.dumps(criteria()).encode()) as proposal, \
                patch("builtins.input", side_effect=["Requirements", "Synthetic labels", "", ""]):
            r2.main(new_case="p4b1", discovery=discovery)
            r2.main(new_case="p4b1", discovery=discovery)
            proposal.assert_called_once()
            self.assertEqual(proposal.call_args.args[0]["approved_discovery"], discovery)

    def test_windows_copy(self):
        text = "---\ntitle: labels — draft\n---\n"
        garbled = text.encode().decode("cp850")
        self.assertIn("ÔÇö", garbled)
        self.assertIn("cp850", recovery.verify_copy(garbled.replace("\n", "\r\n").encode("utf-16"), text))
        with self.assertRaises(Invalid):
            recovery.verify_copy((garbled + "extra").encode("utf-16"), text)

    def test_fail_before_decode(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            def write(*args, **kwargs):
                (folder / "other.bin").write_bytes(b"\xff\xfe")
            with patch.object(wizard.tempfile, "mkdtemp", return_value=tmp), \
                    patch.object(b1, "prepare_session", return_value="fake"), \
                    patch.object(wizard.bmad_bridge, "review", return_value=""), \
                    patch.object(wizard.subprocess, "run", write), self.assertRaisesRegex(Invalid, "other.bin"):
                wizard.launch("review", dict(candidate="candidate", reviewer="reviewer",
                                             policy=dict(dimensions={}), history={}))

    def test_pending_only(self):
        project = b1.ROOT
        resolve = wizard.bmad_bridge.resolve
        def installed(*args):
            with patch.object(b1, "ROOT", project):
                return resolve(*args)
        self.enterContext(patch.object(wizard.bmad_bridge, "resolve", installed))
        t = test_p4.Pipeline()
        self.addCleanup(t.doCleanups)
        t.setUp()
        t.approve()
        t.write(test_p4.BODY + "Synthetic — test\n")
        folder = t.t.base / "session"
        folder.mkdir()

        def interrupted(role, packet):
            wizard.prepare(folder, role, packet)
            result = test_p4.test_viewer.Viewer.agent(role, packet)
            b1.save(folder / "review.md", result.pop("narrative").encode())
            b1.save(folder / "report.json", result)
            text = packet["documents"]["requirements.md"]
            b1.save(folder / "req.txt", text.encode().decode("cp850").encode("utf-16"))
            raise wizard.Pause

        with patch.object(wizard, "launch", interrupted), patch("builtins.input", return_value="IMPORT"), \
                self.assertRaises(wizard.Pause):
            wizard.run(t.journal())
        original = recovery.evidence(folder)
        before = wizard.snapshot(t.folder)
        with patch.object(wizard, "launch", self.fail), patch("builtins.input", return_value="IMPORT"):
            for key in ("req.txt", "packet.json", "AGENTS.md", "form.json", "lens.md", "report.json"):
                path = folder / key
                path.write_bytes(original[key] + b"XX")
                with self.assertRaises(ValueError):
                    recovery.recover(t.journal().reader(), folder)
                path.write_bytes(original[key])
            self.assertEqual(before, wizard.snapshot(t.folder))
            recovery.recover(t.journal().reader(), folder)
            self.assertEqual(original, recovery.evidence(folder))
            self.assertEqual(set(wizard.snapshot(t.folder)) - set(before), {"02-review.json"})
            with self.assertRaisesRegex(Invalid, "No pending review"):
                recovery.recover(t.journal().reader(), folder)
            with patch("builtins.input", side_effect=["OBSERVED", "REJECT", "Test only"]):
                self.assertEqual(wizard.run(t.journal()), "Rejected")
