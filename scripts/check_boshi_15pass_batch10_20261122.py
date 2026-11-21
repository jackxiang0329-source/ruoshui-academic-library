#!/usr/bin/env python3
"""Boshi PDF568–630 63-page, 98 existing source-major labels.

Scope: page locations, source-number dedup, old Q/A environment and main
inclusions. Does not certify all proof arguments nor missing Nankai originals.
"""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"exams/graduate-entrance-problems"
EXPECT={
    "forum-ccnu-2006-analysis-01-09.tex": ("forum:ccnu:2006:analysis",9),
    "forum-ccnu-2007-analysis-01-08.tex": ("forum:ccnu:2007:analysis",8),
    "forum-ccnu-2008-analysis-01-08.tex": ("forum:ccnu:2008:analysis",8),
    "forum-ccnu-2009-analysis-01-08.tex": ("forum:ccnu:2009:analysis",8),
    "forum-ccnu-2010-analysis-01-08.tex": ("forum:ccnu:2010:analysis",8),
    "forum-ccnu-2011-analysis-01-08.tex": ("forum:ccnu:2011:analysis",8),
    "forum-ccnu-2012-analysis-01-08.tex": ("forum:ccnu:2012:analysis",8),
    "forum-ccnu-2013-analysis-01-08.tex": ("forum:ccnu:2013:analysis",8),
    "forum-nankai-2003-analysis-01-08.tex": ("forum:nankai:2003:analysis",8),
    "forum-nankai-2004-analysis-partial-01-02-03-04-06-08.tex": ("forum:nankai:2004:analysis",6),
    "forum-nankai-2004-analysis-supplement-05-07.tex": ("forum:nankai:2004:analysis",2),
    "forum-nankai-2004-analysis-major09-partial-01.tex": ("forum:nankai:2004:analysis",1),
    "forum-nankai-2005-analysis-partial-02-08.tex": ("forum:nankai:2005:analysis",7),
    "forum-cas-2003.tex": ("forum:cas:2003:analysis",9),
}
def run():
    main=(BASE/"main.tex").read_text(encoding="utf8")
    seen=set()
    total=0
    for file,(prefix,n) in EXPECT.items():
        s=(BASE/file).read_text(encoding="utf8")
        ids=re.findall(r"\\begin\{examproblem\}\{([^}]+)\}",s)
        part=[v for v in ids if v.startswith(prefix+":")]
        assert len(part)==n,(file,part,n)
        assert seen.isdisjoint(part),file
        seen.update(part)
        for env in ("examproblem","examsolution"):
            assert s.count(r"\begin{"+env+"}")==len(ids),(file,env)
            assert s.count(r"\end{"+env+"}")==len(ids),(file,env)
        assert main.count(r"\input{graduate-entrance-problems/"+file+"}")==1,file
        total+=n
    assert total==len(seen)==98,total
    doc=(ROOT/"docs/BOSHI_BATCH10_568_630_PAGE_AUDIT.md").read_text(encoding="utf8")
    for p in range(568,631):
        assert re.search(rf"^\| {p} \|",doc,re.M),p
    assert "98" in doc and "新增0" in doc
    print("PASS Boshi batch10 PDF568–630: 63 physical page records, 98 old original-major IDs")
    print("PASS all historic source Q/A pairs and unique master input")
    print("SOURCE WARNING: Nankai 2004–2005 partial statement records are not original-paper authenticated")
if __name__=="__main__":run()
