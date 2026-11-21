#!/usr/bin/env python3
"""WHU Boshi Jiayuan PDF physical pages 316-378: original-exam-ID audit.

This verifies 103 visible first-level question numbers, 102 already archived
and 1 newly transcribed source problem (WHU 2015 analysis #2, printed false).
Does NOT certify malformed Q2 as true, mathematical proof completed or PDF built.
PDF338-339 are corrupted in this source rendering and remain unverified.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
P = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
FILES = {
    "forum-whu-2003-analysis.tex": [f"forum:whu:2003:analysis:{i}" for i in range(1,8)],
    "forum-whu-2004-analysis.tex": [f"forum:whu:2004:analysis:{i}" for i in range(1,9)],
    "forum-whu-2005-analysis.tex": [f"forum:whu:2005:analysis:{i}" for i in range(1,10)],
    "forum-whu-2006-analysis.tex": [f"forum:whu:2006:analysis:{i}" for i in range(1,10)],
    "forum-whu-2007-analysis-01-03.tex": [f"forum:whu:2007:analysis:{i}" for i in range(1,4)],
    "forum-whu-2007-analysis-04-06.tex": [f"forum:whu:2007:analysis:{i}" for i in range(4,7)],
    "forum-whu-2007-analysis-07-09.tex": [f"forum:whu:2007:analysis:{i}" for i in range(7,10)],
    "forum-whu-2008-analysis.tex": [f"forum:whu:2008:analysis:{i}" for i in range(1,9)],
    "forum-whu-2009-analysis.tex": [f"forum:whu:2009:analysis:{i}" for i in range(1,10)],
    "forum-whu-2010-analysis.tex": [f"forum:whu:2010:analysis:{i}" for i in range(1,10)],
    "forum-whu-2011-analysis.tex": [f"forum:whu:2011:analysis:{i}" for i in range(1,9)],
    "forum-whu-2012-analysis.tex": [f"forum:whu:2012:analysis:{i}" for i in range(1,10)],
    "forum-whu-2014-analysis-01.tex": ["forum:whu:2014:analysis:1"],
    "forum-whu-2014-analysis-2-7.tex": [f"forum:whu:2014:analysis:{i}" for i in range(2,8)],
    "forum-whu-2015-analysis-verified-except-ii.tex": [
        f"forum:whu:2015:analysis:{i}" for i in (1,3,4,5,6)
    ],
    "forum-whu-2015-analysis-02-source-anomaly.tex": ["forum:whu:2015:analysis:2"],
    "forum-whu-2015-algebra.tex": [f"forum:whu:2015:algebra:{i}" for i in range(1,9)],
}

def check():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    seen = set()
    for fn, expected in FILES.items():
        s = (BASE / fn).read_text(encoding="utf-8")
        got = P.findall(s)
        assert got == expected, (fn, got, expected)
        assert seen.isdisjoint(got), ("repeated source-major IDs", fn)
        seen.update(got)
        for env in ("examproblem", "examsolution"):
            assert s.count(r"\begin{" + env + "}") == len(expected), (fn, env)
            assert s.count(r"\end{" + env + "}") == len(expected), (fn, env)
        assert master.count(r"\input{graduate-entrance-problems/" + fn + "}") == 1, fn
    assert len(seen) == 106  # WHU2003 math #1-3 appeared in prior batch
    batch_ids = seen - {f"forum:whu:2003:analysis:{n}" for n in (1,2,3)}
    assert len(batch_ids) == 103
    orig = (BASE / "forum-whu-2004-analysis.tex").read_text(encoding="utf-8")
    assert r"\arctan(1/k^2)" in orig
    assert r"\int_{x/y}^{x}y(x-yz)f(z)" in orig
    assert r"\operatorname{Arg}" in orig and "1.4247417784" in orig
    new = (BASE / "forum-whu-2015-analysis-02-source-anomaly.tex").read_text(
        encoding="utf-8"
    )
    assert "原印命题失实" in new and "反例" in new
    assert "x+9y-8" in new
    assert "forum:whu:2015:analysis:2" in batch_ids
    audit = (ROOT / "docs" / "BOSHI_BATCH06_316_378_PAGE_AUDIT.md").read_text(
        encoding="utf-8"
    )
    for num in range(316,379):
        assert re.search(rf"^\| {num} \|", audit, re.M), num
    assert "新增1" in audit and "已收录、新增1个" in audit
    assert "338–339" in audit
    print("PASS batch06 63 physical PDF page rows, 316–378")
    print("PASS 103 source majors on verifiable exam pages; 102 old, 1 source-anomaly entry")
    print("PASS all 106 pairs in 17 source TeX files, unique master inclusion")
    print("PASS original WHU2004 two source mismatches fixed, WHU2015 false problem flagged")
    print("NOT CERTIFIED: black PDF338/339, false WHU2015 Q2, complete mathematics/PDF build")

if __name__ == "__main__":
    check()
