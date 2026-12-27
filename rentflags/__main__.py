"""Command line: python -m rentflags listing.txt (or pipe text in)."""
import sys

from . import check


def main():
    if len(sys.argv) > 2 or sys.argv[1:] in (["-h"], ["--help"]):
        print("Usage: python -m rentflags [listing.txt]")
        return
    if len(sys.argv) == 2:
        try:
            with open(sys.argv[1], encoding="utf-8") as file:
                text = file.read()
        except OSError as error:
            sys.exit(f"Could not read {sys.argv[1]}: {error.strerror}")
    else:
        text = sys.stdin.read()

    flags = check(text)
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
