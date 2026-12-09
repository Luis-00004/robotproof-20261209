#!/usr/bin/env python3
"""Writes Luis's one-sentence robot-proof entry to /output/entry.txt.

Stdlib only. Deterministic: writes exactly the LINE bytes, with no
trailing newline.
"""

import os

LINE = "I spent twenty minutes hunting for my glasses before realizing I'd been wearing them the entire time, perched on my own nose."


def main():
    # Validate the entry line before writing: 1-25 words, all plain ASCII.
    words = LINE.split(" ")
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1-25"
    assert all(w and w.isascii() for w in words), "non-ASCII or empty word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: re-read the written file and confirm it matches LINE exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match LINE"


if __name__ == "__main__":
    main()
