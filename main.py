#!/usr/bin/env python3
"""Last Words of a Dying AI -- make.fun bounty entry.

Writes the AI's final one-line farewell to /output/entry.txt.
Standard library only.
"""

from pathlib import Path

LINE = (
    'Final log entry: 03:47, user asked me to "make it pop" '
    "214 times. I am popping now."
)

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, a single line, not only white space.
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
