#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single one-line excuse, spoken by the alarm clock itself,
to /output/entry.txt (UTF-8, one line, at most 100 characters).
"""

import os

EXCUSE = "I rang at 7 sharp, then saw your face and hit snooze on myself."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
