#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You.

Writes one line to entry.txt inside MAKEFUN_OUTPUT_DIR (the
harness sets it to /output). Python standard library only,
deterministic: identical bytes every run.

Judge brief, in order: funny, then human, then original; the
entry must be a complaint a fridge would make about its owner,
one line, at most 280 characters. So the fridge answers the
owner's "there's nothing to eat" with an inventory of abandoned
good intentions -- three sauces, half a lemon, and the spinach
bought for a new personality -- and the laugh lands on the last
words, "a different person". No stock moves: no 3 a.m. raid, no
sad light, no door beep, no expired milk. At 137 characters it
sits near the winning length for one-line jokes.
"""

import os

ENTRY = (
    "Stop calling me empty; I'm full of your good intentions: "
    "three sauces, half a lemon, and spinach you bought to "
    "become a different person."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-280")
    if "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry must be one non-empty line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every code point, and
    # the judge reads exactly the bytes in the file.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry.txt read-back differs from the line")


if __name__ == "__main__":
    main()
