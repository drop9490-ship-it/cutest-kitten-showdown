#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

The program ships one AI-generated kitten picture and places it where
the grader looks for it. The picture itself lives in the repository as
kitten.png, so the run needs no network at all.
"""

import os
import shutil
import struct

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576


def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("kitten.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def run():
    width, height = png_size(SOURCE)
    if width > 1024 or height > 1024:
        raise ValueError(f"kitten.png is {width}x{height}, over the 1024 cap")
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise ValueError(f"kitten.png is {size} bytes, over the 1 MiB cap")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    run()
