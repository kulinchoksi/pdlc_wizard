import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from test_wizard import answer
import test_p6
from tools.pdlc import Invalid, b1, project as p, wizard


def reviewer(role, packet):
    result = test_p6.Options.agent(role, packet)
    if "coverage" in result:
        result["coverage"] = ["CAP-1", "INV-1"]
    result["narrative"] = "Simulated independent assessment"
    for item in result["safety"].values():
        item["evidence"] = "handoff.md"
    return result


class Checkpoint(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=b1.ROOT / "_bmad-output")
        self.addCleanup(tmp.cleanup)
        self.enterContext(patch.object(p, "ROOT", Path(tmp.name).resolve()))

    def approve(self, base, phase, text):
        records, parents = p.replay(base)
        with patch("builtins.input", answer("FREEZE", "SIGN", "IMPORT", "OBSERVED", "SIGN")), \
                patch.object(wizard, "launch", reviewer):
            log = p.stage(base, phase, records, parents, True)
            (log.folder.parent / log.name).write_bytes(text.encode())
            wizard.run(log)

    def test_handoff(self):
        for key, idea in [("garden", "Track irrigation"), ("parcel", "Handle lost packages")]:
            base = p.create(key, idea)
            discovery = "# Opportunity\nDEC-1 Measure delays for " + idea
            self.approve(base, "Discovery", discovery)
            self.approve(base, "Requirements", "# PRD\nCAP-1 Report delays")
            records, parents = p.replay(base)
            self.assertEqual(len(records), 2)
            draft = parents[-1].events[0][2]
            self.assertIn(discovery, draft["handoff.md"])
            self.assertIn(records[0]["head"], draft["handoff.md"])
            (base / "Discovery/opportunity.md").write_bytes(b"changed")
            with self.assertRaisesRegex(Invalid, "historical"):
                p.replay(base)


DESIGN = """# Dispatch
## Proposed solution
Selection: reuse
CAP-1 A clerk records a parcel. INV-1 permit only assigned clerks.
## Integration and data flows
Record parcel ID with the existing service.
## Operational and security posture
Recovery restores the ledger. Money movement is excluded.
Privacy masks labels. Access is scoped by assignment.
"""
PLAN = """[[entry]]
id = 1
type = "story"
title = "Register parcel"
description = "An assigned clerk records an incoming item."
verify = "The parcel is visible to the assigned clerk."
test = "Submit the same ID twice and check a single entry."
covers = ["CAP-1"]
after = []

[[entry]]
id = 2
type = "story"
title = "Protect parcel data"
description = "Reject requests outside the assigned location."
verify = "No data is disclosed."
test = "Unassigned user gets a denial."
covers = ["INV-1"]
after = [1]
"""
OUTPUT = dict(Discovery="# Opportunity\nMeasure missed parcels.",
              Requirements="# Requirements\nCAP-1 Record a parcel. INV-1 Assigned clerk only.",
              Options=test_p6.document("reuse"), Design=DESIGN, Planning=PLAN)


def resolved(role, packet):
    report = reviewer(role, packet)
    for key, impact in packet["history"].items():
        report["findings"][key] = dict(impact=impact, status="verified", evidence="handoff.md",
                                       reason="Checked owner confirmation against the supplied synthetic source.")
    return report


class Workflow(unittest.TestCase):
    def setUp(self):
        Checkpoint.setUp(self)
        self.base = p.create("courier", "Reduce missed parcel registrations", {"policy.md": "Clerk only"})

    def step(self, phase, text=None, agent=reviewer, actions=("OBSERVED", "SIGN"), route="reuse"):
        def produce(log, task, previous):
            self.assertEqual(log.phase, phase)
            self.assertIn("Clerk only", previous)
            (log.folder.parent / log.name).write_bytes((text or OUTPUT[phase]).encode())
        if phase == "Options":
            actions = (route, *actions)
        with patch.object(p.lifecycle, "author", produce), patch.object(wizard, "launch", agent), \
                patch("builtins.input", answer("FREEZE", "SIGN", *actions)):
            p.command(self.base, "NEXT")

    def through(self, phase="Planning"):
        for name in p.PHASES:
            self.step(name)
            if name == phase:
                break

    def status(self):
        return p.status(self.base)[0]

    def test_old_return_imports_revision_without_restarting(self):
        # Record pre-G1 journal entries with the original rendering contract.
        old = "OBL-1 | Desk | Supply inventory"
        with patch.object(p.Phase, "render", lambda log, text, previous, route: log.legacy(text, previous)):
            self.step("Discovery", "# Lending\n" + old)
            def initial(log, task, previous):
                if task["previous"]:
                    raise wizard.Pause
                (log.folder.parent / log.name).write_bytes(("# PRD\nCAP-1 Loan equipment\n" + old).encode())
            with patch.object(p.lifecycle, "author", initial), patch.object(wizard, "launch", reviewer), \
                    patch("builtins.input", answer("FREEZE", "SIGN", "OBSERVED", "RETURN", "Clarify")), \
                    self.assertRaises(wizard.Pause):
                p.command(self.base, "NEXT")
        folder = self.base / "Requirements"
        saved = {f: f.read_bytes() for f in self.base.rglob("*.json")}
        revised = "CAP-1 Loan equipment. OBL-9 and OBL-10 were prior-draft follow-ups only."
        (folder / "requirements.md").write_bytes(revised.encode())
        with patch("builtins.input", answer("IMPORT", "OBSERVED", "SIGN")), \
                patch.object(b1, "session_binary", self.fail), \
                patch.object(wizard, "launch", side_effect=reviewer) as launch:
            p.command(self.base, "NEXT")
        launch.assert_called_once()
        role, packet = launch.call_args.args
        self.assertEqual(role, "review")
        self.assertIn("focus", packet)
        self.assertEqual(packet["documents"]["requirements.md"], revised)
        self.assertEqual(self.status()["next_phase"], "Options")
        self.assertEqual(set(self.status()["obligations"]), {"OBL-1"})
        for f, data in saved.items():
            self.assertEqual(f.read_bytes(), data)

    def test_prose_never_registers_or_closes(self):
        text = """| OBL-1 | Excel | Open |
OBL-1 | Desk | Verify inventory
OBL-8 previously removed. OBL-9 and OBL-10 never adopted."""
        with patch.object(p.lifecycle, "obligations", self.fail), patch.object(p.lifecycle, "ids", self.fail):
            self.step("Discovery", text)
            self.assertEqual(self.status()["obligations"], {})
            self.step("Requirements", text)
            self.assertEqual(self.status()["next_phase"], "Options")

    def test_checkpoint_needs_resolution(self):
        def defer(role, packet):
            data = reviewer(role, packet)
            data["findings"]["F1"] = dict(status="deferrable", impact="Confirm scope", before="Requirements",
                                           owner="Desk", due="2030-01-01", evidence="handoff.md")
            return data
        self.step("Discovery", agent=defer, actions=("OBSERVED", "SIGN", "Resolve before Requirements"))
        with patch.object(wizard, "launch", self.fail), self.assertRaisesRegex(Invalid, "Discovery-F1"):
            p.command(self.base, "NEXT")
        p.change(self.base, "Requirements", "Owner evidence", evidence={"Discovery-F1": "Desk confirmed scope"})
        self.step("Requirements", agent=resolved)
        self.assertFalse(self.status()["obligations"])

    def test_score_override(self):
        def low(role, packet):
            result = reviewer(role, packet)
            result["scores"] = dict.fromkeys(result["scores"], 1000)
            issues = p.assessment.check(packet, p.assessment.normalize(result), packet["reviewer"])
            self.assertTrue(p.assessment.score_only(packet, issues))
            for failure in ["safety", "reject", "blocker"]:
                import copy
                bad = copy.deepcopy(result)
                if failure == "safety":
                    bad["safety"]["privacy"]["verdict"] = "fail"
                elif failure == "reject":
                    bad["verdict"] = "rejected"
                else:
                    bad["findings"]["F1"] = dict(status="critical", impact="Unsafe", evidence="handoff.md")
                blocked = p.assessment.check(packet, p.assessment.normalize(bad), packet["reviewer"])
                self.assertFalse(p.assessment.score_only(packet, blocked))
            return result
        with self.assertRaises(wizard.Pause):
            self.step("Discovery", agent=low, actions=("OBSERVED", ""))
        from tools.pdlc import owner
        def submit(page, parse, check):
            import re
            html = page("")
            token = re.search("OVERRIDE [0-9a-f]{10}", html)[0]
            with self.assertRaises(Invalid):
                parse(dict(action=token, confirmation=token))
            return parse(dict(action=token, confirmation=token, reason="Limited synthetic exploration"))
        with patch.object(owner, "exchange", submit), patch("builtins.input", answer("BROWSER")):
            p.command(self.base, "NEXT")
        self.assertEqual(self.status()["phases"][0]["decision"], "OVERRIDE")
        self.assertEqual(self.status()["phases"][0]["score"], 6000)

    def test_ready_and_reopen(self):
        self.through()
        receipt = self.status()
        self.assertEqual(receipt["status"], "READY")
        self.assertFalse(receipt["implementation_authorized"])
        self.assertEqual(len(receipt["phases"]), 5)
        with patch.object(p.viewer, "open_snapshot") as opened:
            for phase in p.PHASES:
                p.command(self.base, "VIEW", phase)
                html = p.viewer.page(*opened.call_args.args)
                self.assertIn("Owner approved", html)
                self.assertIn("PDLC.cmd courier", html)
        p.change(self.base, "Requirements", "Include failed scans")
        self.assertEqual(self.status()["next_phase"], "Requirements")
        self.assertEqual(len(self.status()["phases"]), 1)
        self.assertTrue((self.base/"Planning/tickets.toml").is_file())
        with self.assertRaises(Invalid):
            p.command(self.base, "PLANNING")
        self.step("Requirements")
        self.assertEqual(self.status()["next_phase"], "Options")

    def test_hold_then_verified(self):
        p.change(self.base, "Discovery", "Require confirmation",
                 add={"OBL-1": dict(owner="Office", action="Confirm duty roster")})
        self.step("Discovery")
        for phase in p.PHASES[1:]:
            self.step(phase)
        self.assertEqual(self.status()["status"], "HOLD")
        p.change(self.base, "Planning", "Roster supplied", evidence={"OBL-1":"Signed test roster X confirms clerk"})
        self.assertIn("OBL-1", self.status()["obligations"])
        self.step("Planning", agent=resolved)
        self.assertEqual(self.status()["status"], "READY")

    def test_cannot_self_clear(self):
        self.through("Discovery")
        p.change(self.base, "Requirements", "Promote a review finding",
                 add={"OBL-9": dict(owner="Ops", action="Check ledger")})
        p.change(self.base, "Requirements", "Submitted", evidence={"OBL-9":"Sample result from Ops"})
        def dismissed(role, packet):
            report = resolved(role, packet)
            report["findings"]["OBL-9"]["status"] = "dismissed"
            return report
        with self.assertRaises(wizard.Pause):
            self.step("Requirements", agent=dismissed, actions=("OBSERVED", ""))
        self.assertIn("OBL-9", self.status()["obligations"])
        self.assertEqual(self.status()["next_phase"], "Requirements")

    def test_no_build(self):
        self.through("Requirements")
        self.step("Options", "Stay with the current process.", route="close")
        self.assertEqual(self.status()["status"], "CLOSED")
        self.assertFalse((self.base/"Design").exists())
        with self.assertRaises(Invalid):
            p.command(self.base, "NEXT")

    def test_changed_source_and_bad_input(self):
        with self.assertRaises(Invalid):
            p.create("../unsafe", "bad")
        with self.assertRaises(Invalid):
            p.lifecycle.plan({"CAP-1", "INV-1"}, PLAN.replace("after = [1]", "after = [2]"))
        with self.assertRaises(Invalid):
            p.lifecycle.plan({"CAP-1", "INV-1", "CAP-2"}, PLAN)
        with self.assertRaises(Invalid):
            p.lifecycle.plan({"CAP-1", "INV-1"}, PLAN.replace("test =", "omit ="))
        with self.assertRaises(Invalid):
            p.lifecycle.obligations("OBL-2 incomplete", {})
        self.through("Options")
        self.step("Design", "Free-form design with a reference to historical INV-10.")
        self.assertEqual(self.status()["next_phase"], "Planning")

    def test_safety_and_separation(self):
        def unsafe(role, packet):
            report = reviewer(role, packet)
            report["safety"]["access"]["verdict"] = "fail"
            with self.assertRaises(Invalid):
                p.assessment.check(packet, p.assessment.normalize(dict(report, context="mary")), "mary")
            return report
        with self.assertRaises(wizard.Pause):
            self.step("Discovery", agent=unsafe, actions=("OBSERVED", ""))
        self.assertEqual(self.status()["phases"], [])

    def test_deferrable_and_lost_history(self):
        def deferred(role, packet):
            data = reviewer(role, packet)
            data["findings"]["F-9"] = dict(status="deferrable", impact="Confirm retention",
                                            owner="Records", due="2030-01-01", evidence="handoff.md")
            return data
        self.step("Discovery", agent=deferred, actions=("OBSERVED", "SIGN", "Preserve obligation"))
        self.assertIn("Discovery-F-9", self.status()["obligations"])
        (self.base / "Discovery/opportunity.md").write_text("external revision")
        with self.assertRaisesRegex(Invalid, "historical"):
            self.status()
        p.change(self.base, "Discovery", "Correct the underlying assumptions")
        self.assertEqual(self.status()["next_phase"], "Discovery")
        self.assertIn("Discovery-F-9", self.status()["obligations"])
        self.step("Discovery", agent=deferred, actions=("OBSERVED", "SIGN", "Another follow-up"))
        self.assertEqual(set(self.status()["obligations"]), {"Discovery-F-9", "Discovery-1-F-9"})
        (self.base / "change-0001.json").rename(self.base / "old-event")
        with self.assertRaisesRegex(Invalid, "Missing project change"):
            self.status()

    def test_resume_saved_review(self):
        session = self.base / "session"
        session.mkdir()
        def interrupt(role, packet):
            wizard.prepare(session, role, packet)
            report = reviewer(role, packet)
            b1.save(session / "review.md", report.pop("narrative").encode())
            b1.save(session / "report.json", report)
            raise wizard.Pause
        with self.assertRaises(wizard.Pause):
            self.step("Discovery", agent=interrupt)
        with patch("builtins.input", answer("IMPORT", "OBSERVED", "SIGN")), \
                patch.object(wizard, "launch", self.fail):
            p.command(self.base, "RECOVER", str(session))
            p.command(self.base, "NEXT")
        self.assertEqual(self.status()["next_phase"], "Requirements")

    def test_rejected_is_terminal_hold(self):
        self.step("Discovery", actions=("OBSERVED", "REJECT", "Need new evidence"))
        self.assertEqual(self.status()["status"], "HOLD")
        with self.assertRaisesRegex(Invalid, "reassessment"):
            p.command(self.base, "NEXT")

    def test_planning_cannot_add_unregistered_hold(self):
        self.through("Design")
        self.step("Planning", PLAN.replace("Protect parcel data", "Protect parcel data OBL-8"))
        self.assertEqual(self.status()["obligations"], {})

    def test_consult_and_reuse_with_new_review(self):
        self.through("Discovery")
        before = self.status()
        with patch.object(b1, "session_binary", return_value="opencode"), \
                patch.object(p.lifecycle.subprocess, "run") as launch, patch("builtins.input", answer("OPEN")):
            p.command(self.base, "CONSULT", "Sally")
            launch.assert_called_once()
        self.assertEqual(before, self.status())
        p.change(self.base, "Discovery", "Recheck original assumptions")
        with patch("builtins.input", answer("FREEZE", "SIGN", "REUSE", "OBSERVED", "SIGN")), \
                patch.object(wizard, "launch", side_effect=reviewer) as run:
            p.command(self.base, "NEXT")
            run.assert_called_once()
        self.assertNotEqual(before["phases"][0]["head"], self.status()["phases"][0]["head"])

    def test_one_revision_preserves_feedback(self):
        def revise(log, task, previous):
            text = OUTPUT["Discovery"]
            if task["previous"]:
                self.assertEqual(task["feedback"]["owner"]["reason"], "Clarify timing")
                text += " Measure every morning."
            (log.folder.parent / log.name).write_bytes(text.encode())
        with patch.object(p.lifecycle, "author", revise), patch.object(wizard, "launch", reviewer), \
                patch("builtins.input", answer("FREEZE", "SIGN", "OBSERVED", "RETURN",
                                              "Clarify timing", "OBSERVED", "SIGN")):
            p.command(self.base, "NEXT")
        records, logs = p.replay(self.base)
        self.assertIn("every morning", records[0]["text"])
        self.assertEqual(len({v for k, _, v in logs[0].events if k == "session"}), 2)


class ObligationCompatibility(unittest.TestCase):
    def test_lending_extract(self):
        # Synthetic lines from the Windows Discovery run, including wrapped table rows.
        document = """| OBL-8 | Removed as a separate business obligation per owner direction; governance carry-forward is preserved |
| OBL-1 | Current process: shared Excel maintained by three staff | **Partially evidenced; narrowed and open.** Exact apps unknown. **Boundary: before Options** |
| OBL-5 | No backup, restore or rollback evidence supplied | **Open.** Restore-test evidence. **Boundary: before real data** |

OBL-1 | Equipment desk lead | Confirm available apps.
OBL-5 | IT/records owner | Restore-test evidence.

No separate OBL-8 business obligation is retained.
OBL-8: removed per owner direction; obligation-register governance retained."""
        expected = {"OBL-1": dict(owner="Equipment desk lead", action="Confirm available apps."),
                    "OBL-5": dict(owner="IT/records owner", action="Restore-test evidence.")}
        self.assertEqual(p.lifecycle.obligations(document, {}), expected)
        with self.assertRaisesRegex(Invalid, "OBL-8"):
            p.lifecycle.obligations(document + "\nOBL-8 remains mandatory", {})

    def test_status_table_requires_authority(self):
        status = """| ID | Evidence | Status |
| --- | --- | --- |
| OBL-2 | No rehearsal supplied | Open |
"""
        with self.assertRaisesRegex(Invalid, "OBL-2"):
            p.lifecycle.obligations(status, {})
        known = {"OBL-2": dict(owner="IT", action="Test restore")}
        self.assertEqual(p.lifecycle.obligations(status, known), {})
        self.assertEqual(p.lifecycle.obligations(status + "OBL-2 | IT | Test restore", {}), known)
        declaration = """| ID | Owner | Required evidence |
| --- | --- | --- |
| OBL-2 | IT | Test restore |
"""
        self.assertEqual(p.lifecycle.obligations(status + declaration, {}), known)
        for conflict in ("OBL-2 | Legal | Sign off", "| OBL-2 | IT | Other proof |",
                         "OBL-2 | | Test restore"):
            with self.subTest(conflict=conflict), self.assertRaisesRegex(Invalid, "OBL-2"):
                p.lifecycle.obligations(declaration + "\n" + conflict, {})
        with self.assertRaisesRegex(Invalid, "redefine"):
            p.lifecycle.obligations("OBL-2 | Legal | Sign off", known)

    def test_removal_cannot_clear_approved_obligation(self):
        known = {"OBL-8": dict(owner="IT", action="Test restore")}
        rows = p.lifecycle.obligations("OBL-8: removed per owner direction", known)
        self.assertEqual(p.register([dict(duties=known, verified={}),
                                     dict(duties=rows, verified={})], []), known)
