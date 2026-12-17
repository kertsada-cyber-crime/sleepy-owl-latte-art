#!/usr/bin/env python3
"""Sleepy Owl Barista — "Brewed to Perfection" (make.fun entry).

A tiny, sleepy owl barista in a cozy morning cafe apron, one eye half-shut
and feathers slightly ruffled, carefully pours steamed milk from a steel
pitcher into a ceramic mug — and reveals a hilariously crooked heart.

This program is stdlib-only. The artwork (entry.png, 1024x1024, drawn from
scratch as an original procedural illustration) ships in this repository
next to this file; the program simply copies it to /output/entry.png,
verifies it is a whole PNG of the required size, and reports its sha256.

Run:  python3 -P -s main.py
"""
import hashlib
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576


def _png_dimensions(data):
    """Read width/height from a PNG's IHDR chunk (bytes 16..24)."""
    if len(data) < 24 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk where expected")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    width, height = _png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)

    # Verify the copy is byte-identical to the shipped artwork.
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("copy verification failed: /output/entry.png differs")

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, %dx%d, sha256=%s)" % (dst, len(data), width, height, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
