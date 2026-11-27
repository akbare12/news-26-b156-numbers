#!/usr/bin/env python3
"""news-image-20261126 entry program (b156, layout V152).

Stdlib-only on purpose: the grader runs with the standard library and
nothing else, so this program only copies the pre-rendered entry.png
(built at build time by gen.py with Pillow) into MAKEFUN_OUTPUT_DIR.

Revision 27 Nov 2026 (b156 reviser): also prints the sha256 of the
copied file so the coordinator can compare it against the repo file
without opening the image.
"""
import hashlib
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1048576, "entry.png over 1 MiB: %d bytes" % size
    with open(dst, "rb") as fh:
        magic = fh.read(8)
    assert magic == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    with open(dst, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print("copied entry.png (%d bytes) to %s" % (size, dst))
    print("sha256 %s" % digest)


if __name__ == "__main__":
    main()
