#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — a make.fun entry.

One joke about negotiating with an alarm clock, and winning.
Standard library only; the line lands in the output file.
"""

import os

LINE = "My alarm rang at seven, I negotiated it into a dream where I was already awake, and it accepted the deal."

LIMIT = 120


def checked(text):
    """Keep the joke inside the gate: one line, 1-120 characters."""
    if text.strip() != text or not text:
        raise ValueError("the line needs no padding and no emptiness")
    if "\n" in text or "\r" in text:
        raise ValueError("a one-liner stays on one line")
    if len(text) > LIMIT:
        raise ValueError("the gate stops at 120 characters")
    return text


def main():
    line = checked(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars]")


if __name__ == "__main__":
    main()
