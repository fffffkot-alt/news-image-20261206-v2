#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261206.

Deterministically copies the bundled image (source.png) to /output/entry.png.
No network, no randomness, no timestamps: two runs produce identical bytes.
Requires Python 3.13 (any Python 3 works). Run:  python3 main.py
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def png_dimensions(path):
    """Read width/height from a PNG IHDR chunk without any image library."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: " + path)
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    width, height = png_dimensions(SRC)
    if (width, height) != (1024, 1024):
        print("error: source.png must be 1024x1024, got %dx%d" % (width, height),
              file=sys.stderr)
        sys.exit(1)
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    size = os.path.getsize(DST)
    print("wrote", DST, size, "bytes, sha256", digest)
    if size > 1024 * 1024:
        print("error: entry image exceeds 1 MiB", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
