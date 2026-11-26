#!/usr/bin/env python3
"""Write a one-line review of the most boring everyday object.

Entry for make.fun competition
u-xvader-the-most-boring-object-reviewed-in-one-line-bd3117c3.

The entry is a single line (at most 200 characters) reviewing a rubber
band -- an object so boring it only ever gets noticed the moment it
fails. The joke comes from how rubber bands really behave: they hold
together for years, then snap the exact second you finally trust them.
It opens with "Five stars" so the line reads as a product review, not
just a joke -- and so the turn ("then snapped") lands early, with the
last words sharpening it.

Writes the line to /output/entry.txt with no trailing newline.
Python 3 standard library only.
"""

import os

ENTRY = (
    "Five stars: this rubber band held my life together for years, "
    "then snapped the moment I finally trusted it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-200")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
