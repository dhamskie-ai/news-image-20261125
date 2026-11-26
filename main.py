#!/usr/bin/env python3
"""THE WORLD — Wednesday 25 November 2026 (make.fun news-image-20261125).

Copies the pre-rendered broadsheet image entry.png next to this script into
/output/entry.png and validates it before writing.

Stdlib only. Deterministic: the output is a byte-for-byte copy of entry.png.
"""
import binascii
import hashlib
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path("/output/entry.png")

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1 * 1024 * 1024  # 1 MiB

EXPECTED_SHA256 = (
    "d15bc33f151260b3b8c70d3791e044e84322f9b5fc7cd5055a02307fee86f80c"
)

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print("ERROR: " + msg, file=sys.stderr)
    raise SystemExit(1)


def check_chunks(data):
    """Walk every PNG chunk: verify CRCs, require a non-empty IDAT, and
    require IEND to be empty and the final chunk."""
    pos = 8
    seen_idat = False
    last_type = None
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            fail("truncated chunk %r" % ctype)
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        actual_crc = binascii.crc32(data[pos + 4:pos + 8 + length]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail("CRC mismatch in chunk %r" % ctype)
        if ctype == b"IDAT":
            if length == 0:
                fail("empty IDAT chunk")
            seen_idat = True
        if ctype == b"IEND":
            if length != 0:
                fail("IEND chunk is not empty")
            if end != len(data):
                fail("IEND is not the last chunk")
        last_type = ctype
        pos = end
    if pos != len(data):
        fail("trailing bytes after the last chunk")
    if last_type != b"IEND":
        fail("missing IEND chunk")
    if not seen_idat:
        fail("missing IDAT chunk")


def check_header(data):
    """Validate PNG magic bytes and the IHDR chunk."""
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        fail("not a PNG file (bad magic bytes)")
    if len(data) < 33:
        fail("file too short for an IHDR chunk")
    length = struct.unpack(">I", data[8:12])[0]
    ctype = data[12:16]
    if ctype != b"IHDR":
        fail("first chunk is not IHDR")
    if length != 13:
        fail("IHDR length is not 13")
    width, height = struct.unpack(">II", data[16:24])
    bit_depth = data[24]
    colour_type = data[25]
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail("expected %dx%d, got %dx%d"
             % (EXPECTED_WIDTH, EXPECTED_HEIGHT, width, height))
    if bit_depth != 8:
        fail("expected bit depth 8, got %d" % bit_depth)
    if colour_type not in (2, 6):
        fail("expected colour type 2 or 6, got %d" % colour_type)


def main():
    if not SRC.is_file():
        fail("entry.png not found next to main.py")
    data = SRC.read_bytes()
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    check_header(data)
    check_chunks(data)
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("sha256 mismatch: got %s, expected %s" % (digest, EXPECTED_SHA256))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    out_digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    if out_digest != EXPECTED_SHA256:
        fail("output sha256 mismatch after copy")
    print("wrote %s (%d bytes, sha256 %s)" % (OUT, OUT.stat().st_size, out_digest))


if __name__ == "__main__":
    main()
