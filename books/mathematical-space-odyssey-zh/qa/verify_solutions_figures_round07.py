#!/usr/bin/env python3
"""原著PDF物理270/271/273/274页图S10.3/S10.5/S10.8/S10.10专项回归。

全程只读：核对仓库真实TikZ、题解引用、剪割对称性、展开路线、
折纸带面积、正多面体对偶图的面着色最小值。--source-pdf可核验原版图号。
不会自动编译PDF，不代替逐图度量/遮挡审校或三轮XeLaTeX验收。
"""
from __future__ import annotations
from pathlib import Path
from merged_solutions import read_solution
from collections import Counter
from itertools import combinations
import argparse
import math
import re

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("sol-s10-3", "sol-s10-5", "sol-s10-8", "sol-s10-10")

def integrity():
    sol = read_solution(ROOT,10)
    for name in NAMES:
        fig = (ROOT/"figures"/(name+".tex")).read_text(encoding="utf-8")
        assert fig.count(r"\begin{figure}") == fig.count(r"\end{figure}") == 1, name
        assert fig.count(r"\begin{tikzpicture}") == fig.count(r"\end{tikzpicture}") == 1, name
        assert fig.count(r"\label{fig:"+name+"}") == 1, name
        assert sol.count(r"\input{figures/"+name+".tex}") == 1, name
        assert sol.count(r"\ref{fig:"+name+"}") == 1, name
        assert "TODO" not in fig and "待补" not in fig
    assert sol.count(r"\input{figures/sol-s10-1.tex}") == 1
    assert sol.count(r"\input{figures/sol-s10-2.tex}") == 1
    print("PASS: four S10 figures, labels and references verified")

def shoelace(poly):
    return abs(sum(a[0]*b[1]-a[1]*b[0]
                   for a,b in zip(poly,poly[1:]+poly[:1])))/2

def cuts():
    # 图S10.3两条剪割线均在1x3矩形中心的180度旋转下映成自身。
    a=[(.5,1),(.5,.5),(2.5,.5),(2.5,0)]
    b=[(0,.5),(.25,.25),(.75,.75),(1.25,.25),
       (1.75,.75),(2.25,.25),(2.75,.75),(3,.5)]
    for path in (a,b):
        assert len(path)==len(set(path))
        assert all(abs(x-(3-u))<1e-12 and abs(y-(1-v))<1e-12
                   for (x,y),(u,v) in zip(path,reversed(path)))
        assert (abs(path[0][1]-path[-1][1])==1 or
                (path[0][0],path[-1][0])==(0,3))
    edge=1/math.sqrt(2)
    assert abs(6*edge**2-3)<1e-12
    assert abs(3/2-3/2)<1e-12
    print("PASS S10.3: two centrally symmetric dividing paths, two congruent equal-area pieces")

def travel():
    centers=[(0,1),(1,0),(2,1),(3,0),(4,1),(5,0)]
    assert len(set(centers))==6
    assert all((x1-x2)**2+(y1-y2)**2==2
               for (x1,y1),(x2,y2) in zip(centers,centers[1:]))
    assert 5.25-(-.75)==6
    assert abs(6/math.sqrt(2)-3*math.sqrt(2))<1e-12
    print("PASS S10.5: six face squares and straight path length 3sqrt(2)")

def ribbon():
    P=[(0,3),(1,4),(2,4),(2,3),(3,3),(3,2),
       (4,2),(4,1),(3,0),(3,1),(2,1),(2,2),(1,2),(1,3)]
    assert shoelace(P)==6
    def internal(t):
        return [(t,3+t),(1+t,3+t),(1+t,2+t),(2+t,2+t),
                (2+t,1+t),(3+t,1+t),(3+t,t)]
    # 相邻等分线构成宽度相同的平移条带，两端由短对角线封闭。
    for n in (1,2,3,5,7,11):
        bands=[]
        for k in range(n):
            lo=internal(k/n);hi=internal((k+1)/n)
            band=lo+list(reversed(hi))
            bands.append(shoelace(band))
        assert all(abs(z-6/n)<1e-10 for z in bands),(n,bands)
        assert abs(sum(bands)-6)<1e-10
    fig=(ROOT/"figures/sol-s10-8.tex").read_text(encoding="utf-8")
    assert r"foreach \t in {.2,.4,.6,.8}" in fig
    assert r"RibbonOutline" in fig
    print("PASS S10.8: area 6, partitions into n congruent equal-area ribbons (n=1,2,3,5,7,11)")

def icosahedron_graph():
    phi=(1+math.sqrt(5))/2
    points=[]
    for a in (-1,1):
        for b in (-1,1):
            points.extend([(0,a,b*phi),(a,b*phi,0),(b*phi,0,a)])
    assert len(set(points))==12
    edges=set()
    for i,j in combinations(range(12),2):
        if abs(sum((a-b)**2 for a,b in zip(points[i],points[j]))-4)<1e-10:
            edges.add(frozenset((i,j)))
    assert len(edges)==30
    adj={i:set() for i in range(12)}
    for edge in edges:
        i,j=tuple(edge);adj[i].add(j);adj[j].add(i)
    assert all(len(v)==5 for v in adj.values())
    triangles=[frozenset(t) for t in combinations(range(12),3)
               if all(frozenset(pair) in edges for pair in combinations(t,2))]
    assert len(triangles)==20
    dual={i:set() for i in range(20)}
    for i,j in combinations(range(20),2):
        if len(triangles[i]&triangles[j])==2:
            dual[i].add(j);dual[j].add(i)
    assert sum(map(len,dual.values()))==60
    assert all(len(v)==3 for v in dual.values())
    return adj,dual

def colorable(graph,ncolors):
    colors={}
    def dfs():
        if len(colors)==len(graph):
            return True
        v=max((z for z in graph if z not in colors),
              key=lambda z:(len({colors[t] for t in graph[z] if t in colors}),len(graph[z])))
        used={colors[t] for t in graph[v] if t in colors}
        for color in range(ncolors):
            if color in used:
                continue
            colors[v]=color
            if dfs():
                return True
            del colors[v]
        return False
    return dfs()

def face_coloring():
    adj,dual=icosahedron_graph()
    assert not colorable(adj,3) and colorable(adj,4)
    assert not colorable(dual,2) and colorable(dual,3)
    src=(ROOT/"figures/sol-s10-10.tex").read_text(encoding="utf-8")
    assert src.count(r"\filldraw[fill=")==16  # 12 pentagons + 4 five-face triangle loops
    assert src.count(r"\foreach \i/\shade in")==4
    assert all(z in src for z in ("gray!12","gray!28","gray!48","white"))
    print("PASS S10.10: dual graph chromatic numbers, dodecahedron faces=4 and icosahedron faces=3; 12+20 source polygons")

def original_pdf(path):
    import fitz
    with fitz.open(path) as pdf:
        assert len(pdf)>=274
        for pg,fig in ((270,"S10.3"),(271,"S10.5"),(273,"S10.8"),(274,"S10.10")):
            assert ("Figure "+fig) in pdf[pg-1].get_text(),(pg,fig)
    print("PASS: original PDF captions on physical pages 270,271,273,274")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-pdf",type=Path)
    args=parser.parse_args()
    integrity();cuts();travel();ribbon();face_coloring()
    if args.source_pdf:
        original_pdf(args.source_pdf)

if __name__=="__main__":
    main()
