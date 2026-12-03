#!/usr/bin/env python3
"""Entry program for the 3 December 2026 news image.

The repository carries the finished front page as ``entry.png``.  This
program verifies that file is exactly the image it should be, then
places an identical copy at ``$MAKEFUN_OUTPUT_DIR/entry.png`` (or
``/output/entry.png`` when the variable is unset).

Nothing here touches the network and nothing outside the standard
library is used, so the program runs the same way in the grading
sandbox as it does on a developer machine.
"""

from __future__ import annotations

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

# The front page this entry ships, pinned by digest and byte count.
IMAGE_SHA256 = "d083acf508e8e9cf6eaf797e01382cdc37caeea1951f3f2c178ea5a5c4a7b8b5"
IMAGE_SIZE = 150250

# Limits from the competition rules.
LIMIT_BYTES = 1_048_576
DIMENSION = 1024

# First eight bytes of every PNG file.
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def abort(reason: str) -> "SystemExit":
    """Print a failure and stop with a non-zero exit code."""
    print(f"error: {reason}", file=sys.stderr)
    return SystemExit(1)


def validate_png(blob: bytes) -> None:
    """Confirm ``blob`` is one complete 1024x1024 PNG.

    Every chunk is walked in order: its length must stay inside the
    file, its CRC must match the bytes it covers, the header must
    describe a square 1024-pixel image, and the file must end with
    the IEND chunk and nothing after it.
    """
    if len(blob) > LIMIT_BYTES:
        raise abort(f"image is {len(blob)} bytes, above the 1 MiB limit")
    if blob[:8] != SIGNATURE:
        raise abort("first bytes are not the PNG signature")

    cursor = 8
    header_seen = False
    end_seen = False
    while cursor + 8 <= len(blob):
        (payload_len,) = struct.unpack_from(">I", blob, cursor)
        kind = blob[cursor + 4:cursor + 8]
        chunk_end = cursor + 12 + payload_len
        if chunk_end > len(blob):
            raise abort(f"{kind.decode('latin1')} chunk overruns the file")
        payload = blob[cursor + 8:cursor + 8 + payload_len]
        (recorded_crc,) = struct.unpack_from(">I", blob, cursor + 8 + payload_len)
        actual_crc = zlib.crc32(kind + payload) & 0xFFFFFFFF
        if actual_crc != recorded_crc:
            raise abort(f"{kind.decode('latin1')} chunk fails its CRC check")
        if kind == b"IHDR":
            width, height = struct.unpack_from(">II", payload, 0)
            if (width, height) != (DIMENSION, DIMENSION):
                raise abort(f"header says {width}x{height}, want {DIMENSION}x{DIMENSION}")
            header_seen = True
        elif kind == b"IEND":
            end_seen = True
            if chunk_end != len(blob):
                raise abort("trailing bytes after the IEND chunk")
            break
        cursor = chunk_end
    if not header_seen:
        raise abort("no IHDR chunk in the file")
    if not end_seen:
        raise abort("no IEND chunk in the file")


def load_pinned_image() -> tuple[bytes, str]:
    """Read the bundled image and check it against the pinned values."""
    source = Path(__file__).resolve().parent / "entry.png"
    try:
        blob = source.read_bytes()
    except OSError as exc:
        raise abort(f"cannot read {source}: {exc}")
    if len(blob) != IMAGE_SIZE:
        raise abort(f"bundled image is {len(blob)} bytes, want {IMAGE_SIZE}")
    digest = hashlib.sha256(blob).hexdigest()
    if digest != IMAGE_SHA256:
        raise abort(f"bundled image digest {digest} is not the pinned one")
    validate_png(blob)
    return blob, digest


def emit(blob: bytes, digest: str) -> None:
    """Write ``blob`` to the output directory and re-check the copy."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.png"
    try:
        destination.write_bytes(blob)
    except OSError as exc:
        raise abort(f"cannot write {destination}: {exc}")
    try:
        placed = destination.read_bytes()
    except OSError as exc:
        raise abort(f"cannot re-read {destination}: {exc}")
    if placed != blob:
        raise abort("the written copy differs from the bundled image")
    if len(placed) > LIMIT_BYTES:
        raise abort(f"written copy is {len(placed)} bytes, above the 1 MiB limit")
    validate_png(placed)
    print(f"wrote {destination} ({len(placed)} bytes, sha256 {digest})")


def main() -> None:
    blob, digest = load_pinned_image()
    emit(blob, digest)


if __name__ == "__main__":
    main()
