#!/usr/bin/env python3
"""news-image-20261203: write one image to $MAKEFUN_OUTPUT_DIR/entry.png.

The front page was drawn at build time by render.py (Pillow) and shipped
here as frontpage.png. At run time this program does nothing but copy
those exact bytes to the output directory, after checking the PNG
signature, the 1024x1024 dimensions and the 1 MiB size cap, and then
reads the written file back to prove the bytes match. Standard library
only, no network, no randomness: two runs write identical bytes.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "frontpage.png")
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        return fail("frontpage.png is over the 1 MiB limit")
    if data[:8] != PNG_MAGIC:
        return fail("frontpage.png is not a PNG file")
    if data[12:16] != b"IHDR":
        return fail("frontpage.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        return fail("frontpage.png is not 1024x1024")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as handle:
        handle.write(data)
    with open(dest, "rb") as handle:
        written = handle.read()
    if written != data:
        return fail("entry.png differs from frontpage.png")
    print("wrote %s (%d bytes, %dx%d)" % (dest, len(data), width, height))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
