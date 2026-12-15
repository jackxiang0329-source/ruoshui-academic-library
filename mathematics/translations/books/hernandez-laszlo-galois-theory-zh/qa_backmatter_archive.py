#!/usr/bin/env python3
"""Byte-exact provenance of the Galois bibliography and English-page index.

Also verifies that the native, translated-PDF index prints in between.
This is source integrity only, not XeLaTeX, visual or mathematics acceptance.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "backmatter" / "book-endmatter-combined.tex"
SOURCES = (
    ("references.tex", "7567d61c75c513aaea8d0a410e883cfe452124a1", 1916),
    ("index.tex", "50d022b0ce282fdabbf118b979abb7d672b55b7e", 5089),
)
OPEN = "% === BEGIN ARCHIVED SOURCE backmatter/{name} SHA {sha} BYTES {size} ===\n"
CLOSE = "% === END ARCHIVED SOURCE backmatter/{name} ===\n"


def recover(name: str) -> str:
    """Recover one exact original Git blob as an editable Unicode string."""
    details = next(((sha, size) for n, sha, size in SOURCES if n == name), None)
    if details is None:
        raise KeyError(name)
    sha, size = details
    blob = ARCHIVE.read_bytes()
    begin = OPEN.format(name=name, sha=sha, size=size).encode("utf-8")
    end = CLOSE.format(name=name).encode("utf-8")
    assert blob.count(begin) == blob.count(end) == 1, name
    start = blob.index(begin) + len(begin)
    raw = blob[start:start + size]
    assert len(raw) == size and raw.endswith(b"\n"), name
    assert blob[start + size:start + size + len(end)] == end, name
    digest = hashlib.sha1(
        b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
    ).hexdigest()
    assert digest == sha, (name, "historical Git blob hash differs", digest, sha)
    assert not (ROOT / "backmatter" / name).exists(), name
    return raw.decode("utf-8")


def verify() -> int:
    raw = ARCHIVE.read_bytes()
    positions = []
    for name, sha, size in SOURCES:
        marker = OPEN.format(name=name, sha=sha, size=size).encode("utf-8")
        positions.append(raw.index(marker))
        recover(name)
    assert positions == sorted(positions) and len(set(positions)) == 2
    text = raw.decode("utf-8")
    refs_end = CLOSE.format(name="references.tex")
    index_begin = OPEN.format(name="index.tex", sha=SOURCES[1][1], size=SOURCES[1][2])
    interlude = text.split(refs_end, 1)[1].split(index_begin, 1)[0]
    expected = (
        "% 中文索引由正文的真实 \\index 条目生成；后附原著页码对照索引。\n"
        "\\clearpage\\phantomsection\\addcontentsline{toc}{chapter}{中文术语索引}\n"
        "\\renewcommand{\\indexname}{中文术语索引}\n"
        "\\printindex\n"
    )
    assert interlude == expected, "Native Chinese index pagination/ordering changed"
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    assert main.count(r"\input{backmatter/book-endmatter-combined.tex}") == 1
    assert r"\input{backmatter/references.tex}" not in main
    assert r"\input{backmatter/index.tex}" not in main
    assert r"\printindex" not in main, "Native index should print inside backmatter"
    return len(SOURCES)


if __name__ == "__main__":
    count = verify()
    print(f"PASS: {count} original book-end Git blobs restored exactly; native index stays between them.")
    print("LIMIT: static provenance only; no XeLaTeX, source-math or publication sign-off.")
