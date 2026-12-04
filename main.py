#!/usr/bin/env python3
"""Entry for Turn 25 Into More in 7 Days: One Line (u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e).

Writes one line for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """Start with 25 dollars: buy car-wash supplies, six washes a day at twenty dollars nets 115 daily, day 7 clears 690, reinvest into a second crew for about 2000 total by Friday."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
