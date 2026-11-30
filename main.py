#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio -- make.fun entry.

Writes one dating-app bio, in the robot vacuum's own voice, to
/output/entry.txt. The line is a fixed literal: the program is fully
deterministic, uses only the standard library, and performs no I/O
beyond writing the entry file and reading it back to check it.
"""

import os
import sys

# The bio: one line, at most 120 characters, no trailing newline.
# The joke is built for this machine: it maps the flat, eats the crumbs,
# docks itself every night, and its version of ghosting is a dead battery.
BIO = (
    "I map your flat, eat your crumbs, and always come home to my dock. "
    "I never ghost \u2014 I just go quiet when my battery dies."
)

MAX_CHARS = 120


def validate(text):
    """Check the bio against the entry contract; return a list of problems."""
    problems = []
    if not text:
        problems.append("bio is empty")
    if text != text.strip():
        problems.append("bio has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("bio must be a single line")
    if any(ord(char) < 0x20 for char in text):
        problems.append("bio contains a control character")
    if len(text) > MAX_CHARS:
        problems.append(
            "bio is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    return problems


def main():
    problems = validate(BIO)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(BIO)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != BIO:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(BIO)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
