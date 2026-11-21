#!/usr/bin/env python3
"""Boshi batch08 PDF physical pages442–504: original-ID and statement checks.

15 new sourced majors: ZJU2005 math analysis 1–10 and ZJU2010 1–5.
Historical 49 source IDs in other ZJU files are deduplicated.
This does not certify the third-party 2007 analysis scan or missing
ZJU2008 high-algebra original, and does not prove PDF compilation succeeded.
"""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"exams"/"graduate-entrance-problems"
P=re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
NEW={
 "forum-zju-2005-analysis-01-05.tex":
  [f"forum:zju:2005:analysis:{i}" for i in range(1,6)],
 "forum-zju-2005-analysis-06-10.tex":
  [f"forum:zju:2005:analysis:{i}" for i in range(6,11)],
 "forum-zju-2010-analysis-01-05.tex":
  [f"forum:zju:2010:analysis:{i}" for i in range(1,6)]
}
OLD={
 "forum-zju-1999-algebra-01-08.tex":8,
 "forum-zju-2002-analysis-01-04.tex":4,
 "forum-zju-2003-analysis-verified-1-5-7.tex":6,
 "forum-zju-2003-analysis-6-8-reviewed.tex":2,
 "forum-zju-2004-analysis-01-05.tex":5,
 "forum-zju-2004-analysis-06-10.tex":5,
 "forum-zju-2005-algebra-01-05.tex":5,
 "forum-zju-2005-algebra-06-10.tex":5,
 "forum-zju-2007-algebra-01-05.tex":5,
 "forum-zju-2007-algebra-06-09.tex":4
}
def check():
    main=(BASE/"main.tex").read_text(encoding="utf-8")
    seen=set()
    for name, ids in NEW.items():
        content=(BASE/name).read_text(encoding="utf-8")
        got=P.findall(content)
        assert got==ids,(name,got)
        assert seen.isdisjoint(got),(name,"source ID duplicated")
        seen.update(got)
        for env in ("examproblem","examsolution"):
            assert content.count(r"\begin{"+env+"}")==len(ids),(name,env)
            assert content.count(r"\end{"+env+"}")==len(ids),(name,env)
        assert main.count(r"\input{graduate-entrance-problems/"+name+"}")==1,(name,"master input")
    assert len(seen)==15
    old_seen=set()
    for name, n in OLD.items():
        content=(BASE/name).read_text(encoding="utf-8")
        got=P.findall(content)
        assert len(got)==n,(name,len(got),n)
        assert old_seen.isdisjoint(got),(name,"historical duplicate")
        old_seen.update(got)
    assert len(old_seen)==49 and seen.isdisjoint(old_seen)
    q2005=(BASE/"forum-zju-2005-analysis-06-10.tex").read_text(encoding="utf-8")
    assert r"\int_{-\infty}^{+\infty}|f(x)|" in q2005
    assert "M_1" in q2005 and r"\sqrt{M_0M_2}" in q2005
    q2010=(BASE/"forum-zju-2010-analysis-01-05.tex").read_text(encoding="utf-8")
    assert r"\frac16" in q2010 and "原整理稿PDF第500页" in q2010
    assert q2010.count(r"\item")==6  # 2010 math analysis first major has 6 subitems
    audit=(ROOT/"docs"/"BOSHI_BATCH08_442_504_PAGE_AUDIT.md").read_text(encoding="utf-8")
    for p in range(442,505):
        assert re.search(rf"^\| {p} \|",audit,re.M),("missing physical page",p)
    assert "新增15" in audit and "49" in audit and "PDF475–482" in audit
    print("PASS 63 physical pages 442–504 and 49 existing ZJU source IDs")
    print("PASS 15 new original-major IDs, 3 new Q/A source files, unique master includes")
    print("PASS original ZJU2005 absolute integrability and ZJU2010 sphere integral 1/6")
    print("NOT CERTIFIED: 2007 math analysis third-party scan and 2008 high-algebra original")

if __name__=="__main__":
    check()
