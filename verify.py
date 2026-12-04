#!/usr/bin/env python3
"""verify.py — gate checks for the news-image-20261204 v2 entry.

Checks the deliverable the way the make.fun gate does, plus a
content cross-check against RESEARCH-V2.md:

  1. entry.png exists next to this script.
  2. First 8 bytes are the PNG magic signature.
  3. IHDR width/height are 1024 x 1024 (limit: at most 1024 x 1024).
  4. File size is at most 1 MiB (1048576 bytes).
  5. Every PNG chunk's CRC is valid (whole image, nothing truncated).
  6. RESEARCH-V2.md reports 28 stories, 28/28 dated 4 Dec 2026,
     and all six inhabited continents present.

Exit 0 only when every check passes; otherwise exit 1 and name
the failing check. Standard library only.
"""

import binascii
import hashlib
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.png"
RESEARCH = HERE / "RESEARCH-V2.md"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    sys.exit(1)


def main() -> None:
    checks = 0

    # 1. entry.png exists.
    if not ENTRY.is_file():
        fail(f"entry.png missing at {ENTRY}")
    size = ENTRY.stat().st_size
    print(f"[ok] entry.png exists, {size} bytes")
    checks += 1

    data = ENTRY.read_bytes()

    # 2. PNG magic bytes.
    if data[:8] != PNG_MAGIC:
        fail("entry.png does not start with the PNG magic bytes")
    print("[ok] PNG magic bytes")
    checks += 1

    # 3. IHDR dimensions, and 5. chunk CRCs over the whole file.
    if len(data) < 8 + 25 or data[12:16] != b"IHDR":
        fail("first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    print(f"[ok] IHDR {width}x{height}")
    if width > MAX_DIM or height > MAX_DIM:
        fail(f"dimensions {width}x{height} exceed {MAX_DIM}x{MAX_DIM}")
    checks += 1

    pos = 8
    saw_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        ctype = data[pos + 4 : pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail(f"chunk {ctype!r} overruns the file (truncated)")
        (stored_crc,) = struct.unpack(">I", data[end - 4 : end])
        real_crc = binascii.crc32(data[pos + 4 : end - 4]) & 0xFFFFFFFF
        if stored_crc != real_crc:
            fail(f"chunk {ctype!r} CRC mismatch")
        if ctype == b"IEND":
            saw_iend = True
            if end != len(data):
                fail("trailing bytes after IEND")
            break
        pos = end
    if not saw_iend:
        fail("no IEND chunk — image is truncated")
    print("[ok] all PNG chunk CRCs valid, IEND at end of file")
    checks += 1

    # 4. Size cap.
    if size > MAX_BYTES:
        fail(f"entry.png is {size} bytes, over the {MAX_BYTES} byte cap")
    print(f"[ok] size {size} <= {MAX_BYTES} bytes (1 MiB)")
    checks += 1

    # 6. Research cross-check: 28 stories, 28/28 dated 4 Dec,
    #    six inhabited continents named in the DATE CHECK section.
    if not RESEARCH.is_file():
        fail("RESEARCH-V2.md missing")
    text = RESEARCH.read_text(encoding="utf-8")
    m = re.search(r"(\d+) stories total\. (\d+)/(\d+) dated 4 December 2026",
                  text)
    if not m or (m.group(1), m.group(2), m.group(3)) != ("28", "28", "28"):
        fail("RESEARCH-V2.md does not report 28 stories, 28/28 dated 4 Dec")
    print("[ok] RESEARCH-V2.md: 28 stories, 28/28 dated 4 December 2026")
    checks += 1

    continents = ("Europe", "Asia", "Africa", "North America",
                  "South America", "Oceania")
    tail = text[text.find("## DATE CHECK RESULT"):]
    missing = [c for c in continents if c not in tail]
    if missing:
        fail(f"DATE CHECK section missing continents: {missing}")
    print(f"[ok] six inhabited continents present: {', '.join(continents)}")
    checks += 1

    print(f"\nALL CHECKS PASSED ({checks}/7)")
    print(f"entry.png sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
