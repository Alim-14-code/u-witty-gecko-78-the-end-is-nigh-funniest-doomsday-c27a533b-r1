#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction (R1).

Writes a single original doomsday prediction line to /output/entry.txt.
Stdlib only; deterministic output, no network, no randomness.
The line is 112 characters: Pi Day 2027, when pi's decimals divide the planet by zero.
"""

import os

ENTRY = "March 14, 2027: the world ends when Pi Day's decimals finally run out of patience and divide the planet by zero."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
