#!/usr/bin/env python3
"""Pass09 PDF505-567, 8 new Zhejiang source-major IDs, 104 historic IDs.

Checks unique examproblem/examsolution pairs and master input once.
Not a proof of official-scan authenticity, correctness of all old solutions,
or completed PDF compilation.
"""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"exams"/"graduate-entrance-problems"
PAT=re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
NEW={
 "forum-zju-2009-analysis-01-04.tex":[f"forum:zju:2009:analysis:{i}" for i in range(1,5)],
 "forum-zju-2009-analysis-05-07.tex":[f"forum:zju:2009:analysis:{i}" for i in range(5,8)],
 "forum-zju-2010-analysis-06.tex":["forum:zju:2010:analysis:6"],
}
OLD={
 "forum-zju-2015-algebra-01-05.tex":5,
 "forum-zju-2015-algebra-06-09.tex":4,
 "forum-ccnu-2002-analysis-01-08.tex":8,
 "forum-ccnu-2003-analysis-01-05.tex":5,
 "forum-ccnu-2004-analysis-01-08.tex":8,
 "forum-ccnu-2005-analysis-01-09.tex":9,
 "forum-ccnu-2006-analysis-01-09.tex":9,
 "forum-ccnu-2007-analysis-01-08.tex":8,
 "forum-ccnu-2008-analysis-01-08.tex":8,
 "forum-ccnu-2009-analysis-01-08.tex":8,
 "forum-ccnu-2010-analysis-01-08.tex":8,
 "forum-ccnu-2011-analysis-01-08.tex":8,
 "forum-ccnu-2012-analysis-01-08.tex":8,
 "forum-ccnu-2013-analysis-01-08.tex":8,
}
def check():
    main=(BASE/"main.tex").read_text(encoding="utf-8")
    newids=set()
    for name,expected in NEW.items():
        data=(BASE/name).read_text(encoding="utf-8")
        ids=PAT.findall(data)
        assert ids==expected,(name,ids,expected)
        assert newids.isdisjoint(ids),name
        newids.update(ids)
        for env in ("examproblem","examsolution"):
            assert data.count(r"\begin{"+env+"}")==len(ids),(name,env)
            assert data.count(r"\end{"+env+"}")==len(ids),(name,env)
        assert main.count(r"\input{graduate-entrance-problems/"+name+"}")==1,name
    assert len(newids)==8
    olds=set()
    for name,n in OLD.items():
        ids=PAT.findall((BASE/name).read_text(encoding="utf-8"))
        assert len(ids)==n,(name,len(ids),n)
        assert olds.isdisjoint(ids),("duplicate old ID",name)
        olds.update(ids)
    assert len(olds)==104
    assert olds.isdisjoint(newids)
    paper=(BASE/"forum-zju-2009-analysis-01-04.tex").read_text(encoding="utf-8")
    assert r"-1/60" in paper and r"\frac{4\pi abc}{3}" in paper
    audit=(ROOT/"docs/BOSHI_BATCH09_505_567_PAGE_AUDIT.md").read_text(encoding="utf-8")
    for page in range(505,568):
        assert re.search(rf"^\| {page} \|",audit,re.M),page
    assert "历史104＋本次8" in audit and "本科课程期末考试" in audit
    print("PASS 63 physical PDF pages505–567")
    print("PASS 8 new ZJU original-major IDs, 104 historic ZJU/CCNU IDs")
    print("PASS three new Q/A files each included once in ElegantBook")
    print("PASS ZJU2009 corrected -1/60 and ellipsoid integral formula")
    print("NOT CERTIFIED: final PDF compile or all original source text")

if __name__=="__main__":
    check()
