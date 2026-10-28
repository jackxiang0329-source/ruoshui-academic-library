#!/usr/bin/env python3
"""第7章《迭代》数学和LaTeX静态核验。不能替代原书逐图质检/完整编译。"""
from __future__ import annotations
import math
import random
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CHAPTERS=["07-main.tex"]
FIGURES=[
"ch07-color-growth.tex","ch07-squared-rectangle.tex",
"ch07-decomposed-rectangle.tex","ch07-cube-descent.tex",
"ch07-menger-rule.tex","ch07-selfsimilar-tetra.tex",
"ch07-staircase.tex","ch07-schwarz-lantern.tex",
]
PACKING=[
(13,112,141),(14,70,75),(15,44,50),(16,74,140),(17,24,67),
(18,72,82),(19,53,86),(20,40,92),(21,52,65),(22,107,131),
(23,41,73),(26,49,56),(27,36,48),(28,55,123),(30,54,134),
(31,69,78),(33,46,60),(34,110,135),(35,62,127),(37,83,121),
(38,42,90),(45,68,85),(57,87,97),
]
TILES=[(0,0,9),(9,0,10),(19,0,14),(0,9,8),
       (8,9,1),(8,10,7),(15,10,4),(0,17,15),(15,14,18)]

def near(a,b,rel=1e-9):
    return math.isclose(a,b,rel_tol=rel,abs_tol=1e-8)

def verify_math():
    assert len(PACKING)==23
    dims=[n for cuboid in PACKING for n in cuboid]
    assert len(dims)==69 and len(set(dims))==69
    assert sum(a*b*c for a,b,c in PACKING)==147*157*175
    assert len(TILES)==9
    cells=set()
    for x,y,length in TILES:
        for i in range(x,x+length):
            for j in range(y,y+length):
                assert (i,j) not in cells, "overlapping perfect square tiles"
                cells.add((i,j))
    assert len(cells)==32*33
    for n in range(1,30):
        v=(20/27)**n
        area=2*(20/9)**n+4*(8/9)**n
        previous=2*(20/9)**(n-1)+4*(8/9)**(n-1)
        assert 0<v<1
        assert near(area,(20/9)*previous-(48/9)*(8/9)**(n-1))
    assert near(3*6*sum(.5**n for n in range(1,42)),18)
    assert near(3*4*sum(.25**n for n in range(1,42)),4)
    assert near(3*sum(.125**n for n in range(1,42)),3/7)
    assert [int((2*n-1)*(2*n*n-2*n+3)/3) for n in range(1,5)]==[1,7,25,63]
    rng=random.Random(707)
    for _ in range(1500):
        n=rng.randint(50,200)
        c=rng.uniform(.1,5)
        r=rng.uniform(.2,8)
        h=rng.uniform(.2,12)
        m=c*n*n
        exact=2*r*n*math.sin(math.pi/n)*math.sqrt(
          h*h+4*(m*r)**2*math.sin(math.pi/(2*n))**4)
        expanded=2*m*n*r*math.sin(math.pi/n)*math.sqrt(
          (h/m)**2+4*r*r*math.sin(math.pi/(2*n))**4)
        limit=2*math.pi*r*math.sqrt(h*h+c*c*r*r*math.pi**4/4)
        assert near(exact,expanded)
        assert abs(exact/limit-1)<.006
        assert limit>2*math.pi*r*h
    assert 6*8000+18084==66084  # 原书66048与分项相加不一致
    print("ch07 math: 1500 Schwarz tests, Menger, tiles, cuboids, series OK")

def verify_source():
    files=[ROOT/"chapters"/p for p in CHAPTERS]
    figs=[ROOT/"figures"/p for p in FIGURES]
    assert all(p.is_file() for p in files+figs)
    body="\n".join(p.read_text(encoding="utf-8") for p in files)
    original_parts=["07-intro-four-colors.tex","07-squared-cubed.tex","07-menger-fractals.tex","07-self-similarity.tex","07-schwarz-lantern.tex"]
    markers=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$",files[0].read_text(encoding="utf-8"))
    assert markers==original_parts,(markers,original_parts)
    full=body+"\n"+"\n".join(p.read_text(encoding="utf-8") for p in figs)
    assert body.count(r"\section{")==6
    assert re.findall(r"\\tag\{7\.(\d+)\}",body)==["1"]
    challenges=[int(x) for x in re.findall(
      r"\\item\[\\textbf\{7\.(\d+)\.\}\]",body)]
    assert challenges==list(range(1,10)),challenges
    labels=re.findall(r"\\label\{([^}]+)\}",full)
    refs=re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",full)
    assert len(labels)==len(set(labels)), "duplicate labels"
    assert set(refs).issubset(set(labels)),sorted(set(refs)-set(labels))
    for p in FIGURES:
        assert (r"\input{figures/"+p+"}") in body,p
    for env in ["figure","tikzpicture","equation","aligned","enumerate","quote","scope"]:
        assert full.count(r"\begin{"+env+"}")==full.count(r"\end{"+env+"}"),env
    assert "TODO" not in full and "<escape>" not in full
    print("ch07 LaTeX source structure: OK")

if __name__=="__main__":
    verify_math()
    verify_source()
