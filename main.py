#!/usr/bin/env python3
"""news-image-20261126 entrypoint (Python 3.13, standard library only).

Copies the pre-drawn front page entry.png (1024x1024, made by
draw_news.py) to the output directory as /output/entry.png, after
checking it is a whole PNG of the right size and under the 1 MiB cap.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    with open(SRC, "rb") as handle:
        data = handle.read()

    # Whole-PNG gate: magic, then the IHDR chunk must say 1024x1024.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    # The file must end with a whole IEND chunk, or it is truncated.
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        raise SystemExit("entry.png has no IEND chunk: truncated file")

    shutil.copyfile(SRC, dest)
    with open(dest, "rb") as handle:
        copied = handle.read()
    if copied != data:
        raise SystemExit("copied entry.png differs from the source")

    digest = hashlib.sha256(data).hexdigest()
    print(f"entry.png: {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
