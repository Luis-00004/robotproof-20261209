#!/usr/bin/env python3
"""Writes Luis's one-sentence robot-proof entry to /output/entry.txt.

Stdlib only. Deterministic: writes exactly the LINE bytes, with no
trailing newline.
"""

import os

LINE = "I spent twenty minutes hunting for my glasses before realizing I'd been wearing them the entire time, perched on my own nose."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
