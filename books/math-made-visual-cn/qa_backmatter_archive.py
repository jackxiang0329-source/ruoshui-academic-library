#!/usr/bin/env python3
"""Recover and SHA-verify archived original TeX. Static source integrity only."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parent
COMBINED = ROOT / "chapters/backmatter-combined.tex"
PARTS = (
    ("chapters/references.tex", "a7d1dcf5e6bf1d5f01474acbe35221092d8e09f9", 24698),
    ("chapters/index_original.tex", "0b0a8a82ce737a577df9c785f7bf568437813938", 20011),
    ("chapters/authors.tex", "a70a597d5bb29d02ae5852d25e5aeeb3ccb1a02a", 758),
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
