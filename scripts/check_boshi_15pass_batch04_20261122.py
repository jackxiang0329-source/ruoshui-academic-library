#!/usr/bin/env python3
"""Boshi PDF 15-pass batch 04 (physical pages 190-252).

Check 106 historic source-major IDs in 13 original PKU/NJU TeX files.
Scanned pages 241-246 are not empty: PDF text layer is unusable.
This validates source numbering/paired environments/master references only,
not official scan authentication or independent peer review of every proof.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PATT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
EXPECTED = {
    "forum-pku-2010-analysis.tex": ("forum:pku:2010:analysis", range(1,11)),
    "forum-pku-2012-algebra.tex": ("forum:pku:2012:algebra", range(1,9)),
    "forum-pku-2015-analysis.tex": ("forum:pku:2015:analysis", range(1,11)),
    "forum-nju-2000-analysis.tex": ("forum:nju:2000:analysis", range(1,10)),
    "forum-nju-2001-analysis.tex": ("forum:nju:2001:analysis", range(1,8)),
    "forum-nju-2002-analysis.tex": ("forum:nju:2002:analysis", range(1,9)),
    "forum-nju-2003-analysis.tex": ("forum:nju:2003:analysis", range(1,8)),
    "forum-nju-2005-algebra.tex": ("forum:nju:2005:algebra", range(1,6)),
    "forum-nju-2007-algebra.tex": ("forum:nju:2007:algebra", range(1,9)),
    "forum-nju-2008-algebra.tex": ("forum:nju:2008:algebra", range(1,4)),
    "forum-nju-2008-analysis.tex": ("forum:nju:2008:analysis", range(1,14)),
    "forum-nju-2009-analysis.tex": ("forum:nju:2009:analysis", range(1,10)),
    "forum-nju-2010-analysis.tex": ("forum:nju:2010:analysis", range(1,10)),
}

def check():
    source_ids = set()
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    for name, (prefix, ids) in EXPECTED.items():
        src = (BASE / name).read_text(encoding="utf-8")
        expected = [f"{prefix}:{i}" for i in ids]
        got = PATT.findall(src)
        assert got == expected, (name, "missing/reordered source IDs", got)
        assert source_ids.isdisjoint(got), (name, "duplicate source IDs")
        source_ids.update(got)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (name, env)
            assert src.count(r"\end{" + env + "}") == len(expected), (name, env)
        assert main.count(r"\input{graduate-entrance-problems/" + name + "}") == 1
    assert len(source_ids) == 106, len(source_ids)
    doc = (ROOT / "docs" / "BOSHI_BATCH04_190_252_PAGE_AUDIT.md").read_text(encoding="utf-8")
    for page in range(190,253):
        assert re.search(rf"^\| {page} \|", doc, re.M), ("missing physical page", page)
    assert "106" in doc and "本批新增0" in doc
    nju = (BASE / "forum-nju-2008-algebra.tex").read_text(encoding="utf-8")
    assert nju.count(r"\begin{examproblem}") == 3
    assert nju.count(r"\begin{examsolution}") == 3
    print("PASS batch04 PDF190-252: 63 indexed physical pages")
    print("PASS 106 previously archived original-major labels, 13 TeX sources")
    print("PASS matched Q/A environments and unique main.tex inclusions")
    print("NOTE 2008 NJU pages241-246 contain scans; their text layer is not authoritative")

if __name__ == "__main__":
    check()
