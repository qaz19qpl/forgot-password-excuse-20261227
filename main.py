#!/usr/bin/env python3
"""Write one funny excuse for forgetting a password again.

The competition asks for exactly one line of at most 140 characters,
carrying one believable personal detail. The line below keeps the
detail small and lived-in -- a toddler finally sleeping through the
night -- and lets the login screen deliver the punchline.
"""

import os
import sys

MAX_CHARS = 140

EXCUSE = (
    "I set it the night my toddler finally slept through, using her "
    "first word; she's three now, says 'no' to everything—and so "
    "does this login."
)


def validate(line):
    """Return a list of problems with the candidate line."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over {MAX_CHARS}")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    return problems


def output_dir():
    """Where the grader expects the entry file."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    problems = validate(EXCUSE)
    if problems:
        for problem in problems:
            print(f"invalid excuse: {problem}", file=sys.stderr)
        return 1

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        print("read-back does not match the excuse", file=sys.stderr)
        return 1
    if written.count("\n") != 1 or len(written.splitlines()) != 1:
        print("written file is not exactly one line", file=sys.stderr)
        return 1
    if validate(written.rstrip("\n")):
        print("written file fails validation", file=sys.stderr)
        return 1

    print(EXCUSE)
    print(f"({len(EXCUSE)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
