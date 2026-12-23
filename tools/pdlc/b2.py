"""B2 synthetic label case. No transition to Options."""
import re
from argparse import Namespace

from . import (SAFETY, check_dimensions, decode, digest, fields, native, present, require,
               state)
from . import b1, review_gate

POLICY = b1.ROOT / "pdlc/policies/requirements.json"
BUNDLE = "581f19217807b5efb7259a18741eb05d0cf1b6d4c1e39b88ab88fae97c04f2ff"
PRD = "prd-b1-demo/prd-b1-demo.md"
DECISION = "_pdlc/input/decision.md"
BASELINE = "_pdlc/input/baseline.md"
HANDOFF = "_pdlc/input/handoff.md"
ISSUE = dict(id="B2-F01", phase="Discovery", owner=b1.OWNER, affects=["DEC-2", "CAP-4"],
             evidence=[BASELINE, DECISION], blocks="Requirements approval",
             due="before PRD drafting", reason="100 output entries minus 90 distinct = 10 excess > 2",
             question="Does 100 describe the input only? Confirm output counting and set equality.")
AMENDMENT = ("DEC-3 clarifies DEC-2 for synthetic input only. Keep the original unchanged. "
             "For each 100 input entries, count output entries minus distinct output labels. "
             "Allow variable output length with exactly the original distinct set and at most "
             "two excess entries per input batch. Thus 90 to 92 output entries for 90 distinct. "
             "DEC-1 (five) remains superseded. OBL-1 stays open before option selection. "
             "P-1 remains a proposal. No solution or spend approved.")
# Each slot fixes a required source and observable subject. Semantic quality needs review.
SLOTS = {
    "actor": ("sources/idea.md", "library clerk"),
    "journey": ("sources/plan.md", "batch"),
    "exception": ("sources/plan.md", "invalid"),
    "success": ("DEC-3", "excess"),
    "preservation": (DECISION, "distinct"),
    "recovery": (DECISION, "original"),
    "money": (DECISION, "spend"),
    "privacy": (DECISION, "synthetic"),
    "access": (DECISION, "operator"),
    "nonfunctional": (HANDOFF, "offline"),
    "obligation": (HANDOFF, "OBL-1"),
    "revision": (DECISION, "DEC-2"),
}
METRIC = "input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2"
RULES = {"decision": "Invariants", "requirement": "Capabilities Matrix",
         "test": "Acceptance criteria"}


def arithmetic(output, distinct, limit=2):
    require(all(type(x) is int for x in (output, distinct, limit))
            and 1 <= distinct <= output <= 100 and limit >= 0, "invalid label counts")
    return output - distinct <= limit


def policy():
    value = decode(POLICY.read_bytes())
    require(value["version"] == "B2-labels-1" and value["threshold"] == 8000
            and set(value["criteria"]) == set(value["dimensions"])
            and all(type(x) is int and x > 0 for x in value["dimensions"].values())
            and sum(value["dimensions"].values()) == 10000, "invalid B2 policy")
    return value


def inspect_prd(text, approved, amendment):
    """Compare visible PRD clauses against the B1 label profile and accepted amendment."""
    body = native.visible(text)
    parts = native.sections(body)
    gaps = {}
    trace = {}
    for section in ("Problem and users", "Journeys", "OKRs", "Scope and non-goals",
                    "Shared nouns and seams", "Epic map"):
        if not parts.get(section):
            gaps[section] = "missing native section"
    if amendment != AMENDMENT and not arithmetic(100, 90):
        gaps["B2-F01"] = ISSUE["reason"]
    # Count structured rows (including malformed known records), not explanatory prose.
    metric = re.compile(r"^[ \t]*Metric (?:(?:decision|requirement|test)\b|[^\n|]*\|)", re.M)
    for role, heading in RULES.items():
        wanted = f"Metric {role} | {METRIC}"
        lines = [s.strip() for s in parts.get(heading, "").splitlines()
                 if metric.match(s)]
        if lines != [wanted]:
            gaps[role] = f"DEC-3 conflicts with or missing from {PRD} / {heading}"
    matrix = parts.get("Capabilities Matrix", "").splitlines()
    tests = parts.get("Acceptance criteria", "").splitlines()
    for i, (topic, (source, term)) in enumerate(SLOTS.items(), 1):
        cap = f"CAP-{i}"
        test = f"TEST-{i}"
        rows = [s for s in matrix if s.startswith(cap + " | ")]
        cases = [s for s in tests if s.startswith(test + " | ")]
        prefix = f"{cap} | {topic} | {source} | "
        pair = f"{test} | {cap} | "
        if (len(rows) != 1 or not rows[0].startswith(prefix)
                or term.casefold() not in rows[0][len(prefix):].casefold()
                or rows[0].lower().count(" shall ") != 1
                or (source != "DEC-3" and source not in approved["sources"])
                or len(cases) != 1 or not cases[0].startswith(pair)
                or not re.fullmatch(r"Given .+ then .+", cases[0][len(pair):])):
            gaps[topic] = f"{source} -> {cap} -> {test} missing or inconsistent"
        else:
            trace[cap] = [rows[0], cases[0]]
    if len(metric.findall(body)) != 3:
        gaps["metrics"] = "expected exactly three measurement records"
    declared = re.findall(r"^[ \t]*(TEST-[^ |\n]+)[ \t]*\|", body, re.M)
    if sorted(declared) != sorted(f"TEST-{i}" for i in range(1, len(SLOTS) + 1)):
        gaps["test_inventory"] = "missing, duplicate or unassigned test"
    if set(re.findall(r"\bCAP-[\w.-]+\b", body)) - {f"CAP-{i}" for i in range(1, len(SLOTS) + 1)}:
        gaps["scope"] = "unmapped capability"
    for key in approved["ids"]:
        if key not in native.ID.findall(body):
            gaps[key] = "lost upstream reference"
    if native.obligations(parts.get("Deferred decisions and risks", "")) != approved["obligations"]:
        gaps["obligations"] = "reconcile deferrals against the approved handoff"
    if "DEC-1 superseded by DEC-2" not in body or "P-1 provisional" not in body:
        gaps["authority"] = "retain supersession and provisional status"
    return gaps, trace


def candidate(root, phase, prior, history):
    intake = b1.handoff(root)
    source = intake["approved"]
    require(source["discovery_bundle"] == BUNDLE and "OBL-1" in source["obligations"]
            and {"DEC-1", "DEC-2"} <= set(source["ids"]), "expected accepted B1 label bundle")
    docs = intake["documents"]
    require(b1.read(root / "_pdlc", "private").decode() not in str(docs), "private author context")
    docs["DEC-3"] = AMENDMENT
    trace = {}
    gaps = {}
    if phase == "Requirements":
        require(prior, "Discovery clarification approval missing")
        packet = state.execute(Namespace(initiative=root, policy=b1.POLICY,
                                           operation="requirements", check_prd=True))["handoff"]
        raw = native.content(root, PRD)
        require(packet["discovery_bundle"] == BUNDLE and packet["prd_sha256"] == state.fingerprint(raw)
                and packet["status"] == "draft", "stale or non-draft PRD")
        docs[PRD] = raw.decode("utf-8-sig")
        require(b1.read(root / "_pdlc", "private").decode() not in docs[PRD], "private author context")
        gaps, trace = inspect_prd(docs[PRD], source, AMENDMENT)
    else:
        require(phase == "Discovery clarification" and not prior, "unknown phase")
    data = dict(phase=phase, discovery=BUNDLE, authority=prior, issue=ISSUE, documents=docs,
                policy=policy(), history=history)
    return dict(data, candidate=digest(data)), gaps, trace


def texts(value):
    """Accept one nonblank string or a nonempty flat array without editing the report."""
    items = value if isinstance(value, list) else [value]
    return items if items and all(map(present, items)) else []


def review_result(packet, report):
    """Adapt the original B2 report to the internal v1 eligibility contract."""

    fields(report, "candidate context verdict status scores total safety findings arithmetic "
           "counterexample scenarios summary", "review")
    for key in ("arithmetic", "counterexample", "scenarios"):
        require(texts(report[key]), f"{key}: expected text or a nonempty list of texts")
    require(present(report["summary"]), "review summary must be nonempty text")
    return scored_result(packet, report)


def scored_result(packet, report):
    """Shared evidence checks after profile-specific fields have been validated."""
    require(type(report["total"]) is int and 0 <= report["total"] <= 10000, "invalid reported total")

    def supported(value):
        refs = texts(value)
        return bool(refs) and all(ref in packet["documents"] for ref in refs)

    issues = []
    total = check_dimensions(report, packet["policy"],
                             lambda code, why: issues.append(f"{code} {why}"), supported)
    fields(report["safety"], " ".join(SAFETY), "safety")
    for key, item in report["safety"].items():
        fields(item, "verdict evidence justification", key, "accepted")
        if (not supported(item["evidence"]) or not present(item["justification"])
                or item.get("accepted", True) is not True
                or not (item["verdict"] == "pass" or
                        item["verdict"] == "na" and item.get("accepted") is True)):
            issues.append("unsafe " + key)
    findings = report["findings"]
    require(isinstance(findings, dict), "finding inventory missing")
    for key, impact in packet["history"].items():
        require(isinstance(findings.get(key), dict) and findings[key].get("impact") == impact,
                "lost finding " + key)
    for key, item in findings.items():
        fields(item, "impact status reason evidence", key)
        require(present(key) and present(item["impact"]) and present(item["reason"])
                and supported(item["evidence"]), "unsupported finding " + key)
        if item["status"] not in ("verified", "dismissed"):
            issues.append("open " + key)
    return dict(version=1, candidate=report["candidate"], context=report["context"],
                status=report["status"], verdict=report["verdict"], total=total, blockers=issues)


def assess(packet, report, reviewer):
    return review_gate.evaluate(review_result(packet, report), candidate=packet["candidate"],
                                reviewer=reviewer, excluded=(b1.OWNER, b1.AUTHOR, "john"),
                                threshold=packet["policy"]["threshold"])
