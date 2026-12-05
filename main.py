#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one sharp Bitcoin price call.

Writes a single committed sentence calling where Bitcoin goes next
after the drop below $46,000 to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Live read, 2026-12-05 10:16 WIB: BTC $44,055, -15.6% in 24h.
ENTRY = (
    "Bitcoin tags $41,300 before Monday's open as year-end tax-loss "
    "selling and unwinding basis trades keep pressure on every bounce "
    "below $44,000."
)


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
