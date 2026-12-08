#!/usr/bin/env python3
"""Copy this repository's finished news image to /output/entry.png.

Standard library only. No network access, no image generation and no
embedded image data: the PNG is read from the repository file
output/entry.png and copied byte-for-byte, so repeated runs produce
byte-identical output. Before copying, the PNG signature and IHDR
header are checked to confirm the file is a 1024x1024 PNG; an invalid
file is rejected and nothing is written.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def validate_png(data):
    if data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad magic bytes")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("not a PNG file: missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError("unexpected PNG size: %dx%d" % (width, height))


def main():
    src = os.path.join(HERE, "output", "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    validate_png(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
