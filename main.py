#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single line, in the phone's own voice, to /output/entry.txt,
as required by the make.fun competition
u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.

The joke, in one sentence: the phone is the one witness to everything
its owner hides -- passcode, ex, 3 a.m. searches -- and the owner still
leaves it unlocked on the table, unguarded, as if it could never talk.

Draft (first pass): "I know your passcode, your ex's name, and what you
searched at 3 a.m. -- and you still hand me to strangers to show photos."
Revision (second pass): handing the phone to strangers split the joke
into a second scene and softened the kicker, so it was cut. The revision
keeps one scene -- the phone left unlocked on the table -- and ends on
the owner's own carelessness, which is the surprise and the repeatable
punchline: the witness is unguarded.
"""

import os
import sys

LINE = (
    "I know your passcode, your ex's name, and what you searched "
    "at 3 a.m. \u2014 and you still leave me unlocked on the table."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of range", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
