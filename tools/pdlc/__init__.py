"""Offline synthetic Discovery gate. No transition or persistence API."""

import hashlib
import json
from pathlib import Path


SAFETY = ("recovery", "money", "privacy", "access")
ARTIFACTS = ("opportunity.json", "baseline.md", "decision.md", "handoff.md")
EXIT_FIELDS = "users pain baseline success falsification constraints recommendation"


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate key: {key}")
        result[key] = value
    return result


def reject_number(value):
    raise Invalid(f"expected integer, got {value}")


def decode(data):
    value = json.loads(data.decode("utf-8"), object_pairs_hook=unique,
                       parse_float=reject_number, parse_constant=reject_number)
    json.dumps(value, ensure_ascii=False).encode("utf-8")  # Reject isolated surrogates.
    return value


def digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(encoded.encode()).hexdigest()


def present(value):
    return isinstance(value, str) and bool(value.strip())


def fields(obj, names, location, optional=""):
    require(isinstance(obj, dict), f"{location}: expected object")
    missing = set(names.split()) - obj.keys()
    extra = obj.keys() - set((names + " " + optional).split())
    require(not missing and not extra,
            f"{location}: missing {sorted(missing)}, unknown {sorted(extra)}")


def load_policy(path):
    policy = decode(path.read_bytes())
    fields(policy, "version phase threshold dimensions", "policy")
    require(policy["version"] == "discovery-sample-1" and policy["phase"] == "Discovery",
            "unsupported policy version or phase")
    weights = policy["dimensions"]
    fields(weights, "problem_users evidence_baseline falsification_no_action "
           "traceability consistency safety proportionality", "dimensions")
    require(all(type(w) is int and w > 0 for w in weights.values())
            and sum(weights.values()) == 10000 and policy["threshold"] == 8000,
            "expected positive integer maxima totaling 10000 and threshold 8000")
    return policy


def read(root, name):
    # Only fixed, flat filenames are read. Evidence references are logical keys.
    path = root / name
    require(not path.is_symlink(), f"link forbidden: {name}")
    if not path.exists():
        return None
    require(path.is_file(), f"expected regular file: {name}")
    data = path.read_bytes()
    return data if data.decode("utf-8").strip() else None


def check_scores(review, policy, block, score_refs=ARTIFACTS):
    total = check_dimensions(review, policy, block, lambda ref: ref in score_refs)
    if total < policy["threshold"]:
        block("below_threshold", f"{total} < {policy['threshold']}")


def check_dimensions(review, policy, block, supported):
    """Recompute points and check citations using the calling profile's rules."""
    scores = review.get("scores", {})
    weights = policy["dimensions"]
    require(isinstance(scores, dict) and not scores.keys() - weights.keys(),
            "unknown dimension or malformed scores")
    total = 0
    for name, maximum in sorted(weights.items()):
        score = scores.get(name)
        if score is None:
            block("dimension_missing", name)
            continue
        fields(score, "points", name, "reason evidence")
        points = score["points"]
        require(type(points) is int and 0 <= points <= maximum, f"{name}: invalid points")
        total += points
        if not present(score.get("reason")) or not supported(score.get("evidence")):
            block("score_support", name)
    if type(review.get("total")) is not int or total != review["total"]:
        block("wrong_total", f"computed {total} hundredths")
    return total


def check_safety(review, block):
    assessments = review.get("safety", {})
    fields(assessments, "", "safety", " ".join(SAFETY))
    for category in SAFETY:
        item = assessments.get(category, {})
        fields(item, "", category, "verdict evidence justification accepted")
        if item.get("evidence") not in ARTIFACTS:
            block("safety_evidence", category)
        verdict = item.get("verdict")
        if verdict == "na":
            if item.get("accepted") is not True or not present(item.get("justification")):
                block("unsupported_na", category)
        elif verdict != "pass" or item.get("accepted", True) is not True:
            block("safety_verdict", f"{category}: {verdict}")


def check_findings(history, review, candidate, block):
    # Sample contract treats every raw finding as blocking. No silent downgrade.
    findings = review.get("findings", {})
    require(isinstance(history, dict) and isinstance(findings, dict), "invalid findings")
    for key in sorted(history.keys() | findings.keys()):
        require(present(key), "empty finding ID")
        if key not in findings:
            block("lost_finding", key)
            continue
        item = findings[key]
        fields(item, "impact status", key, "candidate verifier evidence reason")
        require(present(item["impact"]), f"{key}: missing impact")
        if key in history and history[key] != item["impact"]:
            block("finding_identity", key)
        if (item["status"] not in ("verified", "dismissed")
                or item.get("candidate") != candidate
                or item.get("verifier") != review.get("context")
                or item.get("evidence") not in ARTIFACTS or not present(item.get("reason"))):
            block("unresolved_finding", f"{key}: {item['status']}")


def evaluate(root, policy_path):
    """Return a JSON-compatible decision and process status for an explicit fixture."""
    try:
        return _evaluate(Path(root), Path(policy_path))
    except (ValueError, RecursionError, OSError) as error:
        unavailable = isinstance(error, OSError)
        code = "unavailable" if unavailable else "invalid_input"
        return ({"outcome": code, "eligible": False, "authorized": False,
                 "blockers": [{"code": code, "reason": str(error), "owner": "operator",
                               "next": "repair fixture or policy and retry"}],
                 "next": "repair inputs"}, 4 if unavailable else 3)


def _evaluate(root, policy_path, *, recorded=None, native=None):
    policy = load_policy(policy_path)
    require(root.is_dir() and not root.is_symlink(), "expected fixture directory")
    allowed = {*ARTIFACTS, "case.json", "history.json", "attestation.json"}
    for entry in sorted(root.iterdir()):
        require(entry.name in allowed, f"unexpected or ambiguous fixture entry: {entry.name}")
    raw = read(root, "case.json")
    require(raw, "missing or empty case.json")
    case = decode(raw)
    fields(case, "version initiative phase generation action producer owner policy completed",
           "case", "review approval closure")
    if recorded is not None:
        require("approval" not in case and "review" not in case, "use separate review and decision")
        case["generation"], case["review"] = recorded
    require(type(case["version"]) is int and case["version"] == 1, "unsupported case version")
    require(type(case["generation"]) is int and case["generation"] >= 1, "invalid generation")
    require(all(present(case[k]) for k in ("initiative", "producer", "owner")),
            "missing initiative, producer or owner")
    require(case["phase"] == policy["phase"], "only synthetic Discovery is supported")
    action = case["action"]
    require(action in ("advance", "no-build", "build-ready"), "unsupported action")
    blockers = []

    def block(code, reason, owner="reviewer", step="supply corrected independent review"):
        blockers.append(dict(code=code, reason=reason, owner=owner, next=step))

    if case["completed"] != [] or action == "build-ready":
        block("phase_scope", "Discovery cannot credit skipped phases or final handoff",
              "owner", "select a Discovery outcome")
    if action == "no-build":
        closure = case.get("closure", {})
        names = "rationale residual_obligations reopen"
        fields(closure, "", "closure", names)
        for key in names.split():
            if not present(closure.get(key)):
                block("closure_missing", key, "producer", "complete closure evidence")
    else:
        require("closure" not in case, "unexpected closure")
    if case["policy"] != digest(policy):
        block("rubric_changed", "policy differs from agreement", "owner", "agree rubric and resubmit")

    candidate = candidate_id(root, case, policy, block)
    if native is not None:
        candidate = digest({"base": candidate, "native": native["files"]})
        for reason in native["errors"]:
            block("native_evidence", reason, "producer", "repair native Discovery package")
    review = case.get("review", {})
    score_refs = ARTIFACTS
    if (recorded is not None and native and not native["errors"]
            and case["initiative"] == "synthetic-b1-demo"
            and native["opportunity"] in native["files"]):
        # Exact candidate-bound logical key only. Never open a reviewer-supplied path.
        score_refs = (*ARTIFACTS, native["opportunity"])
    check_review(root, case, review, candidate, policy, block, score_refs)
    generation = case["generation"]
    bundle = digest(dict(candidate=candidate, review=review, action=action, generation=generation))
    eligible = not blockers
    expected = dict(owner=case["owner"], action=action, generation=generation,
                    bundle=bundle, decision="approved")
    if "approval" in case and (
        case["approval"] != expected or type(case["approval"]["generation"]) is not int
    ):
        block("invalid_approval", "owner, decision, action, generation or bundle mismatch",
              "owner", "reconsider current bundle")
    authorized = not blockers and "approval" in case
    outcome = "blocked" if blockers else "qualified" if authorized else "waiting"
    return (dict(outcome=outcome, eligible=eligible, authorized=authorized, phase=case["phase"],
                 initiative=case["initiative"], generation=generation, action=action,
                 candidate=candidate, bundle=bundle, blockers=blockers,
                 next=blockers[0]["next"] if blockers else
                 "stop at simulation" if authorized else "request owner approval"),
            0 if authorized else 2)


def candidate_id(root, case, policy, block):
    manifest = {}
    for name in ARTIFACTS:
        data = read(root, name)
        if not data:
            block("missing_artifact", name, "producer", "restore artifact and resubmit")
            continue
        manifest[name] = hashlib.sha256(data).hexdigest()
        if name == "opportunity.json":
            opportunity = decode(data)
            fields(opportunity, "", name, EXIT_FIELDS)
            for key in EXIT_FIELDS.split():
                if not present(opportunity.get(key)):
                    block("missing_exit", key, "producer", "complete opportunity and resubmit")

    scope = {k: v for k, v in case.items() if k not in ("approval", "review", "generation")}
    return digest(dict(scope=scope, policy=policy, files=manifest))


def check_review(root, case, review, candidate, policy, block, score_refs=ARTIFACTS):
    fields(review, "", "review", "status verdict context candidate rubric scores total "
           "safety findings history attestation")
    for name in ("history", "attestation"):
        data = read(root, name + ".json")
        if not data or review.get(name) != hashlib.sha256(data).hexdigest():
            block("review_evidence", name + ".json", "operator", "restore verified review evidence")
        if name == "history":
            check_findings(decode(data) if data else {}, review, candidate, block)
        elif data:
            proof = decode(data)
            fields(proof, "", name, "producer reviewer observer fresh reference")
            if (proof.get("producer") != case["producer"]
                    or proof.get("reviewer") != review.get("context")
                    or proof.get("observer") != case["owner"]
                    or proof.get("fresh") is not True or not present(proof.get("reference"))):
                block("independence", "unverified session attestation", "operator",
                      "verify separate fresh session")
    context = review.get("context")
    actors = (context, case["producer"], case["owner"])
    if not present(context) or len({a.strip().casefold() for a in actors}) != 3:
        block("independence", "missing or shared reviewer context")
    if "findings" not in review:
        block("missing_inventory", "explicit findings inventory required")
    if review.get("status") != "complete" or review.get("verdict") != "accepted":
        block("review_required", f"{review.get('status')}: {review.get('verdict')}")
    if review.get("candidate") != candidate or review.get("rubric") != digest(policy):
        block("stale_review", "candidate or rubric mismatch")
    check_safety(review, block)
    check_scores(review, policy, block, score_refs)
