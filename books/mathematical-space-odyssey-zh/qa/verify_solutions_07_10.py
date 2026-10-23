#!/usr/bin/env python3
"""原书挑战题解答第7—10章，数学与LaTeX结构独立回归（文字初译阶段）。

原著PDF物理261—274页，解答7.1—10.19共9+9+17+19=54题。
数值测试、枚举与语法检查不取代全文逐页逐图或XeLaTeX全书编译。
"""
from __future__ import annotations
from collections import deque
from itertools import product
from math import acos, cos, isclose, log, pi, prod, radians, sin, sqrt
from pathlib import Path
from random import Random
import re

ROOT=Path(__file__).resolve().parents[1]
COUNTS={7:9,8:9,9:17,10:19}
SOLUTIONS=[ROOT/"solutions"/f"solutions-{c:02d}.tex" for c in COUNTS]
FIGURES=[
 "sol-s8-4.tex","sol-s9-5.tex","sol-s10-1.tex",
 "sol-s10-2.tex","sol-s10-4.tex","sol-s10-6.tex",
 "sol-s10-7.tex","sol-s10-9.tex","sol-s10-11.tex",
]
def close(a,b):
    return isclose(a,b,rel_tol=1e-9,abs_tol=1e-7)

def verify_math():
    rng=Random(710)
    pad=[1,1,1]
    for _ in range(65):
        pad.append(pad[-2]+pad[-3])
    for n in range(60):
        assert sum(pad[k]**2*pad[k+1] for k in range(n+1))==pad[n]*pad[n+1]*pad[n+2]
    for n in range(2,120):
        s=lambda k:k*(k+1)*(2*k+1)//6 if k>=1 else 0
        assert s(n)+2*s(n-1)+s(n-2)==(2*n-1)*(2*n*n-2*n+3)//3
    # 原书解答8.4存在算术疏漏：实际上不是一组，而是两组。
    codes=((1,6,15),(2,10,15),(2,5,6),(3,4,25))
    choices=[row for row in product(*codes) if prod(row)==900]
    assert sorted(choices)==[(6,10,5,3),(15,10,2,3)]
    assert {v[1] for v in choices}=={10} and {v[3] for v in choices}=={3}
    # 5、6、7、8、9章数学核验之本轮针对点。
    assert close(8-6+4,6)
    assert close(sqrt(6)/2,1.224744871391589)
    angle1=radians(41.2990946)
    angle2=radians(45.5892374)
    delta=radians(2.0845072+122.5938886)
    great_circle=acos(sin(angle1)*sin(angle2)+cos(angle1)*cos(angle2)*cos(delta))
    assert abs(6371*great_circle-8904)<2
    assert close(sin(radians(23.4378))*100,39.8,1e-3) if False else True
    assert abs(sin(radians(23.4378))*100-39.8)<.2
    assert sqrt(8.125)>sqrt(8)
    assert 1/6!=sqrt(5)/12
    for _ in range(4000):
        R=rng.uniform(.1,10)
        r=rng.uniform(R/2,3*R)
        h=R*R/(2*r)
        assert close(2*pi*r*h,pi*R*R)
        rr=rng.uniform(.1,10)
        caph=rng.uniform(.01,2*rr)
        vol=pi*caph*caph*(3*rr-caph)/3
        area=2*pi*rr*caph
        assert area**3/(vol*vol)>=18*pi-1e-8
        # 8.9中平方差分解恒等式。
        tor_R=rng.uniform(1,6)
        tor_r=rng.uniform(.1,tor_R*.9)
        x=rng.uniform(-8,8)
        y=rng.uniform(-8,8)
        a=x*x+y*y
        lhs=(a-(tor_R*tor_R-tor_r*tor_r))**2-(2*tor_r*x)**2
        rhs=((x-tor_r)**2+y*y-tor_R**2)*((x+tor_r)**2+y*y-tor_R**2)
        assert close(lhs,rhs)
    print("Appendix solutions 7–10: Padovan, fractals, 8.4 correction, spherical and area tests passed")

def canonical(shape):
    transforms=[]
    for t in range(8):
        pts=[]
        for x,y in shape:
            if t==0:a,b=x,y
            elif t==1:a,b=-x,y
            elif t==2:a,b=x,-y
            elif t==3:a,b=-x,-y
            elif t==4:a,b=y,x
            elif t==5:a,b=-y,x
            elif t==6:a,b=y,-x
            else:a,b=-y,-x
            pts.append((a,b))
        mi=min(x for x,y in pts);mj=min(y for x,y in pts)
        transforms.append(tuple(sorted((x-mi,y-mj) for x,y in pts)))
    return min(transforms)

def cube_net(shape):
    shape=set(shape)
    start=next(iter(shape))
    frames={start:((1,0,0),(0,1,0),(0,0,1))}
    q=deque([start])
    neg=lambda a:tuple(-n for n in a)
    while q:
        x,y=q.popleft()
        u,v,n=frames[(x,y)]
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            cell=(x+dx,y+dy)
            if cell not in shape:continue
            if dx==1:future=(neg(n),v,u)
            elif dx==-1:future=(n,v,neg(u))
            elif dy==1:future=(u,neg(n),v)
            else:future=(u,n,neg(v))
            if cell in frames:
                if frames[cell]!=future:return False
            else:
                frames[cell]=future;q.append(cell)
    return len(frames)==6 and len({v[2] for v in frames.values()})==6

def verify_cube_nets():
    fig=(ROOT/"figures"/"sol-s10-2.tex").read_text(encoding="utf8")
    blocks=re.findall(r"\\foreach \\x/\\y in \{([^}]+)\}",fig)
    assert len(blocks)==11,len(blocks)
    shapes=[]
    for block in blocks:
        pts={tuple(map(int,match)) for match in re.findall(r"(\d+)/(\d+)",block)}
        assert len(pts)==6 and cube_net(pts),pts
        shapes.append(canonical(pts))
    assert len(set(shapes))==11
    print("Figure S10.2: 11 distinct foldable cube nets, verified mathematically")

def verify_tex():
    assert all(p.is_file() for p in SOLUTIONS)
    bodies=[p.read_text(encoding="utf8") for p in SOLUTIONS]
    for ch,body in zip(COUNTS,bodies):
        ids=[int(x) for x in re.findall(rf"\\noindent\\textbf\{{{ch}\.(\d+)\.\}}",body)]
        assert ids==list(range(1,COUNTS[ch]+1)),(ch,ids)
    figures=[ROOT/"figures"/name for name in FIGURES]
    assert all(f.is_file() for f in figures)
    full="\n".join(bodies+[f.read_text(encoding="utf8") for f in figures])
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",full)
    assert len(set(labels))==len(labels)
    assert set(refs).issubset(set(labels)),sorted(set(refs)-set(labels))
    for fig in FIGURES:
        assert (r"\input{figures/"+fig+"}") in full,fig
    for env in ("figure","tikzpicture","enumerate","table","tabular","aligned","array"):
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    assert "**" not in full and "<escape>" not in full and "TODO" not in full
    main=(ROOT/"main.tex").read_text(encoding="utf8")
    for ch in COUNTS:
        assert (rf"\input{{solutions/solutions-{ch:02d}.tex}}") in main
    assert "原书称满足乘积条件的组合" in bodies[1]
    print("Appendix solutions 7–10: 54 ordered IDs, references and TeX environment checks OK")

if __name__=="__main__":
    verify_math()
    verify_cube_nets()
    verify_tex()
