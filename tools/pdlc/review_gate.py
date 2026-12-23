"""Review eligibility only. Trusted adapters derive blockers from original evidence."""

from . import fields, present, require


def evaluate(result, *, candidate, reviewer, excluded, threshold):
    """Return reasons to hold. An empty list permits an owner decision only."""
    fields(result, "version candidate context status verdict total blockers", "review result")
    require(type(result["version"]) is int and result["version"] == 1,
            "unsupported review result version")
    require(present(candidate) and result["candidate"] == candidate, "stale review")
    require(present(reviewer) and result["context"] == reviewer and reviewer not in excluded,
            "unexpected or shared reviewer")
    require(result["status"] == "complete", "incomplete review")
    require(result["verdict"] in ("accepted", "rejected"), "invalid verdict")
    total = result["total"]
    require(type(total) is int and 0 <= total <= 10000, "invalid review total")
    require(type(threshold) is int and 0 <= threshold <= 10000, "invalid threshold")
    blockers = result["blockers"]
    require(isinstance(blockers, list) and all(map(present, blockers)), "invalid blocker list")
    issues = blockers.copy()
    if total < threshold:
        issues.append(f"below_threshold {total} < {threshold}")
    if result["verdict"] == "rejected":
        issues.append("review rejected")
    return issues
