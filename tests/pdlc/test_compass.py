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
ZIP = PORTABLE / "product-compass-0.1.0-rc.1.zip"
FILES = {"SKILL.md", "brownfield.md", "planning.md", "delivery.md",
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
