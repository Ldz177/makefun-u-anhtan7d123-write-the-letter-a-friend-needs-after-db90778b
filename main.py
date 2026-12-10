#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when OUTPUT_DIR is set, for local testing). Deterministic: the letter is
a fixed string, so every run produces byte-identical output.

The letter is the winning draft C19 from candidates.md ("stopping is the
skill"). It is kept as four paragraph constants below so each part can be
traced back to the judging criteria it serves; the paragraphs are joined
with no separator, so the final text is exactly the approved 672-char
letter. Do not edit the wording of any paragraph: it is the final draft.
"""

import os
import sys

# Paragraph 1 -- the reversal (criteria 1 and 5). The friend expects a
# lecture about what he did wrong; the letter opens by naming the three
# things he actually did right: he stopped, he did not double down, and
# he told someone instead of hiding it.
_PARA_REVERSAL = (
    "Hey \u2014 stop for a second and look at what you actually did right. "
    "You stopped. You didn't double down. You told someone instead of hiding it. "
    "Most people can't do any of those three things. "
)

# Paragraph 2 -- the one honest, specific, experience-bought lesson
# (criterion 2). A concrete number keeps it from being generic advice:
# the writer once threw another $150 after the first $150.
_PARA_LESSON = (
    "I couldn't, my first time. I threw another $150 after the first $150, "
    "like the market owed me a refund. "
)

# Paragraph 3 -- the lesson named, and encouragement grounded in fact,
# not flattery (criterion 3). "Stopping is the skill" is the one sentence
# the friend can remember; the praise points at something he really did.
_PARA_SKILL = (
    "So here's your lesson, and it's a good one: stopping is the skill. "
    "Anyone can buy. Almost nobody can stop, look at the loss, "
    "and say \"enough for today.\" You just did. "
    "That's not luck \u2014 that's judgment, and it's what keeps people in the game. "
    "Hold onto that. "
)

# Paragraph 4 -- the closing the friend can hold onto (criterion 5):
# the money is gone but the judgment stays, and it compounds. Ends on a
# real human relationship, not a slogan: "Call me tonight."
_PARA_CLOSE = (
    "The money's gone, but the judgment stays, "
    "and judgment compounds. "
    "Call me tonight. We'll talk about what's next \u2014 slowly."
)

LETTER = _PARA_REVERSAL + _PARA_LESSON + _PARA_SKILL + _PARA_CLOSE

MAX_CHARS = 700


def check_letter(text: str) -> str | None:
    """Return an error message if `text` fails the 1-700 char gate, else None."""
    if not text.strip():
        return "letter is empty"
    if not 1 <= len(text) <= MAX_CHARS:
        return f"letter is {len(text)} chars, outside the 1-700 gate"
    return None


def main() -> int:
    error = check_letter(LETTER)
    if error is not None:
        print(error, file=sys.stderr)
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
