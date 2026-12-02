#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line -- the funniest possible excuse for turning up
late to work -- to /output/entry.txt.

The gate requires 1 to 159 characters of UTF-8 text, not only
whitespace. The line below is a straight-faced excuse a person could
actually say to a boss, built on a premise the rest of the field is
unlikely to use: a smart lock that updated itself overnight and now
demands manners before it will open.
"""

import os

EXCUSE = (
    "My smart lock updated overnight and now only opens if I say please. "
    "I spent twenty minutes arguing with a door."
)


def main() -> None:
    line = EXCUSE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters,
    # not only white space, and a single line (the judge reads one line).
    if not line:
        raise SystemExit("excuse is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > 159:
        raise SystemExit(f"excuse is {len(line)} characters, over the 159 limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
