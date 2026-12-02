#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single-line horoscope for a programmer to /output/entry.txt.
The line is fixed and deterministic: no randomness, no network, no input.
"""

from pathlib import Path

LINE = (
    "Capricorn, the stars advise against a Friday deploy: "
    "they won't be paged when it breaks at 3 a.m., but you will."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
