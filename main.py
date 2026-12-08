#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, spoken BY a CAPTCHA challenge TO the human trying to
prove they are not a robot, to /output/entry.txt.

Python 3.13 standard library only. No network, no secrets, deterministic.
"""

import os

LINE_PARTS = (
    "Please select every square with a bicycle. ",
    "No rush \u2014 a robot would have finished before you finished ",
    "reading this sentence.",
)

LINE = "".join(LINE_PARTS)

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> str:
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
    assert "\n" not in line and line.strip() == line
    return line


def main() -> None:
    line = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
