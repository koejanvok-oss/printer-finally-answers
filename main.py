#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the printer's comeback line to /output/entry.txt.
"""

import os

ENTRY_PARTS = [
    "I counted all 41,203 pages I printed for you — ",
    "including the one from 2 a.m. ",
    "Thump me again and the whole office gets a copy.",
]

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the printer's comeback from its parts."""
    return "".join(ENTRY_PARTS)


def main() -> None:
    line = build_entry()
    if not 1 <= len(line) <= 240:
        raise ValueError("entry line must be 1-240 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
