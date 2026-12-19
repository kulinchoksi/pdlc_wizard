import argparse
import json

from . import evaluate


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(3, message + "\n")


def main():
    parser = Parser(description="Read-only synthetic Discovery gate")
    parser.add_argument("operation", choices=["check"])
    parser.add_argument("--fixture", required=True)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--human", action="store_true")
    args = parser.parse_args()
    result, status = evaluate(args.fixture, args.policy)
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
