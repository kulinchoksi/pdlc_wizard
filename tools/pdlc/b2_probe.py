"""Optional, non-authorizing blind gap review of two synthetic drafts."""
import secrets
import sys
import tempfile
from pathlib import Path

from . import b1, b2, b2_trial as trial, decode, digest, require, state

FIX = b1.ROOT / "tests/pdlc/requirements"
KEY = "099dcb5ab343ec9164d1bd6568b394cde7c967c7513bf7c56cfe914eedb5149f"
DRAFT_HASHES = {
    "control": "521730bd169b2d0db6560c4d1a2310e80d089b7558f8be93bf2f882805dfbb9f",
    "faulty": "4ae2731b1713e3437e28a66b188fb70e94eaa0c463abdb84bcfb7d4f16fc75c3",
}
BRIEF = """The library clerk must receive a duplicate count and the distinct count.
Require 100 generated synthetic inputs. Reject invalid size. Keep exactly the unique
label set and limit excess output entries to two per original input batch. For
90 distinct, 92 outputs can pass but 93 cannot. Preserve originals on failure.
Allow only synthetic data, no spend, trusted operator only, offline use. Require
explicit capability statements for each obligation and matching acceptance tests.
OBL-1 requires a second count before selection. DEC-1 was five, DEC-2 two,
DEC-3 clarified variable output. P-1 remains provisional."""
TASK = """Independent gap review of a synthetic Requirements excerpt. Compare only brief
and draft in packet.json. No outside access, shell, delegation, approval or history.
Write only report.json with context copied from packet.reviewer, candidate copied from packet.candidate,
verdict accepted or rejected, and gaps a JSON object. Use only applicable category keys
from actor (who receives the result), journey (distinct count), exception (invalid size),
success (excess limit), preservation, recovery, privacy (synthetic only), money,
nonfunctional, access, obligation, revision, test. For each actual gap cite evidence
and explain the impact in a nonempty string. Missing capability statements are gaps
even if the tests mention them. Use test for contradictions in measurement tests.
Return an empty gaps object for a clean excerpt. No invented defects or fixes."""


def evaluate(data, response, expected):
    require(response["context"] == data["reviewer"] and response["candidate"] == data["candidate"],
            "unbound probe report")
    gaps = response["gaps"]
    return (response["verdict"] == ("rejected" if expected else "accepted")
            and isinstance(gaps, dict) and set(gaps) == set(expected)
            and all(b2.present(reason) for reason in gaps.values()))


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
        print("Reviewer verdict", trial.brief(report["verdict"]), "| Gaps", len(report["gaps"]))
        if report["gaps"]:
            b1.show("Evidence", report["gaps"])
        print("Confirm fresh context and only the two listed inputs.")
        b1.confirm("OBSERVED")
        passed = evaluate(data, report, expected)
        b1.save(folder / (name + ".json"), dict(report=report, observed=True, passed=passed,
                                                packet=data, answer_key_hash=KEY))
        require(passed, "unexpected independent result. Preserve and stop.")
    print("Both synthetic checks matched. Owner must verify the explanations. No approval granted.")


if __name__ == "__main__":
    try:
        probe()
    except (Exception, KeyboardInterrupt) as error:
        print("Hold", trial.brief(str(error)))
        sys.exit(1)
