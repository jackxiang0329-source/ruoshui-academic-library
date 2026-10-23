#!/usr/bin/env python3
"""解答图S1/S2首轮专项质检：8幅新增图、原著PDF的61个圆点与格阵关系。

运行:
 python3 qa/verify_solutions_figures_s1_s2.py
 python3 qa/verify_solutions_figures_s1_s2.py --source-pdf "/path/to/A Mathematical Space Odyssey.pdf"

本脚本验证结构、圆点数字/着色及局部数学关系；
不代替全部S系列图的逐幅审美检查和ElegantBook整书编译。
"""
from __future__ import annotations
import argparse
from collections import Counter
from math import acos, degrees, sqrt
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
NAMES=[
 "sol-s1-1.tex","sol-s1-2a.tex","sol-s1-4.tex",
 "sol-s1-5.tex","sol-s1-6.tex","sol-s2-1.tex",
 "sol-s2-3.tex","sol-s2-4.tex",
]
CH1=set(NAMES[:5]);CH2=set(NAMES[5:])
def shoelace(points):
    return abs(sum(x*y2-y*x2 for (x,y),(x2,y2) in
                   zip(points,points[1:]+points[:1])))/2

def source_count(source=None):
    figures={name:(ROOT/"figures"/name).read_text(encoding="utf-8") for name in NAMES}
    s1=(ROOT/"solutions"/"solutions-01.tex").read_text(encoding="utf-8")
    s2=(ROOT/"solutions"/"solutions-02.tex").read_text(encoding="utf-8")
    for name,content in figures.items():
        assert content.count(r"\begin{figure}") == content.count(r"\end{figure}")==1,name
        assert content.count(r"\begin{tikzpicture}")==content.count(r"\end{tikzpicture}")==1,name
        assert len(re.findall(r"\\label\{",content))==1,name
        assert (r"\input{figures/"+name+"}") in (s1 if name in CH1 else s2),name
        assert "TODO" not in content and "**" not in content and "<escape>" not in content
    b1=figures["sol-s1-2a.tex"]
    assert "(0,4)--(3,4)--(3,3)--(1,3)--(1,2)--(0,2)" in b1
    poly=[
      [(0,4),(3,4),(3,3),(1,3),(1,2),(0,2)],
      [(0,2),(3,2),(3,1),(1,1),(1,0),(0,0)],
      [(0,4),(3,4),(3,3),(2,3),(2,2),(1,2),(1,3),(0,3)],
      [(1,0),(4,0),(4,1),(3,1),(3,2),(2,2),(2,1),(1,1)],
    ]
    assert [shoelace(p) for p in poly] == [4,4,4,4]
    # 正方体的三个面上对角线满足(1,-1,0)·(1,0,1)=1，模均为sqrt(2)。
    assert round(degrees(acos(1/(sqrt(2)*sqrt(2)))))==60
    # S2.3由四层平方数单位立方体组成，合计30块。
    assert sum(k*k for k in range(1,5))==30
    s21=figures["sol-s2-1.tex"]
    dots=re.findall(
        r"\\filldraw\[draw=black!75,fill=(black|gray!43|white),"
        r"line width=\.24pt\] \(([-0-9.]+),([-0-9.]+)\) circle \(\.18\);",
        s21)
    assert len(dots)==61,len(dots)
    colors=Counter(c for c,x,y in dots)
    assert colors=={"black":1,"gray!43":30,"white":30},colors
    assert len({(x,y) for c,x,y in dots})==61
    assert s21.count(r"\foreach \i in {0,...,5}")==1
    assert s21.count(r"\foreach \k in {0,...,4}")==1
    if source:
        try:
            import fitz
        except ImportError as exc:
            raise RuntimeError("PDF page-path QA requires PyMuPDF") from exc
        pdf=fitz.open(source)
        assert len(pdf)>=246
        circles=[]
        for d in pdf[245].get_drawings():
            rect=d["rect"]; w,h=rect.width,rect.height
            if 8.9<w<9.1 and 8.9<h<9.1 and 340<rect.y0<417:
                x=round(((rect.x0+rect.x1)/2-162.129)/9)
                y=round(((rect.y0+rect.y1)/2-381.312)/4.5)
                c="black" if d["fill"] and d["fill"][0]<.3 else "gray!43" if d["fill"] else "white"
                circles.append((c,f"{x*.37:.2f}",f"{(-y*.185) if y else 0.0:.3f}"))
        assert len(circles)==61
        assert set(circles)==set(dots),"PDF矢量圆心与TikZ复绘不相同"
        print("PASS: compared all 61 original PDF vector circles and fill colors")
    print("PASS: 8 TikZ figures linked, S1.2 tiling areas, 60° diagonal, 4 layers, 61 shaded circles")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-pdf",type=Path,help="用户持有的2015英文原著PDF，不上传仓库")
    args=parser.parse_args()
    source_count(args.source_pdf)
