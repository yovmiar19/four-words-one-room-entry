#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry line to /output/entry.txt.

The line is one sentence of direct speech a person said out loud in a
room and immediately regretted, with one short sentence of context
before it. The text is fixed and authored; the program only writes it
out, so every run produces byte-identical output.
"""

import os

# The entry: 113 characters (context + quoted line together).
# The em-dash is written as \u2014 so the source stays unambiguous.
ENTRY = (
    'Best-man toast, mic in hand. "To be honest, none of us thought '
    "he'd ever find anyone \u2014 and, yeah, I can see why.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
