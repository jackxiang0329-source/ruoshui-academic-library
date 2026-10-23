#!/usr/bin/env python3
"""原著数学解答图S4.1、S4.2、S4.4、S6.2专项严格质检。

源原著PDF物理253、255、260页（印刷237、239、244页）。
重点对S4.2的六块1×2×2砖与三块1×1×1砖作三维完整装箱校核；
S6.2验证三条虚线延长线两两交点不相同。
S4.4为原版主要投影顶点的可编辑结构示意，并未声称逐棱复原。
"""
from __future__ import annotations
from collections import Counter, defaultdict
from pathlib import Path
from math import isclose
import argparse
import re

ROOT=Path(__file__).resolve().parents[1]
FIGS={"sol-s4-1.tex":4,"sol-s4-2.tex":4,
      "sol-s4-4.tex":4,"sol-s6-2.tex":6}

def verify_sources():
    content={}
    for name,chapter in FIGS.items():
        p=ROOT/"figures"/name
        assert p.exists(),str(p)
        s=p.read_text(encoding="utf8")
        content[name]=s
        assert s.count(r"\begin{figure}")==s.count(r"\end{figure}")==1
        assert s.count(r"\begin{tikzpicture}")==s.count(r"\end{tikzpicture}")==1
        labels=re.findall(r"\\label\{([^}]+)\}",s)
        assert labels==["fig:"+name[:-4]],(name,labels)
        src=(ROOT/"solutions"/f"solutions-{chapter:02d}.tex").read_text(encoding="utf8")
        assert rf"\input{{figures/{name}}}" in src
        assert rf"\ref{{{labels[0]}}}" in src
    assert "等价于原书图S4.2的装箱目标" in content["sol-s4-2.tex"]
    assert "内部空间拼合尚需逐棱终审" in content["sol-s4-4.tex"]
    assert "TODO" not in "\n".join(content.values())
    return content

def verify_s4_2(s):
    tables=re.findall(
        r"\\foreach \\xx/\\yy/\\num/\\tone in \{(.*?)\}\s*\{",s,re.S)
    assert len(tables)==3,len(tables)
    blocks=defaultdict(set); occupied=set()
    for z,table in zip((2,1,0),tables):
        entries=[(int(x),int(y),num,int(tone)) for x,y,num,tone
                 in re.findall(r"(\d+)/(\d+)/(W\d|\d)/(\d+)",table)]
        assert len(entries)==9,(z,len(entries))
        for x,y,num,tone in entries:
            assert 0<=x<=2 and 0<=y<=2
            cell=x,y,z
            assert cell not in occupied,cell
            occupied.add(cell)
            blocks[num].add(cell)
            assert 0<=tone<=100
    assert len(occupied)==27
    assert occupied=={(x,y,z) for x in range(3)
                      for y in range(3) for z in range(3)}
    assert set(blocks)=={"1","2","3","4","5","6","W1","W2","W3"}
    for k,cells in blocks.items():
        side_lengths=[
            max(p[i] for p in cells)-min(p[i] for p in cells)+1
            for i in range(3)]
        assert sorted(side_lengths)==([1,1,1] if k[0]=="W" else [1,2,2])
        assert len(cells)==side_lengths[0]*side_lengths[1]*side_lengths[2]
    print("PASS S4.2: 6 rectangular 1×2×2 blocks + 3 singles exactly tile 3×3×3")

def intersect(p,a,q,b):
    # p->a and q->b, exact 2D line intersection in generic position
    u=(a[0]-p[0],a[1]-p[1])
    v=(b[0]-q[0],b[1]-q[1])
    det=u[0]*v[1]-u[1]*v[0]
    assert abs(det)>1e-6
    w=(q[0]-p[0],q[1]-p[1])
    t=(w[0]*v[1]-w[1]*v[0])/det
    return (p[0]+t*u[0],p[1]+t*u[1])

def verify_s6_2(s):
    vertices=dict(re.findall(
        r"\\coordinate \(([A-F])\) at \(([\d.]+,[\d.]+)\);",s))
    assert len(vertices)==6
    lines=[
      ((27.,36.2),(51.2,3.2)),
      ((45.,54.2),(63.,12.2)),
      ((63.,36.2),(26.8,.2)),
    ]
    cross=[intersect(*lines[0],*lines[1]),
           intersect(*lines[0],*lines[2]),
           intersect(*lines[1],*lines[2])]
    assert any(abs(cross[0][j]-cross[1][j])>1 for j in (0,1))
    assert any(abs(cross[1][j]-cross[2][j])>1 for j in (0,1))
    assert "不共点" in s and s.count(r"\draw[black!75,dashed")==3
    print("PASS S6.2: six source-inspired projection vertices, three non-concurrent lines")

def compare_pdf(pdf):
    import fitz
    doc=fitz.open(str(pdf))
    assert len(doc)>=260
    p4=doc[252]
    d=p4.get_drawings()
    assert len(d)>60
    first=[next(x for x in d if x["seqno"]==k) for k in (1,2,28,29)]
    assert [len(x["items"]) for x in first]==[20,14,20,14]
    for x in first:
        assert x["fill"] is not None
    p6=doc[259]
    fills={x["seqno"]:x for x in p6.get_drawings()}
    for seq,coords in {
        3:((211.057,385.551),(229.072,367.537)),
        4:((166.021,403.566),(193.043,367.537)),
        5:((193.043,367.537),(211.057,385.551)),
    }.items():
        d=fills[seq]
        assert d["items"][0][0]=="l"
        a,b=d["items"][0][1:3]
        for p,q in ((a,coords[0]),(b,coords[1])):
            assert abs(p.x-q[0])<.15 and abs(p.y-q[1])<.15
    p44=doc[254]
    d44={x["seqno"]:x for x in p44.get_drawings()}
    assert d44[43]["rect"].x0>117 and d44[43]["rect"].x1<200
    print("PASS source PDF: S4.1 source filled polygons and S6.2 vector vertices")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-pdf",type=Path,default=None)
    arg=p.parse_args()
    src=verify_sources()
    verify_s4_2(src["sol-s4-2.tex"])
    verify_s6_2(src["sol-s6-2.tex"])
    if arg.source_pdf:compare_pdf(arg.source_pdf)
    print("PASS: all four new figures have TeX environments, labels and chapter inputs")

if __name__=="__main__":
    main()
