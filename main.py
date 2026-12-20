#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You.

A tiny deterministic text-message composer written from the dog's point
of view.  The joke is built out of three beats that a real dog would
actually care about, in the order a dog would care about them:

1. A confession that is really a boast (the chewed shoe).
2. A completely sincere, completely backwards justification for it
   (chewing it was an act of love and home security).
3. A demand, delivered as a threat, because subtlety is for cats.

The fragments live in a small table so the structure of the joke is
explicit and each beat can be weighed on its own.  Assembly is pure
string joining -- no randomness, no clock, no environment lookups --
so every run writes exactly the same single line.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160

# Each beat of the text, with a short note on why it earns its place.
# The "weight" is a rough laugh-per-character score used only to
# document the choice; the final line is fixed and deterministic.
BEATS = (
    {
        "role": "confession",
        "text": "i ate ur left shoe",
        "why": "immediate guilt, instantly visual, classic dog crime",
        "weight": 9,
    },
    {
        "role": "justification",
        "text": "to protect u from walking away",
        "why": "dog logic: destroying the shoe was loyalty, not vandalism",
        "weight": 10,
    },
    {
        "role": "demand",
        "text": "now walk me or the right shoe testifies",
        "why": "dropping 'please' makes it a hostage negotiation; "
        "'testifies' turns the surviving shoe into a witness, "
        "which is funnier and shorter than a plain threat",
        "weight": 10,
    },
)

# Candidate one-liners considered before settling on the beats above.
# Kept here as a record of the selection process; only the winner is
# ever written out.
CANDIDATES = (
    "i ate ur left shoe to protect u from walking away. "
    "now walk me or the right shoe testifies.",
    "i buried ur keys so u can't leave again. "
    "this is not a negotiation. bring cheese and nobody gets licked.",
    "vet said i'm a good boy. didn't mention the couch. "
    "we ride at dawn for walkies or i tell mom.",
)


def assemble(beats):
    """Join the confession/justification into one sentence, then the demand.

    The first two beats form a single run-on excuse (dogs do not pause
    for breath mid-excuse), and the demand gets its own sentence so the
    punchline lands cleanly at the end of the line.
    """
    excuse = " ".join(beat["text"] for beat in beats[:2])
    demand = beats[2]["text"]
    return f"{excuse}. {demand}."


def validate(line):
    """Refuse to write anything that breaks the one-line contract."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main():
    line = validate(assemble(BEATS))

    # Sanity: the assembled winner must be one of the considered
    # candidates, so the table and the shortlist can never drift apart.
    if line not in CANDIDATES:
        raise ValueError("assembled line is not a known candidate")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(line)
    print(f"({len(line)} chars, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
