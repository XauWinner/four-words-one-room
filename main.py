#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech — said out loud in a room and immediately
regretted — to /output/entry.txt. One sentence of context, then the quoted line.
Gate: 1-140 UTF-8 characters, a single line, not only whitespace.
"""

import os
import sys

MAX_CHARS = 140

# One sentence of context (the room), then the line as it was said.
ENTRY = (
    'Baby shower, everyone listening. '
    '"We named her after your ex\u2014 I mean, after your grandmother. Grandmother!"'
)


def validate(text):
    """Enforce the sealed gate. Raises ValueError on any violation.

    The entry is written with no trailing newline: a newline would add a
    character and a second (empty) line, and the gate counts both.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
