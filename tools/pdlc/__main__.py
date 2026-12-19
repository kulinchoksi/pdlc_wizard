import argparse
import json

from . import evaluate, require
from .state import execute, Denied


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(3, message + "\n")


def main():
    parser = Parser(description="Synthetic Discovery gate")
    parser.add_argument("operation", choices=[
        "check", "init", "status", "submit", "record-review", "reject", "reassign",
        "disposition", "resubmit", "advance", "no-build", "reopen", "suspend",
        "resume", "abandon", "requirements",
    ])
    parser.add_argument("--native", metavar="SLUG")
    parser.add_argument("--check-prd", action="store_true")
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--fixture")
    selection.add_argument("--initiative")
    parser.add_argument("--generation", type=int)
    for name in ("actor", "reason", "plan", "report", "bundle", "producer", "finding"):
        parser.add_argument("--" + name)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--human", action="store_true")
    args = parser.parse_args()
    try:
        require(args.native is None or (args.operation == "init" and args.native.strip()),
                "--native SLUG is only for init")
        require(not args.check_prd or args.operation == "requirements",
                "--check-prd requires requirements")
        if args.operation == "check":
            require(args.fixture, "check requires --fixture")
            result, status = evaluate(args.fixture, args.policy)
        else:
            require(args.initiative, "select --initiative")
            result, status = execute(args), 0
    except (Denied, ValueError, RecursionError, OSError, KeyError, TypeError) as exc:
        status = 2 if isinstance(exc, Denied) else 4 if isinstance(exc, OSError) else 3
        result = dict(error=str(exc), authorized=False, blockers=[])
    if args.human:
        for key, value in result.items():
            if key != "blockers":
                print(f"{key}: {value}")
        for item in result["blockers"]:
            print("{code}: {reason} ({owner} — {next})".format(**item))
    else:
        print(json.dumps(result, sort_keys=True))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
