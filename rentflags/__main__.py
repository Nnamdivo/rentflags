"""Command line: python -m rentflags listing.txt (or pipe text in)."""
import argparse
import json
import sys

from . import check


def main():
    parser = argparse.ArgumentParser(prog="python -m rentflags")
    parser.add_argument("listing", nargs="?", help="UTF-8 listing file (default: stdin)")
    parser.add_argument("--json", action="store_true", help="print a JSON array of warnings")
    args = parser.parse_args()
    if args.listing:
        try:
            with open(args.listing, encoding="utf-8") as file:
                text = file.read()
        except OSError as error:
            sys.exit(f"Could not read {args.listing}: {error.strerror}")
    else:
        text = sys.stdin.read()

    flags = check(text)
    if args.json:
        print(json.dumps([
            {
                "id": flag.rule.id,
                "title": flag.rule.title,
                "severity": flag.rule.severity,
                "matched": flag.matched,
                "why": flag.rule.why,
            }
            for flag in flags
        ]))
        return
    if not flags:
        print("No known warning signs found. That does not prove the listing is safe.")
        return
    print(f"{len(flags)} warning sign(s) found:\n")
    for flag in flags:
        print(f"[{flag.rule.severity.upper()}] {flag.rule.title}")
        print(f'  Matched: "{flag.matched}"')
        print(f"  Why: {flag.rule.why}\n")


if __name__ == "__main__":
    main()
