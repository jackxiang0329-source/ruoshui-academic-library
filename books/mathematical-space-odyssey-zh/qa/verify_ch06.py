#!/usr/bin/env python3
"""Chapter 6: independent numerical identities and LaTeX structure smoke QA.
This does not prove geometric assembly or replace figure-by-figure review.
"""
from __future__ import annotations

from math import acos, cos, isclose, pi, sin, sqrt
from pathlib import Path
from random import Random
import re

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ["06-main.tex"]
FIGURES = [
    "ch06-spherical-excess.tex",
    "ch06-circumsphere.tex",
    "ch06-spherometer.tex",
    "ch06-sphere-locus.tex",
    "ch06-rupert-square.tex",
]

def close(a: float,b: float) -> bool:
    return isclose(a,b,abs_tol=1e-9,rel_tol=5e-11)

def verify_math() -> None:
    rng=Random(606)
    delta=acos(1/3)
    D=6*delta
    T=4*(3*delta-pi)
    assert close(T,2*D-4*pi)
    assert 0<T<2*pi and 2*pi<D<3*pi
    for _ in range(5000):
        r=10**rng.uniform(-1,2)
        h=r*(2-sqrt(2))/2
        ball_cap=pi*h*h*(3*r-h)/3
        assert close(ball_cap,pi*r**3*(8-5*sqrt(2))/12)
        tricyl=2*sqrt(2)*r**3+6*(4/pi)*ball_cap
        assert close(tricyl,8*r**3*(2-sqrt(2)))
        theta=rng.uniform(.01,pi)
        assert close(2*r*r*theta,4*pi*r*r*theta/(2*pi))
        # Girard's formula: three right dihedral angles bound a spherical octant
        assert close(r*r*(3*pi/2-pi),4*pi*r*r/8)
        R=r+rng.uniform(.01,2*r)
        aperture=r*rng.uniform(.05,.95)
        x=R-sqrt(R*R-aperture*aperture)
        assert close(R,(x*x+aperture*aperture)/(2*x))
        halfdist=r
        qm=rng.uniform(.1,20)
        K2=2*(qm*qm+halfdist*halfdist)
        assert close(qm,sqrt((K2-2*halfdist*halfdist)/2))
        xquarter=.25
        assert close(2*(1-xquarter)**2,2*xquarter*xquarter+1)
        assert close(sqrt(2)*(1-xquarter),3*sqrt(2)/4)
    # Five length-4 tetrahedral edges and one length-7 edge are infeasible:
    # with the length-7 edge as base, the common radius-4 perpendicular
    # circles have radius sqrt(4^2-(7/2)^2), so opposite vertices
    # cannot be distance 4 apart.
    assert 2*sqrt(16-(7/2)**2)<4

def verify_source() -> None:
    ch=[ROOT/"chapters"/name for name in CHAPTERS]
    figs=[ROOT/"figures"/name for name in FIGURES]
    assert all(p.is_file() for p in ch+figs)
    text="\n".join(p.read_text(encoding="utf-8") for p in ch)
    expected_sources=["06-intro-skew-concurrent.tex","06-tricylinder.tex","06-spherical-triangles.tex","06-tetrahedron-angles.tex","06-circumsphere.tex","06-spherometer-locus-rupert.tex"]
    actual_sources=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",ch[0].read_text(encoding="utf-8"))
    assert actual_sources==expected_sources,(actual_sources,expected_sources)
    full=text+"\n"+"\n".join(p.read_text(encoding="utf-8") for p in figs)
    assert "\\chapter{相交}" in text
    assert len(re.findall(r"\\section\{",text))==10  # §§6.1—6.10
    assert re.findall(r"\\tag\{6\.(\d+)\}",text)==["1"]
    ids=[int(x) for x in re.findall(r"\\item\[\\textbf\{6\.(\d+)\.\}\]",text)]
    assert ids==list(range(1,11))
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",full)
    assert len(labels)==len(set(labels)), "duplicate label"
    assert set(refs).issubset(set(labels)), sorted(set(refs)-set(labels))
    for p in FIGURES:
        assert ("\\input{figures/"+p+"}") in text
    for env in ["equation","figure","tikzpicture","enumerate","aligned","quote"]:
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    assert "TODO" not in full and "<escape>" not in full

if __name__=="__main__":
    verify_math()
    verify_source()
    print("Chapter 6: 5000 parametric checks and TeX static checks OK")
