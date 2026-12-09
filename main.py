#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Bounty: u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.

Writes the entry line to /output/entry.txt.

The entry is 109 characters: one sentence of context ("Work
meeting, the report unread.") plus one line of direct speech a person
said out loud in a room and immediately regretted. The sealed gate
requires /output/entry.txt to be 1-140 characters and not only
whitespace, so the program refuses to write anything outside that
range. The text is fixed and authored; the program only writes it out,
so every run produces byte-identical output.
"""

import os

# The entry: 109 characters (context + quoted line together).
ENTRY = (
    'Work meeting, the report unread. "Nobody in this room has read '
    'it, so can we skip the part where we pretend?"'
)


def write_entry(path: str) -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(ENTRY)}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry("/output/entry.txt")
