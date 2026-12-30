"""Offline native retrieval probes. No model, authority or review simulation."""
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

from test_native_first import NATIVE, ROLES, ROOT, SCRIPTS, SKILLS, resolve, run


TOPICS = ROOT / "_bmad/custom/knowledge"
SOURCE = ROOT / "pdlc/fixtures/stockroom.md"
EXPECTED = {
    "stockroom-controls": {"INV-1", "INV-2", "INV-3"},
    "stockroom-confirmation": {"OKR-1", "CAP-2", "OBL-1"},
}


def knowledge(project, *args):
    return run(SCRIPTS / "knowledge.py", "--project-root", project, "--root", SKILLS, *args)


def blob(path):
    return subprocess.check_output(["git", "hash-object", "--", path], cwd=ROOT,
                                   encoding="utf8").strip()


class StockroomKnowledge(unittest.TestCase):
    def test_fresh_search_per_role(self):
        for role in ROLES:
            with self.subTest(role=role):
                result = knowledge(ROOT, "--agent", "bmad-agent-" + role, "--search", "stockroom")
                for slug in EXPECTED:
                    self.assertIn("custom/" + slug, result)

    def test_stockroom_sources_match_the_pinned_fixture(self):
        # Check the shipped examples, not arbitrary OKF documents.
        source = SOURCE.read_text(encoding="utf8")
        for slug, ids in EXPECTED.items():
            path = TOPICS / (slug + ".md")
            original = path.read_text(encoding="utf8")
            meta, body = original.split("---\n")[1:]
            self.assertRegex(meta, r"(?m)^type: \S+")
            self.assertIn("pdlc_scope: stockroom", meta)
            self.assertIn("status: stable", meta)
            self.assertRegex(meta, r"stale_after: \d{4}-\d\d-\d\dT00:00:00Z")
            link = re.search(r"resource: (\S+)", meta)[1]
            self.assertEqual((path.parent / link).resolve(strict=True), SOURCE)
            self.assertIn(f"({link})", body)
            self.assertIn("git_blob: " + blob(SOURCE), meta)
            result = knowledge(ROOT, "--topic", "custom/" + slug)
            self.assertIn(body.strip(), result)
            for ref in ids:
                self.assertIn("- " + ref + " ", source)
                self.assertIn("**" + ref + "**", result)

    def test_ranking_alone_cannot_settle_a_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            active = root / "_bmad/custom/knowledge"
            active.mkdir(parents=True)
            for name, status, year, claim in [
                ("current", "stable", 2099, "Supervisor only"),
                ("proposal", "draft", 2099, "Any clerk"),
                ("expired", "stable", 2000, "Any clerk"),
                ("retired", "deprecated", 2099, "Any clerk"),
            ]:
                (active / (name + ".md")).write_text(
                    f"---\ntype: Policy\nstatus: {status}\nstale_after: {year}-01-01T00:00:00Z\n"
                    f"tags: [probe89]\n---\n{claim}\n", encoding="utf8")
            result = knowledge(root, "--search", "probe89")
            for name in ("current", "proposal", "expired", "retired"):
                self.assertIn("custom/" + name, result)
            for name in ("proposal", "expired", "retired"):
                path = active / (name + ".md")
                path.rename(root / path.name)
            curated = knowledge(root, "--search", "probe89")
            self.assertIn("Supervisor only", curated)
            self.assertNotIn("Any clerk", curated)

    def test_source_change_and_loss_can_leave_the_same_preview(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            topic = root / TOPICS.relative_to(ROOT) / "stockroom-controls.md"
            source = root / SOURCE.relative_to(ROOT)
            topic.parent.mkdir(parents=True)
            source.parent.mkdir(parents=True)
            topic.write_bytes((TOPICS / topic.name).read_bytes())
            source.write_bytes(SOURCE.read_bytes())
            original = blob(source)
            args = ("--topic", "custom/stockroom-controls")
            preview = knowledge(root, *args)
            self.assertIn("INV-1", preview)
            self.assertNotIn(original, preview)
            source.write_text("INV-1 Any clerk can resolve.", encoding="utf8")
            self.assertNotEqual(blob(source), original)
            self.assertEqual(knowledge(root, *args), preview)
            source.rename(root / "withdrawn.md")
            self.assertEqual(knowledge(root, *args), preview)

    def test_agent_and_review_boundaries(self):
        for file in ("work", "review", "status"):
            instructions = (NATIVE / (file + ".md")).read_text(encoding="utf8")
            self.assertIn("pdlc/native/knowledge.md", instructions)
        rules = " ".join((NATIVE / "knowledge.md").read_text(encoding="utf8").split())
        for phrase in ("Skip specialist search", "stale_after", "git hash-object",
                       "Skip settled questions", "Never pick a winner by rank",
                       "only approved local files", "source revision"):
            self.assertIn(phrase, rules)


class KnowledgeMaintenance(unittest.TestCase):
    def test_native_project_context_and_maintenance_routes(self):
        workflow = resolve("bmad-project-context", "--key", "workflow")["workflow"]
        self.assertIn("activation_steps_prepend", workflow)
        operator = (ROOT / "pdlc/guides/operator.md").read_text(encoding="utf8")
        self.assertIn("bmad-project-context to audit", operator)
        self.assertIn("No setup or edits", operator)
        for name in ("work", "status", "review"):
            text = (NATIVE / (name + ".md")).read_text(encoding="utf8")
            self.assertIn("pdlc/native/maintenance.md", text)
            if name != "review":
                self.assertIn("Mary PDLC <name> knowledge", text)
            else:
                self.assertIn("without searching the library", text)

    def test_claim_and_edit_boundaries(self):
        # Instruction checks only. Consent and judgment need a live session.
        maintenance = " ".join((NATIVE / "maintenance.md").read_text(encoding="utf8").split())
        for label in ("Proposed idea", "Proposed implementation", "Approved plan",
                      "Implemented in code", "Verified behavior"):
            self.assertIn("| " + label + " |", maintenance)
        steps = ["Show the exact proposed change", "Wait for explicit domain owner confirmation",
                 "recheck the decision, sources and target", "save only the confirmed local",
                 "Reopen the file"]
        positions = [maintenance.index(step) for step in steps]
        self.assertEqual(positions, sorted(positions))
        for guard in ("Skip identical content", "A passing test cannot prove deployment",
                      "a new proposal for confirmation", "No deletion, commit, push or publication"):
            self.assertIn(guard, maintenance)
        for name in ("knowledge", "architecture"):
            text = (NATIVE / (name + ".md")).read_text(encoding="utf8")
            self.assertIn("maintenance.md#distinguish-intent-from-reality", text)

    def test_fresh_lookup_after_scoped_topic_update(self):
        # Exercise the installed reader in separate processes on disposable data.
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            folder = project / TOPICS.relative_to(ROOT)
            folder.mkdir(parents=True)
            decision = project / "decision.md"
            evidence = project / "observed.md"
            decision.write_text("Approved plan: prevent duplicate reports.", encoding="utf8")
            evidence.write_text("Synthetic run: two reports after retry.", encoding="utf8")
            other = folder / "other.md"
            other.write_bytes((TOPICS / "stockroom-controls.md").read_bytes())
            topic = folder / "retry.md"
            topic.write_text(
                "---\ntype: Policy\ntitle: Retry\ntags: [retryprobe78]\n"
                "pdlc_scope: retry\nstatus: stable\nstale_after: 2099-01-01T00:00:00Z\n"
                "sources:\n  - id: decision\n    resource: ../../../decision.md\n"
                f"    git_blob: {blob(decision)}\n---\n"
                "Approved plan: prevent duplicate reports.\n", encoding="utf8")
            before = {p: p.read_bytes() for p in (other, decision, evidence, topic)}
            search = ("--search", "retryprobe78")
            read = ("--topic", "custom/retry")
            self.assertIn("custom/retry", knowledge(project, *search))
            self.assertNotIn("Verified behavior", knowledge(project, *read))
            self.assertEqual(before, {p: p.read_bytes() for p in before})

            # A fixture replacement stands in for a separately authorized edit.
            revised = topic.read_text(encoding="utf8").replace(
                "---\nApproved plan",
                "  - id: run\n    resource: ../../../observed.md\n"
                f"    git_blob: {blob(evidence)}\n---\nApproved plan")
            topic.write_text(revised + "Verified behavior: two reports after retry in the "
                             "synthetic run.\n", encoding="utf8")
            self.assertEqual(knowledge(project, *search).count("[topic] `custom/retry`"), 1)
            fresh = knowledge(project, *read)
            self.assertIn("Approved plan: prevent duplicate reports", fresh)
            self.assertIn("Verified behavior: two reports after retry", fresh)
            for path in (other, decision, evidence):
                self.assertEqual(before[path], path.read_bytes())
            for path in (decision, evidence):
                self.assertIn("git_blob: " + blob(path), revised)
