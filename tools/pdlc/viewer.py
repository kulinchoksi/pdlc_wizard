"""P1/P2. Inspect a verified synthetic Wizard checkpoint without running a role."""
from html import escape
import os
from pathlib import Path
import re
import sys
import tempfile
import webbrowser

from . import assessment, b2, decode, digest, r2, read, require, wizard
from .reading import changes, document, inline

FILES = {"requirements.md": "Requirements", "handoff.md": "Handoff"}
CASE = r"[a-z][a-z0-9]{0,23}"


def replay(case):
    require(re.fullmatch(CASE, case), "Invalid case ID")
    folder = wizard.ROOT / ("case-" + case)
    rubric = r2.ROOT / folder.name
    require(folder.resolve() == folder and rubric.resolve() == rubric, "Linked workspace")
    require(folder.is_dir() and rubric.is_dir(), "Keep the saved trial and matching R2 rubric together")
    context = decode(read(rubric, "context.json") or b"")
    require(context["case"] == case and context["phase"] == "Requirements", "Wrong case or phase")
    record = r2.latest(rubric, context)
    require(record, "Missing frozen rubric")
    log = wizard.Journal(folder, rubric, context, digest(record), read_only=True)
    return replay_log(log, record["version"])


def replay_log(log, version):
    try:
        wizard.run(log)
    except wizard.Pause:
        pass  # First unsaved step. Never call its producer.
    log.check()
    require(log.index == len(log.before), "Unexpected trial files")
    require(log.events, "No saved draft yet")
    return log, version


def timeline(events):
    drafts, rounds, answers = [], [], []
    for step, inputs, value in events:
        if step == "draft":
            drafts.append(value)
            rounds.append(dict(version=len(drafts), gaps=wizard.draft_gaps(inputs, value)))
        elif step == "session" and "owner-challenge" in inputs["documents"]:
            rounds.append(dict(version=len(drafts), gaps=[]))
        elif step == "review":
            report = assessment.normalize(value)
            issues = assessment.check(inputs, report, inputs["reviewer"])
            rounds[-1].update(report=report, issues=issues, override=assessment.score_only(inputs, issues))
        elif step == "observed":
            rounds[-1]["observed"] = True
        elif step == "decision":
            rounds[-1]["decision"] = value
        elif step == "answer":
            answers.append((inputs[0], value))
    return drafts, rounds, answers


def status(current, last):
    action = current.get("decision", {}).get("action")
    if action:
        return {"APPROVE": "Owner approved", "ACCEPT-RISK": "Owner approved with risk",
                "OVERRIDE": "Owner approved below threshold", "REJECT": "Owner rejected", "CHALLENGE": "Reassessment pending",
                "RETURN": "Revision pending"}[action]
    if current["gaps"]:
        return "On hold · missing source links"
    if "report" not in current:
        return "Review pending"
    if not current.get("observed"):
        return "Reviewer observation pending"
    if current.get("override"):
        return "Below threshold · owner override requires a reason"
    if current["issues"]:
        return "On hold · escalate to owner" if last else "On hold · changes needed"
    return "Owner decision pending"


def findings(report, docs, indices, files=FILES):
    rows = []
    order = ("critical", "blocking", "open", "deferrable", "advisory", "verified", "dismissed")
    def priority(pair):
        status = pair[1]["status"]
        return order.index(status) if status in order else 0

    for key, item in sorted(report["findings"].items(), key=priority):
        links = []
        for ref in b2.texts(item["evidence"]):
            if ref in files:
                target = ref[:-3]
                matches = {indices[ref][i] for i, line in enumerate(docs[ref].splitlines())
                           if re.search(r"(?<![\w-])" + re.escape(key) + r"(?![\w-])", line)}
                if len(matches) == 1:
                    target = next(iter(matches))[0]
                links.append(f'<a href="#{target}">{files[ref]}</a>')
            else:
                links.append(f'<a href="#history">{escape(ref)}</a>')
        detail = ""
        if item["status"] == "deferrable":
            if "before" in item:
                detail += f'<p>Required before {escape(item["before"])} approval</p>'
            detail += f'<p>Follow up · {escape(item["owner"])} by {escape(item["due"])}</p>'
        if item.get("reason"):
            detail += "<p>" + inline(str(item["reason"])) + "</p>"
        if key in report.get("questions", {}):
            q = report["questions"][key]
            detail += (f'<p><b>{inline(q["question"])}</b></p><p>A · {inline(q["recommended"])}'
                       f'<br>B · {inline(q["alternative"])}</p><p>{inline(q["rationale"])}</p>')
        rows.append(f'<article><b>{escape(key)} · {escape(str(item["status"]))}</b>'
                    f'<p>{inline(item["impact"])}</p>{detail}{" · ".join(links)}</article>')
    return "".join(rows) or "<p>No findings recorded.</p>"


def assessment_text(report, prefix):
    narrative = document(report.get("narrative", report["summary"]), prefix)[0]
    safety = "".join(f'<p><b>{escape(k)} · {escape(str(v["verdict"]))}</b> '
                     f'{inline(str(v["justification"]))}</p>' for k, v in report["safety"].items())
    scores = "".join(f'<li>{escape(k)} · {(v if type(v) is int else v["points"])/100:g}</li>'
                     for k, v in report["scores"].items())
    return f'{narrative}<h3>Safety</h3>{safety}<h3>Score contributions</h3><ul>{scores}</ul>'


def page(log, rubric_version):
    drafts, rounds, answers = timeline(log.events)
    current, docs = rounds[-1], drafts[-1]
    case = escape(log.context["case"])
    state = status(current, len(rounds) == 2)
    options = log.context["phase"] == "Options"
    phase = log.context["phase"]
    files = {"evaluation.md": "Evaluation", "handoff.md": "Handoff"} if options else FILES
    if phase == "Design":
        files = {"design.md": "Design", "handoff.md": "Handoff"}
    if phase == "Discovery":
        files = {"opportunity.md": "Opportunity", "handoff.md": "Handoff"}
    if phase == "Planning":
        files = {"plan.md": "Plan", "handoff.md": "Handoff"}
        state = "Plan only · " + state
    first = next(iter(files))[:-3]
    if answers and answers[-1][1]["choice"] == "DEFER":
        state = "Paused · owner clarification deferred"
    body, indices, diffs = [], {}, []
    count = 0
    for name, label in files.items():
        prefix = name[:-3]
        content, indices[name] = document(docs[name], prefix)
        body.append(f'<section id="{prefix}"><small>Latest · v{len(drafts)}</small><h2>{label}</h2>{content}</section>')
        if len(drafts) > 1:
            n, diff = changes(drafts[-2][name], docs[name], indices[name])
            count += n
            diffs.append(f'<h3>{label} · {n} changed block{"s" if n != 1 else ""}</h3>{diff}')
    if not diffs:
        diffs.append("<p>Reassessment of the same draft. No text changes.</p>" if len(rounds) > 1
                     else "<p>First draft. No earlier version to compare.</p>")
    history = [f'<h3>Original brief</h3><p>{inline(log.context["brief"])}</p>']
    for i, entry in enumerate(rounds, 1):
        history.append(f'<h3>Round {i} · draft v{entry["version"]}</h3>')
        if entry is not current and "report" in entry:
            prior = entry["report"]
            history.append(f'<details><summary>Previous review · {prior["total"]/100:g}/100</summary>'
                           + assessment_text(prior, "prior") + "</details>")
        if entry["gaps"]:
            history.append("<p>" + escape(" · ".join(entry["gaps"])) + "</p>")
        if "decision" in entry:
            event = entry["decision"]
            history.append(f'<p><b>{escape(event["action"])}</b> {inline(event["reason"])}</p>')
    for key, answer in answers:
        history.append(f'<p><b>{escape(key)} · {inline(answer["question"])}</b><br>'
                       f'{inline(answer["answer"])} · {inline(answer["reason"])}</p>')
    for name, label in files.items():
        if len(drafts) > 1:
            history.append(f'<details><summary>Superseded · {label} v1</summary>'
                           + document(drafts[0][name], "old-" + name[:-3])[0] + "</details>")
    report = current.get("report")
    score, summary, details = "Pending", "", "<p>No current assessment.</p>"
    if report:
        score = f'{report["total"]/100:g}/100 · {escape(report["verdict"])}'
        summary = f'<p>{inline(report["summary"])}</p>'
        if report.get("risk"):
            summary += f'<p><b>Residual risk</b> · {inline(report["risk"])}</p>'
        items = report["findings"].values()
        resolved = sum(item["status"] in assessment.CLOSED for item in items)
        pending = len(items) - resolved
        summary += (f'<p><a href="#findings">{pending} outstanding · {resolved} resolved</a>'
                    f' · {len(report.get("questions", {}))} clarification questions</p>')
        details = (findings(report, docs, indices, files)
                   + '<details><summary>Full review, safety and scores</summary>'
                   + assessment_text(report, "review") + "</details>")
    blockers = current.get("issues", current["gaps"])
    if blockers:
        summary += '<p class="alert">' + escape(" · ".join(blockers)) + "</p>"
    notice = "Reopen Review.cmd after changes"
    if options:
        notice = "Recheck with P6.cmd " + log.context["case"][2:].upper() + " VIEW"
        summary = (f"<p><b>Winston · {escape(log.outcome)}</b> · Synthetic only</p>"
                   f"<p>Candidate ranking · {escape(log.ranking)}</p>"
                   f"<p>{inline(log.context['brief'])}</p>" + summary)
    if phase == "Design":
        notice = "Recheck with P7.cmd " + log.context["case"][2:].upper() + " VIEW"
        summary = (f"<p>Winston · {escape(log.outcome)} · No later phase authorized</p>"
                   f"<p>{inline(log.context['brief'])}</p>" + summary)
    if phase == "Planning":
        notice = "Recheck with P8.cmd VIEW"
        summary = f"<p class='alert'>Sofia · {escape(log.outcome)} · No execution authorized</p>" + summary
    if log.context.get("unified"):
        notice = "Recheck with PDLC.cmd " + case + " VIEW " + phase
        summary = f"<p><b>{escape(log.summary(report))}</b></p>" + summary
    if hasattr(log, "intake"):
        source = log.intake["approved"]["discovery_bundle"][:12]
        notice = "Recheck with P4.cmd VIEW after changes"
        summary = f"<p>John · Native PRD · Discovery {source}</p>" + summary
        history.append("<h3>Approved Discovery evidence</h3>")
        for n, (name, content) in enumerate(log.intake["documents"].items()):
            history.append(f"<details><summary>{escape(name)}</summary>"
                           + document(content, f"source-{n}")[0] + "</details>")
    css = Path(__file__).with_name("viewer.css").read_text(encoding="utf-8")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{case} · {phase} · v{len(drafts)}</title><style>{css}</style></head>
<body><header id="summary"><b>PDLC Wizard</b> / Synthetic {phase} / {case}
<h1>{state}</h1>Read-only snapshot · {log.head[:10]} · {notice}</header>
<nav><a href="#summary">Summary</a><a href="#changes">Changes ({count})</a>
<a href="#findings">Findings</a><a href="#{first}">{files[first+".md"]}</a>
<a href="#handoff">Handoff</a><a href="#history">History</a></nav>
<main><section><div class="stats"><div><small>Latest draft</small>v{len(drafts)}</div>
<div><small>Review · round {len(rounds)}</small>{score}</div>
<div><small>Rubric</small>v{rubric_version}</div></div>{summary}
<a href="#{'changes' if count else 'findings' if report else first}">Start reading →</a>
</section><section id="changes"><h2>Changes since previous draft</h2>{"".join(diffs)}</section>
<section id="findings"><h2>Findings</h2>{details}</section>{"".join(body)}
<section id="history"><h2>History</h2>{"".join(history)}</section></main></body></html>"""


def current(log):
    log.check()
    version = r2.latest(log.rubric, log.context)["version"]
    saved, version = replay_log(log.reader(), version)
    require(saved.head == log.head and saved.before == log.before, "Stale owner view")
    return saved, version


def open_case(case, *, log=None):
    log, version = current(log) if log else replay(case)
    return open_snapshot(log, version)


def open_snapshot(log, version):
    case = log.context["case"]
    html = page(log, version)
    log.check()
    folder = log.folder.parent / "views"
    require(folder.resolve() == folder, "Linked view folder")
    folder.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder, delete=False,
                                     prefix=case + "-", suffix=".html") as output:
        output.write(html)
    path = Path(output.name)
    print("Read-only snapshot", path)
    if os.name == "nt":
        os.startfile(str(path))
    else:
        webbrowser.open(path.as_uri())
    return path


def main():
    cases = sorted(p.name[5:] for p in wizard.ROOT.glob("case-*")
                   if re.fullmatch(CASE, p.name[5:]) and (p / "00-draft.json").is_file())
    require(cases, "No saved S4 drafts in this checkout. Use the original Windows trial folder.")
    case = cases[0] if len(cases) == 1 else input("Choose saved case (" + ", ".join(cases) + ") > ").strip()
    require(case in cases, "Choose a listed case")
    open_case(case)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, ValueError, KeyError, TypeError, OSError) as error:
        sys.exit("Cannot open review. Preserve evidence. " + wizard.plain(error))
