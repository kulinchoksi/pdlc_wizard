"""Read installed BMad resources via shipped resolvers without editing managed files."""
from subprocess import run

from . import b1, decode, present, require

SKILLS = b1.ROOT / ".agents/skills"


def resolve(script, *args):
    result = run(["uv", "run", "--offline", str(b1.ROOT / "_bmad/scripts" / script),
                  "--project-root", str(b1.ROOT), *map(str, args)],
                 cwd=b1.ROOT, capture_output=True, check=True, timeout=30)
    return decode(result.stdout)


def settings(skill, *keys):
    return resolve("resolve_customization.py", "--no-workspace", "--skill", SKILLS / skill,
                   *(arg for key in keys for arg in ("--key", key)))


def persona(role):
    # Deliberately don't forward hooks, menus, persistent facts or file references.
    keys = ["agent." + k for k in ("name", "role", "identity", "communication_style", "principles")]
    data = settings("bmad-agent-" + role, *keys)
    require(isinstance(data.get(keys[-1]), list), "BMad agent profile changed")
    lines = [data.get(k) for k in keys[:-1]] + data[keys[-1]]
    require(all(present(v) and not v.startswith("file:") for v in lines), "Check BMad profile")
    return "\n".join(lines)


def planning(folder):
    template = folder / "prd.md"
    resolved = resolve("list_templates.py", "--root", SKILLS,
                       "--libraries-of", SKILLS / "bmad-facilitate",
                       "--libraries-of", SKILLS / "bmad-agent-pm",
                       "--agent", "bmad-agent-pm", "--template", "prd", "--merge", template)
    matches = resolved["templates"]
    require(len(matches) == 1 and matches[0]["id"] == "prd" and not matches[0]["order_problems"]
            and template.is_file(), "Check BMad PRD template and extensions")
    return persona("pm")


def review(folder):
    cfg = settings("bmad-review", "workflow.lenses", "workflow.review_guidance")
    require(any(l["code"] == "edge-case-hunter" for l in cfg["workflow.lenses"]),
            "Check BMad edge-case review configuration")
    lens = SKILLS / "bmad-review/references/lens-edge-case-hunter.md"
    b1.save(folder / "lens.md", lens.read_bytes())
    guidance = cfg["workflow.review_guidance"]
    require(all(present(v) and not v.startswith("file:") for v in guidance),
            "Use inline reviewer guidance for isolated trials")
    return "\n".join(guidance)


def lint(path):
    """Advisory only. Lint findings never substitute for independent review."""
    result = run(["uv", "run", "--offline", str(b1.ROOT / "_bmad/method/scripts/spec_lint.py"),
                  str(path)], cwd=b1.ROOT, capture_output=True, check=True, timeout=30)
    return decode(result.stdout)["summary"]
