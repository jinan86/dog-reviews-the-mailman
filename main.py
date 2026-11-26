#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review that a dog gives the mailman
to /output/entry.txt (and prints it to stdout).
"""

import os

ENTRY = "Visits every house on the street like he isn't exclusively mine. Sir, we need to discuss commitment."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
