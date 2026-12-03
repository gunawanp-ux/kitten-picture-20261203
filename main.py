#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Copies the AI-generated kitten picture shipped with this repository
(entry.png) to /output/entry.png, then verifies it against the
competition gate: a whole PNG or JPEG, at most 1 MiB, exactly
1024 x 1024 pixels.

Usage:
    python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

MAX_BYTES = 1_048_576
EXPECTED_SIZE = (1024, 1024)


def check_png(path):
    """Read the PNG header and return (width, height). Raises on bad data."""
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("missing PNG IHDR chunk")
    if b"IEND" not in data[-12:]:
        raise ValueError("truncated PNG: no IEND chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: {SOURCE} not found", file=sys.stderr)
        return 1

    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)

    size = os.path.getsize(DEST)
    width, height = check_png(DEST)

    print(f"wrote {DEST}")
    print(f"format: PNG, dimensions: {width}x{height}, "
          f"bytes: {size} ({size / 1024:.1f} KiB)")

    if (width, height) != EXPECTED_SIZE:
        print(f"error: expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}",
              file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"error: {size} bytes exceeds the 1 MiB limit", file=sys.stderr)
        return 1

    print("gate check passed: 1024x1024 PNG, under 1 MiB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
