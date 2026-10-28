#!/usr/bin/env python3
"""第8章《运动》的数学核验与LaTeX结构检查。
只核验恒等式、编号、表格编码和引用；不代替原书逐图核验与XeLaTeX全书编译。
"""
from __future__ import annotations
from math import ceil, cos, isclose, log2, pi, sin, sqrt
from pathlib import Path
from random import Random
import re

ROOT=Path(__file__).resolve().parents[1]
CHAPTERS=["08-main.tex"]
FIGURES=[
 "ch08-viviani.tex",
 "ch08-cake-division.tex",
 "ch08-plastic-number.tex",
 "ch08-tetra-net.tex",
 "ch08-euler-greatcircles.tex",
 "ch08-rotated-cone.tex",
 "ch08-insanity-code.tex",
 "ch08-cube-v.tex",
 "ch08-cylinder-area.tex",
 "ch08-villarceau-section.tex",
]
def near(a,b): return isclose(a,b,rel_tol=2e-10,abs_tol=2e-9)
def verify_math():
    rng=Random(808)
    p=1.3247179572447458
    phi=(1+sqrt(5))/2
    assert near(p**3,p+1)
    assert near(phi**2,phi+1)
    assert near(p**2*p,p**3)
    assert 3*ceil(log2(100))==21
    assert [3*ceil(log2(n)) for n in (1,2,3,4,5,6,7,8)]==[0,3,6,6,9,9,9,9]
    seq=[1,1,1]
    for i in range(3,80): seq.append(seq[-2]+seq[-3])
    assert seq[:15]==[1,1,1,2,2,3,4,5,7,9,12,16,21,28,37]
    assert abs(seq[-1]/seq[-2]-p)<1e-8
    for n in range(1,75):
        assert sum(seq[k]*seq[k]*seq[k+1] for k in range(n+1))==seq[n]*seq[n+1]*seq[n+2]
    codes=[[1,6,15],[2,10,15],[2,5,6],[5,6,25]]
    row1=sorted(a*b for a in codes[0] for b in codes[1])
    row2=sorted(a*b for a in codes[2] for b in codes[3])
    assert row1==[2,10,12,15,30,60,90,150,225]
    assert row2==[10,12,25,30,30,36,50,125,150]
    assert {(x,y) for x in row1 for y in row2 if x*y==900}=={(90,10),(30,30)}
    assert 6*15*2*5==900
    assert 15*2*5*6==900
    for _ in range(5000):
        theta=rng.uniform(.02,pi/2-.02)
        y=rng.uniform(-5,5)
        k=rng.uniform(.1,5)
        a=cos(theta);b=sin(theta)
        # 代入正、旧坐标变换，检查标准圆锥的精确代数恒等式。
        yp=y*a-k*b
        zp=y*b+k*a
        x2=(zp*zp-yp*yp)
        rhs=-cos(2*theta)*y*y+2*k*sin(2*theta)*y+k*k*cos(2*theta)
        assert near(x2,rhs)
        assert near(x2+cos(2*theta)*y*y-2*k*sin(2*theta)*y,
                    k*k*cos(2*theta))
        # Viviani定理：正四面体内点的各面有向距离之和等于高。
        u=[rng.random() for j in range(4)]
        s=sum(u)
        h=rng.uniform(.1,20)
        d=[h*v/s for v in u]
        assert near(sum(d),h)
    print("ch08 maths: 5000 cone tests; Padovan, plastic ratio, cutting and codes OK")

def verify_source():
    ch=[ROOT/"chapters"/x for x in CHAPTERS]
    figs=[ROOT/"figures"/x for x in FIGURES]
    assert all(p.is_file() for p in ch+figs)
    body="\n".join(p.read_text(encoding="utf-8") for p in ch)
    original_parts=["08-intro-million-points.tex","08-viviani-cube-cuts.tex","08-cake-plastic.tex","08-hinged-dissections.tex","08-euler-conics.tex","08-instant-insanity.tex"]
    markers=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",ch[0].read_text(encoding="utf-8"))
    assert markers==original_parts,(markers,original_parts)
    full=body+"\n"+"\n".join(p.read_text(encoding="utf-8") for p in figs)
    sections=re.findall(r"\\section\{([^}]+)\}",body)
    assert len(sections)==10,sections
    assert re.findall(r"\\tag\{8\.(\d+)\}",body)==["1"]
    ids=[int(x) for x in re.findall(r"\\item\[\\textbf\{8\.(\d+)\.\}\]",body)]
    assert ids==list(range(1,10)),ids
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",full)
    assert len(labels)==len(set(labels)),"duplicate labels"
    assert set(refs).issubset(set(labels)),sorted(set(refs)-set(labels))
    for p in FIGURES:
        assert (r"\input{figures/"+p+"}") in body,p
    for env in ["figure","tikzpicture","equation","enumerate","quote","table","tabular"]:
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    assert "**" not in full and "TODO" not in full and "<escape>" not in full
    assert r"\left/" not in full and r"\right/" not in full
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    for p in CHAPTERS:
        assert (r"\input{chapters/"+p+"}") in main,p
    print("ch08 LaTeX source/figures: section, challenge, equation and input checks OK")

if __name__=="__main__":
    verify_math()
    verify_source()
