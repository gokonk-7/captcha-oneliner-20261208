#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, spoken BY a CAPTCHA challenge TO the human trying to
prove they are not a robot, to /output/entry.txt.

Python 3.13 standard library only. No network, no secrets, deterministic.
"""

import os

LINE = (
    "Please select every square with a bicycle. "
    "No rush \u2014 a robot would have finished before you finished "
    "reading this sentence."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
