"""Read-only bridge to the installed BMad initiative and run conventions."""

import hashlib
import re
import subprocess
from pathlib import Path

from . import EXIT_FIELDS, decode, present, read, require

PROJECT = Path(__file__).resolve().parents[2]
ID = re.compile(r"\b(?:INIT|CAP|E\d+-REQ|INV|OKR|OBL|DEC)-[A-Za-z0-9]+(?:[-.][A-Za-z0-9]+)*\b")


def run(script, *args):
    try:
        process = subprocess.run(
            ["uv", "run", "--offline", str(PROJECT / "_bmad/method/scripts" / script), *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, cwd=PROJECT)
    except subprocess.TimeoutExpired as exc:
        raise OSError(f"{script} timeout") from exc
    if process.returncode:
        raise OSError(f"{script} failed ({process.returncode}). Check uv cache and native inputs.")
    return decode(process.stdout)


def inventory(root):
    result = run("tickets.py", "--project-root", str(root.parents[1]), "status", str(root))
    require(result.get("folder") == root.name and result.get("container_type") == "initiative",
            "BMad did not resolve selected initiative")
    return result["unadopted_runs"]


def content(root, ref):
    directory, name = ref.split("/")
    parent = root / directory
    require(not parent.is_symlink(), f"linked directory: {directory}")
    return read(parent, name)


def agreed_plan(root, slug):
    require(re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", slug), "invalid native slug")
    data = content(root, "sources/plan.md")
    require(data, "missing sources/plan.md")
    return hashlib.sha256(data).hexdigest()


def document(root, runs, template, slug):
    folder = f"{template}-{slug}"
    path = f"{folder}/{folder}.md"
    raw = content(root, path)
    if not raw:
        return path, None, "", [], "missing"
    match = [r for r in runs if r["path"] == path and r["template"] == template]
    require(len(match) == 1, f"expected one native {template} run at {path}")
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    header, sep, body = text.partition("\n---\n")
    require(sep and header.startswith("---\n"), f"invalid frontmatter: {path}")
    # Restricted native profile. Reject ambiguous YAML rather than guessing citations.
    keys = {}
    key = None
    refs = []
    for line in header.splitlines()[1:]:
        if not line.strip():
            continue
        if re.fullmatch(r"  - [./a-zA-Z0-9_-]+", line) and key == "sources":
            refs.append(line[4:])
            continue
        require(re.fullmatch(r"[a-zA-Z_][-\w]*:.*", line), f"unsupported header in {path}")
        key, value = line.split(":", 1)
        require(key not in keys, f"duplicate {key} in {path}")
        keys[key] = value.strip()
        if key == "sources":
            require(not value.strip(), "use a sources block list")
    require(keys.get("template") == template and keys.get("status") == match[0]["status"],
            f"explicit native template and status required: {path}")
    require(len(refs) == len(set(refs)), "duplicate source")
    return path, raw, visible(body), refs, match[0]["status"]


def visible(text):
    """Ignore template comments and fenced examples when testing coverage."""
    lines = []
    fence = None
    for line in re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S).splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
        elif opening := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = opening[1]
        else:
            lines.append(line)
    return "\n".join(lines)


def sections(body):
    parts = re.split(r"^##[ \t]+(.+?)\s*$", body,
                     flags=re.M)
    result = {}
    for heading, text in zip(parts[1::2], parts[2::2]):
        require(heading not in result, f"duplicate section {heading}")
        result[heading] = text.strip()
    return result


def obligations(text):
    """Require an owner, evidence and blocked activity for each open obligation."""
    rows = {}
    for line in text.splitlines():
        if line.startswith("OBL-"):
            parts = [part.strip() for part in line.split("|")]
            require(len(parts) == 4 and ID.fullmatch(parts[0]) and all(parts)
                    and parts[0] not in rows, "expected OBL-ID | owner | evidence | blocked activity")
            rows[parts[0]] = parts[1:]
    return rows


def discovery(root, first):
    slug = first["slug"]
    path, raw, body, refs, status = document(root, inventory(root), "opportunity", slug)
    errors = []
    manifest = {}
    if status != "final":
        errors.append(f"{path}: native status {status}, final required")
    if raw:
        manifest[path] = hashlib.sha256(raw).hexdigest()
    if "../sources/plan.md" not in refs:
        errors.append("missing agreed plan citation")
    for ref in refs:
        require(re.fullmatch(r"\.\./sources/[a-z0-9-]+\.md", ref), f"unsupported source {ref}")
        data = content(root, ref[3:])
        if not data:
            errors.append(f"missing {ref}")
        else:
            manifest[ref[3:]] = hashlib.sha256(data).hexdigest()
    if manifest.get("sources/plan.md") != first["plan_hash"]:
        errors.append("agreed plan missing or changed")
    inputs = root / "_pdlc/input"
    index = decode(read(inputs, "opportunity.json") or b"{}")
    require(isinstance(index, dict), "invalid heading index")
    headings = sections(body)
    for field in EXIT_FIELDS.split():
        if not present(index.get(field)) or not headings.get(index[field]):
            errors.append(f"missing opportunity section for {field}")
    handoff = (read(inputs, "handoff.md") or b"").decode()
    decisions = (read(inputs, "decision.md") or b"").decode()
    handoff = visible(handoff)
    ids = set(ID.findall(body + "\n" + visible(decisions)))
    rows = obligations(handoff)
    for key in sorted(ids | set(ID.findall(handoff))):
        if key.startswith("OBL-") and key not in rows:
            errors.append(f"missing obligation row {key}")
    for key in sorted(ids - set(ID.findall(handoff))):
        errors.append(f"missing handoff ID {key}")
    return dict(files=manifest, errors=errors, opportunity=path, status=status,
                obligations=rows, ids=sorted(ids | set(ID.findall(handoff))))


def requirements(root, view, slug, check_prd):
    """Expose an accepted Discovery bundle. Never authorize Requirements exit."""
    evidence = view["native"]
    sources = [evidence["opportunity"], "_pdlc/input/handoff.md", "_pdlc/input/decision.md",
               "_pdlc/input/baseline.md", *sorted(k for k in evidence["files"] if k.startswith("sources/"))]
    packet = dict(specialist="bmad-agent-pm", template="prd", sources=sources,
                  ids=evidence["ids"], obligations=evidence["obligations"],
                  discovery_bundle=view["bundle"],
                  requirements_approved=False)
    if check_prd:
        path, raw, body, refs, status = document(root, inventory(root), "prd", slug)
        require(raw and status in ("draft", "final"), "missing or unsupported PRD")
        required = {"../" + source for source in sources}
        require(set(refs) == required, f"reconcile PRD citations: {sorted(required ^ set(refs))}")
        missing = set(packet["ids"]) - set(ID.findall(body))
        require(not missing, f"missing upstream IDs: {sorted(missing)}")
        parts = sections(body)
        for heading in ("Capabilities Matrix", "Invariants", "Acceptance criteria",
                        "Deferred decisions and risks"):
            require(parts.get(heading), f"empty or missing PRD section: {heading}")
        caps = {key for key in ID.findall(parts["Capabilities Matrix"]) if key.startswith("CAP-")}
        require(caps and caps <= set(ID.findall(parts["Acceptance criteria"])),
                "each capability needs acceptance evidence")
        deferred = parts["Deferred decisions and risks"]
        rows = obligations(deferred)
        for key, row in packet["obligations"].items():
            require(rows.get(key) == row, f"unreconciled obligation {key}")
        for key in ID.findall(body):
            if key.startswith("OBL-"):
                require(key in rows, f"missing deferral owner, evidence or blocked activity: {key}")
        lint = run("spec_lint.py", str(root / path))
        require(lint.get("files_checked") == 1, "PRD lint did not run")
        require(content(root, path) == raw, "PRD changed during lint, repeat the check")
        packet.update(prd=path, prd_sha256=hashlib.sha256(raw).hexdigest(),
                      status=status, advisory_lint=lint)
    return packet
