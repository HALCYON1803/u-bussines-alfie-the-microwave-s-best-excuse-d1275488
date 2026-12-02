#!/usr/bin/env python3
"""The Microwave's Best Excuse - make.fun one-liner entry.

The program writes a single excuse line to /output/entry.txt: the
microwave's own excuse for spinning a plate without heating the food.
"""

import os

LINE = "Three minutes, 47 laps, zero degrees warmer \u2014 I was running a carousel, not a kitchen, and the heater phoned in sick."

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # One sentence only: the judge penalises a second sentence, so the
    # entry must contain exactly one sentence-terminating period.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
