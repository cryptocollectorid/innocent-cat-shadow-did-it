#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry program: validate the bundled picture and copy it to the output dir.

The artwork (entry.png, 1024x1024) ships with the repo; this program is
stdlib-only and deterministic: it checks the PNG signature, IHDR size and
byte budget, then writes the exact same bytes to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png).
"""
import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> None:
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    if b"IEND" not in data[-16:]:
        raise ValueError("entry.png is truncated: no IEND chunk at the end")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    validate(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write via a temp file in the same directory so a reader never sees a
    # half-written entry.png, then atomically replace the destination.
    tmp = out_dir / ".entry.png.tmp"
    tmp.write_bytes(data)
    os.replace(tmp, out_dir / "entry.png")
    print(f"wrote {out_dir / 'entry.png'} ({len(data)} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
