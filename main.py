#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes exactly one line -- the review a cat would write about its
human's life choices -- to /output/entry.txt.

The joke is a performance review from the cat: the human traded his
twenties, evenings and savings for a job title, a screen and unworn
shoes, and then blames the cat for the one honest thing in the house --
sitting on the laptop, right where the work happens. Feline priorities
(treats, naps, disdain) colour the verdict on career, hours, money and
relationships, and the turn lands on the last clause.
"""

import os

# One line, 164 characters: inside the 1-199 character gate.
LINE = (
    "Three stars. He traded his twenties for a job title, his evenings "
    "for a screen, and his savings for shoes he never wears \u2014 then "
    "blames me for sitting on his laptop."
)

MAX_CHARS = 199


def main() -> None:
    text = " ".join(LINE.split())
    assert text, "one-liner must not be empty"
    assert "\n" not in text, "one-liner must be a single line"
    assert len(text) <= MAX_CHARS, f"one-liner is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the line
    # with no trailing newline so the file holds exactly the line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
