"""Install only the Product Compass skill beside an existing BMad installation."""
import argparse
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tomllib

NAME = "product-compass"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
FILES = ("SKILL.md", "bmod.toml", "help/routing.toml", "brownfield.md",
         "planning.md", "delivery.md")
ROOTS = (".agents/skills", ".claude/skills", ".opencode/skills")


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


def install(project, layout, apply):
    root = project.resolve(strict=True)
    if not (root / ".git").exists():
        raise ValueError("Specify the target Git checkout root.")
    if not shutil.which("uv"):
        raise ValueError("uv required. Ask the operator for approved setup.")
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
    if target.exists():
        inspect_tree(target)
        if payload(target) != files:
            raise ValueError("Existing skill differs. Review local changes and use the upgrade guide.")
        print("Already installed. No changes.")
        return
    ignored = subprocess.run(["git", "-C", str(root), "check-ignore", "--no-index", "--",
                              *[str((target / f).relative_to(root)) for f in FILES]])
    if ignored.returncode != 1:
        raise ValueError("Cannot verify Git visibility. Check ignore rules before installing.")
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
    parser.add_argument("--skills", choices=ROOTS, default=ROOTS[0])
    parser.add_argument("--apply", action="store_true", help="create after preview approval")
    args = parser.parse_args()
    try:
        install(args.project, args.skills, args.apply)
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Stopped: {error}")
