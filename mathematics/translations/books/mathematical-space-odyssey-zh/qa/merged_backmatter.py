#!/usr/bin/env python3
"""Read original backmatter modules from SHA-verified lossless TeX bundle.

Source-level integrity only, not mathematics or full XeLaTeX/PDF acceptance.
"""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parents[1]
COMBINED = ROOT / "backmatter/book-endmatter-combined.tex"
MANIFEST = {
    "backmatter/references.tex": (
        "29852fc4df93a1bb9bdf99e3eb62c407fa663a3b", 14817),
    "backmatter/index.tex": (
        "1479e8237aaf4c720ca8c8f36c96f9e7275e5a87", 16099),
    "backmatter/about-authors.tex": (
        "9666f0f1ded15ac00e16a85cf783b7dc2450c41f", 2737),
}


def original_bytes(filename: str) -> bytes:
    """Return archived original TeX byte-for-byte or raise on provenance drift."""
    sha, expected_length = MANIFEST[filename]
    body = COMBINED.read_bytes()
    begin = (
        f"% === BEGIN ARCHIVED SOURCE {filename} SHA {sha} BYTES "
        f"{expected_length} ===\n"
    ).encode("utf-8")
    end = f"% === END ARCHIVED SOURCE {filename} ===\n".encode("utf-8")
    assert body.count(begin) == body.count(end) == 1, filename
    start = body.index(begin) + len(begin)
    stop = body.index(end, start)
    source = body[start:stop]
    assert len(source) == expected_length, ("source byte count", filename)
    recovered_sha = hashlib.sha1(
        b"blob " + str(len(source)).encode("ascii") + b"\0" + source
    ).hexdigest()
    assert recovered_sha == sha, ("archived Git blob SHA", filename)
    assert not (ROOT / filename).exists(), ("obsolete file remains", filename)
    return source


def archive_section(filename: str) -> str:
    return original_bytes(filename).decode("utf-8")


def verify_archive() -> None:
    body = COMBINED.read_bytes()
    order = [body.index(
        f"% === BEGIN ARCHIVED SOURCE {name} SHA {sha} BYTES {count} ===\n"
        .encode("utf-8"))
        for name, (sha, count) in MANIFEST.items()]
    assert order == sorted(order), "Original book-end section order changed"
    for name in MANIFEST:
        original_bytes(name)


if __name__ == "__main__":
    verify_archive()
    print("PASS: original references/index/author TeX restored exactly (3 Git SHA blobs)")
    print("NOTICE: this is static source integrity, not XeLaTeX or visual/PDF acceptance")
