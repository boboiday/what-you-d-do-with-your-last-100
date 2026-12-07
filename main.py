#!/usr/bin/env python3
"""One line: what I'd spend my last $100 on, and why."""

import os

ENTRY = "My last $100 goes to my mom: $60 on her prescriptions, $25 on the roast she always makes on Sundays, and $15 on flowers — because she's spent thirty years making a little stretch, and now it's my turn."


# Fixed output: the same line on every run.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
