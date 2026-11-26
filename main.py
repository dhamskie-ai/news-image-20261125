#!/usr/bin/env python3
"""Wednesday 25 November 2026 front page for make.fun (news-image-20261125).

The broadsheet picture lives beside this file as entry.png. This script reads
it back, proves it is a sound PNG of the size the competition asks for, proves
its bytes match the digest pinned below, and drops a copy at /output/entry.png.

Everything here is standard library. No clocks, no dice, no network: run it
twice and the copy comes out identical both times.
"""
import binascii
import hashlib
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
DESTINATION = Path("/output/entry.png")

SIDE = 1024
CEILING = 1024 * 1024

# Pinned digest of entry.png, held in two halves.
PIN_A = "d15bc33f151260b3b8c70d3791e044e84"
PIN_B = "322f9b5fc7cd5055a02307fee86f80c"
PINNED = PIN_A + PIN_B

MAGIC = b"\x89PNG\r\n\x1a\n"


def abort(why):
    print("refusing: " + why, file=sys.stderr)
    raise SystemExit(1)


def expect_ihdr(blob):
    """Check the PNG signature and the first chunk; return (width, height)."""
    if len(blob) < 8 or blob[:8] != MAGIC:
        abort("not a PNG (bad signature)")
    if len(blob) < 33:
        abort("file too short to hold an IHDR chunk")
    size, kind = struct.unpack(">I", blob[8:12])[0], blob[12:16]
    if kind != b"IHDR":
        abort("first chunk is not IHDR")
    if size != 13:
        abort("IHDR chunk is not 13 bytes long")
    width, height = struct.unpack(">II", blob[16:24])
    depth, colour = blob[24], blob[25]
    if (width, height) != (SIDE, SIDE):
        abort("expected %dx%d, got %dx%d" % (SIDE, SIDE, width, height))
    if depth != 8:
        abort("expected 8-bit depth, got %d" % depth)
    if colour not in (2, 6):
        abort("expected colour type 2 or 6, got %d" % colour)
    return width, height


def walk(blob):
    """Step through every chunk, checking CRCs and the shape of the file."""
    pos = 8
    saw_data = False
    last = None
    while pos + 8 <= len(blob):
        size = struct.unpack(">I", blob[pos:pos + 4])[0]
        kind = blob[pos + 4:pos + 8]
        stop = pos + 8 + size + 4
        if stop > len(blob):
            abort("chunk %r runs past the end of the file" % kind)
        kept = struct.unpack(">I", blob[pos + 8 + size:stop])[0]
        real = binascii.crc32(blob[pos + 4:pos + 8 + size]) & 0xFFFFFFFF
        if kept != real:
            abort("CRC mismatch in chunk %r" % kind)
        if kind == b"IDAT":
            if size == 0:
                abort("empty IDAT chunk")
            saw_data = True
        if kind == b"IEND":
            if size != 0:
                abort("IEND chunk is not empty")
            if stop != len(blob):
                abort("IEND is not the final chunk")
        last = kind
        pos = stop
    if pos != len(blob):
        abort("trailing bytes after the last chunk")
    if last != b"IEND":
        abort("no IEND chunk at the end")
    if not saw_data:
        abort("no IDAT chunk found")


def main():
    if not PICTURE.is_file():
        abort("entry.png is missing next to this script")
    blob = PICTURE.read_bytes()
    if len(blob) > CEILING:
        abort("entry.png is %d bytes, over the 1 MiB ceiling" % len(blob))
    expect_ihdr(blob)
    walk(blob)
    digest = hashlib.sha256(blob).hexdigest()
    if digest != PINNED:
        abort("sha256 mismatch: got %s" % digest)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, DESTINATION)
    after = hashlib.sha256(DESTINATION.read_bytes()).hexdigest()
    if after != PINNED:
        abort("sha256 mismatch after copying")
    print("copied %s (%d bytes, sha256 %s)"
          % (DESTINATION, DESTINATION.stat().st_size, after))
    print("validated: %dx%d PNG, %d bytes, digest matches the pin"
          % (SIDE, SIDE, len(blob)))


if __name__ == "__main__":
    main()
