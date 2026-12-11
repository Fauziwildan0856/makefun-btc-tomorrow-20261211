#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry program.

Writes the one-line BTC price call to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), then reads it back and verifies it byte-for-byte.
Standard library only.
"""

import os
import sys

ENTRY = (
    "BTC closes tomorrow at $48,121: a 38.2% retrace of the "
    "$50,432-to-$46,693 Fed/CPI flush, carried by Dec 10's $339.91M "
    "spot-ETF inflow despite DXY 105.7."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the entry against the bounty gate; raise ValueError if unfit."""
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text != text.strip() or "  " in text or "\t" in text:
        raise ValueError("entry must have no leading, trailing, or double spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    total = len(text) + 1  # trailing newline counts toward the gate
    if not MIN_CHARS <= total <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters including newline; gate is %d-%d"
            % (total, MIN_CHARS, MAX_CHARS)
        )


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    payload = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        read_back = handle.read()
    if read_back != payload:
        raise ValueError("read-back mismatch: %r != %r" % (read_back, payload))
    print("wrote %s (%d characters including newline)" % (path, len(payload)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
