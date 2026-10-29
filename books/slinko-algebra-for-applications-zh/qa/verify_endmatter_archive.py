#!/usr/bin/env python3
"""Byte-exact, order-preserving archive check for Slinko references/index.

The output is source integrity evidence, NOT mathematical, GAP or PDF approval.
"""
from pathlib import Path
from merged_tex import archived_endmatter, from_chapters, verify_endmatter_archive

BOOK = Path(__file__).resolve().parents[1]


def verify() -> None:
    verify_endmatter_archive(BOOK)
    refs = archived_endmatter(BOOK, "ch11_references.tex")
    index = archived_endmatter(BOOK, "index_zh.tex")
    assert refs.count(r"\item ") == 26, "Original 26 bibliography entries changed"
    assert r"\chapter*{参考文献}" in refs
    assert r"\begin{multicols}{2}" in index
    assert r"\end{multicols}" in index
    assert "并非中文版页码" in index
    assert index.count(r"\SIndex{") >= 305
    for name in (
        "number", "crypto", "group_curve", "field_poly", "sharing",
        "code", "fingerprint", "compression", "appendix",
    ):
        part = f"index_zh_{name}.tex"
        assert f"% --- BEGIN ORIGINAL {part} ---" in index
        assert f"% --- END ORIGINAL {part} ---" in index
        assert from_chapters(BOOK, part).strip(), part
    # Audit the actual TeX source file as well as both virtual historic sources.
    master = (BOOK / "main.tex").read_text(encoding="utf-8")
    assert master.count(r"\input{chapters/book-endmatter-combined.tex}") == 1


if __name__ == "__main__":
    verify()
    print("PASS: 2/2 original TeX Git blobs restored, 26 references, 305+ bilingual index entries and 9 source groups.")
    print("LIMIT: no statement about mathematics, GAP, XeLaTeX, Chinese pagination or finished PDF.")
