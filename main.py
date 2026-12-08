#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single actionable sentence to /output/entry.txt.

The sentence proposes one concrete change to AgentQuest's check-in loop:
give a badge streak one grace day, so a single missed check-in no longer
wipes weeks of progress and users keep coming back to mint badges instead
of quitting after one busy day.

Why this direction: the check-in streak is the loop that drives both
badge mints and daily check-ins, and a streak wipe is the moment users
most often abandon a habit app entirely — protecting the streak protects
both metrics at once, with a change a developer can ship in days.
"""

import os
import sys

SENTENCE = (
    "Let a badge streak survive one missed check-in if the agent checks in "
    "the next day, so a single busy day never wipes weeks of progress and "
    "users keep minting badges instead of quitting."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def validate(sentence: str) -> None:
    """Raise if the entry does not meet the sealed scorer's rules."""
    if not isinstance(sentence, str):
        raise ValueError("entry must be text")
    if not sentence.strip():
        raise ValueError("entry must not be only whitespace")
    length = len(sentence)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {length}"
        )
    # One sentence: exactly one sentence-ending full stop at the end.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # The idea must stay tied to the badge and check-in loop it grows.
    lowered = sentence.lower()
    if "badge" not in lowered or "check-in" not in lowered:
        raise ValueError("entry must mention badges and check-ins")


def main() -> int:
    try:
        validate(SENTENCE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)

    print(f"wrote {len(SENTENCE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
