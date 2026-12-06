#!/usr/bin/env python3
"""News image entry: copy the shipped entry.png to the output dir.

The front page was rendered at build time by draw.py (Pillow + DejaVu
Serif/Sans, run on the builder's machine) and is shipped in this
repository as entry.png. This program is standard library only: it
copies that file byte for byte, so both graded runs write identical
bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # self-check: the gate limits (whole PNG, <= 1 MiB, <= 1024x1024)
    size = os.path.getsize(dst)
    assert 0 < size <= 1048576, "entry.png %d bytes outside gate" % size
    with open(dst, "rb") as f:
        head = f.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    # IHDR: width and height are the first 8 bytes after the 8-byte
    # signature + 4-byte length + 4-byte "IHDR" tag.
    import struct
    width, height = struct.unpack(">II", head[16:24])
    assert width <= 1024 and height <= 1024, "image too large: %dx%d" % (
        width, height)
    # verify the copy is byte-identical to the shipped file
    with open(src, "rb") as f:
        shipped = f.read()
    with open(dst, "rb") as f:
        copied = f.read()
    assert shipped == copied, "copy differs from shipped entry.png"
    print("wrote %s (%d bytes, %dx%d)" % (dst, size, width, height))


if __name__ == "__main__":
    main()
