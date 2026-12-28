"""One local synthetic initiative, five gated phases. No build execution."""
import json
import subprocess
import sys
from pathlib import Path
import re

from . import (assessment, b1, decode, digest, lifecycle, p6, p7, present, r2, read, recovery,
               require, state, viewer, wizard)
from .owner import Cancelled

ROOT = b1.ROOT / "_bmad-output/projects"
PHASES = assessment.PHASES
FILES = dict(zip(PHASES, ("opportunity.md", "requirements.md", "evaluation.md",
                          "design.md", "tickets.toml")))


def checked(path):
    require(path.resolve() == path, "Linked project location")
    return path


def location(key):
    require(re.fullmatch(viewer.CASE, key), "Use 1–24 lowercase letters or digits, letter first")
    return checked(ROOT / ("project-" + key))


def create(key, idea, sources=None):
    base = location(key)
    require(present(idea), "Describe the need")
    data = dict(case=key, idea=idea, sources=sources or {})
    base.mkdir(parents=True)
    b1.save(base / "project.json", dict(data=data, pin=digest(data)))
    return base


def brief(base):
    record = decode(read(base, "project.json") or b"")
    data = record["data"]
    require(location(data["case"]) == base and digest(data) == record["pin"],
            "Project identity or sources changed")
    return data


def rubric(phase):
    return {name: dict(weight=w, guidance=g) for name, w, g in (
        ("completeness", 20, f"Cover the {phase} scope, exclusions and material unknowns."),
        ("consistency", 15, "Respect decisions and separate evidence from assumptions."),
        ("testability", 20, "Require observable success, failure and recovery checks."),
        ("traceability", 15, "Link sources, IDs, decisions and obligations without omissions."),
        ("safety", 20, "Assess recovery, financial exposure, privacy and access."),
        ("proportionality", 10, "Justify trade-offs, scope and cost against demonstrated need."))}


def handoff(data, records):
    parts = ["# Initial idea", data["idea"]]
    for name, text in data["sources"].items():
        parts.extend(["## Source · " + name, text])
    for item in records:
        parts.extend(["## Approved " + item["phase"], item["text"],
                      json.dumps({k: v for k, v in item.items() if k != "text"}, ensure_ascii=False)])
    return "\n\n".join(parts)


def changes(base):
    """Append-only owner changes select a new generation from the affected phase."""
    result = []
    previous = digest(brief(base))
    pins = {f.name for f in base.glob("pin-*.txt")}
    for n, path in enumerate(sorted(base.glob("change-*.json")), 1):
        row = decode(read(base, path.name) or b"")
        event = row["event"]
        require(path.name == f"change-{n:04}.json" and event["previous"] == previous
                and row["pin"] == digest(event) and event["phase"] in PHASES,
                "Changed project history")
        pin = f"pin-{n:04}.txt"
        require(pin in pins and read(base, pin) == row["pin"].encode(), "Changed project change pin")
        pins.remove(pin)
        previous = row["pin"]
        result.append(event)
    require(not pins, "Missing project change. Preserve evidence and stop.")
    return result


def branch(base, phase):
    index = PHASES.index(phase)
    relevant = [(i, e) for i, e in enumerate(changes(base), 1) if PHASES.index(e["phase"]) <= index]
    version = relevant[-1][0] if relevant else 0
    return checked(base / (phase if not version else f"{phase}-{version}")), [e for _, e in relevant]


def register(records, events):
    duties = dict(events[-1]["carry"]) if events else {}
    # The last change already includes all outstanding earlier duties.
    start = PHASES.index(events[-1]["phase"]) if events else 0
    for item in records[start:]:
        duties.update(item["duties"])
        for key in item["verified"]:
            duties.pop(key, None)
    return duties


def change(base, phase, reason, *, add=None, evidence=None):
    # Reopening reads historical bytes solely to preserve old obligations.
    records, _ = replay(base, supersede=phase if not add and not evidence else None)
    count = len(records)
    require(present(reason) and PHASES.index(phase) <= count, "Invalid change or skipped phase")
    events = changes(base)
    duties = register(records, events)
    # A superseded resolution is no longer evidence of closure.
    for item in records[PHASES.index(phase):]:
        duties.update(item["duties"])
        for key in item["verified"]:
            duties[key] = item["prior"][key]
    previous_ids = {k for event in events for k in event["carry"]}
    previous_ids.update(k for item in records for k in item["duties"])
    for key, duty in (add or {}).items():
        require(re.fullmatch(r"OBL-\d+", key) and key not in previous_ids and
                present(duty["owner"]) and present(duty["action"]), "Use a new OBL-number, owner and action")
        duties[key] = duty
    for key, proof in (evidence or {}).items():
        require(key in duties and present(proof), "Supply evidence for an open obligation")
    prior = {}
    index = PHASES.index(phase)
    if index < count:
        prior = dict(head=records[index]["head"], text=records[index]["text"])
    event = dict(phase=phase, prior=prior, previous=digest(events[-1] if events else brief(base)),
                 reason=reason, owner=b1.OWNER, carry=duties, evidence=evidence or {},
                 superseded=[r["head"] for r in records[PHASES.index(phase):]])
    require(changes(base) == events, "Concurrent project change")
    b1.save(base / f"pin-{len(events)+1:04}.txt", digest(event).encode())
    b1.save(base / f"change-{len(events)+1:04}.json", dict(event=event, pin=digest(event)))


def terminal(records):
    return bool(records and (len(records) == len(PHASES) or
                records[-1]["choice"] in ("process", "no-build")))


def verdict(records, duties):
    if not terminal(records):
        return "IN PROGRESS"
    if duties:
        return "HOLD"
    last = records[-1]
    if last["phase"] == "Planning":
        return "READY"
    return "CLOSED" if last["outcome"] == "Close without a build" else "MONITOR"


class Phase(wizard.Journal):
    def __init__(self, folder, context, pin, data, records, parents, *, read_only=False):
        self.base = location(data["case"])
        self.data, self.records, self.parents = data, records, parents
        self.phase = context["phase"]
        self.name = FILES[self.phase]
        self.events_at_start = branch(self.base, self.phase)[1]
        self.open = register(records, self.events_at_start)
        self.prior_draft = ""
        for event in reversed(self.events_at_start):
            if event["phase"] != self.phase:
                break
            if event["prior"]:
                self.prior_draft = event["prior"]["text"]
                break
        self.required = {key for record in records for key in record.get("coverage", [])}
        self.selection = next((r["choice"] for r in records if r["phase"] == "Options"), None)
        self.choice = None
        self.expected = None
        self.historical = False
        self.outcome = self.phase + " only"
        super().__init__(checked(folder / "journal"), checked(folder / "rubric"),
                         context, pin, read_only=read_only)

    def reader(self):
        return Phase(self.folder.parent, self.context, self.pin, self.data, self.records,
                     self.parents, read_only=True)

    def check(self):
        super().check()
        require(brief(self.base) == self.data and branch(self.base, self.phase) ==
                (self.folder.parent, self.events_at_start), "Changed project or superseded approval")
        if self.parents:
            self.parents[-1].check()
        if self.expected is not None and not (self.read_only and self.historical):
            require(read(self.folder.parent, self.name) == self.expected,
                    self.phase + " changed. Approval is historical. Use PDLC.cmd " + self.data["case"] + " REOPEN " + self.phase + ".")

    def draft(self, task):
        previous = handoff(self.data, self.records)
        previous += "\n\n## Current obligations\n" + json.dumps(self.open, ensure_ascii=False)
        for event in self.events_at_start:
            previous += "\n\nOwner change · " + event["reason"]
        if self.context["evidence"]:
            previous += "\n\n## Submitted resolution evidence\n" + json.dumps(self.context["evidence"], ensure_ascii=False)
        if self.prior_draft:
            task["superseded"] = self.prior_draft
        task["upstream"] = digest(previous)
        self.expected = None

        def capture():
            lifecycle.author(self, task, previous)
            raw = read(self.folder.parent, self.name)
            require(raw, "Missing " + self.name)
            text = raw.decode("utf8")
            require(text != task["previous"].get(self.name), "Unchanged revision")
            self.expected = raw
            route = None
            if self.phase == "Options":
                route = wizard.ask("Proposed path for review · build / buy / reuse / process / monitor / close").lower()
            return self.render(text, previous, route)

        draft = self.step("draft", task, capture)
        if self.expected is None:
            if "gate.json" in draft:
                route = decode(draft["gate.json"].encode())["route"]
                expected = self.render(draft[self.name], previous, route)
            else:
                expected = self.legacy(draft[self.name], previous)
            require(draft == expected, "Changed handoff")
        self.expected = draft[self.name].encode()
        return draft

    def render(self, text, previous, route):
        """Bind the decision inputs to this draft without interpreting its prose."""
        self.duties = {}
        require(present(text.lstrip("\ufeff")), "Empty phase document")
        if self.phase == "Options":
            require(route in ("build", "buy", "reuse", "process", "monitor", "close"),
                    "Choose an explicit path for independent review")
            self.choice = "no-build" if route in ("close", "monitor") else route
            self.outcome = {"close": "Close without a build",
                            "monitor": "Keep current process with monitoring (initiative remains open)"
                            }.get(route, "Select " + route)
            self.ranking = "See the reviewed evaluation"
        else:
            require(route is None, "Unexpected path")
        gate = dict(version=1, route=route, obligations=self.open)
        draft = {self.name: text, "handoff.md": previous,
                 "gate.json": json.dumps(gate, sort_keys=True, ensure_ascii=False)}
        if self.phase == "Design":
            self.outcome = "Design · " + self.selection
        if self.phase == "Planning":
            # Earlier PRDs had no structured inventory. Native trace can still
            # check ticket structure. The reviewer checks against the full PRD.
            if not self.required:
                self.required = lifecycle.ticket_ids(text)
            draft["plan.md"] = lifecycle.plan(self.required, text)
        return draft

    def legacy(self, text, previous):
        """Reconstruct already journaled pre-G1 drafts byte-for-byte only."""
        self.required = set().union(*(lifecycle.ids(r["text"]) for r in self.records
                                     if r["phase"] in ("Discovery", "Requirements", "Design")))
        draft = {self.name: text, "handoff.md": previous}
        self.duties = {}
        if self.phase != "Planning":
            self.duties = lifecycle.obligations(text, self.open)
            require(text.lstrip("\ufeff \r\n").startswith(("# ", "---")), "Use a titled native document")
        if self.phase == "Requirements":
            require(self.required <= lifecycle.ids(text), "Missing Discovery IDs")
            require(any(i.startswith(("CAP-", "REQ-")) for i in lifecycle.ids(text)),
                    "Missing mandatory capability IDs")
        if self.phase == "Options":
            self.choice, scores, self.outcome = p6.evaluate_options(text)
            self.ranking = " · ".join(f"{k} {v/100:g}/5" if v else f"{k} excluded"
                                      for k, v in sorted(scores.items(), key=lambda x: x[1] or 0, reverse=True))
        if self.phase == "Design":
            p7.validate(text, {"selection": self.selection}, required=self.required)
            self.outcome = "Design · " + self.selection
        if self.phase == "Planning":
            require(set(lifecycle.DUTY.findall(text)) <= self.open.keys(),
                    "Register new planning obligations with HOLD before submitting the plan")
            draft["plan.md"] = lifecycle.plan(self.required, text)
            self.outcome = "Planning only"
        return draft

    def followups(self, report):
        duties = {}
        for key, item in assessment.followups(report).items():
            name = self.phase + "-" + key
            # Finding numbers can restart when a phase is reopened.
            if name in self.open:
                name = f"{self.folder.parent.name}-{key}"
            require(name not in self.open and name not in duties, "Ambiguous follow-up ID")
            duties[name] = dict(owner=item["owner"], action=item["impact"], due=item["due"])
            if "before" in item:
                duties[name]["before"] = item["before"]
        return duties

    def summary(self, report):
        duties = {**self.open, **self.duties}
        if report:
            duties.update(self.followups(report))
        for key in self.context["evidence"]:
            if report and report["findings"].get(key, {}).get("status") == "verified":
                duties.pop(key, None)
        status = "Open · " + ", ".join(sorted(duties)) if duties else "No recorded obligations"
        if self.phase == "Planning" or self.choice in ("process", "no-build"):
            pending = dict(phase=self.phase, choice=self.choice, outcome=self.outcome)
            proposal = verdict(self.records + [pending], duties)
            status = f"If approved · {proposal} · " + status
        if self.context["evidence"]:
            status += " · Review closure of " + ", ".join(self.context["evidence"])
        if report and report.get("coverage"):
            status += " · Required IDs · " + ", ".join(report["coverage"])
        return f"{self.outcome} · {status}"

    def approved_message(self):
        return "Approved synthetic " + self.outcome + ". No implementation authorized."

    def approved(self):
        if not self.events or self.events[-1][0] != "decision":
            return None
        last = {k: v for k, _, v in self.events}
        if last["decision"]["action"] not in ("APPROVE", "ACCEPT-RISK", "OVERRIDE"):
            return None
        report = assessment.normalize(last["review"])
        duties = self.duties.copy()
        duties.update(self.followups(report))
        return dict(**({"coverage": report["coverage"]} if "coverage" in report else {}),
                    phase=self.phase, head=self.head, text=last["draft"][self.name],
                    choice=self.choice, outcome=self.outcome, duties=duties, verified=self.context["evidence"],
                    prior={k: self.open[k] for k in self.context["evidence"]},
                    rubric=self.pin, score=report["total"], safety=report["safety"],
                    owner=last["decision"], findings=report["findings"], risk=report.get("risk"),
                    answers=next(x["documents"]["sources"] for k,x,_ in reversed(self.events) if k == "session"))


def stage(base, phase, records, parents, start=False):
    data = brief(base)
    require(phase == PHASES[len(records)], "Earlier approval required")
    require(not terminal(records), "Terminal outcome. Reopen an earlier decision first.")
    folder, events = branch(base, phase)
    evidence = {}
    for event in reversed(events):
        if event["phase"] != phase:
            break
        if not event["evidence"]:
            break
        for key, proof in event["evidence"].items():
            evidence.setdefault(key, proof)
    policy = checked(folder / "rubric")
    context = dict(case=data["case"], phase=phase, brief=data["idea"].replace("|", "/"),
                   upstream=digest([data, records, events]), evidence=evidence, unified=True)
    if start:
        pending = [key for key, duty in register(records, events).items()
                   if duty.get("before") == phase and key not in evidence]
        require(not pending, "Use RESOLVE before " + phase + " for " + ", ".join(pending))
        policy.mkdir(parents=True, exist_ok=True)
        b1.preserve(policy / "context.json", context)
        if not r2.latest(policy, context):
            r2.edit(policy, context, rubric(phase), None)
        checked(folder / "journal").mkdir(exist_ok=True)
    record = r2.latest(policy, context)
    require(record, "Freeze rubric first")
    return Phase(folder, context, digest(record), data, records[:], parents[:], read_only=not start)


def replay(base, *, supersede=None, stops=None):
    records, parents = [], []
    for phase in PHASES:
        if terminal(records) or not checked(branch(base, phase)[0] / "journal").exists():
            break
        log = stage(base, phase, records, parents)
        log.historical = supersede is not None and PHASES.index(phase) >= PHASES.index(supersede)
        try:
            outcome = wizard.run(log)
            if stops is not None and (outcome == "Rejected" or outcome.startswith("Hold.")):
                stops.append(outcome)
        except wizard.Pause:
            pass
        log.check()
        require(log.index == len(log.before), "Unexpected journal files")
        item = log.approved()
        if not item:
            break
        records.append(item)
        parents.append(log)
    return records, parents


def status(base):
    """Compute from verified journals. An exported snapshot is never an input."""
    stops = []
    records, parents = replay(base, stops=stops)
    history = changes(base)
    duties = register(records, history)
    result = "HOLD" if stops else verdict(records, duties)
    key = brief(base)["case"]
    index = []
    for item, log in zip(records, parents):
        index.append(dict(phase=item["phase"], decision=item["owner"]["action"], head=item["head"],
                          artifact=(log.folder.parent / log.name).relative_to(base).as_posix(),
                          score=item["score"], rubric=item["rubric"], outcome=item["outcome"]))
    current = None if terminal(records) else PHASES[len(records)]
    receipt = dict(case=key, project=digest(brief(base)), change=digest(history),
                   phases=index, obligations=duties, status=result, next_phase=current,
                   implementation_authorized=False)
    print(f"\n{key} · {result} ·", " → ".join(r["phase"] for r in records) or "No approvals yet")
    if duties:
        for name, row in duties.items():
            checkpoint = row.get("before", "readiness")
            print(wizard.plain(f"{name} · before {checkpoint} · {row['owner']} · {row['action']} {row.get('due','')}"))
    if stops:
        print(stops[0], "Stop for owner reassessment.")
    elif current:
        print("Next ·", current, "·", lifecycle.ROLES[current][1])
    else:
        print(records[-1]["outcome"], "· No implementation authorized")
    return receipt, records, parents


def publish(base):
    receipt, records, parents = status(base)
    if not terminal(records):
        return
    export = checked(base / ("snapshot-" + digest(receipt)[:16]))
    export.mkdir(exist_ok=True)
    for item, log in zip(records, parents):
        b1.preserve(export / log.name, item["text"].encode())
        b1.preserve(export / (log.phase + ".json"), {k: v for k, v in item.items() if k != "text"})
    b1.preserve(export / "sources.json", brief(base))
    b1.preserve(export / "changes.json", changes(base))
    if records[-1]["phase"] == "Planning":
        tree = checked(export / "initiative-project")
        tickets = checked(tree / "tickets")
        tickets.mkdir(parents=True, exist_ok=True)
        b1.preserve(tree / "initiative-project.md", lifecycle.initiative(parents[-1].required).encode())
        b1.preserve(tickets / "tickets.toml", records[-1]["text"].encode())
    parents[-1].check()
    b1.preserve(export / "readiness.json", receipt)
    print("Historical snapshot ·", export, "· Recheck STATUS before use")


def new_project(key):
    idea = wizard.ask("Brief synthetic idea")
    sources = {}
    while True:
        value = input("Approved synthetic .md or .txt source path (Enter when done) > ").strip().strip('"')
        if not value:
            break
        path = Path(value)
        require(path.is_file() and not path.is_symlink() and path.suffix.lower() in (".md", ".txt")
                and path.name not in sources, "Choose a distinct regular Markdown or text file")
        text = path.read_text(encoding="utf-8-sig")
        require(present(text), "Empty source")
        sources[path.name] = text
    return create(key, idea, sources)


def select(base, records, parents, phase):
    require(phase in PHASES, "Use a phase name")
    index = PHASES.index(phase)
    if index < len(parents):
        return parents[index]
    return stage(base, phase, records, parents)


def command(base, action, arg=""):
    if action == "REOPEN":
        phase = (arg or wizard.ask("Phase to reopen")).title()
        require(phase in PHASES, "Unknown phase")
        print("A new version will supersede this phase and later approvals.")
        reason = wizard.ask("Reason and updated decisions")
        b1.confirm("REOPEN")
        change(base, phase, reason)
        return
    receipt, records, parents = status(base)
    current = receipt["next_phase"]
    target = current or records[-1]["phase"]
    if action == "STATUS":
        return
    if action == "CONSULT":
        lifecycle.consult(base, arg, handoff(brief(base), records), receipt)
        require(status(base)[0] == receipt, "Project changed during consultation")
    elif action == "VIEW":
        phase = arg.title() if arg else target
        if not arg and current and not (branch(base, current)[0] / "journal").exists() and records:
            phase = records[-1]["phase"]
        log = select(base, records, parents, phase)
        if not log.events:
            log = log.reader()
            viewer.replay_log(log, r2.latest(log.rubric, log.context)["version"])
        viewer.open_snapshot(log, r2.latest(log.rubric, log.context)["version"])
    elif action == "RECOVER":
        require(current and arg, "Supply the pending review folder")
        recovery.recover(select(base, records, parents, current), Path(arg).absolute())
    elif action in ("HOLD", "RESOLVE"):
        phase = target
        print("New version from", phase, "· Current and later approvals become historical.")
        add, evidence = {}, {}
        if action == "HOLD":
            key = wizard.ask("New OBL-number")
            add[key] = dict(owner=wizard.ask("Responsible owner"),
                            action=wizard.ask("Action and required proof, including finding reference"))
            checkpoint = input("Required before phase approval (Enter for final readiness) > ").strip().title()
            if checkpoint:
                require(checkpoint in PHASES[PHASES.index(phase):], "Choose current or later phase")
                add[key]["before"] = checkpoint
        if action == "RESOLVE":
            require(receipt["obligations"], "No outstanding obligations")
            key = wizard.ask("Obligation ID as displayed")
            evidence[key] = wizard.ask("Evidence source, actual result and why this resolves the obligation")
        reason = wizard.ask("Reason and updated decisions")
        b1.confirm(action)
        change(base, phase, reason, add=add, evidence=evidence)
        print("Recorded. Fresh review and owner approval required.")
    elif action in ("NEXT", *[x.upper() for x in PHASES]):
        require(current and action in ("NEXT", current.upper()), "Use the next phase or VIEW an earlier one")
        require(receipt["status"] != "HOLD", "Stop for owner reassessment")
        log = stage(base, current, records, parents, True)
        print(wizard.run(log))
        log.check()
        publish(base)
    elif action == "EXPORT":
        publish(base)
    else:
        require(False, "Choose NEXT, VIEW, CONSULT, STATUS, HOLD, RESOLVE, REOPEN, EXPORT or RECOVER")


def main(args):
    require(sys.stdin.isatty() and sys.stdout.isatty(), "Owner terminal required")
    print("PDLC · Synthetic only · No implementation · Enter pauses")
    require(len(args) <= 3, "PDLC.cmd [project [command [phase or review folder]]]")
    if not args:
        print("Local projects", ", ".join(sorted(p.name[8:] for p in ROOT.glob("project-*"))) or "none")
    key = (args[0] if args else wizard.ask("New or existing project ID")).lower()
    base = location(key)
    if not base.exists():
        require(len(args) == 1 or not args, "Unknown project")
        base = new_project(key)
    if len(args) > 1:
        return command(base, args[1].upper(), args[2] if len(args) == 3 else "")
    while True:
        receipt, _, _ = status(base)
        print("Phases ·", " / ".join(PHASES))
        print("Consult · Mary / John / Winston / Sally / Sofia")
        raw = wizard.ask("NEXT / VIEW phase / CONSULT role / HOLD / RESOLVE / REOPEN phase / EXPORT / Enter to pause")
        action, _, arg = raw.partition(" ")
        command(base, action.upper(), arg.strip())


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (wizard.Pause, Cancelled, KeyboardInterrupt, EOFError):
        print("Paused. Resume with the same project ID.")
    except (ValueError, OSError, KeyError, TypeError, IndexError, state.Denied, subprocess.SubprocessError) as error:
        sys.exit("Hold. Preserve evidence. " + wizard.plain(error))
