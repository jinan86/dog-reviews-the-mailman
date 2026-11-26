#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review that a dog gives the mailman
to /output/entry.txt (and prints it to stdout).
"""

import os

# The entry is built from two parts so the wording stays readable
# while the final text is exactly one line.
_PART_ONE = "Visits every house on the street like he isn't exclusively mine. "
_PART_TWO = "Sir, we need to discuss commitment."

ENTRY = _PART_ONE + _PART_TWO


def build_entry() -> str:
    """Return the exact entry text.

    The dog's complaint in two beats: the mailman visits every house
    (not loyal), then the relationship talk — "we need to discuss
    commitment." The joined text must stay byte-identical.
    """
    return ENTRY


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
