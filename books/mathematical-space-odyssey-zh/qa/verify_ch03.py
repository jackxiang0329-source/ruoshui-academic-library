#!/usr/bin/env python3
"""第3章数学回归。需要Python标准库；本脚本不代替原书逐图或出版级复核。"""
from __future__ import annotations

import math
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ["03-main.tex"]

def near(a, b, rel=1e-9):
    return math.isclose(a, b, rel_tol=rel, abs_tol=1e-8)

def check_math():
    rng = random.Random(3261)
    for _ in range(200):
        a, b, c = [10 ** rng.uniform(-1, 1) for _ in range(3)]
        L = (a+b+c)**3
        assert near(L, a**3+b**3+c**3+3*(a+b)*(b+c)*(a+c))
        assert a**3+b**3+c**3+1e-8 >= 3*a*b*c
        assert L <= 9*(a**3+b**3+c**3)+1e-7
        assert a*a+b*b+c*c+1e-8 >= a*b+b*c+c*a
        assert (a+b+c)**2+1e-8 >= 3*(a*b+b*c+c*a)
        assert (a+b+c)**2 <= 3*(a*a+b*b+c*c)+1e-7
        x, y, z = a, b, c
        V=x*y*z
        F=2*(x*y+y*z+x*z)
        E=4*(x+y+z)
        d=math.sqrt(x*x+y*y+z*z)
        assert 6*V**(2/3) <= F+1e-8 <= E*E/24+1e-8 <= 2*d*d+1e-7
        assert (x*y)**2+(y*z)**2+(x*z)**2+1e-7 >= math.sqrt(3)*V*d
        assert (x+y)*(y+z)*(z+x)+1e-7 >=8*x*y*z
        assert math.sqrt((x*x+y*y)*(y*y+z*z)*(x*x+z*z))+1e-8 >=2*math.sqrt(2)*V
        assert math.sqrt((x*x+y*y)*(y*y+z*z)*(x*x+z*z)) <= 2*math.sqrt(6)*d**3/9+1e-7
        means=[
          3*a*b*c/(a*b+b*c+a*c),
          (a*b*c)**(1/3), (a+b+c)/3,
          math.sqrt((a*a+b*b+c*c)/3),
          ((a**3+b**3+c**3)/3)**(1/3)
        ]
        assert all(u<=v+1e-9 for u,v in zip(means,means[1:]))
        assert (a*b)**2+(b*c)**2+(a*c)**2 <= d**4/3+1e-7
        assert 2*a**3+1 >= 3*a*a-1e-8
    assert 36**3//4==11664
    assert 22**3==10648 and 22*5==110
    assert 14*10*4==560
    assert near(9**3,27**2)
    assert 2*9**3==1458
    phi=(1+math.sqrt(5))/2
    assert near(phi**3-(1/phi)**3,4)
    assert near(math.pi*(2/3)*(1/math.sqrt(3))/3,
                2*math.pi*math.sqrt(3)/27)

def check_source():
    source="\n".join(
        (ROOT/"chapters"/name).read_text(encoding="utf-8") for name in CHAPTERS
    )
    old_parts=["03-representation.tex","03-inclusion.tex","03-optimization.tex","03-boxes.tex","03-means.tex"]
    boundary=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",(ROOT/"chapters"/CHAPTERS[0]).read_text(encoding="utf-8"))
    assert boundary==old_parts,(boundary,old_parts)
    for j in range(1,16):
        assert rf"\tag{{3.{j}}}" in source, f"missing eq (3.{j})"
    assert len(re.findall(r"\\item\[\\textbf\{3\.\d+\.\}\]",source))==13
    labs=re.findall(r"\\label\{([^}]+)\}",source)
    refs=re.findall(r"\\(?:eqref|ref)\{([^}]+)\}",source)
    assert len(labs)==len(set(labs))
    assert set(refs).issubset(set(labs))
    for env in ["equation","example","enumerate","aligned"]:
        assert source.count(r"\begin{"+env+"}")==source.count(r"\end{"+env+"}")
    assert "TODO" not in source and "<escape>" not in source

if __name__=="__main__":
    check_math()
    check_source()
    print("ch03 maths and source checks: OK")
