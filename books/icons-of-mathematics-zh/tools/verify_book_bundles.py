#!/usr/bin/env python3
"""Byte-exact source preservation for Icons of Mathematics book-front/end bundles.

Verifies original Git blob SHA-1 for all five TeX sources and their
relative order, without claiming mathematics, translation or PDF acceptance.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = {
    "chapters/frontmatter-combined.tex": (
        ("chapters/preface.tex", "7acc8f6cf51e5b403c1d0900120dd541aa949ffd", 3501),
        ("chapters/icons-index.tex", "5f3bc90a55f5907afd02735a38e08bfa137fd145", 695),
    ),
    "backmatter/book-endmatter-combined.tex": (
        ("backmatter/references.tex", "8569a318b1a323ed0a9646291fa5facfcba4a733", 24743),
        ("backmatter/source-index.tex", "20ba0a3df0756bae4a47b09480dfc297067e9045", 962),
        ("backmatter/about-authors.tex", "ff970a20bfdb4bb10ae3616771374ee9822355a7", 2614),
    ),
}


def recover(name: str) -> str:
    """Recover one original source only when its SHA and original bytes agree."""
    for archive, parts in ARCHIVES.items():
        for old, sha, nbytes in parts:
            if old != name:
                continue
            data = (ROOT / archive).read_bytes()
            begin = f"% === BEGIN ARCHIVED SOURCE {old} SHA {sha} BYTES {nbytes} ===\n".encode("utf-8")
            end = f"% === END ARCHIVED SOURCE {old} ===\n".encode("utf-8")
            assert data.count(begin) == data.count(end) == 1, old
            pos = data.index(begin) + len(begin)
            raw = data[pos:pos+nbytes]
            assert len(raw) == nbytes and raw.endswith(b"\n"), old
            assert data[pos+nbytes:pos+nbytes+len(end)] == end, old
            gitsha = hashlib.sha1(
                b"blob " + str(nbytes).encode("ascii") + b"\0" + raw
            ).hexdigest()
            assert gitsha == sha, (old, sha, gitsha)
            assert not (ROOT / old).exists(), ("Removed source still present", old)
            return raw.decode("utf-8")
    raise KeyError(name)


def verify() -> int:
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    front = r"\input{chapters/frontmatter-combined}"
    end = r"\input{backmatter/book-endmatter-combined}"
    assert main.count(front) == main.count(end) == 1
    for removed in (
        r"\input{chapters/preface}", r"\input{chapters/icons-index}",
        r"\input{backmatter/references}", r"\input{backmatter/source-index}",
        r"\input{backmatter/about-authors}",
    ):
        assert removed not in main, ("stale input", removed)
    checked = 0
    for archive, parts in ARCHIVES.items():
        data = (ROOT / archive).read_bytes()
        previous = -1
        for old, sha, nbytes in parts:
            marker = f"% === BEGIN ARCHIVED SOURCE {old} SHA {sha} BYTES {nbytes} ===\n".encode("utf-8")
            at = data.index(marker)
            assert at > previous, ("archival order", old)
            previous = at
            recover(old)
            checked += 1
    assert checked == 5
    index = (ROOT / "backmatter/index-zh.tex")
    assert index.is_file()
    assert r"\input{backmatter/index-zh}" in recover("backmatter/source-index.tex")
    return checked


if __name__ == "__main__":
    amount = verify()
    print(f"PASS: {amount} original source files restored with exact Git blob SHA-1")
    print("LIMIT: static source audit, not mathematical/visual/XeLaTeX acceptance")
