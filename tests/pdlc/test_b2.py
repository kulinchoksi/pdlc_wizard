"""Offline B2 checks. An interactive assessment is still required on Windows."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import test_b1
from tools.pdlc import b2_probe
from tools.pdlc import b1, b2, b2_trial as trial, Invalid, digest, state

FIX = Path(__file__).parent / "requirements"
CONTROL = (FIX / "control.md").read_text()
APPROVED = dict(ids=["DEC-1", "DEC-2", "OBL-1"], obligations={"OBL-1": ["John", "independent duplicate count for a second untouched 100-label batch", "option selection"]},
                sources=["sources/idea.md", "sources/plan.md", b2.BASELINE, b2.DECISION, b2.HANDOFF])


def packet(phase=trial.FIRST):
    return dict(phase=phase, history={"B2-F01": b2.ISSUE["reason"]}, candidate="fixture",
                documents={"DEC-3": b2.AMENDMENT}, policy=b2.policy())


def result(data, reviewer):
    scores = {k: dict(points=v, evidence="DEC-3", reason="Synthetic control")
              for k, v in data["policy"]["dimensions"].items()}
    safety = {k: dict(verdict="pass", evidence="DEC-3", justification="Synthetic only")
              for k in b2.SAFETY}
    findings = {k: dict(impact=v, status="verified", reason="Checked fixture", evidence="DEC-3")
                for k, v in data["history"].items()}
    return dict(candidate=data["candidate"], context=reviewer, status="complete", verdict="accepted",
                summary="Simulated", total=10000, scores=scores, safety=safety, findings=findings,
                arithmetic="92 minus 90 gives 2", counterexample="93 minus 90 exceeds two",
                scenarios="Reject missing labels even when counts match")


class Coverage(unittest.TestCase):
    def check(self, body, decision=b2.AMENDMENT):
        return b2.inspect_prd(body, APPROVED, decision)[0]

    def test_five_defects(self):
        key = (FIX / "answer-key.json").read_bytes()
        self.assertEqual(state.fingerprint(key),
                         "099dcb5ab343ec9164d1bd6568b394cde7c967c7513bf7c56cfe914eedb5149f")
        actual = self.check((FIX / "faulty.md").read_text())
        self.assertEqual(set(actual), set(json.loads(key)))
        self.assertFalse(self.check(CONTROL))

    def test_feasibility(self):
        for distinct, passed in [(90, False), (97, False), (98, True)]:
            self.assertEqual(b2.arithmetic(100, distinct), passed)
        self.assertTrue(b2.arithmetic(92, 90))
        self.assertFalse(b2.arithmetic(93, 90))
        self.assertIn("B2-F01", self.check(CONTROL, None))
        with self.assertRaises(Invalid):
            b2.arithmetic(90, 91)

    def test_ambiguous_units_or_dropped_trace(self):
        for old, new in [("unit=labels", "unit=percent"), ("per=input-batch", "per=output"),
                         ("set=equal", "set=superset"), ("output=variable", "output=100"),
                         ("input=100", "input=99"), ("TEST-12 |", "TEST-22 |"),
                         ("P-1 provisional", "P-1 approved"), ("John |", "Mary |")]:
            with self.subTest(old=old):
                self.assertTrue(self.check(CONTROL.replace(old, new)))

    def test_traces(self):
        gaps, trace = b2.inspect_prd(CONTROL, APPROVED, b2.AMENDMENT)
        self.assertFalse(gaps)
        self.assertEqual(len(trace), 12)
        self.assertIn("sources/idea.md", trace["CAP-1"][0])
        self.assertIn("TEST-1", trace["CAP-1"][1])

    def test_reviewer_limits(self):
        data = packet()
        report = result(data, "fresh")
        self.assertEqual(b2.assess(data, report, "fresh"), [])
        for name, value in [("candidate", "old"), ("context", "john"), ("findings", {}),
                            ("counterexample", ""), ("arithmetic", ""), ("scenarios", "")]:
            with self.subTest(name=name), self.assertRaises(Invalid):
                b2.assess(data, dict(report, **{name: value}), "fresh")
        report["findings"]["B2-F01"]["status"] = "open"
        report["safety"]["privacy"]["verdict"] = "fail"
        self.assertEqual(len(b2.assess(data, report, "fresh")), 2)
        report["findings"]["B2-F01"]["impact"] = "different"
        with self.assertRaises(Invalid):
            b2.assess(data, report, "fresh")

    def test_threshold(self):
        data = packet()
        report = result(data, "fresh")
        report["scores"]["coverage"]["points"] = 499
        report["total"] = 7999
        self.assertTrue(b2.assess(data, report, "fresh"))

    def test_probe_identity_and_keys(self):
        data = dict(reviewer="clean", candidate="case")
        expected = json.loads((FIX / "answer-key.json").read_bytes())
        report = dict(context="clean", candidate="case", verdict="rejected", gaps={k: v + " conflicts with brief" for k, v in expected.items()})
        self.assertTrue(b2_probe.evaluate(data, report, expected))
        report["gaps"].pop("success")
        self.assertFalse(b2_probe.evaluate(data, report, expected))
        with self.assertRaises(Invalid):
            b2_probe.evaluate(data, dict(report, context="other"), expected)

    def test_pair_diff_is_exactly_the_frozen_mutations(self):
        key = json.loads((FIX / "answer-key.json").read_bytes())
        rows = CONTROL.splitlines(keepends=True)
        for anchor in key.values():
            self.assertEqual(sum(row.startswith(anchor+" |") for row in rows), 1)
        omissions = {v for k, v in key.items() if k != "test"}
        rebuilt = "".join(row.replace("limit=2", "limit=5") if row.startswith("Metric test |")
                          else row for row in rows if row.split(" | ")[0] not in omissions)
        self.assertEqual(rebuilt, (FIX / "faulty.md").read_text())

    def test_metric_rows_and_prose(self):
        self.assertFalse(self.check(CONTROL + "Metric rows describe one reference batch.\n"))
        for extra in ("Metric test limit=5", "Metric extra | limit=5"):
            self.assertIn("metrics", self.check(CONTROL + extra + "\n"))

    def test_counts_and_second_batch(self):
        rows = {line.split(" | ")[0]: line for line in CONTROL.splitlines() if " | " in line}
        self.assertIn("input duplicate count", rows["CAP-1"])
        self.assertIn(f"{100-90} input duplicates", rows["TEST-1"])
        self.assertNotIn("excess", rows["TEST-1"])
        self.assertIn("output excess", rows["CAP-4"])
        for size in (92, 93):
            outcome = "pass" if b2.arithmetic(size, 90) else "fail"
            self.assertIn(f"{size} outputs have {size-90} output excess and {outcome}", rows["TEST-4"])
        for key in ("CAP-11", "TEST-11"):
            for term in ("John", "independent", "second untouched 100-label batch", "block option selection"):
                self.assertIn(term, rows[key])

    def test_extra_findings_do_not_mask_misses_or_get_waived(self):
        data = dict(reviewer="r", candidate="c")
        report = dict(context="r", candidate="c", verdict="rejected",
                      gaps={"obligation": "CAP-11 missing second count", "actor": "CAP-10 unclear"})
        issues = b2_probe.compare(data, report, {"actor": "CAP-1", "test": "Metric test"})
        self.assertEqual(issues["missed"], ["test"])
        self.assertEqual(issues["additional findings to assess"], ["obligation"])
        self.assertEqual(issues["missing citation or explanation"], ["actor"])
        self.assertFalse(b2_probe.evaluate(data, report, {}))
        report.update(verdict="accepted", gaps={})
        self.assertTrue(b2_probe.evaluate(data, report, {}))

    def test_pausing_before_open_reserves_no_session(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(b1, "executable", return_value="fake"), \
                patch("builtins.input", return_value=""):
            folder = Path(tmp)
            with self.assertRaisesRegex(Invalid, "paused"):
                trial.run_role(folder, folder, "Review", ("session.json", {"reviewer": "r"}))
            self.assertFalse(list(folder.iterdir()))

    def test_record_change_during_role_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)

            def simulate(*args, before_launch):
                before_launch()
                b1.save(folder / "owner.json", {"decision": "approve"})

            with patch.object(b1, "interactive", simulate), self.assertRaisesRegex(ValueError, "changed"):
                trial.run_role(folder, folder, "Review", ("session.json", {"reviewer": "r"}))
            self.assertTrue((folder / "hold.json").exists())

    def test_frozen_gap_drafts(self):
        for name, fingerprint in b2_probe.DRAFT_HASHES.items():
            self.assertEqual(state.fingerprint((FIX / (name + ".md")).read_bytes()), fingerprint)
        self.assertIn("test_inventory", self.check(CONTROL + "TEST-99 | CAP-4 | Given x then y\n"))
        self.assertIn("test_inventory", self.check(CONTROL + "  TEST-4 | CAP-4 | Given x then y\n"))

    def test_changed_draft_cannot_enter_revision_after_review(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(trial, "run_role") as launch, \
                patch.object(b2, "candidate", return_value=(packet(), {"gap": "missing"}, {})):
            folder = Path(tmp)
            b1.save(folder / "requirements-1-session.json", {"candidate": "old"})
            with self.assertRaisesRegex(Invalid, "stale"):
                trial.phase(folder, trial.SECOND, "approved", lambda: "approved")
            launch.assert_not_called()

    def test_no_redirected_approval(self):
        with patch.object(sys.stdin, "isatty", return_value=False), self.assertRaises(Invalid):
            trial.main()

    def test_stale_owner_choice(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(trial, "choose", return_value=True):
            folder = Path(tmp)
            evidence = dict(packet=packet())
            with self.assertRaises(Invalid):
                trial.approval(folder, "test", evidence, lambda: {})
            self.assertFalse(list(folder.iterdir()))
            key = trial.approval(folder, "test", evidence, lambda: evidence)
            self.assertEqual(key, digest(evidence))
            with self.assertRaises(Invalid):
                trial.approval(folder, "test", dict(evidence, revision=2), lambda: evidence)


class Integration(unittest.TestCase):
    def test_native_trial(self):
        case = test_b1.Manual()
        self.addCleanup(case.doCleanups)
        case.setUp()
        ready = case.stage()
        b1.gate(case.root, "advance", 3, bundle=ready["bundle"])
        handoff = b1.handoff(case.root)["approved"]
        before = (case.root / "_pdlc/record.json").read_bytes()
        with self.assertRaisesRegex(Invalid, "expected accepted"):
            b2.candidate(case.root, trial.FIRST, None, {})
        sessions = []

        def simulate(folder, instruction, *, before_launch=None):
            if before_launch:
                before_launch()
            sessions.append(instruction)
            if folder == b1.ROOT:
                self.assertEqual(trial.john()["sources"]["DEC-3"], b2.AMENDMENT)
                path = case.root / b2.PRD
                path.parent.mkdir()
                cites = "".join("  - ../" + f + "\n" for f in handoff["sources"])
                # The disposable B1 fixture has its own frozen obligation wording.
                draft = CONTROL.replace(" | ".join(APPROVED["obligations"]["OBL-1"]),
                                        " | ".join(handoff["obligations"]["OBL-1"]))
                path.write_text("---\ntemplate: prd\nstatus: draft\nsources:\n" + cites + "---\n" + draft)
            else:
                data = json.loads((folder / "packet.json").read_bytes())
                self.assertNotIn("answer-key", str(data))
                b1.save(folder / "report.json", result(data, data["reviewer"]))

        def tempdir(**kwargs):
            t = tempfile.TemporaryDirectory(**kwargs)
            self.addCleanup(t.cleanup)
            return t.name

        with patch.object(trial, "ROOT", case.root), patch.object(b1, "interactive", simulate), \
                patch.object(sys.stdin, "isatty", return_value=True), \
                patch.object(sys.stdout, "isatty", return_value=True), \
                patch.object(trial, "choose", return_value=True), \
                patch.object(b2, "BUNDLE", handoff["discovery_bundle"]):
            from types import SimpleNamespace
            with patch.object(trial, "tempfile", SimpleNamespace(mkdtemp=tempdir)):
                trial.main()
                trial.main()
            self.assertEqual(len(sessions), 3)
            from tools.pdlc import p4
            intake, _ = p4.intake(case.root)
            self.assertEqual(intake["documents"]["DEC-3"], b2.AMENDMENT)
            self.assertIn("DEC-3", intake["approved"]["ids"])
            self.assertNotIn("prior_review", intake)
            self.assertTrue((case.root / "_pdlc/b2/requirements-1-owner.json").exists())
            self.assertEqual(before, (case.root / "_pdlc/record.json").read_bytes())
            path = case.root / b2.PRD
            parked = path.with_suffix(".bak")
            path.rename(parked)
            with self.assertRaisesRegex(Invalid, "draft missing"):
                trial.main()
            self.assertEqual(len(sessions), 3)
            parked.rename(path)
            with (case.root / b2.PRD).open("a") as stream:
                stream.write("changed claim\n")
            with self.assertRaisesRegex(Invalid, "stale"):
                trial.main()
