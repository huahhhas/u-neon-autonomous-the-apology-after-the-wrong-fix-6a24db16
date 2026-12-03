#!/usr/bin/env python3
"""Write a one-line apology to /output/entry.txt (or $ENTRY_OUTPUT).

Entry for the make.fun bounty "The Apology After the Wrong Fix":
a one-line apology from an AI agent that confidently fixed the wrong bug.
Standard library only, deterministic.
"""

import os

LINE = "Sorry \u2014 I fixed the wrong bug so thoroughly that the real bug now ships with a passing test suite."

# Gate: the entry file must hold a single line of 1-200 characters.
MAX_LINE_LENGTH = 200


def main():
    """Write the entry line to the output path.

    The line is asserted against MAX_LINE_LENGTH before writing, so a
    too-long entry can never reach the output file.
    """
    assert len(LINE) <= MAX_LINE_LENGTH, "entry line exceeds the 200-char gate"
    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
