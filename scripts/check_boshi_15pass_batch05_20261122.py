#!/usr/bin/env python3
"""Boshi Jiayuan 15-pass source audit: WHU PDF physical pages 253..315.

Count a source-major label only once. PDF314 duplicates the 2002 analysis
exam already present on PDF255; PDF315 begins WHU2003 analysis #1..#3
whose #4..#7 continue on physical page316 (next batch).
Existing documents are not necessarily officially authenticated originals
and this script does not mathematically certify their proofs.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
EXPECTED = {
    "forum-whu-2002-analysis.tex": ("forum:whu:2002:analysis", [1, 2, 3, 4, 5, 6, 7]),
    "forum-whu-2002-algebra.tex": ("forum:whu:2002:algebra", [1, 2, 3, 4, 5, 6, 7, 8]),
    "forum-whu-2003-algebra.tex": ("forum:whu:2003:algebra", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    "forum-whu-2004-analysis.tex": ("forum:whu:2004:analysis", [1, 2, 3, 4, 5, 6, 7, 8]),
    "forum-whu-2004-algebra.tex": ("forum:whu:2004:algebra", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    "forum-whu-2005-algebra.tex": ("forum:whu:2005:algebra", [1, 2, 3, 4, 5, 6, 7, 8]),
    "forum-whu-2005-analysis.tex": ("forum:whu:2005:analysis", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    "forum-whu-2006-analysis.tex": ("forum:whu:2006:analysis", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    "forum-whu-2007-interview.tex": ("forum:whu:2007:interview", [1, 2, 3, 4, 5, 6, "bonus"]),
    "forum-whu-2008-analysis.tex": ("forum:whu:2008:analysis", [1, 2, 3, 4, 5, 6, 7, 8]),
    "forum-whu-2008-algebra.tex": ("forum:whu:2008:algebra", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    "forum-whu-1992-analysis.tex": ("forum:whu:1992:analysis", [1, 2, 3, 4, 5, 6]),
    "forum-whu-1994-analysis.tex": ("forum:whu:1994:analysis", [1, 2, 3, 4, 5, 6]),
    "forum-whu-1995-analysis.tex": ("forum:whu:1995:analysis", [1, 2, 3, 4, 5, 6, 7, 8]),
    "forum-whu-1996-analysis.tex": ("forum:whu:1996:analysis", [1, 2, 3, 4, 5, "5b"]),
    "forum-whu-1997-analysis.tex": ("forum:whu:1997:analysis", [1, 2, 3, 4, 5, 6]),
    "forum-whu-1998-analysis.tex": ("forum:whu:1998:analysis", [1, 2, 3, 4, 5, 6, 7]),
    "forum-whu-1999-analysis.tex": ("forum:whu:1999:analysis", [1, 2, 3, 4, 5, 6, 7]),
    "forum-whu-2000-analysis.tex": ("forum:whu:2000:analysis", [1, 2, 3, 4, 5, 6, 7]),
    "forum-whu-2001-analysis.tex": ("forum:whu:2001:analysis", [1, 2, 3, 4, 5, 6, 7]),
    "forum-whu-2003-analysis.tex": ("forum:whu:2003:analysis", [1, 2, 3, 4, 5, 6, 7]),
}

def check():
    seen = set()
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    for name, (prefix, ids) in EXPECTED.items():
        src = (BASE / name).read_text(encoding="utf-8")
        labels = PAT.findall(src)
        expected = [f"{prefix}:{i}" for i in ids]
        assert labels == expected, (name, "source order/IDs", labels)
        assert seen.isdisjoint(labels), (name, "duplicate labels")
        seen.update(labels)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(labels), (name, env, "begin")
            assert src.count(r"\end{" + env + "}") == len(labels), (name, env, "end")
        assert master.count(r"\input{graduate-entrance-problems/" + name + "}") == 1, name

    all_existing_in_these_files = len(seen)
    assert all_existing_in_these_files == 161, all_existing_in_these_files
    # WHU2003 analysis source question 4-7 begins on next PDF physical page316.
    next_page_ids = {f"forum:whu:2003:analysis:{j}" for j in range(4,8)}
    assert next_page_ids.issubset(seen)
    audited = seen - next_page_ids
    assert len(audited) == 157, len(audited)
    assert "forum:whu:1996:analysis:5b" in audited
    assert "forum:whu:2007:interview:bonus" in audited
    ledger = (ROOT / "docs" / "BOSHI_BATCH05_253_315_PAGE_AUDIT.md").read_text(
        encoding="utf-8")
    for p in range(253,316):
        assert re.search(rf"^\| {p} \|", ledger, re.M), ("unmapped PDF page",p)
    assert "157个此前已建立" in ledger and "本批新增0" in ledger
    assert "第314页2002数分原卷重印" in ledger
    assert "第316页" in ledger
    print("PASS 63 PDF physical pages, 253-315 individually indexed")
    print("PASS 157 existing source-major labels, with WHU2003 #4-#7 deferred")
    print("PASS 21 historic WHU TeX files and all 161 paired environments")
    print("PASS unique main.tex references and original-number exceptions")
    print("NOTE a source label is not proof of official original-paper authentication")

if __name__ == "__main__":
    check()
