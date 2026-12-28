"""Decision-only review form. Keep the signed-off text separate from gate mechanics."""
from datetime import date
import difflib

from . import SAFETY, decode, b1, b2, fields, present, require, review_gate

BLOCKING = ("critical", "blocking")
CLOSED = ("verified", "dismissed")


PHASES = ("Discovery", "Requirements", "Options", "Design", "Planning")


def structured(packet):
    return packet.get("context", {}).get("unified") and "gate.json" in packet["documents"]


def score_only(packet, issues):
    """Only an otherwise accepted, safe, observed review can be overridden."""
    return bool(structured(packet) and len(issues) == 1 and issues[0].startswith("below_threshold "))


def form(packet):
    """No passing defaults. The reviewer supplies each judgement explicitly."""
    result = dict(version=2, candidate=packet["candidate"], context=packet["reviewer"],
                verdict=None, scores=dict.fromkeys(packet["policy"]["dimensions"]),
                safety={k: dict(verdict=None, evidence=None, justification=None) for k in SAFETY},
                findings={k: dict(impact=v, status=None, evidence=None)
                          for k, v in packet["history"].items()}, questions={})
    if structured(packet) and packet["context"]["phase"] == "Requirements":
        result["coverage"] = []
    return result


def normalize(raw):
    """Create a display view only. Never overwrite the journal or guess conflicting values."""
    require(isinstance(raw, dict), "Expected review object")
    view = raw.copy()
    if "optional_risk" in view:
        require("risk" not in view, "Ambiguous residual risk")
        view["risk"] = view.pop("optional_risk")
    if "risk" in view:
        require(present(view["risk"]), "Missing residual risk description")
    if "version" in view:
        require(type(view["version"]) is int and view["version"] == 2, "Unknown review version")
        fields(view, "version candidate context verdict scores safety findings narrative",
               "review form", "questions risk coverage")
        require(present(view["narrative"]), "Missing review text")
        require(isinstance(view["scores"], dict)
                and all(type(x) is int for x in view["scores"].values()), "Incomplete scoring")
        view["total"] = sum(view["scores"].values())
        view["summary"] = view["narrative"].strip().splitlines()[0]
    else:
        fields(view, "candidate context status verdict scores total safety findings summary",
               "historical review", "questions risk")
        require(present(view["summary"]), "Missing summary")
    return view


def check(packet, report, reviewer, producer="john"):
    """Legacy reviews retain their original statuses and stricter open-finding rule."""
    if "version" not in report:
        result = b2.scored_result(packet, report)
        blocking = ("open",)
    else:
        result = decision(packet, report)
        blocking = BLOCKING
    phase = packet.get("context", {}).get("phase")
    if packet.get("context", {}).get("unified"):
        require(report.get("version") == 2, "Use current review form")
        if phase == "Discovery":
            producer = "mary"
        for key in packet["context"]["evidence"]:
            item = report["findings"].get(key, {})
            if (item.get("status") != "verified" or not present(item.get("reason"))
                    or "handoff.md" not in b2.texts(item.get("evidence", ""))):
                result["blockers"].append("Unverified resolution " + key)
    if structured(packet):
        register = decode(packet["documents"]["gate.json"].encode())["obligations"]
        for key, duty in register.items():
            if duty.get("before") == phase and key not in packet["context"]["evidence"]:
                result["blockers"].append("Evidence required before approval " + key)
        if phase == "Requirements":
            from .lifecycle import ID
            ids = report.get("coverage", [])
            require(isinstance(ids, list) and all(isinstance(i, str) and ID.fullmatch(i) for i in ids)
                    and len(ids) == len(set(ids)), "Invalid coverage inventory")
            if not ids:
                result["blockers"].append("Missing mandatory coverage inventory")
    if not structured(packet) or phase != "Requirements":
        require("coverage" not in report, "Unexpected coverage")
    if phase in ("Options", "Design"):
        producer = "winston"
    if phase == "Planning":
        producer = "sofia"
    issues = review_gate.evaluate(result, candidate=packet["candidate"], reviewer=reviewer,
                                  excluded=(producer, b1.OWNER, "proposer") + (("sally",) if phase == "Design" else ()),
                                  threshold=packet["policy"]["threshold"])
    questions = report.get("questions", {})
    require(isinstance(questions, dict) and len(questions) <= 5, "Invalid question batch")
    for key, q in questions.items():
        fields(q, "question recommended alternative rationale", "clarification")
        require(all(map(present, q.values())) and report["findings"].get(key, {}).get("status") in blocking,
                "Question needs a blocking finding")
    return issues


def decision(packet, report):
    """Mechanical checks only. The reviewer owns the substantive judgement."""
    issues = []
    maxima = packet["policy"]["dimensions"]
    require(report["scores"].keys() == maxima.keys(), "Score every frozen criterion")
    for key, points in report["scores"].items():
        require(type(points) is int and 0 <= points <= maxima[key], f"Invalid score for {key}")

    def supported(item):
        refs = b2.texts(item["evidence"])
        return refs and all(ref in packet["documents"] for ref in refs)

    fields(report["safety"], " ".join(SAFETY), "safety")
    for key, item in report["safety"].items():
        fields(item, "verdict evidence justification", key, "accepted")
        if not (supported(item) and present(item["justification"])
                and item.get("accepted", True) is True and
                (item["verdict"] == "pass" or item["verdict"] == "na" and item.get("accepted") is True)):
            issues.append("unsafe " + key)
    inventory = report["findings"]
    require(isinstance(inventory, dict) and packet["history"].keys() <= inventory.keys(),
            "Incomplete finding inventory")
    for key, item in inventory.items():
        fields(item, "impact status evidence", key, "owner due reason before")
        if "before" in item:
            require(structured(packet) and item["status"] == "deferrable" and
                    item["before"] in PHASES[PHASES.index(packet["context"]["phase"])+1:],
                    "Use a later phase checkpoint on " + key)
        require(present(key) and present(item["impact"]) and supported(item),
                f"Unsupported finding {key}")
        if key in packet["history"]:
            require(item["impact"] == packet["history"][key], "Changed impact " + key)
        status = item["status"]
        require(status in BLOCKING + CLOSED + ("deferrable", "advisory"), "Unclassified " + key)
        if status in BLOCKING:
            issues.append(status + " " + key)
        if status == "deferrable":
            require(present(item.get("owner")) and present(item.get("due")), "Missing follow-up " + key)
            try:
                date.fromisoformat(item["due"])
            except ValueError:
                require(False, "Use a calendar date for " + key)
    return dict(version=1, candidate=report["candidate"], context=report["context"],
                status="complete", verdict=report["verdict"], total=report["total"], blockers=issues)


def followups(report):
    return {key: item for key, item in report["findings"].items() if item["status"] == "deferrable"}


def focus(previous, report, current):
    """Give a fresh reviewer the issues and changes, without earlier grades or conversation."""
    changes = {}
    for name, text in current.items():
        old = previous.get(name, "")
        if old != text:
            changes[name] = "\n".join(difflib.unified_diff(old.splitlines(), text.splitlines(),
                                                          n=1, lineterm=""))
    return dict(changes=changes, findings=report["findings"])
