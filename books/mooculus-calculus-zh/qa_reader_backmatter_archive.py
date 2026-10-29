#!/usr/bin/env python3
"""Recover and SHA-verify archived original TeX. Static source integrity only."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parent
COMBINED = ROOT / "chapters/reader-backmatter-combined.tex"
PARTS = (
    ("chapters/errata_final6.tex", "622d0e780068c8c74b4c14283ed0d162d5a457b7", 2026),
    ("chapters/index_zh.tex", "e694e8c1e7d0471b776f049243f09fefd6fed24b", 2357),
)


def original_bytes(name: str) -> bytes:
    entries = {part[0]: part[1:] for part in PARTS}
    sha, byte_size = entries[name]
    whole = COMBINED.read_bytes()
    start_marker = (
        f"% === BEGIN ARCHIVED SOURCE {name} SHA {sha} BYTES {byte_size} ===\\n"
    ).replace("\\n", "\n").encode("utf-8")
    end_marker = (f"% === END ARCHIVED SOURCE {name} ===\\n"
                  ).replace("\\n", "\n").encode("utf-8")
    assert whole.count(start_marker) == whole.count(end_marker) == 1, name
    start = whole.index(start_marker) + len(start_marker)
    ending = start + byte_size
    original = whole[start:ending]
    assert len(original) == byte_size and original.endswith(b"\n"), name
    assert whole[ending:ending + len(end_marker)] == end_marker, name
    actual = hashlib.sha1(
        b"blob " + str(byte_size).encode("ascii") + b"\0" + original
    ).hexdigest()
    assert actual == sha, ("original Git blob changed", name)
    assert not (ROOT / name).exists(), ("obsolete TeX path not removed", name)
    return original


def original_text(name: str) -> str:
    return original_bytes(name).decode("utf-8")


def verify() -> None:
    joined = COMBINED.read_bytes()
    cursors = []
    for name, sha, size in PARTS:
        begin = f"% === BEGIN ARCHIVED SOURCE {name} SHA {sha} BYTES {size} ===\n"
        cursors.append(joined.index(begin.encode("utf-8")))
        original_bytes(name)
    assert cursors == sorted(cursors), "TeX archive order changed"


if __name__ == "__main__":
    verify()
    print("PASS: Git SHA-1 and original UTF-8 bytes restored:", len(PARTS))
    print("LIMIT: not a mathematical proof or XeLaTeX/PDF test")
