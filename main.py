#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes a single passive-aggressive note, spoken by a neglected
houseplant to the person who forgot to water it, to
/output/entry.txt. The same line is written on every run.

The line is built for the published judge brief:
- courtesy on the surface ("No apology needed") doing the accusing,
  rather than an open complaint;
- one concrete scene of plant life -- water carried past cracked
  soil to make tea -- so the neglect is specific, not generic;
- a long memory made literal: the plant counted, and kept a dry
  leaf for every cup;
- a single line with no setup and no explanation of the joke.

Before writing, the program checks the line against the gate:
UTF-8 text, 1 to 200 characters, one line, not only white space.
"""

import os
import sys

ENTRY = (
    "No apology needed. I counted every time you carried water "
    "past my cracked soil to make tea; I've saved you one dry "
    "leaf for every cup."
)


def main() -> None:
    if not ENTRY.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(ENTRY) <= 200:
        print(
            f"gate failure: entry is {len(ENTRY)} characters, "
            "must be 1-200",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate failure: entry is not a single line", file=sys.stderr)
        sys.exit(1)
    if ENTRY != ENTRY.strip():
        print(
            "gate failure: entry has leading/trailing space",
            file=sys.stderr,
        )
        sys.exit(1)
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("gate failure: entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
