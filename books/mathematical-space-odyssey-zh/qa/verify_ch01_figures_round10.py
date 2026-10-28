#!/usr/bin/env python3
"""第10轮：正文图1.1.4/6/7/8/11与数学论证的只读回归。

可选 --source-pdf 检查英文原版PDF物理20、21、22、25页图号。
不生成任何本地输出文件，不代表XeLaTeX或复杂透视图完全验收。
"""
from __future__ import annotations
from itertools import combinations, product
from math import sqrt, hypot, isclose
from pathlib import Path
import argparse

ROOT=Path(__file__).resolve().parents[1]
FIGS={
    "ch01-figure-1-1-4":"fig:ch01-pyramid-prism-dissection",
    "ch01-figure-1-1-6":"fig:ch01-bicylinder-slices",
    "ch01-figure-1-1-7":"fig:ch01-coloring-four-five-regions",
    "ch01-figure-1-1-8":"fig:ch01-pyramid-tetrahedron-gluing",
    "ch01-figure-1-1-11":"fig:ch01-box-diagonal-net",
}

def structural():
    chapter=(ROOT/"chapters/01-main.tex").read_text(encoding="utf-8").split("% --- source: 01-inhabitants.tex ---", 1)[0]
    for stem,label in FIGS.items():
        fig=(ROOT/"figures"/(stem+".tex")).read_text(encoding="utf-8")
        assert fig.count(r"\begin{figure}")==fig.count(r"\end{figure}")==1,stem
        assert fig.count(r"\begin{tikzpicture}")==fig.count(r"\end{tikzpicture}")==1,stem
        assert fig.count(r"\label{"+label+"}")==1,stem
        assert chapter.count(r"\input{figures/"+stem+".tex}")==1,stem
        expected_refs = 3 if stem == "ch01-figure-1-1-7" else 1
        assert chapter.count(r"\ref{"+label+"}") == expected_refs,stem
        assert "TODO" not in fig and "待补" not in fig
    assert r"x^2+z^2\le r^2" in chapter
    assert r"y^2+z^2\le r^2" in chapter
    assert r"AB=AX=AY=BX=BY=XY=1" in chapter
    assert r"\frac1{\sqrt2}" in chapter
    print("PASS: all five TikZ sources, labels, references, geometric conditions")

def pyramid_volume():
    # Vp=3Vp/8+VpPrism/8+(VpPrism-Vp)/8
    for prism in (1,3,7,11):
        pyramid=prism/3
        rhs=3*pyramid/8+prism/8+(prism-pyramid)/8
        assert isclose(rhs,pyramid,abs_tol=1e-12)
    print("PASS 1.1.4: five-piece volume identity gives Vp=Vprism/3")

def bicylinder():
    # 正交x/y轴圆柱公共部分的z=t截面Q_t是正方形。
    for r in (.25,.75,1,2,5):
        for t in (-r,-.5*r,0,.5*r,r):
            half=sqrt(max(0,r*r-t*t))
            for x,y in ((0,0),(half,half),(-half,-half),(half,-half)):
                assert x*x+t*t<=r*r+1e-10
                assert y*y+t*t<=r*r+1e-10
            assert isclose((2*half)**2,4*(r*r-t*t),abs_tol=1e-10)
        # ∫-r^r 4(r²−t²)dt = 16r³/3，不含π。
        assert isclose(4*(2*r**3-2*r**3/3),16*r**3/3,rel_tol=1e-12)
    print("PASS 1.1.6: exact square sections, bicylinder volume=16r³/3")

def adjacency():
    # 原图(a)中的三块三角形内部区域A/B/C两两共享径向线段，
    # 每块均共享外三角形的一条边，与剩余区域D相邻。
    planar={frozenset(pair) for pair in combinations("ABCD",2)}
    assert len(planar)==6
    spatial=planar|{frozenset((x,"E")) for x in "ABCD"}
    assert len(spatial)==10
    assert spatial=={frozenset(pair) for pair in combinations("ABCDE",2)}
    print("PASS 1.1.7: planar K4 six contacts, extruded/capped spatial K5 ten contacts")

def tetrahedron():
    h=1/sqrt(2)
    A=(-.5,.5,h);B=(.5,.5,h);X=(0.,0.,0.);Y=(0.,1.,0.)
    L0=(-1.,0.,0.);L1=(-1.,1.,0.)
    def delta(p,q):return tuple(u-v for u,v in zip(p,q))
    def cross(a,b):return (a[1]*b[2]-a[2]*b[1],
                          a[2]*b[0]-a[0]*b[2],
                          a[0]*b[1]-a[1]*b[0])
    def triple(p,q,r,s):
        return sum(a*b for a,b in
                   zip(cross(delta(q,p),delta(r,p)),delta(s,p)))
    all_d=[hypot(*delta(p,q)) if False else
           sqrt(sum(t*t for t in delta(p,q)))
           for p,q in combinations((A,B,X,Y),2)]
    assert len(all_d)==6 and all(isclose(d,1,abs_tol=1e-12) for d in all_d)
    assert abs(triple(A,L0,X,B))<1e-12
    assert abs(triple(A,L1,Y,B))<1e-12
    tetra_volume=abs(triple(A,B,X,Y))/6
    assert isclose(tetra_volume,sqrt(2)/12,abs_tol=1e-12)
    print("PASS 1.1.8: regular tetrahedron, six unit edges and two coplanar rhombus mergers")

def unfolding():
    for a,b,c in product((.5,1,1.35,2,3),repeat=3):
        # 五个无重叠矩形恰有两片a×c、两片a×b、一片b×c。
        area=2*a*c+2*a*b+b*c
        assert isclose(area,2*(a*b+b*c+c*a)-b*c)
        # 折线路径在展开网格的三个向量
        # (a,c),(c,b),(b,a)上，总位移(S,S)。
        components=((a,c),(c,b),(b,a))
        dx=sum(x for x,y in components)
        dy=sum(y for x,y in components)
        S=a+b+c
        assert isclose(dx,S) and isclose(dy,S)
        P=sum(hypot(x,y) for x,y in components)
        assert P>=sqrt(2)*S-1e-11
        if a==b==c:
            assert isclose(P,sqrt(2)*S,abs_tol=1e-11)
        else:
            assert P>sqrt(2)*S
    fig=(ROOT/"figures/ch01-figure-1-1-11.tex").read_text(encoding="utf-8")
    assert "0/0/\\pyramA/\\pyramC" in fig
    assert "\\sumac,\\sumbc" in fig
    assert r"(\sumall,\sumall)" in fig
    print("PASS 1.1.11: valid five-face area, endpoint displacement (S,S), shortest line bound")

def original(path:Path):
    import fitz
    with fitz.open(str(path)) as pdf:
        assert len(pdf)>=25
        for no,fig in ((20,"1.1.4"),(21,"1.1.6"),
                       (22,"1.1.7"),(22,"1.1.8"),(25,"1.1.11")):
            assert "Figure "+fig in pdf[no-1].get_text(),(no,fig)
    print("PASS: original figure positions in English source")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-pdf",type=Path)
    opts=parser.parse_args()
    structural();pyramid_volume();bicylinder();adjacency();tetrahedron();unfolding()
    if opts.source_pdf is not None:
        original(opts.source_pdf)
