#!/usr/bin/env python3
"""Phone's confession, assembled from the things it knows.

The entry is a single line spoken by the phone itself. This program
keeps the line in pieces -- the secrets the phone has seen and the
twist about being left unguarded -- joins them into one spoken line,
checks the result, and writes it to /output/entry.txt for the make.fun
competition u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.

The joke in one sentence: the phone is the only witness to everything
its owner hides, and the owner still leaves it unlocked on the table,
as if it could never talk.
"""

import os
import sys

# The three things the phone knows, in the order the owner would
# least want repeated out loud.
WITNESSED = [
    "your passcode",
    "your ex's name",
    "what you searched at 3 a.m.",
]

# The twist: the witness is never guarded.
PUNCHLINE = "and you still leave me unlocked on the table."

DESTINATION = "/output/entry.txt"
SHORTEST = 1
LONGEST = 200
DASH = "\u2014"


def join_with_and(items):
    """Join a short list the way people say it: commas, and before last."""
    head, tail = items[:-1], items[-1]
    return ", ".join(head) + ", and " + tail


def build_line():
    """Assemble the phone's one line from what it witnessed."""
    known = join_with_and(WITNESSED)
    return "I know " + known + " " + DASH + " " + PUNCHLINE


def find_problem(text):
    """Return a reason the line cannot be entered, or None if it is fine."""
    stripped = text.strip()
    if not stripped:
        return "entry is blank"
    if len(stripped) < SHORTEST or len(stripped) > LONGEST:
        return "entry length %d out of range" % len(stripped)
    if "\n" in stripped or "\r" in stripped:
        return "entry must be a single line"
    if DASH not in stripped:
        return "entry lost its turn -- the dash that sets up the twist"
    if not stripped.endswith("."):
        return "entry must end on its punchline, with a full stop"
    return None


def main():
    line = build_line()
    problem = find_problem(line)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(line.strip() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
