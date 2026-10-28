#!/usr/bin/env python3
"""第五章《平面截面》独立数学及TeX静态回归，非逐页出版终审。"""
from __future__ import annotations

from math import comb, cos, isclose, pi, sin, sqrt, tan
from pathlib import Path
from random import Random
import re

ROOT = Path(__file__).resolve().parents[1]
CHAPTER_FILES = ["05-main.tex"]
FIGURE_FILES = [
    "ch05-hexagon.tex", "ch05-cavalieri-sphere.tex",
    "ch05-right-tetrahedron.tex", "ch05-sphere-radius.tex",
    "ch05-parallelepiped.tex", "ch05-prismatoid.tex",
    "ch05-focus-directrix.tex", "ch05-euclid-construction.tex",
]

def close(a:float,b:float)->bool:
    return isclose(a,b,rel_tol=1e-10,abs_tol=1e-9)

def verify_math()->None:
    rng=Random(505)
    phi=(1+sqrt(5))/2
    for _ in range(3000):
        a,b,c=[10**rng.uniform(-1,1.5) for _ in range(3)]
        h=1/sqrt(1/a**2+1/b**2+1/c**2)
        K=sqrt(a*a*b*b+a*a*c*c+b*b*c*c)/2
        assert close(1/h**2,1/a**2+1/b**2+1/c**2)
        assert 4*K*K+1e-7>=a*b*c*sqrt(3*(a*a+b*b+c*c))
        x,y,z=a,b,c
        V=x*y*z/3
        F=2*sqrt(x*x*y*y+y*y*z*z+x*x*z*z)
        E=2*(sqrt(x*x+y*y)+sqrt(x*x+z*z)+sqrt(y*y+z*z))
        assert F+1e-7>=6*3**(1/6)*V**(2/3)
        assert F<=E*E*sqrt(3)/36+1e-7
        a,b=sorted([rng.uniform(.1,15),rng.uniform(.1,15)])
        height=rng.uniform(.1,10)
        prism=height/3*(a*a+a*b+b*b)
        assert close(prism,height/6*(a*a+4*((a+b)/2)**2+b*b))
        r=rng.uniform(.1,6)
        assert close(2*(pi*r*r*r-pi*r*r*r/3),4*pi*r**3/3)
        assert close((height/(2*pi*r))*(4*pi*r**3/3),2*r*r*height/3)
        diam=rng.uniform(.1,12)
        st=diam*sqrt(6)/3
        sc=diam*sqrt(3)/3
        so=diam*sqrt(2)/2
        sd=diam/(phi*sqrt(3))
        si=diam/sqrt(2+phi)
        assert close(st*sqrt(6)/2,diam)
        assert close(sc*sqrt(3),diam)
        assert close(so*sqrt(2),diam)
        assert close(sd*phi*sqrt(3),diam)
        assert close(si*sqrt(2+phi),diam)
        assert close(5/6*phi**2*si**3,5/12*(3+sqrt(5))*si**3)
        for n in range(3,9):
            s=rng.uniform(.1,7)
            A=lambda k,l:k*l*l/(4*tan(pi/k))
            exact=height/6*(2*A(n,s)+4*A(2*n,s/2))
            simplified=height*n*s*s/12*(1/tan(pi/n)+1/tan(pi/(2*n)))
            assert close(exact,simplified)
    # 过3x3x3立方体中心且垂直对角线的平面切过的单位小立方体
    count=sum(i+j+k<4.5<i+j+k+3
        for i in range(3) for j in range(3) for k in range(3))
    assert count==19
    # 三角形/球体积、外接球体积及题5.17样例比较
    ds=2
    dd=ds/(phi*sqrt(3))
    di=ds/sqrt(2+phi)
    vol_d=dd**3*(15+7*sqrt(5))/4
    vol_i=di**3*5*(3+sqrt(5))/12
    assert vol_d>vol_i>0

def verify_source()->None:
    chapters=[ROOT/"chapters"/p for p in CHAPTER_FILES]
    figures=[ROOT/"figures"/p for p in FIGURE_FILES]
    assert all(f.is_file() for f in chapters+figures)
    body="\n".join(f.read_text(encoding="utf-8") for f in chapters)
    expected_sources=["05-introduction-hexagon.tex","05-prismoidal.tex","05-cavalieri.tex","05-de-gua.tex","05-isosceles-inequalities.tex","05-commandino.tex","05-conics.tex","05-platonic-sphere.tex","05-sphere-radius.tex","05-parallelepiped.tex"]
    actual_sources=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",chapters[0].read_text(encoding="utf-8"))
    assert actual_sources==expected_sources,(actual_sources,expected_sources)
    full=body+"\n"+"\n".join(f.read_text(encoding="utf-8") for f in figures)
    assert "\\chapter{平面截面}" in body
    assert [int(t) for t in re.findall(r"\\tag\{5\.(\d+)\}",body)]==[1,2,3,4,5]
    challenges=[int(t) for t in re.findall(r"\\item\[\\textbf\{5\.(\d+)\.\}\]",body)]
    assert challenges==list(range(1,19)), challenges
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:eqref|ref)\{([^}]+)\}",full)
    assert len(set(labels))==len(labels)
    assert set(refs).issubset(set(labels)),sorted(set(refs)-set(labels))
    for env in ["equation","figure","tikzpicture","enumerate","proof","aligned"]:
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    for name in FIGURE_FILES:
        assert ("\\input{figures/"+name+"}") in body,name
    assert "TODO" not in body and "<escape>" not in body

if __name__=="__main__":
    verify_math()
    verify_source()
    print("Chapter 5: 3000 math samples and TeX structure checks OK")
