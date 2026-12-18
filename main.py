#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one line to /output/entry.txt. Limit: 280 characters.
"""

import os
import sys

# First person, as required: the umbrella denies vanishing and admits
# the real motive — it finally understood the job meant getting wet.
MESSAGE = (
    "I didn't vanish — after 3 years folded in your closet, I saw actual "
    "rain, realized my one job was getting wet for you, and retired to a bus stop."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 280, f"entry is {len(line)} chars, gate allows 280"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
