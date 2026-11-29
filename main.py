#!/usr/bin/env python3
"""news-image-20261129 entry: copy the pre-rendered entry.png to the
output directory. Standard library only.

The image was rendered locally during the build (PIL) and is shipped in
this repository as entry.png. This program only copies it in the grader,
validating the PNG signature and size, and verifying its SHA-256.
"""
import hashlib
import os
import sys

EXPECTED_SHA256 = (
    "904f5a7ab287be2064302d2fe94ecee1b509f70471a4b3e1045080748fb9551d"
)
MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    if not data.startswith(PNG_SIGNATURE):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    # IHDR: width and height are big-endian uint32 at bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        print("entry.png exceeds 1024x1024", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry.png sha256 mismatch", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (dst, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
