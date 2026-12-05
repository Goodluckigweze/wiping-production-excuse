#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production - make.fun entry.

Writes the one-line excuse to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters.
"""

import os

ENTRY = "The replica caught it in 40 milliseconds, before I could even hit Ctrl-C — 2.1 million rows, gone."

def main():
    # Self-check the sealed gate: 1 to 140 characters of UTF-8 text.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
