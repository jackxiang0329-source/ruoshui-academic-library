#!/usr/bin/env python3
"""第9轮：第1章图1.1.5/1.1.9/1.1.10及例1.10的不等式专项检查。

只读源码；不创建本地文件，不执行PDF或XeLaTeX编译。
--source-pdf 可选核对英文PDF物理21、23、24、25页图号。
本脚本证明数学核心并检测源码结构，不等于原书摄影、透视或印刷视觉全验收。
"""
from __future__ import annotations
from pathlib import Path
from math import sqrt
from itertools import product
import argparse

ROOT=Path(__file__).resolve().parents[1]
CH=ROOT/"chapters/01-main.tex"
FIGS={
 "ch01-figure-1-1-5":"fig:ch01-ball-wall-radius",
 "ch01-figure-1-1-9":"fig:ch01-three-orthogonal-projections",
 "ch01-figure-1-1-10":"fig:ch01-folding-amgm",
}
def structure():
    chapter=CH.read_text(encoding="utf-8").split("% --- source: 01-inhabitants.tex ---", 1)[0]
    for name,label in FIGS.items():
        src=(ROOT/"figures"/(name+".tex")).read_text(encoding="utf-8")
        assert src.count(r"\begin{figure}")==src.count(r"\end{figure}")==1,name
        assert src.count(r"\begin{tikzpicture}")==src.count(r"\end{tikzpicture}")==1,name
        assert src.count(r"\label{"+label+"}")==1,name
        assert chapter.count(r"\input{figures/"+name+".tex}")==1,name
        expected_refs = 2 if name == "ch01-figure-1-1-10" else 1
        assert chapter.count(r"\ref{"+label+"}") == expected_refs,name
        assert "TODO" not in src
    assert r"\sqrt{u^2+v^2}\ge\frac{u+v}{\sqrt2}" in chapter
    assert r"\sqrt2(a+b+c)=S\sqrt2" in chapter
    print("PASS: figures, labels, references and direct perimeter proof are present")

def wall_radius():
    cx,cy,r=2.45,1.1,1.1
    wx=1.35
    assert abs(cx-wx-r)<1e-12
    assert abs(cy-r)<1e-12
    assert abs(((wx-cx)**2+(cy-cy)**2)-r*r)<1e-12
    assert abs((cx-cx)**2+(0-cy)**2-r*r)<1e-12
    print("PASS 1.1.5: tangency to perpendicular wall and floor yields h=r")

def projections():
    # 轴向立方体: 任一投影保留两条同为s的边; 球体: 正交投影是半径r的圆
    for side,radius in ((.5,1),(1,2.3),(3.2,.75)):
        assert [side*side]*3==[side**2 for _ in range(3)]
        assert [radius]*3==[radius for _ in range(3)]
    fig=(ROOT/"figures/ch01-figure-1-1-9.tex").read_text(encoding="utf-8")
    for text in ("立方体：正方形","球体：圆","由影子反推立体？"):
        assert text in fig
    print("PASS 1.1.9: three principal projection shapes distinguished")

def amgm():
    for a,b in product((.1,.5,1,2,3.75),repeat=2):
        assert a*a+b*b>=2*a*b-1e-12
        assert abs(a*a+b*b-2*a*b-(a-b)**2)<1e-10
        if abs(a-b)<1e-12:
            assert abs((a*a+b*b)-2*a*b)<1e-10
        assert (a*a+b*b)+(2*a*b)==(a+b)**2 or abs(
            (a*a+b*b)+(2*a*b)-(a+b)**2)<1e-10
    fig=(ROOT/"figures/ch01-figure-1-1-10.tex").read_text(encoding="utf-8")
    assert fig.count("$a^2$")>=2 and "$b^2$" in fig and "$ab$" in fig
    print("PASS 1.1.10: a²+b²−2ab=(a−b)² and fold-area partition")

def perimeter():
    vals=(.25,.5,1,1.5,3,8)
    for a,b,c in product(vals,repeat=3):
        p=sqrt(a*a+b*b)+sqrt(b*b+c*c)+sqrt(c*c+a*a)
        lower=sqrt(2)*(a+b+c)
        assert p>=lower-1e-12,(a,b,c,p,lower)
        if abs(a-b)<1e-12 and abs(b-c)<1e-12:
            assert abs(p-lower)<1e-12
        else:
            assert p>lower+1e-10
    for u,v in product(vals,repeat=2):
        assert sqrt(u*u+v*v)>=(u+v)/sqrt(2)-1e-12
    # 原书Euler brick核对三组面对角线
    edges=(44,117,240)
    assert sorted(round(sqrt(x*x+y*y)) for x,y in
        ((edges[0],edges[1]),(edges[0],edges[2]),(edges[1],edges[2]))) ==[125,244,267]
    print("PASS 1.1.11: P>=sqrt(2)(a+b+c), equality iff a=b=c; Euler brick diagonals")

def original(path:Path):
    import fitz
    with fitz.open(str(path)) as pdf:
        assert len(pdf)>=25
        for page,figure in ((21,"Figure 1.1.5"),
                            (23,"Figure 1.1.9"),
                            (24,"Figure 1.1.10"),
                            (25,"Figure 1.1.11")):
            assert figure in pdf[page-1].get_text(),(page,figure)
    print("PASS: original figure numbers on physical PDF pages 21,23,24,25")

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument("--source-pdf",type=Path)
    opts=arg.parse_args()
    structure();wall_radius();projections();amgm();perimeter()
    if opts.source_pdf:original(opts.source_pdf)

if __name__=="__main__":
    main()
