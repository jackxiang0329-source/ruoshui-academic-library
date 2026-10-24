#!/usr/bin/env python3
"""Eight-round read-only structural review. Never writes files."""
from pathlib import Path
import re
from math import sqrt, pi
ROOT=Path(__file__).resolve().parents[1]
def read(p):
    x=ROOT/p
    assert x.is_file(), p
    return x.read_text(encoding="utf-8")
def review():
    chapters=[1,2,3,4,5,6,7,8,9,10]
    intro=read("chapters/01-introduction.tex")
    assert intro.count(r"\begin{example}[")==10
    assert intro.count(r"\end{example}")==10
    assert "公元2—4世纪" in read("chapters/01-inhabitants.tex")
    print("11/18 PASS: first chapter")
    for n in range(2,11):
        p=list((ROOT/"chapters").glob(f"{n:02d}-*.tex"))
        assert p and all(x.read_text(encoding="utf-8").strip() for x in p)
        if n in (2,4,6,8,10): print(f"{n//2+11}/18 PASS: chapters through {n}")
    expected=[11,13,13,10,18,10,9,9,17,19]
    for i,n in enumerate(expected,1):
        q=read(f"chapters/{i:02d}-challenges.tex")
        a=read(f"solutions/solutions-{i:02d}.tex")
        qq=[int(x) for x in re.findall(r"\\item\[\\textbf\{"+str(i)+r"\.(\d+)\.\}\]",q)]
        aa=[int(x) for x in re.findall(r"\\noindent\\textbf\{"+str(i)+r"\.(\d+)\.",a)]
        assert qq==aa==list(range(1,n+1)),i
    print("17/18 PASS: 129 numbered challenges and solutions")
    main=read("main.tex")
    inputs=re.findall(r"\\input\{([^}]+)\}",main)
    assert len(inputs)==96
    assert all((ROOT/x).is_file() for x in inputs)
    references="".join(read(f"backmatter/references-{i:02d}.tex") for i in range(1,4))
    indices="".join(read(f"backmatter/index-{i:02d}.tex") for i in range(1,8))
    assert references.count(r"\BackRef{")==88
    assert indices.count(r"\Idx{")+indices.count(r"\IdxSub{")==390
    print("18/18 PASS: main dependencies, 88 references and 390 ORIGINAL-page index entries")
    print("OUTSTANDING: original-image fidelity, Chinese index pagination and actual XeLaTeX/PDF inspection")
if __name__=="__main__": review()
