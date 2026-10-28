#!/usr/bin/env python3
"""挑战题解答第4—6章可复现数学及TeX静态核验。

范围：原PDF物理253—261页、印刷237—245页，共10+18+10=38道解答。
数值检验不是原书逐图验证，也不代表ElegantBook已整体编译。
"""
from __future__ import annotations
import math
import random
import re
from pathlib import Path
from merged_solutions import read_solution

ROOT=Path(__file__).resolve().parents[1]
CHAPTERS=(4,5,6)
FIGURES=[ROOT/"figures"/n for n in (
    "sol-s4-3.tex","sol-s5-1.tex","sol-s6-1.tex")]
PACKINGS={
 29:(4,[(5,2),(24,1)]),
 34:(6,[(26,2),(8,1)]),
 36:(4,[(4,2),(32,1)]),
 38:(4,[(1,3),(37,1)]),
 39:(9,[(1,6),(18,3),(1,2),(19,1)]),
 41:(6,[(25,2),(16,1)]),
 43:(4,[(3,2),(40,1)]),
 45:(8,[(1,6),(36,2),(8,1)]),
 46:(9,[(1,6),(18,3),(27,1)]),
}
def close(a,b,tol=1e-10):
    return math.isclose(a,b,rel_tol=tol,abs_tol=1e-8)

def verify_math():
    for num,(edge,cubes) in PACKINGS.items():
        assert sum(n for n,s in cubes)==num
        assert sum(n*s**3 for n,s in cubes)==edge**3
    assert close((2*math.sqrt(2)-math.sqrt(2)/3),5*math.sqrt(2)/3)
    assert close(8*0.5*(math.sqrt(2))**3,8*math.sqrt(2))
    assert 7>4*math.sqrt(3)
    assert close(16,9+2*(math.sqrt(7/2))**2) # 题5.13根号包含7/2。
    phi=(1+math.sqrt(5))/2
    volume_d=(7*phi+4)/2*(2/(phi*math.sqrt(3)))**3
    volume_i=5*phi**2/6*(2/math.sqrt(2+phi))**3
    assert close(volume_d,2.785163863122623)
    assert close(volume_i,2.536150710120410)
    assert volume_d>volume_i
    assert close(3-phi**2,phi**(-2))
    assert close((math.sqrt(2)/2)*math.sqrt(2),1)
    assert close(math.sqrt(2)/3,(math.sqrt(6)/18)*(2*math.sqrt(3)))
    rng=random.Random(406)
    for _ in range(2000):
        r=rng.uniform(.1,6)
        h=rng.uniform(.1,2*r)
        a2=r*r-(h/2)**2
        assert close(math.pi*(r*r-a2),math.pi*(h/2)**2)
        cap_radius2=2*r*h-h*h
        cap_volume=math.pi*h/6*(3*cap_radius2+h*h)
        assert close(cap_volume,math.pi*h*h/3*(3*r-h))
        n=rng.randrange(2,30)
        pts=[tuple(rng.uniform(-10,10) for _ in range(3))
             for _ in range(n)]
        center=[sum(p[j] for p in pts)/n for j in range(3)]
        variance=sum(sum((p[j]-center[j])**2 for j in range(3))
                     for p in pts)
        k=1e4
        rad2=(k*k-variance)/n
        assert rad2>0
        q=[center[0]+math.sqrt(rad2),center[1],center[2]]
        assert close(sum(sum((q[j]-p[j])**2 for j in range(3))
                         for p in pts),k*k)
    print("solutions 4–6 math: 9 volume count identities + 2000 geometry tests OK")

def verify_source():
    assert all(p.is_file() for p in FIGURES) and all((ROOT/"solutions"/f"solutions-{i:02d}.tex").is_file() for i in (1,6))
    bodies=[read_solution(ROOT,i) for i in CHAPTERS]
    labels=[]
    allsrc="\n".join(bodies+[p.read_text(encoding="utf8") for p in FIGURES])
    for chapter,body,number in zip((4,5,6),bodies,(10,18,10)):
        ids=[int(x) for x in re.findall(
            rf"\\noindent\\textbf\{{{chapter}\.(\d+)\.\}}",body)]
        assert ids==list(range(1,number+1)),(chapter,ids)
    for name in ("sol-s4-3.tex","sol-s5-1.tex","sol-s6-1.tex"):
        assert (r"\input{figures/"+name+"}") in allsrc,name
    labels=re.findall(r"\\label\{([^}]+)\}",allsrc)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",allsrc)
    assert len(labels)==len(set(labels))
    assert set(refs).issubset(set(labels))
    for env in ("figure","tikzpicture","enumerate","aligned","equation"):
        assert allsrc.count(r"\begin{"+env+"}") == allsrc.count(r"\end{"+env+"}"),env
    assert "TODO" not in allsrc and "<escape>" not in allsrc and "**" not in allsrc
    main=(ROOT/"main.tex").read_text(encoding="utf8")
    for i in (4,5,6):
        assert rf"\input{{solutions/solutions-{1 if i<=5 else 6:02d}.tex}}" in main
    print("solutions 4–6 TeX: 38 ordered answer IDs, diagrams, main inputs OK")

if __name__=="__main__":
    verify_math()
    verify_source()
