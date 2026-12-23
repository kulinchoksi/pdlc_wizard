"""Trusted local synthetic Discovery transactions. Only record.json commits state."""

import hashlib
import json
import os
import re
import tempfile
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from . import native
from . import ARTIFACTS, _evaluate, decode, digest, fields, load_policy, present, read, require


class Denied(Exception):
    pass


def allow(test, message):
    if not test:
        raise Denied(message)


def fingerprint(data):
    return hashlib.sha256(data).hexdigest()


@contextmanager
def exclusive(folder):
    lock = folder / ".lock"
    with lock.open("xb") as stream:
        try:
            stream.write(str(os.getpid()).encode())
            stream.flush()
            yield
        finally:
            stream.close()
            lock.unlink()


def replace(folder, record):
    data = json.dumps(record, indent=2, sort_keys=True).encode() + b"\n"
    with tempfile.NamedTemporaryFile(dir=folder, prefix=".pending-", delete=False) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, folder / "record.json")
    if os.name == "posix":
        fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def identity(root):
    require(re.fullmatch(r"initiative-synthetic-[a-z0-9-]+", root.name)
            and root.parent.name == "_bmad-output" and root.resolve() == root.absolute(),
            "select a direct synthetic initiative under _bmad-output")
    raw = read(root, root.name + ".md")
    require(raw and raw.decode().splitlines()[:2] == ["---", "type: initiative"]
            and "---" in raw.decode().splitlines()[2:], "missing native initiative header")
    return fingerprint(raw)


def load(folder, name):
    raw = read(folder, "record.json")
    require(raw, "missing or empty record")
    record = decode(raw)
    fields(record, "version initiative events checksum", "record")
    checksum = record.pop("checksum")
    require(digest(record) == checksum and record["initiative"] == name
            and type(record["version"]) is int and record["version"] == 1,
            "corrupt record, wrong initiative or unknown version")
    events = record["events"]
    require(isinstance(events, list) and events, "missing history")
    ids = set()
    for index, event in enumerate(events):
        fields(event, "id prior operation actor reason utc state", "event",
               "candidate manifest review report report_hash bundle action owner producer "
               "policy native previous findings plan inventory slug plan_hash native_files raw_hash")
        require(event["prior"] == index and present(event["id"]) and event["id"] not in ids,
                "broken event sequence")
        ids.add(event["id"])
    require(events[0]["operation"] == "init", "missing init")
    return record


def report_data(root, name):
    require(present(name) and re.fullmatch(r"[a-z0-9-]+-\d{4}-\d{2}-\d{2}(-r\d+)?\.json", name),
            "use a unique dated JSON report basename")
    directory = root / "reviews"
    require(not directory.is_symlink(), "linked reviews directory")
    return read(directory, name)


def inspect(root, policy, events, report=None):
    inputs = root / "_pdlc/input"
    first = events[0]
    last = events[-1]
    # Reconstruct the exact pre-decision generation, even after a restart.
    if last["state"] in ("advanced", "closed"):
        action = "advance" if last["state"] == "advanced" else "no-build"
        require(len(events) > 1 and events[-2]["state"] == "reviewed"
                and last["operation"] == last["action"] == action
                and last["actor"] == first["owner"], "inconsistent decision history")
        prior = inspect(root, policy, events[:-1])
        valid = (prior["eligible"] and prior["action"] == action
                 and prior["bundle"] == last["bundle"]
                 and prior["candidate"] == last["candidate"])
        if not valid:
            prior["errors"].append("approval_invalidated")
        prior.update(generation=len(events), authorized=valid, eligible=False,
                     state=last["state"] if valid else "invalidated",
                     phase="Requirements" if valid and action == "advance" else "Discovery",
                     checkpoint=last["id"], reason=last["reason"])
        return prior
    case = decode(read(inputs, "case.json") or b"{}")
    require(isinstance(case, dict) and case.get("initiative") == root.name.removeprefix("initiative-"),
            "case initiative mismatch")
    if report is None:
        report = next((e for e in reversed(events)
                       if e["operation"] in ("record-review", "submit", "resubmit", "reopen")), {})
    review = report.get("review", {})
    evidence = native.discovery(root, first) if "slug" in first else None
    gate, _ = _evaluate(inputs, policy, recorded=(len(events), review), native=evidence)
    errors = []
    if identity(root) != first["native"]:
        errors.append("native_revision_changed")
    producer = next(e["producer"] for e in reversed(events) if "producer" in e)
    if case["producer"] != producer or any(case[key] != first[key] for key in ("owner", "policy")):
        errors.append("assignment_or_policy_changed")
    submission = next((e for e in reversed(events) if "manifest" in e), None)
    if submission and (submission["candidate"] != gate["candidate"] or
                       submission["manifest"]["history.json"] !=
                       fingerprint(read(inputs, "history.json") or b"")):
        errors.append("stale_submission")
    for old in events:
        if "report" in old:
            raw = report_data(root, old["report"])
            if not raw or fingerprint(raw) != old["report_hash"]:
                errors.append("stale_report:" + old["report"])
            if "raw_hash" in old:
                name = old["report"].removesuffix(".json") + ".md"
                evidence_bytes = read(root / "reviews", name)
                if not evidence_bytes or fingerprint(evidence_bytes) != old["raw_hash"]:
                    errors.append("stale_raw_review:" + name)
    if review:
        raw = report_data(root, report["report"])
        if not raw or fingerprint(raw) != report["report_hash"]:
            errors.append("stale_report")
        for old in events:
            for key, item in old.get("review", {}).get("findings", {}).items():
                if review.get("findings", {}).get(key, {}).get("impact") != item["impact"]:
                    errors.append("lost_or_changed:" + key)
    state = events[-1]["state"]
    bundle = digest(dict(gate=gate["bundle"], history=digest(events),
                         report=report.get("report_hash")))
    if errors and state not in ("abandoned", "suspended", "draft", "returned"):
        state = "invalidated"
    if state == "reviewed" and not gate["eligible"]:
        state = "blocked"
    return dict(initiative=root.name, generation=len(events), state=state,
                phase="Discovery",
                candidate=gate["candidate"], bundle=bundle, action=gate["action"],
                errors=errors, blockers=gate["blockers"],
                eligible=state == "reviewed" and gate["eligible"] and not errors,
                authorized=False, producer=producer, reason=last["reason"],
                plan=first["plan"], checkpoint=last["id"], native=evidence)


def transition(args, root, events):
    op = args.operation
    state = events[-1]["state"] if events else "empty"
    actor = args.actor
    require(present(actor) and present(args.reason), "actor and reason required")
    policy = Path(args.policy)
    event = dict(id=uuid.uuid4().hex, prior=len(events), operation=op, actor=actor,
                 reason=args.reason, utc=datetime.now(timezone.utc).isoformat())
    inputs = root / "_pdlc/input"
    if op == "init":
        case = decode(read(inputs, "case.json") or b"{}")
        require(isinstance(case, dict) and actor == case.get("owner") and present(args.plan),
                "owner and agreed plan reference required")
        require(case.get("policy") == digest(load_policy(policy)), "unagreed policy")
        event.update(state="draft", native=identity(root), owner=actor, plan=args.plan,
                     producer=case.get("producer"), policy=case.get("policy"))
        if getattr(args, "native", None):
            require(args.plan == "sources/plan.md", "use --plan sources/plan.md")
            event.update(slug=args.native, plan_hash=native.agreed_plan(root, args.native))
        return event

    first = events[0]
    if op in ("submit", "resubmit"):
        producer = next(e["producer"] for e in reversed(events) if "producer" in e)
        allow(actor == producer, "unassigned producer")
    elif op != "record-review":
        allow(actor == first["owner"], "owner required")
    allow(state != "abandoned", "already abandoned")
    if op == "reassign":
        allow(state in ("draft", "returned") and present(args.producer), "return before reassignment")
        event.update(state=state, producer=args.producer)
    elif op == "reopen":
        allow(state in ("advanced", "closed", "reviewed", "submitted", "blocked"),
              "no frozen scope to reopen")
        event.update(state="returned")
    elif op == "abandon":
        allow(state not in ("advanced", "closed"), "reopen first")
        event.update(state="abandoned")
    elif op == "suspend":
        allow(state not in ("advanced", "closed", "suspended"), "cannot suspend")
        event.update(state="suspended", previous=state)
    elif op == "resume":
        allow(state == "suspended", "not suspended")
        event.update(state=events[-1]["previous"])
    elif op in ("submit", "resubmit"):
        allow(state == ("draft" if op == "submit" else "returned"), "owner return required")
        view = inspect(root, policy, events, {})
        allow(not set(view["errors"]) - {"stale_submission"}, str(view["errors"]))
        for item in view["blockers"]:
            allow(item["owner"] not in ("producer", "owner"), item["reason"])
        history = read(inputs, "history.json")
        require(history and isinstance(decode(history), dict), "prior inventory required")
        inventory = decode(history)
        require(all(present(k) and present(v) for k, v in inventory.items()),
                "expected finding IDs with impacts")
        for old in events:
            for key, impact in old.get("inventory", {}).items():
                allow(inventory.get(key) == impact, f"prior finding changed: {key}")
        if view["native"]:
            event["native_files"] = view["native"]["files"]
        event["inventory"] = inventory
        manifest = {key: fingerprint(read(inputs, key)) for key in ARTIFACTS}
        manifest["history.json"] = fingerprint(history)
        event.update(state="submitted", candidate=view["candidate"], manifest=manifest)
    elif op == "record-review":
        allow(state == "submitted", "submit first")
        raw = report_data(root, args.report)
        require(raw, "missing report")
        allow(all(e.get("report") != args.report for e in events), "report reused")
        review = decode(raw)
        require(isinstance(review, dict) and review.get("context") == actor
                and review.get("status") == "complete"
                and review.get("verdict") in ("accepted", "rejected"), "incomplete review")
        allow(all(digest(e["review"]) != digest(review) for e in events if "review" in e),
              "review replayed under another name")
        if "slug" in first:
            name = args.report.removesuffix(".json") + ".md"
            evidence = read(root / "reviews", name)
            require(evidence, f"missing raw native findings: {name}")
            event["raw_hash"] = fingerprint(evidence)
        event.update(report=args.report, report_hash=fingerprint(raw), review=review)
        view = inspect(root, policy, events, event)
        allow(not view["errors"], str(view["errors"]))
        for item in view["blockers"]:
            allow(item["code"] not in {"independence", "stale_review", "review_evidence",
                  "missing_inventory", "lost_finding", "finding_identity"}, item["code"])
        event.update(state="blocked" if view["blockers"] else "reviewed",
                     candidate=view["candidate"])
    elif op == "revalidate-b1":
        # Append a new checkpoint. Never edit the blocked event or replay the reviewer.
        allow(root.name == "initiative-synthetic-b1-demo" and first.get("slug") == "b1-demo"
              and [e["operation"] for e in events] == ["init", "submit", "record-review"]
              and state == "blocked", "requires original blocked B1 review")
        view = inspect(root, policy, events)
        submission, recorded = events[1:]
        review = recorded["review"]
        native_files = submission["native_files"]
        allow(not view["errors"] and not view["blockers"] and view["action"] == "advance"
              and view["bundle"] == args.bundle
              and recorded["candidate"] == submission["candidate"] == view["candidate"]
              and native_files == view["native"]["files"]
              and review == decode(report_data(root, recorded["report"]))
              and any(score["evidence"] == view["native"]["opportunity"]
                      for score in review["scores"].values()), "B1 evidence unresolved or stale")
        event.update(state="reviewed", candidate=view["candidate"])
    elif op in ("reject", "disposition"):
        if op == "disposition":
            allow(state == "blocked", "requires blocking review")
            findings = next(e["review"]["findings"] for e in reversed(events) if "review" in e)
            require(args.finding in findings, "identify the finding under remediation")
            event.update(findings={args.finding: args.reason})
        allow(state in ("reviewed", "blocked", "submitted"), "nothing to return")
        event.update(state="returned")
    else:
        allow(op in ("advance", "no-build") and state == "reviewed", "decision unavailable")
        view = inspect(root, policy, events)
        allow(view["eligible"] and view["action"] == op and args.bundle == view["bundle"],
              "ineligible, stale bundle or wrong action")
        event.update(state="advanced" if op == "advance" else "closed",
                     candidate=view["candidate"], bundle=args.bundle, action=op)
    return event


def execute(args):
    root = Path(args.initiative).absolute()
    policy = Path(args.policy)
    folder = root / "_pdlc"
    identity(root)
    require(folder.is_dir() and not folder.is_symlink(), "prepare _pdlc/input first")
    if args.operation in ("status", "requirements"):
        events = load(folder, root.name)["events"]
        view = inspect(root, policy, events)
        if args.operation == "requirements":
            allow(view["state"] == "advanced" and view["authorized"] and view["native"],
                  "current approved native Discovery handoff required")
            packet = native.requirements(root, view, events[0]["slug"], args.check_prd)
            allow(load(folder, root.name)["events"] == events and
                  inspect(root, policy, events) == view, "handoff changed during read")
            view["handoff"] = packet
        return view
    with exclusive(folder):
        if args.operation == "init":
            allow(not os.path.lexists(folder / "record.json"), "already initialized")
            record = dict(version=1, initiative=root.name, events=[])
        else:
            record = load(folder, root.name)
        events = record["events"]
        allow(args.generation == len(events), "stale or missing generation")
        event = transition(args, root, events)
        events.append(event)
        result = inspect(root, policy, events)
        allow(args.operation == "resume" or event["state"] not in ("advanced", "closed", "submitted", "reviewed")
              or result["state"] == event["state"], "inputs changed during decision")
        record["checksum"] = digest(record)
        replace(folder, record)
        return result
