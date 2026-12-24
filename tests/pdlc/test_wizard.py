"""Offline synthetic trials. Scripted model output never measures model recall."""
from pathlib import Path
import json
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools.pdlc import Invalid, b1, digest, r2, wizard as w
from test_r2 import criteria
from test_b2 import result

# S2 and S3 are critical. Exercise each omission independently in both artifacts.
CASES = {
    "library": ("Count duplicate labels per 100 inputs", "Keep original labels untouched",
                "Decline real records", "Preserve the exact distinct set"),
    "leave": ("Submit leave", "Only the assigned manager may decide",
              "Keep reasons private", "Reject overlapping leave"),
    "commerce": ("Place orders", "Avoid repeat charges on retry",
                 "Deny cross-account refunds", "Release inventory on cancellation"),
}


def clean(sources):
    body = "\n".join(f"[{key}] {value}" for key, value in sources.items())
    return {"requirements.md": "# Requirement\n" + body, "handoff.md": "# Next\n" + body}


def review(packet, question=False):
    data = result(packet, packet["reviewer"])
    for key in ("arithmetic", "scenarios", "counterexample"):
        del data[key]
    for group in ("scores", "safety", "findings"):
        for item in data[group].values():
            item["evidence"] = "requirements.md"
    if question:
        data.update(verdict="rejected", questions={"F1": dict(
            question="Which pending requests count?", recommended="All pending",
            alternative="Approved only", rationale="Avoid conflicting actions")})
        data["findings"]["F1"] = dict(status="open", impact="Unclear scope",
                                       reason="Pending", evidence="handoff.md")
    return data


def answer(*commands):
    it = iter(commands)

    def respond(prompt):
        command = next(it)
        if command == "SIGN":
            return re.search(r"(?:APPROVE|ACCEPT-RISK) [0-9a-f]{10}", prompt)[0]
        return command
    return respond


class Trial(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.rubric = self.base / "rubric"
        self.folder = self.base / "case-leave"
        self.folder.mkdir()
        self.rubric.mkdir()
        self.context = dict(case="leave", phase="Requirements", brief="|".join(CASES["leave"]))
        b1.save(self.rubric / "context.json", self.context)
        with patch("builtins.input", lambda p: "FREEZE" if "EDIT" in p else p.split("Type ")[1].split(" >")[0]):
            r2.edit(self.rubric, self.context, criteria(), None)
        self.pin = digest(r2.latest(self.rubric, self.context))

    def trial(self, agent, *commands):
        log = w.Journal(self.folder, self.rubric, self.context, self.pin)
        with patch.object(w, "launch", agent), patch("builtins.input", answer(*commands)):
            return w.run(log)

    def test_seeded_trace_and_controls(self):
        for case, statements in CASES.items():
            sources = {f"S{i}": v for i, v in enumerate(statements, 1)}
            control = clean(sources)
            self.assertFalse(w.trace_gaps(sources, control))
            for key in sources:
                for name in control:
                    with self.subTest(case=case, source=key, document=name):
                        defective = dict(control)
                        defective[name] = defective[name].replace(f"[{key}] {sources[key]}", "")
                        self.assertEqual(w.trace_gaps(sources, defective), [f"{name} missing [{key}]"])

    def test_decisions_resume_and_export(self):
        sessions = []

        def agent(role, packet):
            if role == "draft":
                return clean(packet["sources"])
            self.assertNotIn("feedback", packet)
            sessions.append(packet["reviewer"])
            return review(packet, len(sessions) == 1)

        self.assertIn("Deferred", self.trial(agent, "OBSERVED", "RETURN", "Clarify",
                                             "DEFER", "Owner tomorrow"))
        self.assertIn("Approved", self.trial(agent, "CUSTOM", "All pending", "Avoid conflicts",
                                             "OBSERVED", "DETAILS", "READ", "SIGN"))
        self.assertEqual(len(set(sessions)), 2)
        export = next(self.base.glob("approved-*"))
        for name in ("handoff.md", "requirements.md", "sources.json"):
            self.assertIn("All pending", (export / name).read_text())
        self.assertIn("Approved", self.trial(self.fail))
        receipt = next(self.folder.glob("*-review.json"))
        receipt.write_bytes(receipt.read_bytes().replace(b"Simulated", b"Edited"))
        with self.assertRaises(Invalid):
            self.trial(self.fail)

    def test_challenge_and_nonblocking_risk(self):
        def agent(role, packet):
            if role == "draft":
                return clean(packet["sources"])
            if "owner-challenge" in packet["documents"]:
                self.assertEqual(packet["history"], {"F1": "Unclear scope"})
                return dict(review(packet), risk="Small sample")
            return review(packet, True)
        self.assertIn("Approved", self.trial(agent, "OBSERVED", "CHALLENGE", "See S4",
                                             "OBSERVED", "SIGN", "Owner repeats before rollout"))
        self.assertEqual(len(list(self.folder.glob("*-draft.json"))), 1)
        self.assertIn("ACCEPT-RISK", sorted(self.folder.glob("*-decision.json"))[-1].read_text())

    def test_mandatory_safety_and_rejection(self):
        def agent(role, packet):
            if role == "draft":
                return clean(packet["sources"])
            data = review(packet)
            data["safety"]["money"]["verdict"] = "fail"
            return data

        def deny(prompt):
            self.assertNotIn("APPROVE", prompt)
            self.assertNotIn("ACCEPT-RISK", prompt)
            return "REJECT" if "READ" in prompt else "Mandatory safety failure"

        with self.assertRaises(w.Pause):
            self.trial(agent, "OBSERVED", "")
        with patch("builtins.input", deny):
            self.assertEqual(w.run(w.Journal(self.folder, self.rubric, self.context, self.pin)), "Rejected")
        self.assertFalse(list(self.base.glob("approved-*")))

    def test_single_repair_limit(self):
        def agent(role, data):
            self.assertEqual(role, "draft")
            return clean({"S1": "x" + str(len(list(self.folder.iterdir())))})
        self.assertIn("Hold", self.trial(agent))
        self.assertEqual(len(list(self.folder.glob("*-draft.json"))), 2)
        self.assertIn("Hold", self.trial(self.fail))

    def test_external_change_during_approval(self):
        def agent(role, data):
            return clean(data["sources"]) if role == "draft" else review(data)

        with self.assertRaises(w.Pause):
            self.trial(agent, "OBSERVED", "")

        def change(prompt):
            b1.save(self.folder / "unexpected", {})
            return answer("SIGN")(prompt)

        with patch("builtins.input", change), self.assertRaisesRegex(Invalid, "Evidence changed"):
            w.run(w.Journal(self.folder, self.rubric, self.context, self.pin))
        self.assertFalse(list(self.folder.glob("*-decision.json")))

    def test_terminal_trials(self):
        # Real packet files, role boundaries, R2 edits, review, owner and restart.
        make = tempfile.mkdtemp
        for case, statements in CASES.items():
            calls = []

            def simulate(*args, cwd, **kwargs):
                data = json.loads((cwd / "packet.json").read_bytes())
                if "reviewer" in data:
                    self.assertTrue((cwd / "lens.md").exists())
                    form = json.loads((cwd / "form.json").read_bytes())
                    self.assertEqual(form, w.assessment.form(data))
                    form.update(verdict="accepted", scores=data["policy"]["dimensions"],
                                safety=review(data)["safety"])
                    b1.save(cwd / "report.json", form)
                    b1.save(cwd / "review.md", b"Simulated\nAll sources checked.")
                else:
                    self.assertIn("John", (cwd / "AGENTS.md").read_text(encoding="utf-8"))
                    self.assertIn("template: prd", (cwd / "prd.md").read_text(encoding="utf-8"))
                    docs = clean(data["sources"])
                    if not calls:
                        docs["handoff.md"] = "Missing source links"
                    else:
                        self.assertEqual(len(data["feedback"]["repair"]), 4)
                    for name, body in docs.items():
                        b1.save(cwd / name, body.encode())
                calls.append(cwd)

            with self.subTest(case=case), patch.object(w, "ROOT", self.base / "work"), \
                    patch.object(r2, "ROOT", self.base / "rubrics"), \
                    patch.object(sys.stdin, "isatty", return_value=True), \
                    patch.object(sys.stdout, "isatty", return_value=True), \
                    patch.object(r2, "propose", return_value=json.dumps(criteria(case)).encode()), \
                    patch.object(b1, "prepare_session", return_value="fake"), \
                    patch.object(w.subprocess, "run", simulate), \
                    patch.object(tempfile, "mkdtemp", side_effect=lambda **kw: make(dir=self.base)):
                commands = iter([case, "Requirements", "|".join(statements), "FREEZE",
                                 "OBSERVED", "SIGN", case])

                def inputs(prompt):
                    if prompt.startswith("Type APPROVE"):
                        return prompt.split("Type ")[1].split(" >")[0]
                    return answer(next(commands))(prompt)

                with patch("builtins.input", inputs):
                    w.main()
                    w.main()
                self.assertEqual(len(set(calls)), 3)
                self.assertEqual(len(calls), 3)
                self.assertTrue(list((w.ROOT / ("case-" + case)).glob("*-decision.json")))

    def test_batch_and_rubric_percent(self):
        q = dict(question="Which?", recommended="One", alternative="Two", rationale="Safer")
        choices = {}
        with patch("builtins.input", answer("1A 2B", "Less effort")):
            self.assertEqual(w.clarify([q, q], 0, choices)["answer"], "One")
            self.assertEqual(w.clarify([q, q], 1, choices)["reason"], "Less effort")
        prior = r2.latest(self.rubric, self.context)
        with patch("builtins.input", answer("EDIT privacy", "bad", "EDIT privacy", "20%", "", "FREEZE")):
            r2.edit(self.rubric, self.context, prior["criteria"], prior)
        self.assertEqual(prior, r2.latest(self.rubric, self.context))

    def test_wrong_review_or_incomplete_question_cannot_approve(self):
        log = w.Journal(self.folder, self.rubric, self.context, self.pin)
        docs = clean({"S1": "One"})
        data = r2.packet(self.rubric, self.context, docs, {}, self.pin)
        report = review(dict(data, reviewer="r"), True)
        for bad in [dict(context="john"), dict(candidate="stale"), dict(questions={"F1": {}})]:
            with self.subTest(bad=bad), self.assertRaises(Invalid):
                w.assess(log, docs, {}, "john", "r", dict(report, **bad))
        for key in ["S1", "S2"]:
            body = clean({key: "text"})
            body["handoff.md"] = f"<!-- [{key}] -->"
            self.assertTrue(w.trace_gaps({key: "text"}, body))

    def test_changed_rubric_blocks_resume(self):
        def agent(role, packet):
            return clean(packet["sources"]) if role == "draft" else review(packet)
        with self.assertRaises(w.Pause):
            self.trial(agent, "OBSERVED", "")
        prior = r2.latest(self.rubric, self.context)
        with patch("builtins.input", lambda p: "FREEZE" if "EDIT" in p else p.split("Type ")[1].split(" >")[0]):
            r2.edit(self.rubric, self.context, criteria("manager"), prior)
        with self.assertRaisesRegex(Invalid, "Rubric changed"):
            self.trial(self.fail)

    def test_repeated_business_issue_escalates_without_third_review(self):
        calls = []

        def agent(role, data):
            if role == "draft":
                calls.append(data)
                return clean(data["sources"])
            if len(calls) == 2:
                self.assertIn("F1", data["focus"]["findings"])
                self.assertIn("requirements.md", data["focus"]["changes"])
                self.assertNotIn("scores", data["focus"])
            return review(data, True)

        self.assertIn("Hold", self.trial(agent, "OBSERVED", "RETURN", "Resolve", "A", "OBSERVED"))
        self.assertEqual(len(calls), 2)
        self.assertEqual(json.loads(calls[-1]["sources"]["D1"])["answer"], "All pending")
        self.assertIn("Hold", self.trial(self.fail))
        self.assertFalse(list(self.base.glob("approved-*")))

    def test_conditional_acceptance_and_export(self):
        def agent(role, data):
            if role == "draft":
                return clean(data["sources"])
            form = w.assessment.form(data)
            form.update(verdict="accepted", scores=data["policy"]["dimensions"],
                        narrative="Review complete.\n" + "Additional detail " * 60,
                        safety=review(data)["safety"])
            form["findings"]["F1"] = dict(status="deferrable", impact="Hosting target",
                evidence="requirements.md", owner="Operations", due="2030-01-31")
            return form

        self.assertIn("Approved", self.trial(agent, "OBSERVED", "DETAILS", "SIGN", "Owned by Operations"))
        export = next(self.base.glob("approved-*"))
        self.assertIn("Operations", (export / "followups.md").read_text())
        self.assertIn("ACCEPT-RISK", (export / "decision.json").read_text())
        self.assertIn("Additional detail", (export / "review.md").read_text())
        self.assertIn("Approved", self.trial(self.fail))

    def test_expense_trial_new_contract(self):
        """A seeded business choice, one focused review and no prior score disclosure."""
        self.context.update(brief="Employees submit expenses | No self-approval | Avoid duplicate payouts")
        self.rubric = self.base / "expenses"
        self.rubric.mkdir()
        b1.save(self.rubric / "context.json", self.context)
        with patch("builtins.input", lambda p: "FREEZE" if "EDIT" in p else p.split("Type ")[1].split(" >")[0]):
            r2.edit(self.rubric, self.context, criteria("reimbursement"), None)
        self.pin = digest(r2.latest(self.rubric, self.context))
        sessions = []

        def agent(role, data):
            if role == "draft":
                return clean(data["sources"])
            sessions.append(data["reviewer"])
            form = w.assessment.form(data)
            form.update(verdict="accepted", scores=data["policy"]["dimensions"],
                        narrative="Evidence checked against the brief.", safety=review(data)["safety"])
            if "focus" not in data:
                form["verdict"] = "rejected"
                form["findings"]["F1"] = dict(impact="Missing approver", status="blocking",
                                               evidence="requirements.md")
                form["questions"]["F1"] = dict(question="Who approves?", recommended="Line manager",
                                                alternative="Finance", rationale="Knows business purpose")
            else:
                self.assertIn("Line manager", data["focus"]["changes"]["handoff.md"])
                self.assertEqual(set(data["focus"]), {"changes", "findings"})
                self.assertEqual(form["findings"]["F1"]["impact"], "Missing approver")
                form["findings"]["F1"].update(status="verified", evidence="handoff.md")
            return form

        self.assertIn("Approved", self.trial(agent, "OBSERVED", "RETURN", "Clarify", "A",
                                             "OBSERVED", "READ", "SIGN"))
        self.assertEqual(len(set(sessions)), 2)
        self.assertIn("Approved", self.trial(self.fail))
