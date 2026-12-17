#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work — entry.

A single line of at most 140 characters that could actually be said
out loud to a manager.

The joke is a commute that never leaves home: the GPS keeps
rerouting through the same neighborhood, so the driver racks up a
full 40-minute commute without getting anywhere. It is ridiculous,
but anyone who has trusted a navigation app in a suburb has lived
some version of it, which keeps it believable enough to deliver
with a straight face.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My GPS rerouted me through my own neighborhood three times, so "
    "technically I commuted 40 minutes without leaving home."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Raise ValueError unless the entry satisfies every gate rule."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def output_path() -> Path:
    """Where the harness expects the entry, overridable for local tests."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate sees exactly len(ENTRY) characters.
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
