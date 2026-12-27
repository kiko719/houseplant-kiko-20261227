#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Entry for the make.fun bounty
u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.

Writes one sentence (1-200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), UTF-8, mode 0644.

The plant speaks for itself and refuses the obvious story: it did not
die of neglect while the owner was on holiday. It resigned, on
principle, after the neighbor drafted as plant-sitter watered it with
leftover iced coffee and rebranded the dregs as plant protein. The
excuse works because every clause shifts the blame one step further
from the plant: holiday, neighbor, coffee, and finally the neighbor's
own cheerful name for the crime.

Standard library only.
"""

import os
import sys

LINE = (
    "I didn't die while you were on holiday; I resigned after your "
    "neighbor watered me with leftover iced coffee and called it "
    "plant protein."
)

MIN_CHARS = 1
MAX_CHARS = 200
EXPECTED_CHARS = 136


def validate(line):
    """Return an error message if the line breaks the brief, else None."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return "entry is %d chars, limit is %d-%d" % (
            len(line),
            MIN_CHARS,
            MAX_CHARS,
        )
    if len(line) != EXPECTED_CHARS:
        return "entry drifted: %d chars, expected %d" % (
            len(line),
            EXPECTED_CHARS,
        )
    if line != line.strip():
        return "entry must not have leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    # One sentence: a single full stop, and it closes the line. The
    # semicolon carries the turn (death denied, resignation confessed)
    # without splitting the excuse into two sentences.
    if line.count(".") != 1 or not line.endswith("."):
        return "entry must be exactly one sentence ending in a full stop"
    if "!" in line or "?" in line:
        return "entry must not add a second sentence terminator"
    return None


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    problem = validate(LINE)
    if problem is not None:
        print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write to a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.txt.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)
    print("wrote %d/%d chars to %s" % (len(LINE), MAX_CHARS, path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
