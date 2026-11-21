#!/usr/bin/env python3
"""Source-fidelity checks for ZJU 2007 mathematics analysis third-party PDF image.

Original PDF physical pages 475-482 contain exactly major labels 1..8;
these are 8 first-level majors, not 13 individually numbered subproblems.
This verifies TeX ID structure and source note, not an official exam stamp.
"""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"exams/graduate-entrance-problems"
ITEMS=[
 ("forum-zju-2007-analysis-01-04.tex",range(1,5)),
 ("forum-zju-2007-analysis-05-08.tex",range(5,9))
]
def run():
    main=(BASE/"main.tex").read_text(encoding="utf-8")
    labels=[]
    for fn,nums in ITEMS:
        text=(BASE/fn).read_text(encoding="utf-8")
        found=re.findall(r"\\begin\{examproblem\}\{([^}]+)\}",text)
        expected=[f"forum:zju:2007:analysis:{j}" for j in nums]
        assert found==expected,(fn,found,expected)
        assert text.count(r"\begin{examproblem}")==4,fn
        assert text.count(r"\end{examproblem}")==4,fn
        assert text.count(r"\begin{examsolution}")==4,fn
        assert text.count(r"\end{examsolution}")==4,fn
        assert main.count(r"\input{graduate-entrance-problems/"+fn+"}")==1,fn
        assert "第三方" in text or "非官方" in text
        labels.extend(found)
    assert len(labels)==len(set(labels))==8
    f1=(BASE/ITEMS[0][0]).read_text(encoding="utf-8")
    f2=(BASE/ITEMS[1][0]).read_text(encoding="utf-8")
    assert r"\sup S=\frac32" in f1 and r"\inf S=-\frac32" in f1
    assert r"f'_+(-1)" in f2 and r"\lim_{x\to1^-}f'(x)" in f2
    assert r"\frac{n+1}{(b-a)^{n+1}}" in f2
    print("PASS ZJU2007 PDF images475–482: 8 verified source-major IDs and Q/A pairs")
    print("PASS master inclusion exactly once for both source TeX files")
    print("SOURCE STATUS: third-party written solutions, not authenticated university paper")
if __name__=="__main__":run()
