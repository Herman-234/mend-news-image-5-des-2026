#!/usr/bin/env python3
"""Copy the 5 December 2026 world-news summary image to the grader output.

Pure Python 3 standard library: no network, no clock, no randomness, so two
runs write byte-identical files. The picture itself (entry.png, drawn by
gen_image.py in this repository) sums up Saturday 5 December 2026 in one
1024x1024 newspaper-style front page: 9 stories, 12 headlines, 6 regions.

Output directory, in order: MAKEFUN_OUTPUT_DIR when it names a writable
directory, then /output, then ./output. The program also prints the gate
limits for entry.png to stderr, so a local run shows any problem early.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def pick_output_dir():
    """First writable candidate wins: env var, /output, ./output."""
    for cand in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not cand:
            continue
        try:
            os.makedirs(cand, exist_ok=True)
            probe = os.path.join(cand, ".write-probe")
            with open(probe, "wb") as fh:
                fh.write(b"ok")
            os.remove(probe)
            return cand
        except OSError:
            continue
    raise SystemExit("no writable output directory found")


def png_size(path):
    """Width and height from a PNG header, or None when it is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def gate_notes(path):
    """One stderr line per gate limit entry.png is past; none when it fits."""
    notes = []
    size = os.path.getsize(path)
    dims = png_size(path)
    if size > MAX_BYTES:
        notes.append("picture cap: entry.png is %d bytes (max %d)"
                     % (size, MAX_BYTES))
    if dims is None:
        notes.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        notes.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                     % (dims[0], dims[1], MAX_SIDE, MAX_SIDE))
    return notes


def main():
    out_dir = pick_output_dir()
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    for note in gate_notes(dest):
        print("main.py: " + note, file=sys.stderr)
    dims = png_size(dest)
    print("wrote %s (%d bytes, %dx%d)"
          % (dest, os.path.getsize(dest), dims[0], dims[1]))


if __name__ == "__main__":
    main()
