import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.pdlc import SAFETY, evaluate

HERE = Path(__file__).resolve().parent
POLICY = HERE.parents[1] / "pdlc/policies/discovery.json"


class Gate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = shutil.copytree(HERE / "discovery", Path(tmp.name) / "case")
        self.policy = Path(tmp.name) / "policy.json"
        shutil.copy(POLICY, self.policy)
        self.path = self.root / "case.json"
        self.case = json.loads(self.path.read_bytes())
        self.review = self.case["review"]

    def run_case(self):
        self.path.write_text(json.dumps(self.case), encoding="utf-8")
        return evaluate(self.root, self.policy)

    def approve(self):
        self.case["approval"]["bundle"] = self.run_case()[0]["bundle"]

    def rebind(self):
        candidate = self.run_case()[0]["candidate"]
        self.review["candidate"] = candidate
        self.review["findings"]["F-01"]["candidate"] = candidate
        self.case["approval"]["action"] = self.case["action"]
        self.approve()

    def denied(self, code, status=2):
        result, actual = self.run_case()
        self.assertEqual(actual, status, result)
        self.assertFalse(result["authorized"])
        self.assertIn(code, [b["code"] for b in result["blockers"]])
        for item in result["blockers"]:
            self.assertTrue(all(item[k] for k in ("reason", "owner", "next")))

    def test_threshold_and_arithmetic(self):
        self.assertEqual(self.run_case()[1], 0)
        scores = self.review["scores"]
        scores["problem_users"]["points"] -= 1
        self.approve()
        self.denied("wrong_total")
        self.review["total"] = 7999
        self.approve()
        self.denied("below_threshold")
        scores.pop("safety")
        self.denied("dimension_missing")

    def test_invalid_scores(self):
        for value in (True, -1, 2001, 100.5):
            self.review["scores"]["problem_users"]["points"] = value
            self.denied("invalid_input", 3)

    def test_rubric(self):
        policy = json.loads(self.policy.read_bytes())
        policy["dimensions"]["safety"] += 1
        self.policy.write_text(json.dumps(policy))
        self.denied("invalid_input", 3)
        policy["dimensions"]["consistency"] -= 1
        self.policy.write_text(json.dumps(policy))
        self.denied("rubric_changed")
        policy["version"] = "future"
        self.policy.write_text(json.dumps(policy))
        self.denied("invalid_input", 3)

    def test_safety_veto_at_95(self):
        for item in self.review["scores"].values():
            item["points"] = item["points"] * 5 // 4
        self.review["scores"]["problem_users"]["points"] -= 500
        self.review["total"] = 9500
        self.approve()
        self.assertEqual(self.run_case()[1], 0)
        finding = self.review["findings"]["F-01"]
        finding["status"] = "open"
        self.approve()
        self.denied("unresolved_finding")
        finding["status"] = "verified"
        safety = self.review["safety"]
        for category in SAFETY:
            original = safety.pop(category)
            for item, code in [
                (None, "safety_evidence"),
                ({"verdict": "pass"}, "safety_evidence"),
                ({"verdict": "fail", "evidence": "decision.md"}, "safety_verdict"),
                ({"verdict": "partial", "evidence": "decision.md"}, "safety_verdict"),
                ({"verdict": "na", "evidence": "decision.md"}, "unsupported_na"),
                ({"verdict": "na", "accepted": True, "evidence": "decision.md"}, "unsupported_na"),
            ]:
                with self.subTest(category=category, item=item):
                    if item:
                        safety[category] = item
                    self.approve()
                    self.denied(code)
            safety[category] = original

    def test_explicit_rejection_overrides_pass(self):
        self.review["safety"]["access"]["accepted"] = False
        self.approve()
        self.denied("safety_verdict")

    def test_observer_cannot_attest_own_review(self):
        self.case["owner"] = self.review["context"]
        self.case["approval"]["owner"] = self.case["owner"]
        proof = self.root / "attestation.json"
        data = json.loads(proof.read_bytes())
        data["observer"] = self.case["owner"]
        proof.write_text(json.dumps(data))
        self.review["attestation"] = hashlib.sha256(proof.read_bytes()).hexdigest()
        self.rebind()
        self.denied("independence")

    def test_review(self):
        for status in ("interrupted", "unavailable"):
            self.review["status"] = status
            self.approve()
            self.denied("review_required")
        self.review.update(status="complete", verdict="rejected")
        self.approve()
        self.denied("review_required")
        self.review.update(verdict="accepted", context=self.case["producer"])
        self.denied("independence")
        self.review["context"] = "session-b"
        proof = self.root / "attestation.json"
        proof.write_text('{"fresh":true}')
        self.review["attestation"] = hashlib.sha256(proof.read_bytes()).hexdigest()
        self.approve()
        self.denied("independence")
        proof.unlink()
        self.denied("review_evidence")
        del self.case["review"]
        self.denied("review_required")

    def test_lineage(self):
        findings = self.review["findings"]
        item = findings["F-01"]
        for status in ("open", "fixed", "disputed", "reopened"):
            item["status"] = status
            self.approve()
            self.denied("unresolved_finding")
        item["status"] = "dismissed"
        self.approve()
        self.assertEqual(self.run_case()[1], 0)
        item["verifier"] = self.case["producer"]
        self.denied("unresolved_finding")
        item["impact"] = "different"
        self.denied("finding_identity")
        findings.clear()
        self.approve()
        self.denied("lost_finding")

    def test_artifacts(self):
        for name in ("decision.md", "baseline.md", "handoff.md", "opportunity.json"):
            path = self.root / name
            raw = path.read_bytes()
            path.write_bytes(raw + b" ")
            self.denied("stale_review")
            path.unlink()
            self.denied("missing_artifact")
            path.write_bytes(raw)

    def test_exit_and_paths(self):
        path = self.root / "opportunity.json"
        data = json.loads(path.read_bytes())
        del data["users"]
        path.write_text(json.dumps(data))
        self.rebind()
        self.denied("missing_exit")
        self.review["scores"]["safety"]["evidence"] = "../policy.json"
        self.denied("score_support")

    def test_approval(self):
        original = self.case["approval"]
        for key, value in dict(owner="other", generation=True, decision="refused",
                               action="no-build", bundle="old").items():
            self.case["approval"] = {**original, key: value}
            self.denied("invalid_approval")
        self.case["approval"] = original
        self.case["generation"] += 1
        self.denied("invalid_approval")
        del self.case["approval"]
        result, status = self.run_case()
        self.assertEqual((status, result["outcome"], result["eligible"], result["authorized"]),
                         (2, "waiting", True, False))

    def test_changed_review_needs_new_approval(self):
        self.review["scores"]["safety"]["reason"] += " Revised."
        self.denied("invalid_approval")

    def test_scope(self):
        self.case["action"] = "no-build"
        self.rebind()
        self.denied("closure_missing")
        self.case["closure"] = dict(rationale="Low impact", residual_obligations="None",
                                    reopen="More duplicate reports")
        self.rebind()
        self.assertEqual(self.run_case()[1], 0)
        del self.case["closure"]
        self.case["action"] = "build-ready"
        self.rebind()
        self.denied("phase_scope")
        self.case.update(action="advance", completed=["Requirements"])
        self.rebind()
        self.denied("phase_scope")

    def test_changed_history(self):
        path = self.root / "history.json"
        path.write_bytes(path.read_bytes() + b" ")
        self.denied("review_evidence")

    def test_ambiguous_path(self):
        (self.root / "extra.md").write_text("undeclared companion")
        self.denied("invalid_input", 3)

    def test_alias(self):
        path = self.root / "decision.md"
        path.unlink()
        try:
            path.symlink_to(self.root / "baseline.md")
        except OSError as exc:
            self.skipTest(str(exc))
        self.denied("invalid_input", 3)

    def test_corruption(self):
        for raw in (b"{", b"\xff", b'{"a":0,"a":1}', b'{"a":NaN}', b"[]"):
            self.path.write_bytes(raw)
            self.assertEqual(evaluate(self.root, self.policy)[1], 3)
        self.case["version"] = 2
        self.denied("invalid_input", 3)
        self.policy.unlink()
        self.denied("unavailable", 4)

    def test_repeatable_cli(self):
        def snapshot():
            return {p: p.read_bytes() for p in self.root.iterdir()}

        cmd = [sys.executable, "-B", "-m", "tools.pdlc", "check",
               "--fixture", str(self.root), "--policy", str(self.policy)]
        before = snapshot()
        output = subprocess.check_output(cmd)
        self.assertEqual(output, subprocess.check_output(cmd))
        self.assertEqual(before, snapshot())
        self.review["scores"] = dict(reversed(self.review["scores"].items()))
        self.assertEqual(json.loads(output), self.run_case()[0])
        self.assertIn(b"qualified", subprocess.check_output(cmd + ["--human"]))
