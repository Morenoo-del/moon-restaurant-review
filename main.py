#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
reviewer has just eaten there, to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

The review has to land in one breath and in at most 240 characters:
a verdict, a complaint, a recommendation, the room, the dish and
the bill -- all of it only possible on the Moon.
"""

import os
import sys

REVIEW = (
    "The dining room is a cold crater with no atmosphere, the bread "
    "tastes of powdered rock, the bill costs more than the rocket, "
    "and yet Earth hanging in the window is the best view in the "
    "solar system \u2014 book the window seat, eat beforehand."
)

MAX_CHARS = 240


def output_dir():
    """Return the directory the entry text goes in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = REVIEW.strip()
    if not text:
        print("review is empty", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"review is {len(text)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("review must be exactly one sentence", file=sys.stderr)
        return 1
    # The brief's first test: the sentence must actually be a review
    # of the Moon as a restaurant, not a generic space joke.
    lowered = text.lower()
    if "moon" not in lowered and "crater" not in lowered:
        print("review does not name the Moon", file=sys.stderr)
        return 1

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself: the grader owns it and cannot recreate it.
    target = os.path.join(out, "entry.txt")
    if os.path.exists(target):
        os.remove(target)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(target, 0o644)
    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
