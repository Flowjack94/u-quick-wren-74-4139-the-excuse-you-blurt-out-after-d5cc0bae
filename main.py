#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line (140 characters or fewer) to <output>/entry.txt:
the excuse a developer blurts out the instant the production
database is gone. Pure stdlib, deterministic, no network.
"""

import os

EXCUSE = (
    "The .env pointed at staging, so my migration ran on prod \u2014 "
    "4.2M rows gone in 11 seconds, and the only backup is a USB "
    "stick in my drawer."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

# Note: the line is 137 characters (counted with len(EXCUSE)),
# inside the competition gate of 1-140 characters, and it ends
# with a single trailing newline in entry.txt.
