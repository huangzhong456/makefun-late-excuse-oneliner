#!/usr/bin/env python3
"""Entry for make.fun "Late Again: The One-Line Excuse-Off".

Writes one line, a single sentence under 140 characters: the
funniest excuse for arriving late, to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late — my GPS took me to my old office, and for a "
    "second I honestly considered just working there."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
