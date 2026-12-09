#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters) to /output/entry.txt: the review
a cat would write about its human's life choices, in the cat's own voice.
The verdict covers the career, the hours, the money and the relationships
through strictly feline priorities: food on time, lap availability, warm
hardware, and who is actually in charge of the house.
"""

import os
import sys

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"

# The review, built from its beats so each clause earns its place:
# verdict -> the charges (food, lap, career) -> the twist (the cat stays
# anyway, because supervision is a duty, not a favour).
VERDICT = "Two stars."
CHARGES = (
    "The food is late, the lap is always busy, "
    "and he calls staring at a glowing box 'a career'."
)
TWIST = "I sleep on the keyboard anyway \u2014 someone has to supervise."


def build_review() -> str:
    return f"{VERDICT} {CHARGES} {TWIST}"


def validate(line: str) -> None:
    if not line or not line.strip():
        raise SystemExit("review is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("review must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"review is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if line != line.strip():
        raise SystemExit("review has leading or trailing whitespace")


def main() -> int:
    line = build_review()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read it back: what the judge sees must be exactly what we validated.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise SystemExit("round-trip check failed: file differs from validated line")
    if len(written.strip()) > MAX_CHARS:
        raise SystemExit("written line exceeds the character limit")
    print(line)
    print(f"({len(line)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
