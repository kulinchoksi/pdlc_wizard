"""Import only a pending P4 review. Never run a role or write to the session."""
import tempfile
from pathlib import Path

from . import Invalid, assessment, b1, require, state, wizard


def lines(text):
    return text.replace("\r\n", "\n").rstrip("\n")


def verify_copy(raw, original):
    # Windows PowerShell can redirect native UTF-8 via the OEM code page to UTF-16LE.
    text = raw.decode("utf-16") if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else raw.decode("utf-8-sig")
    if lines(text) == lines(original):
        return "matching PRD"
    for codec in ("cp437", "cp850", "cp1252"):
        try:
            rendered = original.encode().decode(codec)
        except UnicodeError:
            continue
        if lines(text) == lines(rendered):
            return "matching PRD via " + codec
    raise Invalid("req.txt differs from the authorized PRD. Hold for inspection.")


def evidence(folder):
    require(folder.is_dir() and folder.resolve() == folder, "Missing or linked session")
    required = {"AGENTS.md", "form.json", "lens.md", "packet.json", "report.json", "review.md"}
    names = {p.name for p in folder.iterdir()}
    require(names in (required, required | {"req.txt"}),
            f"Unexpected or missing session files {sorted(names ^ required)}")
    files = {}
    for name in names:
        path = folder / name
        require(path.resolve() == path and path.is_file() and not path.is_symlink(), "Linked or invalid file")
        files[name] = path.read_bytes()
        require(files[name].strip(), "Empty " + name)
    return files


def verify(folder, request):
    files = evidence(folder)
    with tempfile.TemporaryDirectory() as scratch:
        expected = Path(scratch)
        wizard.prepare(expected, "review", request)
        for path in expected.iterdir():
            require(files[path.name] == path.read_bytes(), "Stale or altered " + path.name)
    copy = "none"
    if "req.txt" in files:
        docs = request["documents"]
        name = next(key for key in ("plan.md", "design.md", "evaluation.md", "requirements.md", "opportunity.md") if key in docs)
        copy = verify_copy(files["req.txt"], docs[name])
    raw = wizard.review_output(files)
    report = assessment.normalize(raw)
    issues = assessment.check(request, report, request["reviewer"])
    print(f"Review {report['total']/100:g}/100 · {report['verdict']} · req.txt: {copy}")
    print("Gate issues", wizard.plain(issues))
    return files, raw, copy


def recover(log, folder):
    require(log.read_only, "Offline replay required")
    try:
        wizard.run(log)
    except wizard.Pause:
        pass
    require(log.index == len(log.before) and log.events and log.events[-1][0] == "session",
            "No pending review. Do not retry a saved import.")
    _, packet, reviewer = log.events[-1]
    request = dict(packet, reviewer=reviewer)
    previous = [event for event in log.events if event[0] == "review"]
    if previous:
        _, prior, raw = previous[-1]
        request["focus"] = assessment.focus(prior["documents"], assessment.normalize(raw), packet["documents"])
    log.check()
    files, raw, copy = verify(folder, request)
    print("Confirm a fresh reviewer used only authorized inputs, no producer chat or external help.")
    print("Any req.txt is an extra output. Confirm it was only a local document copy. If unsure, pause.")
    b1.confirm("IMPORT")
    require(files == evidence(folder), "Session changed during confirmation")
    log.check()
    receipt = dict(reviewer=reviewer, checkpoint=log.head, copy=copy,
                   files={k: state.fingerprint(v) for k, v in sorted(files.items())})
    b1.preserve(log.folder.parent / ("recovery-" + log.head + ".json"), receipt)
    log.read_only = False
    try:
        log.step("review", request, lambda: raw)
    finally:
        log.read_only = True
    print("Review imported only. Resume the same case to confirm observation and decide.")
