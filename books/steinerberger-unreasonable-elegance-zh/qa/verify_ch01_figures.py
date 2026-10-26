#!/usr/bin/env python3
"""Exact mathematical reconstruction QA for the user-provided source Figs 1.2 (left) and 1.3.

Read-only standard-library source verification. Neither historical images nor TeX
build, rendering, publishing rights or all narrative fidelity are certified.
"""
from math import sqrt, pi, sin, hypot, cos, isclose
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def barrier_projection_test():
    # Unit square: top-left, bottom-left, bottom-right joined at P;
    # top-right joined to the center Q, which lies in the triangle
    # formed by the first three square corners.
    a = (3-sqrt(3))/6
    P = (a,a)
    Q = (0.5,0.5)
    A,B,C,D=(0,1),(0,0),(1,0),(1,1)
    dist=lambda v,w:hypot(v[0]-w[0],v[1]-w[1])
    length = sum(dist(v,w) for v,w in [(A,P),(B,P),(C,P),(D,Q)])
    exact = sqrt(2)+sqrt(3/2)
    assert isclose(length,exact,abs_tol=1e-13), (length,exact)
    assert a > 0 and a < .5
    # Sufficient geometric proof: connected tripod contains projections
    # between extrema of A, B, C. Q is in conv(A,B,C). Its joining segment
    # reaches D. Thus the union covers the projection of the unit square in
    # each direction, hence intersects every line that meets the square.
    assert isclose(Q[0]+Q[1],1)
    assert all(0<=v<=1 for v in Q)
    for j in range(720):
        theta = 2*pi*j/720
        u=(cos(theta),sin(theta))
        dot=lambda v:v[0]*u[0]+v[1]*u[1]
        segments=sorted((min(dot(v),dot(w)),max(dot(v),dot(w)))
                        for v,w in ((A,P),(B,P),(C,P),(D,Q)))
        low,high=segments[0]
        for x,y in segments[1:]:
            assert x<=high+1e-10, (j,segments)
            high=max(high,y)
        extremes=[dot(v) for v in (A,B,C,D)]
        assert low<=min(extremes)+1e-10
        assert high>=max(extremes)-1e-10

    tex=(ROOT/"figures/ch01-opaque-square.tex").read_text(encoding="utf-8")
    assert r"(3-sqrt(3))/6" in tex
    for fragment in ("(0,1)--(P)","(0,0)--(P)","(1,0)--(P)","(1,1)--(Q)"):
        assert fragment in tex
    return length


def harmonic_plot_test():
    n=50000
    data=(ROOT/"figures/ch01-sine-harmonic-50000.tex").read_text(encoding="utf-8")
    source=re.search(r"\\draw\[very thin,black\] plot coordinates \{([\s\S]+?)\};",data)
    assert source,"No numerical vector plot found"
    plotted=[(float(x),float(y)) for x,y in re.findall(r"\(([\d.]+),(-?[\d.]+)\)",source.group(1))]
    assert len(plotted)>=600,len(plotted)
    assert all(plotted[j][0]<=plotted[j+1][0] for j in range(len(plotted)-1))
    assert abs(plotted[0][0]-.1)<1e-7
    assert abs(plotted[-1][0]-.9)<1e-7
    # Plot ordinates are f(pi*t)-6. Check source-computable rational
    # coordinates, avoiding rounded x=1/3 in the LaTeX coordinate stream.
    by_t={round(t,7):y for t,y in plotted}
    for t in (.1,.125,.2,.25,.4,.5,.6,.75,.8,.875,.9):
        key=round(t,7)
        assert key in by_t,(t,key)
        x=pi*t
        calculated=sum(abs(sin(k*x))/k for k in range(1,n+1))-6
        assert abs(by_t[key]-calculated)<1e-4, (t,by_t[key],calculated)
    c1=(ROOT/"chapters/ch01.tex").read_text(encoding="utf-8")
    assert r"\input{figures/ch01-opaque-square.tex}" in c1
    assert r"\input{figures/ch01-sine-harmonic-50000.tex}" in c1
    assert "原书图 1.2 的图题" not in c1 and "原书图 1.3 的图题" not in c1
    assert r"\setcounter{figure}{1}" in c1  # reserve original Fig 1.1 label


if __name__=="__main__":
    print("Opaque barrier exact L=",barrier_projection_test())
    harmonic_plot_test()
    print("Chapter 1 source-grounded opaque geometry and 50000-harmonic vector plot: PASS")
