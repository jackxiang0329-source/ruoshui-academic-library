#!/usr/bin/env python3
"""挑战题解答第1—3章（PDF物理243—252页）公式、题号、附图格网的可复现抽检。

仅说明源码完整性和部分数学恒等式；图S1.1至S3.1未全部复原，
不能据此声称原书插图、几何布局或XeLaTeX全书质量验收已经完成。
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import permutations, product
from math import pi, sqrt
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
SOLUTION_FILES=[ROOT/"solutions"/f"solutions-{i:02d}.tex" for i in (1,2,3)]
FIGURE=ROOT/"figures"/"sol-s1-2b.tex"

def verify_math():
    for n in range(1,101):
        assert sum((2*k-1)**2 for k in range(1,n+1)) == n*(2*n-1)*(2*n+1)//3
        assert 6*sum(k*k for k in range(1,n+1))==n*(n+1)*(2*n+1)
        assert 4*sum(k*k for k in range(1,n+1))== (2*n)*(2*n+1)*(2*n+2)//6
        assert (n-1)*n*(2*n-1)//6+n*(n+1)*(2*n+1)//6==n*(2*n*n+1)//3
        assert sum(k**3 for k in range(1,n+1)) == (n*(n+1)//2)**2
        c=n*n-n+2
        s=n*(n*n-3*n+8)//3
        assert s==2+sum(k*k-k+2 for k in range(1,n))
        if n>=2:
            p=n-1
            assert s-p*(p*p-3*p+8)//3==p*p-p+2
    phi=(1+sqrt(5))/2
    assert abs(phi**3-phi**(-3)-4)<1e-12
    assert abs((36**3)/pi-14851.1)<1  # 圆柱包裹最大体积近似值
    assert abs((3* (8*2*3*4*5**2)**(1/3))**3
               -27*8*2*3*4*5**2)<1e-8
    print("Solutions 1–3: 100 terms, combinatorial counts, golden ratio, AM–GM checks OK")

def normalize(coords):
    offsets=tuple(min(v[k] for v in coords) for k in range(3))
    return tuple(sorted(tuple(v[k]-offsets[k] for k in range(3)) for v in coords))

def verify_tiling():
    figure=FIGURE.read_text(encoding="utf8")
    grids=re.findall(r"\\foreach \\column/\\row/\\tileId in \{(.*?)\}",
                     figure,flags=re.S)
    assert len(grids)==2
    shapes=defaultdict(set)
    for z,grid in enumerate(grids):
        cells=[tuple(map(int,p)) for p in re.findall(r"(\d+)/(\d+)/(\d+)",grid)]
        assert len(cells)==16,len(cells)
        assert {(x,y) for x,y,_ in cells}==set(product(range(4),repeat=2))
        for x,y,tile in cells:
            assert 1<=tile<=8
            shapes[tile].add((x,y,z))
    assert len(shapes)==8 and all(len(s)==4 for s in shapes.values())
    canonical=set()
    for permutation in permutations(range(3)):
        for signs in product((-1,1),repeat=3):
            canonical.add(normalize({
                tuple(signs[i]*v[permutation[i]] for i in range(3))
                for v in shapes[1]
            }))
    assert all(normalize(v) in canonical for v in shapes.values())
    print("Original Figure S1.2(b): all 32 cells; eight congruent four-cube tiles OK")

def verify_tex():
    assert all(p.exists() for p in SOLUTION_FILES+[FIGURE])
    contents=[p.read_text(encoding="utf8") for p in SOLUTION_FILES]
    for chapter,text in enumerate(contents,start=1):
        ids=[int(x) for x in re.findall(
            rf"\\noindent\\textbf\{{{chapter}\.(\d+)\.\}}",text)]
        expected=list(range(1,{1:12,2:14,3:14}[chapter]))
        assert ids==expected,(chapter,ids,expected)
    total="\n".join(contents+[FIGURE.read_text(encoding="utf8")])
    assert total.count(r"\begin{figure}")==total.count(r"\end{figure}")
    assert total.count(r"\begin{tikzpicture}")==total.count(r"\end{tikzpicture}")
    for env in ("aligned","enumerate","description"):
        assert total.count(r"\begin{"+env+"}")==total.count(r"\end{"+env+"}"),env
    assert "\\input{figures/sol-s1-2b.tex}" in contents[0]
    assert "**" not in total and "TODO" not in total
    main=(ROOT/"main.tex").read_text(encoding="utf8")
    for i in (1,2,3):
        assert rf"\input{{solutions/solutions-{i:02d}.tex}}" in main
    print("Original solutions 1–3: 11+13+13 problem numbers and source inputs OK")

if __name__=="__main__":
    verify_math()
    verify_tiling()
    verify_tex()
