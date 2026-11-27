#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261127 submission.

Copies the pre-rendered entry.png (which sits next to this file) into the
directory named by the MAKEFUN_OUTPUT_DIR environment variable, as
entry.png. The grading sandbox has no Pillow and no fonts, so this file
uses only the standard library (os, struct, sys) and never imports the
renderer.

Before writing, it validates the payload:
  * the first 8 bytes are the PNG magic,
  * the IHDR chunk reports width and height of at most 1024 each,
  * the file is at most 1 MiB.
Any failure exits non-zero without writing anything.
"""
import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_DIM = 1024
MAX_BYTES = 1024 * 1024


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(src):
        return fail(f"entry.png not found next to main.py ({src})")

    with open(src, "rb") as handle:
        blob = handle.read()

    if len(blob) > MAX_BYTES:
        return fail(f"entry.png is {len(blob)} bytes, over the 1 MiB limit")
    if blob[:8] != PNG_MAGIC:
        return fail("entry.png does not start with the PNG magic bytes")
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk where expected")
    width, height = struct.unpack(">II", blob[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return fail(f"entry.png is {width}x{height}, over the 1024x1024 limit")

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as handle:
        handle.write(blob)
    print(f"main.py: wrote {dest} ({len(blob)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
