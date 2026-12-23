#!/usr/bin/env python3
"""Washing machine's one-line excuse for eating one sock.

Writes the excuse (1-160 chars, one line, first-person machine voice)
to /output/entry.txt and prints it.
"""

import os

LINE = (
    "I kept your left sock from the delicates cycle because it never once "
    "called me a glorified bucket \u2014 unlike you, who overloads me every "
    "Sunday."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
