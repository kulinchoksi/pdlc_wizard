"""Install only the Product Compass skill beside an existing BMad installation."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tomllib

NAME = "product-compass"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
RC1_FILES = ("SKILL.md", "bmod.toml", "help/routing.toml", "brownfield.md",
         "planning.md", "delivery.md")
RC1_DIGEST = "889d3acabdef050babb62de588d70d20de570bb34fd89b57235f02f4caaede71"
RC2_DIGEST = "2cb207749123a2ad5a3c2a09dea5f106afbcd83fc5272c3cfd35a313a0f0213a"
RC3_DIGEST = "f116dc78306519607dbd30b5274fd2c81b7cf3480269e042ad8c1a48b9789fc8"
PREVIOUS_FILES = (*RC1_FILES, "owner.md")
FILES = (*PREVIOUS_FILES, "entry.md")
PREDECESSORS = {RC1_DIGEST: "0.1.0-rc.1", RC2_DIGEST: "0.1.0-rc.2", RC3_DIGEST: "0.1.0-rc.3"}
ROOTS = (".agents/skills", ".codex/skills", ".claude/skills", ".opencode/skills")


def safe(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    if (stat.S_ISLNK(info.st_mode) or
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError(f"Linked path requires manual review: {path}")


def checked(root, relative):
    path = root
    for part in Path(relative).parts:
        path /= part
        safe(path)
    return path


def payload(folder):
    return {name: checked(folder, name).read_text(encoding="utf8") for name in FILES}


def inspect_tree(folder, prefix=""):
    for entry in folder.iterdir():
        safe(entry)
        name = prefix + entry.name
        if entry.is_dir() and name == "help":
            inspect_tree(entry, "help/")
        elif name not in FILES or not entry.is_file():
            raise ValueError(f"Unexpected content at {entry}. Preserve and reconcile first.")


def upgrade_tree(root, target, files, apply):
    # Only accept the reviewed predecessor, including every unchanged file.
    old = {name: checked(target, name).read_text(encoding="utf8")
           for name in FILES if (target / name).exists()}
    digest = hashlib.sha256(json.dumps(old, sort_keys=True).encode()).hexdigest()
    version = PREDECESSORS.get(digest)
    if version is None:
        raise ValueError("Existing skill differs from supported releases. Preserve local changes.")
    git = ["git", "-C", str(root)]
    if subprocess.check_output(git + ["status", "--porcelain", "--untracked-files=all"]):
        raise ValueError("Upgrade requires a clean checkout with RC1, RC2 or RC3 committed.")
    patch = []
    for name, content in files.items():
        if old.get(name) == content:
            continue
        path = (target / name).relative_to(root).as_posix()
        print("Update" if name in old else "Add", path)
        patch.extend(difflib.unified_diff(
            old.get(name, "").splitlines(True), content.splitlines(True),
            "a/" + path if name in old else "/dev/null", "b/" + path))
    data = "".join(patch).encode()
    subprocess.run(git + ["apply", "--check", "-"], input=data, check=True)
    if not apply:
        print("Preview only. Upgrade", version, "to 0.1.0-rc.4")
        return
    subprocess.run(git + ["apply", "-"], input=data, check=True)
    if payload(target) != files:
        raise ValueError("Upgrade verification failed. Inspect the diff before committing.")
    print("Upgrade verified. Review and commit this skill separately.")


def install(project, layout, apply, upgrade):
    root = project.resolve(strict=True)
    if not (root / ".git").exists():
        raise ValueError("Specify the target Git checkout root.")
    if not shutil.which("uv"):
        raise ValueError("uv required. Ask the operator for approved setup.")
    if layout is None:
        candidates = [r for r in ROOTS if (root / r / "bmod-method/bmod.toml").is_file()]
        if len(candidates) != 1:
            raise ValueError("Select exactly one existing native BMad root with --skills.")
        layout = candidates[0]
    skills = checked(root, layout)
    target = checked(skills, NAME)
    for other in ROOTS:
        if other != layout and checked(root, Path(other) / NAME).exists():
            raise ValueError("Another skill root already contains Product Compass.")
    files = payload(SOURCE)
    module = tomllib.loads(files["bmod.toml"])["bmod"]
    print("Product Compass", module["version"], "at", target)
    for filename in ("config.toml", "scripts/knowledge.py", "scripts/render_skill.py",
                     "scripts/resolve_customization.py", "method/scripts/tickets.py"):
        if not checked(root, "_bmad/" + filename).is_file():
            raise ValueError(f"Missing _bmad/{filename}. Request native BMad setup.")
    tomllib.loads((root / "_bmad/config.toml").read_text(encoding="utf8"))
    for code in ("core-tools", "method"):
        record = checked(skills, f"bmod-{code}/bmod.toml")
        data = tomllib.loads(record.read_text(encoding="utf8"))["bmod"]
        if data["code"] != code or data["version"] != "7.2.1":
            raise ValueError(f"Unsupported {code} {data['version']}. RC requires BMad 7.2.1.")
        print(code, data["version"])
    missing = [d["skill"] for d in module["required_skills"]
               if not checked(skills, d["skill"] + "/SKILL.md").is_file()]
    if missing:
        raise ValueError("Missing native skills: " + ", ".join(missing))
    for record in skills.glob("*/bmod.toml"):
        if record.parent == target:
            continue
        checked(skills, record.relative_to(skills))
        if tomllib.loads(record.read_text(encoding="utf8")).get("bmod", {}).get("code") == module["code"]:
            raise ValueError(f"Conflicting module: {record}")
    ignored = subprocess.run(["git", "-C", str(root), "check-ignore", "--no-index", "--",
                              *[str((target / f).relative_to(root)) for f in FILES]])
    if ignored.returncode != 1:
        raise ValueError("Cannot verify Git visibility. Check ignore rules before installing.")
    if target.exists():
        inspect_tree(target)
        if all((target / name).is_file() for name in FILES) and payload(target) == files:
            print("Already installed. No changes.")
            return
        if upgrade:
            return upgrade_tree(root, target, files, apply)
        raise ValueError("Existing skill differs. Preview with --upgrade for a committed RC1, RC2 or RC3.")
    if upgrade:
        raise ValueError("No installation to upgrade.")
    if not apply:
        print("Preview only. Would add:", ", ".join(FILES))
        return
    # Exclusive creation preserves collisions, including a concurrent install.
    target.mkdir()
    (target / "help").mkdir()
    for name, text in files.items():
        with (target / name).open("x", encoding="utf8", newline="\n") as f:
            f.write(text)
    if payload(target) != files:
        raise ValueError("Read-back mismatch. Inspect the partial installation.")
    print("Installed and read back. Verify native discovery before use.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--skills", choices=ROOTS)
    parser.add_argument("--upgrade", action="store_true", help="upgrade pristine RC1, RC2 or RC3 only")
    parser.add_argument("--apply", action="store_true", help="create after preview approval")
    args = parser.parse_args()
    try:
        install(args.project, args.skills, args.apply, args.upgrade)
    except (subprocess.CalledProcessError, OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Stopped: {error}")
