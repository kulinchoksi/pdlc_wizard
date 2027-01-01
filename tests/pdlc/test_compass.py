"""Offline RC checks in disposable brownfield repositories. No model calls."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

from test_native_first import ROOT, SKILLS, SCRIPTS

PORTABLE = ROOT / "portable"
ZIP = PORTABLE / "product-compass-0.1.0-rc.4.zip"
FILES = {"entry.md", "owner.md", "SKILL.md", "brownfield.md", "planning.md", "delivery.md",
         "bmod.toml", "help/routing.toml"}


class Compass(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.repo = base / "existing"
        self.repo.mkdir()
        self.command("git", "init", "-q")
        self.release = base / "release"
        with zipfile.ZipFile(ZIP) as archive:
            self.assertCountEqual(archive.namelist(), ["README.md", "install.py"] +
                                  ["skills/product-compass/" + f for f in FILES])
            archive.extractall(self.release)
        self.skills = self.repo / ".agents/skills"
        for source in (SKILLS, SCRIPTS, ROOT / "_bmad/method/scripts"):
            shutil.copytree(source, self.repo / source.relative_to(ROOT),
                            ignore=shutil.ignore_patterns("__pycache__", "*.user.toml"))
        (self.repo / "_bmad/custom").mkdir()
        self.existing = {"AGENTS.md": "Keep current policy.\n",
                         "_bmad/custom/rules.toml": "# team policy\n",
                         "_bmad/config.toml": '[core]\nproject_name = "example"\noutput_folder = "{project-root}/_bmad-output"\n',
                         "app.py": "def due(days): return days > 7\n"}
        for path, data in self.existing.items():
            (self.repo / path).write_text(data)
        self.target = self.skills / "product-compass"

    def command(self, *args, ok=True):
        result = subprocess.run(args, cwd=self.repo, capture_output=True, text=True, timeout=45)
        self.assertEqual(result.returncode == 0, ok, result.stderr or result.stdout)
        return result.stdout if ok else result.stderr

    def install(self, *args, **kwargs):
        return self.command(sys.executable, "-B", self.release / "install.py",
                            self.repo, *args, **kwargs)

    def test_reproducible_allowlist(self):
        self.command(sys.executable, "-B", PORTABLE / "package.py")
        self.assertEqual((self.repo / ZIP.name).read_bytes(), ZIP.read_bytes())
        self.assertEqual(hashlib.sha256(ZIP.read_bytes()).hexdigest(),
                         Path(str(ZIP) + ".sha256").read_text().split()[0])
        for path in self.release.rglob("*.md"):
            text = path.read_text()
            self.assertNotIn("pdlc/fixtures", text)
            self.assertNotIn("/pdlc ", text)

    def test_preview_repeat_preservation_and_native_discovery(self):
        self.assertIn("Preview only", self.install())
        self.assertFalse(self.target.exists())
        self.install("--apply")
        self.assertIn("No changes", self.install("--apply"))
        for path, data in self.existing.items():
            self.assertEqual((self.repo / path).read_text(), data)
        digest = self.command("uv", "run", "--offline", "_bmad/scripts/knowledge.py",
                              "--project-root", ".", "--root", ".agents/skills", "--digest")
        self.assertIn("product-compass", digest)
        modified = self.target / "planning.md"
        modified.write_text("keep")
        self.assertIn("differs", self.install("--apply", ok=False))
        self.assertEqual(modified.read_text(), "keep")

    def test_alternate_layouts(self):
        root = self.skills.parent
        for host in (".claude", ".opencode"):
            root = root.rename(self.repo / host)
            layout = host + "/skills"
            self.install("--apply", "--skills", layout)
            self.assertEqual((root / "skills/product-compass/brownfield.md").read_bytes(),
                             (self.release / "skills/product-compass/brownfield.md").read_bytes())
            (root / "skills/product-compass").rename(self.repo / (host + "-saved"))

    def test_reject_incompatible_or_incomplete(self):
        manifest = self.skills / "bmod-method/bmod.toml"
        original = manifest.read_text()
        manifest.write_text(original.replace("7.2.1", "0.0.1"))
        self.assertIn("Unsupported", self.install("--apply", ok=False))
        manifest.write_text(original)
        (self.skills / "bmad-build").rename(self.repo / "saved")
        self.assertIn("Missing native skills", self.install("--apply", ok=False))
        self.assertFalse(self.target.exists())

    def test_ignored_and_linked(self):
        (self.repo / ".gitignore").write_text("product-compass/\n")
        self.assertIn("Git visibility", self.install("--apply", ok=False))
        self.assertFalse(self.target.exists())
        outside = self.repo.parent / "external"
        outside.mkdir()
        self.target.symlink_to(outside, target_is_directory=True)
        self.assertIn("Linked path", self.install("--apply", ok=False))
        self.assertEqual(list(outside.iterdir()), [])

    def test_one_change_rehearsal(self):
        # Exercise the handoff contract with a controlled edit, not an agent run.
        self.install("--apply")
        for skill, flags in (("bmad-build", []), ("bmad-code-review", ["--set", "workflow.fixes=handoff"])):
            self.command("uv", "run", "--offline", "_bmad/scripts/render_skill.py",
                         "--project-root", ".", "--skill", self.skills / skill,
                         "--require-version", "2", *flags)
        (self.repo / "ticket.md").write_text("Synthetic approved scope: app.py only. Due from day 7.\n")
        self.command("git", "add", ".")
        self.command("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                     "commit", "-qm", "Synthetic baseline")
        check = [sys.executable, "-B", "-c", "from app import due; assert due(7)"]
        self.assertIn("AssertionError", self.command(*check, ok=False))
        (self.repo / "app.py").write_text("def due(days): return days >= 7\n")
        self.command(*check)
        self.assertEqual(self.command("git", "status", "--porcelain").strip(), "M app.py")
        self.command("git", "diff", "--check")
        self.command(sys.executable, "-B", "-c",
                     "from app import due; assert [due(i) for i in (6,7,8)] == [False,True,True]")

    def baseline(self):
        previous = self.release.parent / "previous"
        archive = PORTABLE / "product-compass-0.1.0-rc.1.zip"
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),
                         "cfcbba298bad0bc0d9ea33615a0a86366c5c5d4fc7a9666f69ce40355c4b9f07")
        with zipfile.ZipFile(archive) as source:
            source.extractall(previous)
        self.command(sys.executable, "-B", previous / "install.py", self.repo, "--apply")
        for path in ("_bmad/custom/knowledge/team.md", "_bmad-output/decisions.md"):
            file = self.repo / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("Synthetic project record. Preserve.")
        self.command("git", "config", "user.name", "Fixture")
        self.command("git", "config", "user.email", "test@example.invalid")
        self.command("git", "add", ".")
        self.command("git", "commit", "-qm", "RC1")

    def test_upgrade_and_revert(self):
        self.baseline()
        original = self.command("git", "rev-parse", "HEAD^{tree}")
        self.assertIn("Preview only", self.install("--upgrade"))
        self.assertFalse(self.command("git", "status", "--porcelain"))
        self.assertIn("Upgrade verified", self.install("--upgrade", "--apply"))
        self.assertIn("No changes", self.install("--upgrade", "--apply"))
        for name in FILES:
            self.assertEqual((self.target / name).read_text(),
                             (PORTABLE / "skills/product-compass" / name).read_text())
        self.command("git", "add", ".agents/skills/product-compass")
        self.command("git", "commit", "-qm", "RC4")
        self.assertFalse(self.command("git", "status", "--porcelain"))
        self.command("git", "revert", "--no-edit", "HEAD")
        self.assertEqual(self.command("git", "rev-parse", "HEAD^{tree}"), original)
        self.assertIn("Preview only", self.install("--upgrade"))
        self.assertIn("product-compass", self.command(
            "uv", "run", "--offline", "_bmad/scripts/knowledge.py",
            "--project-root", ".", "--root", ".agents/skills", "--digest"))

    def test_upgrade_refuses_drift_and_dirty_project(self):
        self.baseline()
        (self.repo / "app.py").write_text("pending")
        self.assertIn("clean checkout", self.install("--upgrade", "--apply", ok=False))
        (self.target / "planning.md").write_text("local edit")
        self.command("git", "commit", "-qam", "Local customizations")
        self.assertIn("differs", self.install("--upgrade", "--apply", ok=False))
        self.assertEqual((self.target / "planning.md").read_text(), "local edit")
        self.assertFalse(self.command("git", "status", "--porcelain"))

    def test_auto_detect_and_explicit_host_root(self):
        self.skills.parent.rename(self.repo / ".codex")
        self.assertIn("Preview only", self.install())
        shutil.copytree(self.repo / ".codex", self.repo / ".claude")
        self.assertIn("Select exactly one", self.install("--apply", ok=False))
        self.install("--skills", ".claude/skills", "--apply")
        self.assertIn("Another skill root", self.install("--skills", ".codex/skills",
                                                        "--apply", ok=False))

    def test_shared_owner_rules_ship_with_every_mode(self):
        source = PORTABLE / "skills/product-compass"
        installed = self.release / "skills/product-compass"
        for entry in ("SKILL", "planning", "brownfield", "delivery"):
            self.assertIn("](owner.md)", (installed / (entry + ".md")).read_text())
        for entry in ("status", "work", "review"):
            pilot = ROOT / "pdlc/native" / (entry + ".md")
            self.assertIn("../../portable/skills/product-compass/owner.md", pilot.read_text())
        self.assertEqual((source / "owner.md").read_bytes(), (installed / "owner.md").read_bytes())

    def test_upgrade_rejects_new_file_conflict(self):
        self.baseline()
        owner = self.target / "owner.md"
        owner.write_text("Project notes")
        self.command("git", "add", ".")
        self.command("git", "commit", "-qm", "Unrelated local file")
        self.assertIn("differs", self.install("--upgrade", "--apply", ok=False))
        self.assertEqual(owner.read_text(), "Project notes")
        self.assertFalse(self.command("git", "status", "--porcelain"))

    def test_rc2_link_fix_and_rollback(self):
        previous = self.release.parent / "rc2"
        archive = PORTABLE / "product-compass-0.1.0-rc.2.zip"
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),
                         "8c3dbd279c6c6ae6a18ec78e3928e483bbfce698f7124e8e29793f856565be37")
        with zipfile.ZipFile(archive) as source:
            source.extractall(previous)
        self.command(sys.executable, "-B", previous / "install.py", self.repo, "--apply")
        self.command("git", "add", ".")
        self.command("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                     "commit", "-qm", "RC2")
        self.assertIn("0.1.0-rc.2 to 0.1.0-rc.4", self.install("--upgrade"))
        self.assertFalse(self.command("git", "status", "--porcelain"))
        self.install("--upgrade", "--apply")
        self.command("git", "add", ".agents/skills/product-compass")
        changed = set(self.command("git", "diff", "--cached", "--name-only").splitlines())
        self.assertEqual(changed, {".agents/skills/product-compass/" + f
                                   for f in FILES - {"brownfield.md"}})
        guide = " ".join((self.target / "owner.md").read_text().split())
        self.assertIn("Never append a heading fragment", guide)
        self.assertIn("absolute path inside the active checkout", guide)
        self.assertIn("outside the link", guide)
        self.assertIn("No changes", self.install("--upgrade", "--apply"))
        identity = ("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid")
        self.command(*identity, "commit", "-qam", "RC3")
        self.command(*identity, "revert", "--no-edit", "HEAD")
        self.assertFalse(self.command("git", "diff", "HEAD~2", "HEAD"))

    def test_rc3_phase_entry_upgrade_and_rollback(self):
        previous = self.release.parent / "rc3"
        archive = PORTABLE / "product-compass-0.1.0-rc.3.zip"
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),
                         "24d36f5515de0500508b6a2aa23fb6e69016fc95b1dda75423e01c17b9034573")
        with zipfile.ZipFile(archive) as source:
            source.extractall(previous)
        self.command(sys.executable, "-B", previous / "install.py", self.repo, "--apply")
        identity = ("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid")
        self.command("git", "add", ".")
        self.command(*identity, "commit", "-qm", "RC3")
        self.assertIn("0.1.0-rc.3 to 0.1.0-rc.4", self.install("--upgrade"))
        self.assertFalse(self.command("git", "status", "--porcelain"))
        self.install("--upgrade", "--apply")
        self.assertTrue((self.target / "entry.md").is_file())
        self.assertIn("No changes", self.install("--upgrade", "--apply"))
        self.command("git", "add", ".agents/skills/product-compass")
        self.command(*identity, "commit", "-qm", "RC4")
        self.command(*identity, "revert", "--no-edit", "HEAD")
        self.assertFalse(self.command("git", "diff", "HEAD~2", "HEAD"))
        self.assertFalse(self.command("git", "status", "--porcelain"))

    def test_entry_instructions_and_review_boundaries(self):
        self.install("--apply")
        for doc in ("SKILL", "planning"):
            self.assertIn("](entry.md)", (self.target / (doc + ".md")).read_text())
        for route in ("work", "review", "status"):
            text = (ROOT / "pdlc/native" / (route + ".md")).read_text()
            self.assertIn("../../portable/skills/product-compass/entry.md", text)
        entry = " ".join((self.target / "entry.md").read_text().split())
        for rule in ("Greenfield", "earliest missing decision", "Brownfield",
                     "explicit owner confirmation", "Selected design-bearing route",
                     "cannot authorize software Design", "Accepted Design", "Synthetic training",
                     "Never simulate a missing measurement", "explicit training disposition",
                     "Reject simulated evidence in real work", "pending reviews"):
            self.assertIn(rule, entry)
        self.assertIn("Reject training initiatives", (self.target / "delivery.md").read_text())

    def test_isolated_access_design_preset(self):
        preset = ROOT / "pdlc/fixtures/accesstraining.md"
        for name in ("work", "review"):
            path = ROOT / "pdlc/native" / (name + ".md")
            self.assertIn("../fixtures/accesstraining.md", path.read_text())
        text = " ".join(preset.read_text().split())
        for phrase in ("TRAINING ONLY", "Start at Design", "AC-1 through AC-5",
                       "Never run the adapter", "explicit training owner decision before Planning"):
            self.assertIn(phrase, text)
        self.assertNotIn("_bmad-output/", text)
        self.assertNotIn("accesstraining", (self.release / "skills/product-compass/entry.md").read_text())
