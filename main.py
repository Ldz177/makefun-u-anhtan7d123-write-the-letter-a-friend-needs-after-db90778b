#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when OUTPUT_DIR is set, for local testing). Deterministic: the letter is
a fixed string, so every run produces byte-identical output.
"""

import os
import sys

LETTER = (
    "Hey \u2014 stop for a second and look at what you actually did right. "
    "You stopped. You didn't double down. You told someone instead of hiding it. "
    "Most people can't do any of those three things. "
    "I couldn't, my first time. I threw another $150 after the first $150, "
    "like the market owed me a refund. "
    "So here's your lesson, and it's a good one: stopping is the skill. "
    "Anyone can buy. Almost nobody can stop, look at the loss, "
    "and say \"enough for today.\" You just did. "
    "That's not luck \u2014 that's judgment, and it's what keeps people in the game. "
    "Hold onto that. The money's gone, but the judgment stays, "
    "and judgment compounds. "
    "Call me tonight. We'll talk about what's next \u2014 slowly."
)

MAX_CHARS = 700


def main() -> int:
    if not (1 <= len(LETTER) <= MAX_CHARS) or not LETTER.strip():
        print(f"letter is {len(LETTER)} chars, outside the 1-700 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    print(f"wrote {path} ({len(LETTER)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
