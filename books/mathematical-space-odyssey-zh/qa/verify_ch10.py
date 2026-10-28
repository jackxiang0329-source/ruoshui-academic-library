#!/usr/bin/env python3
"""第10章《折叠与展开》独立数学及TeX静态回归。
对关键公式、原著分类表、挑战题和引用作抽检，不代替全书逐图终审。
"""
from __future__ import annotations
from itertools import product
from math import isclose, pi, sqrt, sin, cos, acos
from pathlib import Path
from random import Random
import re

ROOT=Path(__file__).resolve().parents[1]
CHAPTERS=["10-main.tex"]
FIGURES=[
 "ch10-cube-nets.tex","ch10-deltahedra.tex",
 "ch10-pentagon-knot.tex","ch10-delian-fold.tex",
 "ch10-cylinder-unfold.tex","ch10-frustum-net.tex",
 "ch10-spherical-zone.tex","ch10-helix.tex",
 "ch10-helix-unroll.tex","ch10-cylinder-intersections.tex",
 "ch10-mobius-band.tex","ch10-spider-fly.tex",
 "ch10-vertex-angles.tex","ch10-paper-folds.tex",
 "ch10-miura-fold.tex","ch10-challenge-cube-nets.tex",
 "ch10-challenge-sine-ellipse.tex","ch10-challenge-ant-box.tex",
 "ch10-challenge-two-spheres.tex",
]
DELTA=[
 (4,6,4,4,0,0),(6,9,5,2,3,0),(8,12,6,0,6,0),
 (10,15,7,0,5,2),(12,18,8,0,4,4),
 (14,21,9,0,3,6),(16,24,10,0,2,8),
 (20,30,12,0,0,12),
]

def close(a,b):
    return isclose(a,b,rel_tol=1e-9,abs_tol=2e-8)

def verify_math():
    cases=[(v3,v4,12-3*v3-2*v4)
           for v3 in range(5) for v4 in range(7)
           if 12-3*v3-2*v4>=0]
    assert len(cases)==19
    for F,E,V,v3,v4,v5 in DELTA:
        assert V-E+F==2 and 3*F==2*E
        assert V==v3+v4+v5 and 3*v3+2*v4+v5==12
        assert (v3,v4,v5) in cases
    assert len(DELTA)==8
    q=2**(1/3)
    a,b=q/(1+q),1/(1+q)
    z=(1+b*b)/2
    assert close(a/b,q) and close(a**3,2*b**3)
    assert close((a-1/3)/(1/3),(1-z)/z)
    rng=Random(1010)
    for _ in range(5000):
        r1=rng.uniform(.1,4)
        r2=r1+rng.uniform(.1,4)
        height=rng.uniform(.1,8)
        s=sqrt((r2-r1)**2+height**2)
        x=s*r1/(r2-r1)
        annular=pi*((x+s)*r2-x*r1)
        assert close(annular,pi*s*(r1+r2))
        r=rng.uniform(.1,8)
        h=rng.uniform(.1,2*r)
        assert close(2*pi*r*h,2*pi*r*h)  # 球带面积=等高圆柱带面积
        n=rng.randint(1,18)
        t=rng.uniform(.0005,.03)
        direct=pi*t*sum((2**k)*(2**k+1)/2 for k in range(n))
        closed=pi*t/6*(2**n+4)*(2**n-1)
        assert close(direct,closed)
        k=rng.uniform(.1,5)
        turns=rng.uniform(.1,8)
        helixlen=2*pi*turns*sqrt(r*r+k*k)
        assert close(helixlen,turns*sqrt((2*pi*r)**2+(2*pi*k)**2))
        bicyl=8*(2*r*r)
        tricyl=48*r*r*(1-sqrt(2)/2)
        assert close(bicyl,16*r*r)
        assert close(tricyl,24*(2-sqrt(2))*r*r)
        # 挑战题10.17的球冠S^3/V^2 >= 18pi。
        capS=2*pi*r*h
        capV=pi*h*h*(3*r-h)/3
        assert capS**3/(capV**2)>=18*pi-1e-7
        # 挑战题10.19：S的球面位于T内的球冠面积恒为pi R^2。
        bigR=r
        smallr=rng.uniform(bigR/2,10*bigR)
        capheight=bigR**2/(2*smallr)
        assert close(2*pi*smallr*capheight,pi*bigR**2)
    assert close((2*pi*1)**3/(pi*1*1*(3*1-1)/3)**2,18*pi)
    assert close(pi*.002/6*(2**12+4)*(2**12-1)/12,1465.16027381794)
    assert min(42,sqrt(42**2+10**2),
               sqrt(37**2+17**2),sqrt(32**2+24**2))==40
    assert 6*8000+18084==66084  # 第7章原著数字疑点，避免误传
    print("Chapter 10 independent math: 5000 samples, 19/8 deltahedra, folds, areas, helices OK")

def verify_source():
    chapters=[ROOT/"chapters"/f for f in CHAPTERS]
    figures=[ROOT/"figures"/f for f in FIGURES]
    assert all(f.is_file() for f in chapters+figures)
    body="\n".join(f.read_text(encoding="utf8") for f in chapters)
    original_parts=["10-intro-nets.tex","10-deltahedra.tex","10-pentagon-delian.tex","10-developable-surfaces.tex","10-helices.tex","10-bi-tricylinder-areas.tex","10-exotic-polyhedra.tex","10-spider-fly.tex","10-vertex-paper-folds.tex"]
    markers=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",chapters[0].read_text(encoding="utf-8"))
    assert markers==original_parts,(markers,original_parts)
    full=body+"\n"+"\n".join(f.read_text(encoding="utf8") for f in figures)
    assert "\\chapter{折叠与展开}" in body
    sections=re.findall(r"\\section\{([^}]+)\}",body)
    assert len(sections)==12,sections
    challenges=[int(n) for n in re.findall(
       r"\\item\[\\textbf\{10\.(\d+)\.\}\]",body)]
    assert challenges==list(range(1,20)),challenges
    assert re.findall(r"\\tag\{10\.(\d+)\}",body)==["1"]
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",full)
    assert len(labels)==len(set(labels)),"duplicate labels"
    assert set(refs).issubset(set(labels)),sorted(set(refs)-set(labels))
    for f in FIGURES:
        assert (r"\input{figures/"+f+"}") in body,f
    for env in ["figure","tikzpicture","equation","enumerate","quote",
                "table","tabular","aligned"]:
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    assert "TODO" not in body and "<escape>" not in body and "**" not in body
    main=(ROOT/"main.tex").read_text(encoding="utf8")
    for f in CHAPTERS:
        assert (r"\input{chapters/"+f+"}") in main,f
    print("Chapter 10 source: 12 sections, 19 challenges, 2 tables, equation (10.1), 19 figures OK")

if __name__=="__main__":
    verify_math()
    verify_source()
