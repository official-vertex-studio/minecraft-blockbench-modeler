#!/usr/bin/env python3
"""Conservative PNG dimension/readability validator (stdlib only)."""
import argparse
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

def inspect_png(path: Path):
    data = path.read_bytes()
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise ValueError("Not a valid PNG signature or file is truncated")
    length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if length != 13 or chunk_type != b"IHDR":
        raise ValueError("PNG does not begin with a valid IHDR chunk")
    width, height, bit_depth, color_type, compression, filtering, interlace = struct.unpack(">IIBBBBB", data[16:29])
    expected_crc = struct.unpack(">I", data[29:33])[0]
    actual_crc = zlib.crc32(data[12:29]) & 0xffffffff
    if expected_crc != actual_crc:
        raise ValueError("IHDR CRC mismatch")
    if width == 0 or height == 0:
        raise ValueError("Image dimensions must be positive")
    return width, height, bit_depth, color_type, interlace

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("png", type=Path)
    args = parser.parse_args()
    try:
        w, h, depth, color, interlace = inspect_png(args.png)
        print(f"PASS: PNG header readable: {w}x{h}, bit_depth={depth}, color_type={color}, interlace={interlace}")
        print("NOTE: This checks PNG header integrity only; it does not fully decode pixels or inspect visual quality.")
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
