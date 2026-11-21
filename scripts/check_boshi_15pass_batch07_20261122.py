#!/usr/bin/env python3
"""Batch07 PDF379-441: crosswalk 94 previously archived source-major IDs.

These pages are chiefly solution compilations, not 94 newly sourced originals.
Do not infer that source answers are correct or that 2013 Q5 has complete text.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
P = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
GROUPS = {
    "forum-whu-2004-analysis.tex": ("forum:whu:2004:analysis",range(1,9)),
    "forum-whu-2005-analysis.tex": ("forum:whu:2005:analysis",range(1,10)),
    "forum-whu-2006-analysis.tex": ("forum:whu:2006:analysis",range(1,10)),
    "forum-whu-2007-analysis-01-03.tex": ("forum:whu:2007:analysis",range(1,4)),
    "forum-whu-2007-analysis-04-06.tex": ("forum:whu:2007:analysis",range(4,7)),
    "forum-whu-2007-analysis-07-09.tex": ("forum:whu:2007:analysis",range(7,10)),
    "forum-whu-2008-analysis.tex": ("forum:whu:2008:analysis",range(1,9)),
    "forum-whu-2009-analysis.tex": ("forum:whu:2009:analysis",range(1,10)),
    "forum-whu-2010-analysis.tex": ("forum:whu:2010:analysis",range(1,10)),
    "forum-whu-2011-analysis.tex": ("forum:whu:2011:analysis",range(1,9)),
    "forum-whu-2012-analysis.tex": ("forum:whu:2012:analysis",range(1,10)),
    "forum-whu-2013-analysis-01-03.tex": ("forum:whu:2013:analysis",range(1,4)),
    "forum-whu-2013-analysis-04-06.tex": ("forum:whu:2013:analysis",range(4,7)),
    "forum-whu-2013-analysis-07-09.tex": ("forum:whu:2013:analysis",range(7,10)),
    "forum-whu-2014-analysis-01.tex": ("forum:whu:2014:analysis",[1]),
    "forum-whu-2014-analysis-2-7.tex": ("forum:whu:2014:analysis",range(2,8))
}

def check():
    main = (BASE/"main.tex").read_text(encoding="utf-8")
    all_ids = set()
    for fn,(prefix,nums) in GROUPS.items():
        content = (BASE/fn).read_text(encoding="utf-8")
        actual = P.findall(content)
        expected = [f"{prefix}:{num}" for num in nums]
        assert actual == expected, (fn,actual,expected)
        assert all_ids.isdisjoint(actual), fn
        all_ids.update(actual)
        for env in ("examproblem","examsolution"):
            assert content.count(r"\begin{"+env+"}") == len(expected), (fn,env)
            assert content.count(r"\end{"+env+"}") == len(expected), (fn,env)
        assert main.count(r"\input{graduate-entrance-problems/"+fn+"}") == 1, fn
    assert len(all_ids) == 94
    src = (BASE/"forum-whu-2004-analysis.tex").read_text(encoding="utf-8")
    assert "1.4247417784" in src and r"\int_{x/y}^{x}y(x-yz)f(z)" in src
    report=(ROOT/"docs/BOSHI_BATCH07_379_441_PAGE_AUDIT.md").read_text(encoding="utf-8")
    for p in range(379,442):
        assert re.search(rf"^\| {p} \|",report,re.M),p
    assert "新增0" in report and "94个历史来源题号" in report
    print("PASS 63 physical pages, 379–441")
    print("PASS 94 historic original-major IDs in 16 unique TeX source files")
    print("PASS WHU2004 exam-vs-answer correction persists; no duplicate new IDs")
    print("NOTE 2013 source question #5 remains partly unverified from solution notes")

if __name__ == "__main__":
    check()
