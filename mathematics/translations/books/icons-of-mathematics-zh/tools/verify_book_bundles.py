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



def verify_markdown_history_archive() -> int:
    """Recover exactly the three old QA Markdown Git blobs from one readable file."""
    path = ROOT / "qa/historical-qa-and-build.md"
    raw = path.read_bytes()
    sources = (
        ("figure-audit-rounds-1-6.md", "04fa10ea2307dbd6d49d1e3c10ad138a1f3bb7a8", 59872),
        ("private-build-handoff.md", "fef28d65e5651d1ef8a681030b27a328151a43a7", 4729),
        ("publication-editorial-audit.md", "3f821646859e6d6b0cf2438a8b18be30060ab75f", 10857),
    )
    assert raw.count(b"<!-- ICONS_MD_BEGIN ") == len(sources)
    assert raw.count(b"<!-- ICONS_MD_END ") == len(sources)
    cursor = 0
    for name, sha, nbytes in sources:
        begin = f"<!-- ICONS_MD_BEGIN name={name} sha={sha} bytes={nbytes} -->\n".encode("utf-8")
        at = raw.index(begin, cursor)
        start = at + len(begin)
        original = raw[start:start + nbytes]
        end = f"\n<!-- ICONS_MD_END name={name} -->".encode("utf-8")
        assert len(original) == nbytes and raw[start+nbytes:start+nbytes+len(end)] == end, name
        restored_sha = hashlib.sha1(
            b"blob " + str(len(original)).encode("ascii") + b"\0" + original
        ).hexdigest()
        assert restored_sha == sha, (name, sha, restored_sha)
        assert not (ROOT / "qa" / name).exists(), ("stale QA report", name)
        cursor = start + nbytes + len(end)
    return len(sources)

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
    assert verify_markdown_history_archive() == 3
    index = (ROOT / "backmatter/index-zh.tex")
    assert index.is_file()
    assert r"\input{backmatter/index-zh}" in recover("backmatter/source-index.tex")
    return checked


if __name__ == "__main__":
    amount = verify()
    print(f"PASS: {amount} original source files restored with exact Git blob SHA-1")
    print("LIMIT: static source audit, not mathematical/visual/XeLaTeX acceptance")
