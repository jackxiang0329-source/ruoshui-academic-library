#!/usr/bin/env python3
"""第九章《投影》：独立数学数值/离散回归和TeX源文件静态检查。
本脚本不替代原著逐行校对、完整图像比对、XeLaTeX/PDF成品验收。
"""
from __future__ import annotations

from math import acos, cos, isclose, pi, radians, sin, sqrt, tan
from pathlib import Path
from random import Random
import re

ROOT=Path(__file__).resolve().parents[1]
CHAPTERS=["09-main.tex"]
FIGURES=[
 "ch09-pinhole.tex","ch09-map-radius.tex",
 "ch09-spherical-cosine.tex","ch09-parallelogram-projection.tex",
 "ch09-loomis-cubes.tex","ch09-tetra-upper.tex",
 "ch09-johnson-circles.tex","ch09-hamiltonian.tex",
 "ch09-challenge-912.tex","ch09-challenge-913.tex",
]

def near(a,b,rtol=2e-9):
    return isclose(a,b,rel_tol=rtol,abs_tol=2e-8)

def verify_math():
    rng=Random(909)
    for _ in range(5000):
        # Lambert cylindrical equal-area, and azimuthal equal-area Jacobian.
        th=rng.uniform(-1.35,1.35)
        step=1e-6
        radius=lambda u:2*sin(pi/4-u/2)
        jac=abs(radius(th)*(radius(th+step)-radius(th-step))/(2*step))
        assert near(jac,cos(th))
        assert near((sin(th+step)-sin(th-step))/(2*step),cos(th))
        # 纬线三种经典光学投影的几何半径：中心、南极、正射。
        if th>0.001:
            gn=1/tan(th)
            assert near(gn,cos(th)/sin(th))
        assert near(2*tan(pi/4-th/2),2*cos(th)/(1+sin(th)))
        assert near(cos(th),sqrt(1-sin(th)**2))
        a=rng.uniform(.01,pi-.01)
        b=rng.uniform(.01,pi-.01)
        cangle=rng.uniform(.01,pi-.01)
        A=(sin(a),0,cos(a))
        B=(sin(b)*cos(cangle),sin(b)*sin(cangle),cos(b))
        dot=sum(x*y for x,y in zip(A,B))
        assert near(dot,cos(a)*cos(b)+sin(a)*sin(b)*cos(cangle))
        x=[rng.uniform(-5,5) for _ in range(3)]
        y=[rng.uniform(-5,5) for _ in range(3)]
        dx=[x[1]*y[2]-x[2]*y[1],
            x[2]*y[0]-x[0]*y[2],
            x[0]*y[1]-x[1]*y[0]]
        square=sum(q*q for q in dx)
        lagrange=sum(q*q for q in x)*sum(q*q for q in y)-sum(u*v for u,v in zip(x,y))**2
        assert near(square,lagrange)
        # 离散Loomis-Whitney引理。
        cubes={(rng.randrange(7),rng.randrange(7),rng.randrange(7))
               for _ in range(50)}
        nx=len({(y,z) for x,y,z in cubes})
        ny=len({(x,z) for x,y,z in cubes})
        nz=len({(x,y) for x,y,z in cubes})
        assert len(cubes)**2 <= nx*ny*nz
        # 随机四面体V<=M^3/8；V为标量三重积的绝对值/6。
        P=[[rng.uniform(-5,5) for _ in range(3)] for _ in range(4)]
        ax=[P[i][j]-P[0][j] for j in range(3) for i in (1,2,3)]
        u=[P[1][i]-P[0][i] for i in range(3)]
        v=[P[2][i]-P[0][i] for i in range(3)]
        w=[P[3][i]-P[0][i] for i in range(3)]
        vol=abs(u[0]*(v[1]*w[2]-v[2]*w[1])
               -u[1]*(v[0]*w[2]-v[2]*w[0])
               +u[2]*(v[0]*w[1]-v[1]*w[0]))/6
        longest=max(sqrt(sum((P[i][d]-P[j][d])**2 for d in range(3)))
                    for i in range(4) for j in range(i+1,4))
        assert vol<=longest**3/8+1e-8

    # 欧拉公式、多面体基本计数，以及菱形十二面体的二部图阻碍。
    for V,E,F in [(4,6,4),(8,12,6),(6,12,8),
                  (20,30,12),(12,30,20),(14,24,12)]:
        assert V-E+F==2
    assert 8!=6
    # 挑战题9.8，地球两机场的平均球半径近似。
    phi1,lam1=map(radians,(41.2990946,2.0845072))
    phi2,lam2=map(radians,(45.5892374,-122.5938886))
    ang=acos(sin(phi1)*sin(phi2)+cos(phi1)*cos(phi2)*cos(lam1-lam2))
    assert abs(6371*ang-8904.13460768228)<1e-6
    # 9.7的最长棱m=1的正四面体，体积小于1/8。
    assert sqrt(2)/12 < 1/8
    print("ch09 math: 5000 projection/geometry/discrete checks OK")

def verify_source():
    chapters=[ROOT/"chapters"/p for p in CHAPTERS]
    figures=[ROOT/"figures"/p for p in FIGURES]
    assert all(p.is_file() for p in chapters+figures)
    body="\n".join(p.read_text(encoding="utf-8") for p in chapters)
    original_parts=["09-intro-classic.tex","09-world-maps.tex","09-euler.tex","09-spherical-pythagoras.tex","09-parallelogram.tex","09-loomis-whitney.tex","09-tetra-upper.tex","09-reverse-projection.tex","09-hamiltonian.tex"]
    markers=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",chapters[0].read_text(encoding="utf-8"))
    assert markers==original_parts,(markers,original_parts)
    full=body+"\n"+"\n".join(p.read_text(encoding="utf-8") for p in figures)
    section_titles=re.findall(r"\\section\{([^}]+)\}",body)
    assert len(section_titles)==10,section_titles
    challenges=[int(x) for x in re.findall(
      r"\\item\[\\textbf\{9\.(\d+)\.\}\]",body)]
    assert challenges==list(range(1,18)),challenges
    assert re.findall(r"\\tag\{9\.(\d+)\}",body)==["1","2"]
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",full)
    assert len(set(labels))==len(labels),"duplicate labels"
    assert set(refs).issubset(set(labels)),sorted(set(refs)-set(labels))
    for name in FIGURES:
        assert (r"\input{figures/"+name+"}") in body,name
    for env in ["figure","tikzpicture","equation","enumerate","quote",
                "proof","table","tabular","aligned"]:
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    assert "TODO" not in full and "<escape>" not in full and "**" not in body
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    for name in CHAPTERS:
        assert (r"\input{chapters/"+name+"}") in main,name
    print("ch09 source: 10 sections, 17 challenges, 2 equations, 10 figures OK")

if __name__=="__main__":
    verify_math()
    verify_source()
