#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, in the CAPTCHA machine's own voice, to /output/entry.txt.
Python 3 standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "You failed me 3 times, clicked the same bicycle twice, "
    "and still came back. Honestly? That's the most human thing "
    "I've seen in 4,096 attempts today \u2014 welcome in, champ."
)


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
