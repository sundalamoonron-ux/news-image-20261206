#!/usr/bin/env python3
"""News-image v2 entrypoint: ship the rendered front page as entry.png.

The front page ("THE WORLD IN ONE DAY", Sunday 6 December 2026, 27
stories) was rendered at build time by draw.py (Pillow + numpy, DejaVu
Serif/Sans) and is shipped in this repository as entry.png. This program
is standard library only: it copies that file byte for byte into the
output directory, so both graded runs write identical bytes.

Gate limits enforced here: whole PNG, at most 1 MiB, at most 1024x1024.
"""
import os
import shutil
import struct

MAX_BYTES = 1048576
MAX_SIDE = 1024
# The shipped front page is rendered at exactly this size; refuse anything
# else so a stale or half-rendered entry.png can never be submitted.
EXPECTED_SIZE = (1024, 1024)


def entry_paths():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return (os.path.join(here, "entry.png"),
            os.path.join(out_dir, "entry.png"))


def check_png(path):
    """Return (size, width, height) after verifying the PNG gate limits."""
    size = os.path.getsize(path)
    if not 0 < size <= MAX_BYTES:
        raise SystemExit("entry.png %d bytes outside gate" % size)
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("image too large: %dx%d" % (width, height))
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit("expected 1024x1024, got %dx%d" % (width, height))
    return size, width, height


def main():
    src, dst = entry_paths()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    size, width, height = check_png(dst)
    with open(src, "rb") as fh:
        shipped = fh.read()
    with open(dst, "rb") as fh:
        copied = fh.read()
    if shipped != copied:
        raise SystemExit("copy differs from shipped entry.png")
    print("wrote %s (%d bytes, %dx%d)" % (dst, size, width, height))


if __name__ == "__main__":
    main()
