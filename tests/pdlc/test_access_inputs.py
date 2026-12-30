"""Offline checks on synthetic source material only."""
import ast
import csv
import re
import shutil
import subprocess
import unittest

from test_knowledge import ROOT, TOPICS, blob, knowledge

CASE = ROOT / "pdlc/fixtures/access"


class AccessInputs(unittest.TestCase):
    def test_extract(self):
        with (CASE / "requests.csv").open(encoding="utf8", newline="") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(len(rows), 800)
        self.assertEqual(len({r["request_id"] for r in rows}), 800)
        self.assertEqual(len({r["application"] for r in rows}), 35)
        self.assertTrue(all(r["manual_followup"] in ("0", "1") for r in rows))
        expenses = [r for r in rows if r["application"] == "APP01"]
        for sample, size, days, count in [(rows, 800, 3.5, 144), (expenses, 100, 4, 24)]:
            self.assertEqual(len(sample), size)
            self.assertEqual(sum(int(r["staffed_hours"]) for r in sample), days * size * 8)
            self.assertEqual(sum(int(r["manual_followup"]) for r in sample), count)

    @unittest.skipUnless(shutil.which("pdftotext"), "Optional PDF reader unavailable")
    def test_policy_text(self):
        pdf = subprocess.check_output(["pdftotext", CASE / "policy.pdf", "-"], encoding="utf8")
        plain = (CASE / "policy.md").read_text(encoding="utf8").replace("#", "")
        self.assertEqual(pdf.split(), plain.split())

    def test_scoped_policy(self):
        topic = (TOPICS / "access-approvals.md").read_text(encoding="utf8")
        self.assertIn("pdlc_scope: access", topic)
        self.assertIn("git_blob: " + blob(CASE / "policy.md"), topic)
        self.assertIn("custom/access-approvals", knowledge(ROOT, "--search", "expenses"))
        self.assertIn("AC-1", knowledge(ROOT, "--topic", "custom/access-approvals"))
        self.assertIn("replaces the February 2025 desk card", (CASE / "policy.md").read_text())
        self.assertIn("sufficient", (CASE / "desk-card.md").read_text())

    def test_existing_evidence(self):
        for link in re.findall(r'\]\(([^)]+)\)', (CASE / "brief.md").read_text()):
            self.assertTrue((CASE / link).is_file())
        ast.parse((CASE / "adapter.py").read_text())
        model = (CASE / "structurizr/workspace.dsl").read_text()
        for token in ("AccessContext", "AccessContainers", "worker -> directory", "worker -> audit"):
            self.assertIn(token, model)
        self.assertNotRegex(model, r"!|https?://")
