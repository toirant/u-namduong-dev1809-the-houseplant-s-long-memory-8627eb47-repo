#!/usr/bin/env python3
"""The Houseplant's Long Memory.

A neglected houseplant leaves one line for the person who forgot to
water it. The note has to stay polite on the surface and sting
underneath: courtesy first, guilt second, one concrete detail of
plant life, and no explanation of the joke.

The program writes that single line to /output/entry.txt, the file
the make.fun gate checks (UTF-8, 1 to 200 characters, not only
whitespace). It checks the length itself before writing, so a bad
line fails here instead of failing the gate.
"""

from pathlib import Path

# The note. A polite opener ("Don't worry about me"), one concrete
# detail (leaves drooping), and the sting delivered as a compliment
# the plant pays itself: the neglect now looks deliberate, even
# fashionable, to anyone who walks in. The plant never complains
# outright, never explains the joke, and never asks for water --
# the guilt is supposed to do that work on its own.
NOTE = (
    "Don't worry about me \u2014 I've taught my leaves to droop so "
    "elegantly, guests assume it's a design choice."
)

MAX_CHARS = 200

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def build_note() -> str:
    """Return the note, checked against the gate's length rule."""
    text = NOTE.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(
            f"note must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    return text


def main() -> None:
    """Write the houseplant's note to /output/entry.txt."""
    # Create the directory if it is not there, but never remove it:
    # the grader mounts it, so deleting it would fail the run.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(build_note() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
