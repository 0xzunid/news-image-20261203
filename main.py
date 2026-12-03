#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

Writes the bundled front-page image for Thursday 3 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.png. The image ships in this repository as
entry.png; this program copies its exact bytes after checking the file
is a whole, well-formed 1024x1024 PNG. Standard library only, no
network access.
"""
import hashlib
import os
import struct
import sys
import zlib

PINNED_SHA256 = "d083acf508e8e9cf6eaf797e01382cdc37caeea1951f3f2c178ea5a5c4a7b8b5"
PINNED_BYTES = 150250
BYTE_CAP = 1048576
EDGE = 1024

MAGIC = b"\x89PNG\r\n\x1a\n"


def die(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_png(data):
    """Walk every chunk: CRCs, a 1024x1024 IHDR, and a closing IEND."""
    if len(data) > BYTE_CAP:
        die(f"image is {len(data)} bytes, over the 1 MiB cap")
    if len(data) < 8 or data[:8] != MAGIC:
        die("not a PNG (bad magic bytes)")
    offset = 8
    got_ihdr = False
    got_iend = False
    while offset + 8 <= len(data):
        size = struct.unpack(">I", data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        stop = offset + 12 + size
        if stop > len(data):
            die(f"chunk {kind!r} runs past the end of the file")
        body = data[offset + 8:offset + 8 + size]
        want_crc = struct.unpack(">I", data[offset + 8 + size:stop])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != want_crc:
            die(f"chunk {kind!r} has a bad CRC")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", body[:8])
            if (width, height) != (EDGE, EDGE):
                die(f"IHDR is {width}x{height}, expected {EDGE}x{EDGE}")
            got_ihdr = True
        if kind == b"IEND":
            got_iend = True
            if stop != len(data):
                die("bytes follow the IEND chunk")
            break
        offset = stop
    if not got_ihdr:
        die("no IHDR chunk")
    if not got_iend:
        die("no IEND chunk")


def read_bundled():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.png")
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        die(f"cannot read bundled entry.png: {exc}")
    if len(data) != PINNED_BYTES:
        die(f"bundled entry.png is {len(data)} bytes, expected {PINNED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != PINNED_SHA256:
        die(f"bundled entry.png sha256 {digest} is not the pinned value")
    check_png(data)
    return data, digest


def main():
    data, digest = read_bundled()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    try:
        with open(target, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        die(f"cannot write {target}: {exc}")
    try:
        with open(target, "rb") as handle:
            placed = handle.read()
    except OSError as exc:
        die(f"cannot re-read {target}: {exc}")
    if placed != data:
        die("placed copy differs from the bundled image")
    if len(placed) > BYTE_CAP:
        die(f"placed copy is {len(placed)} bytes, over the 1 MiB cap")
    check_png(placed)
    print(f"wrote {target} ({len(placed)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
