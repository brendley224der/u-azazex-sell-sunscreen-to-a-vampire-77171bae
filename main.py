#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - make.fun program/v1 entry.

Writes a single line (at most 199 characters) selling sunscreen to a
vampire to /output/entry.txt. Pure Python standard library only.
"""

import os

LINE = "Sunlight is the only thing that can actually kill you, vampire - one bottle of SPF 100 and daylight is just weather."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
