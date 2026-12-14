#!/usr/bin/env python3
# Overslept excuse: a negotiation the alarm clock lost.

from os import environ, makedirs
from os.path import join

DEAL = (
    "My alarm rang at seven, I negotiated it into a dream where "
    "I was already awake, and it accepted the deal."
)
CAP = 120


def seal(text):
    """Check the dream deal fits the gate before signing it."""
    problems = []
    if text != text.strip():
        problems.append("padded")
    if "\r" in text or "\n" in text:
        problems.append("multiline")
    if len(text) > CAP or not text:
        problems.append("wrong length")
    if problems:
        raise ValueError(", ".join(problems))
    return text


def deliver():
    line = seal(DEAL)
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"[{len(line)}/{CAP}] {line}  # deal sealed, snooze approved")


if __name__ == "__main__":
    deliver()
