#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.

The line was chosen against the judge's brief (laugh first, believability
second, fresh and specific, lands fast in one short sentence):

  * (a) smart lock firmware — vivid, but a lock updating mid-morning is a
    stretch and the joke needs 109 characters to land.
  * (b) toddler ransoming a shoe — cute and plausible, but the laugh is
    gentle and "so here I am" is a weak tail.
  * (c) helping a goose cross the road — funny image, but nobody actually
    stops traffic for a goose; believability fails at second glance.
  * (d) funeral procession — WINNER. A real, everyday trap (you cannot
    overtake a hearse), a sharp punchline in "leaving felt rude", and at
    86 characters it lands before the listener's patience runs out.

The program validates the line before writing it: one sentence, one line,
1-140 characters, non-blank UTF-8. Deterministic: same output every run.
"""

import os
import sys

EXCUSE = (
    "I got stuck behind a funeral procession for a man "
    "I didn't know and leaving felt rude."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the sealed gate's rules: 1-140 chars, one sentence, one line."""
    if not line or not line.strip():
        raise ValueError("excuse must not be blank")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the line.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if any(mark in line for mark in ("?", "!")):
        raise ValueError("excuse must be exactly one sentence")


def pick_output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return OUTPUT_PATH
    except OSError:
        return FALLBACK_PATH


def main() -> int:
    validate(EXCUSE)
    path = pick_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # No trailing newline: the file content is exactly the judged line.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(EXCUSE)
    print(f"Wrote {len(EXCUSE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
