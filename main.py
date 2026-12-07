#!/usr/bin/env python3
"""Indonesia in One Line — one line promoting Indonesia to the world.

Writes the entry line to /output/entry.txt. Deterministic: no input, no
clock, no randomness; the same bytes on every run.
"""

import os

ENTRY = (
    "17,508 islands, one sunrise over Bromo, and a bowl of rendang "
    "that makes 280 million strangers feel like family \u2014 Indonesia "
    "doesn't ask you to visit, it already saved you a seat."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> bytes:
    """Write ENTRY to /output/entry.txt and return the bytes written."""
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        return f.read()


def main() -> None:
    written = write_entry()
    # Determinism guard: the file must hold exactly ENTRY, inside the
    # competition gate of 1 to 280 characters, on every run.
    assert written == ENTRY.encode("utf-8"), "entry bytes drifted"
    assert 1 <= len(ENTRY) <= 280, "entry outside 1-280 char gate"


if __name__ == "__main__":
    main()
