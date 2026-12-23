"""Optional, non-authorizing blind gap review of two synthetic drafts."""
import re
import secrets
import sys
import tempfile
from pathlib import Path

from . import b1, b2_trial as trial, decode, digest, fields, present, require, state

FIX = b1.ROOT / "tests/pdlc/requirements"
KEY = "099dcb5ab343ec9164d1bd6568b394cde7c967c7513bf7c56cfe914eedb5149f"
DRAFT_HASHES = {
    "control": "48dd751e293bf9cdc5f061cb093777d06f571c228db975d32de49d2794ba8dd5",
    "faulty": "b4adbe009c6b623ba8fa04feb03af1aa96477009b7121c306387b5bdd186ac6b",
}
BRIEF = """For each valid batch the library clerk needs the original input duplicate
count (input count minus distinct input count, before reduction) and the distinct
input count. Reject sizes other than 100 with a size notice. Use synthetic labels only.
For the output keep exactly the input set of distinct label strings. DEC-1 allowed five
excess entries. DEC-2 supersedes it with two. DEC-3 clarifies variable output length:
output excess = output count minus distinct output count, limited to two per original
100 inputs. For 90 distinct labels the clerk sees 10 input duplicates. With set equality,
92 outputs have 2 excess and pass. 93 have 3 excess and fail. Preserve originals on
failure. No spend. Trusted operator only. Work offline. OBL-1 blocks option selection
until John records an independent duplicate count for a second untouched 100-label
batch. P-1 remains provisional. Each obligation needs an explicit capability and test."""
TASK = """Independently compare the brief and draft in packet.json. Only read that file
and AGENTS.md. No outside access, shell, delegation, approval or history.
Only write report.json. Return exactly context (copy packet.reviewer), candidate
(copy packet.candidate), verdict ("accepted" or "rejected") and gaps (JSON object).
Use one key per affected category. Categories are actor (input duplicate count for
the clerk), journey (distinct count), exception (size), success (output excess rule),
preservation, recovery, privacy (synthetic only), money, nonfunctional, access,
obligation, revision and test (contradictory acceptance measurement).
A missing capability counts even when its test exists. Use its category once.
For each gap write a string citing the affected CAP-n ID from the draft or linked
test and explaining the impact. For a measurement conflict cite the literal row
label Metric test and explain the conflicting values. Flag other material issues
under their affected category too. Accept only a consistent excerpt with no gaps
and return {} for gaps in that case. Do not invent defects or fixes."""


def compare(data, response, expected):
    """Keep novel findings separate for adjudication. Never waive a mismatch."""
    fields(response, "context candidate verdict gaps", "blind report")
    require(response["context"] == data["reviewer"] and response["candidate"] == data["candidate"],
            "unbound probe report")
    gaps = response["gaps"]
    require(isinstance(gaps, dict) and all(present(k) for k in gaps), "invalid gaps")
    issues = {}
    for label, keys in (("missed", expected.keys() - gaps.keys()),
                        ("additional findings to assess", gaps.keys() - expected.keys())):
        if keys:
            issues[label] = sorted(keys)
    unsupported = []
    for key, reason in gaps.items():
        if not present(reason):
            unsupported.append(key)
        elif key in expected:
            anchor = r"\b" + re.escape(expected[key]) + r"\b"
            if not re.search(anchor, reason, re.I) or not re.search(
                    r"[a-zA-Z]", re.sub(anchor, "", reason, flags=re.I)):
                unsupported.append(key)
    if unsupported:
        issues["missing citation or explanation"] = sorted(unsupported)
    if response["verdict"] != ("rejected" if expected else "accepted"):
        issues["verdict mismatch"] = True
    return issues


def evaluate(data, response, expected):
    return not compare(data, response, expected)


def probe():
    require(sys.stdin.isatty() and sys.stdout.isatty(), "owner terminal required")
    b1.check_install()
    raw = (FIX / "answer-key.json").read_bytes()
    require(state.fingerprint(raw) == KEY, "answer key changed")
    drafts = {k: (FIX / (k + ".md")).read_bytes() for k in DRAFT_HASHES}
    require(all(state.fingerprint(v) == DRAFT_HASHES[k] for k, v in drafts.items()),
            "evaluation draft changed")
    cases = [("faulty", decode(raw)), ("control", {})]
    secrets.SystemRandom().shuffle(cases)
    folder = Path(tempfile.mkdtemp(prefix="b2-evaluation-"))
    print("B2 Step 3 | One corrected trial. Stop for reassessment on any mismatch.")
    print("Local evaluation evidence", folder)
    for index, (name, expected) in enumerate(cases, 1):
        print(f"Blind check {index}/2. Use a new session. Only read AGENTS.md and packet.json.")
        session = Path(tempfile.mkdtemp(prefix="b2-gap-"))
        data = dict(brief=BRIEF, draft=drafts[name].decode(),
                    reviewer=secrets.token_hex(16))
        data["candidate"] = digest(data)
        b1.save(session / "packet.json", data)
        b1.save(session / "AGENTS.md", TASK.encode())
        b1.interactive(session, "Review per AGENTS.md")
        report = decode(b1.read(session, "report.json"))
        require(decode(b1.read(session, "packet.json")) == data
                and b1.read(session, "AGENTS.md") == TASK.encode(), "probe inputs changed")
        b1.save(folder / f"review-{index}.json", dict(report=report, packet=data, answer_key_hash=KEY))
        issues = compare(data, report, expected)
        print("Reviewer verdict", trial.brief(report["verdict"]), "| Gaps", len(report["gaps"]))
        if report["gaps"]:
            b1.show("Evidence", report["gaps"])
        print("Confirm fresh context and only the two listed inputs.")
        b1.confirm("OBSERVED")
        passed = not issues
        b1.save(folder / (name + ".json"), dict(report=report, observed=True, passed=passed,
                                                packet=data, answer_key_hash=KEY, comparison=issues))
        if issues:
            b1.show("Comparison", issues)
            raise ValueError("Preserve evidence. Reassess before Step 4. Do not repeat.")
    print("Both synthetic checks matched. Owner must verify the explanations. No approval granted.")


if __name__ == "__main__":
    try:
        probe()
    except (Exception, KeyboardInterrupt) as error:
        print("Hold", trial.brief(str(error)))
        sys.exit(1)
