#!/usr/bin/env python3
"""第6轮解答插图核验：原著S9.3/S9.4（PDF物理第267—268页）。

只读TikZ与题解文本并独立计算图论不变量。不会生成任何本地文件。
本脚本核查组合结构、题解引图和哈密顿回路；不能证明示意图的
边长使十二个五边形和两个六边形全部成为正多边形，
也不能代替完整XeLaTeX或印刷透视逐线验收。
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
from merged_solutions import read_solution
import argparse

ROOT=Path(__file__).resolve().parents[1]

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def graph(vertices,edges,cycle,edge_count,faces):
    vv=set(vertices)
    ee={edge(*pair) for pair in edges}
    assert len(vv)==len(vertices)
    assert len(ee)==edge_count
    assert all(a in vv and b in vv for a,b in ee)
    assert len(cycle)==len(vv)+1 and cycle[0]==cycle[-1]
    assert len(set(cycle[:-1]))==len(vv) and set(cycle[:-1])==vv
    assert all(edge(a,b) in ee for a,b in zip(cycle,cycle[1:]))
    assert len(vv)-len(ee)+faces==2
    return ee

def check_s93():
    top=[f"T{i}" for i in range(6)]
    bot=[f"B{i}" for i in range(6)]
    ring=[f"E{i}" for i in range(12)]
    polygons=[top,bot]
    for i in range(6):
        j=(i+1)%6
        polygons.append([top[i],ring[2*i],ring[(2*i+1)%12],
                         ring[(2*i+2)%12],top[j]])
        polygons.append([bot[i],ring[(2*i+1)%12],ring[(2*i+2)%12],
                         ring[(2*i+3)%12],bot[j]])
    incidence=Counter()
    for face in polygons:
        for u,v in zip(face,face[1:]+face[:1]):
            incidence[edge(u,v)]+=1
    assert len(top+bot+ring)==24
    assert len(polygons)==14
    assert len(incidence)==36 and set(incidence.values())=={2}
    assert Counter(map(len,polygons))=={5:12,6:2}
    assert 24-36+14==2
    print("PASS S9.3: 24 vertices, 36 edges, 12 pentagons, 2 hexagons; each edge lies on 2 faces")

def check_s94():
    vs="A B C D U V W X p q r s".split()
    es=[("A","B"),("B","C"),("C","D"),("D","A"),
        ("p","q"),("q","r"),("r","s"),("s","p")]
    es += [(a,b) for a,b in
       (("A","U"),("B","U"),("B","V"),("C","V"),("C","W"),
        ("D","W"),("D","X"),("A","X"),("U","p"),("U","q"),
        ("V","q"),("V","r"),("W","r"),("W","s"),("X","s"),("X","p"))]
    ham="A B C D W r V q U p s X A".split()
    edges=graph(vs,es,ham,24,14)
    assert all(sum(v in e for e in edges)==4 for v in vs)
    print("PASS S9.4(a): 12 vertices, 24 edges, all degree 4, valid Hamiltonian cycle")

    vs=[f"H{i}" for i in range(6)]
    vs += [f"U{i}" for i in range(3)]+[f"L{i}" for i in range(3)]
    es=[(f"H{i}",f"H{(i+1)%6}") for i in range(6)]
    es += [(f"U{i}",f"U{(i+1)%3}") for i in range(3)]
    es += [(f"L{i}",f"L{(i+1)%3}") for i in range(3)]
    es += [("U0","H0"),("U1","H2"),("U2","H4"),
           ("L0","H1"),("L1","H5"),("L2","H3")]
    ham="H0 H1 H2 H3 L2 L0 L1 H5 H4 U2 U1 U0 H0".split()
    edges=graph(vs,es,ham,18,8)
    assert all(sum(v in e for e in edges)==3 for v in vs)
    print("PASS S9.4(b): 12 vertices, 18 edges, all degree 3, valid Hamiltonian cycle")

def check_source():
    sol=read_solution(ROOT,9)
    for short,needle in [("sol-s9-3",r"(T\i)--(T\j)"),
                         ("sol-s9-4",r"(H0)--(H1)")]:
        code=(ROOT/"figures"/(short+".tex")).read_text(encoding="utf-8")
        assert code.count(r"\begin{figure}")==code.count(r"\end{figure}")==1
        assert code.count(r"\begin{tikzpicture}")==code.count(r"\end{tikzpicture}")==1
        label="fig:"+short
        assert code.count(r"\label{"+label+"}")==1
        assert needle in code
        assert sol.count(r"\input{figures/"+short+".tex}")==1
        assert sol.count(r"\ref{"+label+"}")==1
        assert "TODO" not in code
    fig=(ROOT/"figures/sol-s9-4.tex").read_text(encoding="utf-8")
    assert "(A)--(B)--(C)--(D)--(W)--(r)--(V)--(q)" in fig
    assert "(H0)--(H1)--(H2)--(H3)--(L2)--(L0)" in fig
    assert "F_5=12" in (ROOT/"figures/sol-s9-3.tex").read_text(encoding="utf-8")
    print("PASS source: S9.3/S9.4 figure, label, input and reference checks")

def source_pdf_check(path):
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError("Use PyMuPDF to check the English original") from exc
    with fitz.open(path) as pdf:
        assert len(pdf)>=268
        assert "Figure S9.3" in pdf[266].get_text()
        assert "Figure S9.4" in pdf[267].get_text()
    print("PASS original: Figure S9.3 on physical p267, S9.4 on p268")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--source-pdf",type=Path)
    args=ap.parse_args()
    check_s93()
    check_s94()
    check_source()
    if args.source_pdf:
        source_pdf_check(args.source_pdf)

if __name__=="__main__":
    main()
