#!/usr/bin/env python3
"""解答插图严格质检第2轮：S1.3、S2.2、S2.5、S2.6、S3.1。

选用原著PDF第245、247、248、250、252物理页的数学构型。
静态检查原图题号、TikZ配对；可选--source-pdf对S3.1的27个
原PDF矢量矩形进行逐项位置、尺寸、灰度比对。

S1.3和S2.5是原理/投影示意，不能以本测试替代严格的逐图终审。
"""
from __future__ import annotations

import argparse
from collections import Counter
from math import isclose, sqrt
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
FIGURES=["sol-s1-3.tex","sol-s2-2.tex","sol-s2-5.tex","sol-s2-6.tex","sol-s3-1.tex"]
PROBLEMS={1:["sol-s1-3.tex"],2:["sol-s2-2.tex","sol-s2-5.tex","sol-s2-6.tex"],
          3:["sol-s3-1.tex"]}
RECT_RE=re.compile(r"(\d+)/(\d+)/(\d+)/(\d+)/(\d+)")
SHADES={0.92:8,0.85:15,0.78:22}

def read_figures():
    data={f:(ROOT/"figures"/f).read_text(encoding="utf8") for f in FIGURES}
    for name,src in data.items():
        assert src.count(r"\begin{figure}")==src.count(r"\end{figure}")==1,name
        assert src.count(r"\begin{tikzpicture}")==src.count(r"\end{tikzpicture}")==1,name
        assert len(re.findall(r"\\label\{[^}]+\}",src))==1,name
        assert not re.search(r"TODO|<escape>|\*\*",src),name
    for chapter,names in PROBLEMS.items():
        source=(ROOT/"solutions"/f"solutions-{chapter:02d}.tex").read_text(encoding="utf8")
        for n in names:
            assert rf"\input{{figures/{n}}}" in source,(chapter,n)
            label=re.search(r"\\label\{([^}]+)\}",data[n]).group(1)
            assert rf"\ref{{{label}}}" in source,(chapter,label)
    return data

def s31_rectangles(source):
    blocks=re.findall(r"\\foreach \\a/\\b/\\w/\\h/\\tone in \{(.*?)\}\s*\{",source,re.S)
    assert len(blocks)==3,len(blocks)
    areas=[]
    for block in blocks:
        rects=[tuple(map(int,m)) for m in RECT_RE.findall(block)]
        assert len(rects)==9,len(rects)
        assert Counter(t for x,y,w,h,t in rects)=={8:3,15:3,22:3}
        occupied=set()
        for x,y,w,h,tone in rects:
            assert tone in (8,15,22) and w>0 and h>0
            assert 0<=x<x+w<=15 and 0<=y<y+h<=15
            cells={(i,j) for i in range(x,x+w) for j in range(y,y+h)}
            assert not occupied.intersection(cells),"overlapping brick rectangles"
            occupied.update(cells)
        assert len(occupied)==222, len(occupied)
        assert len({(i,j) for i in range(15) for j in range(15)}-occupied)==3
        areas.append(rects)
    return areas

def verify_pdf_original(pdf_path,drawn):
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError("Install PyMuPDF to compare the original PDF") from exc
    pdf=fitz.open(str(pdf_path))
    assert len(pdf)>=252
    page=pdf[251]
    origins=(69.487,169.542,269.601)
    unit=6.164
    for chapter,x0 in enumerate(origins):
        original=[]
        for drawing in page.get_drawings():
            rect=drawing["rect"]
            fill=drawing["fill"]
            if (fill and x0-.2<=rect.x0<x0+93
                and 179.5<=rect.y0<=272.2
                and rect.width>=20 and rect.height>=20):
                fields=tuple(round(a) for a in (
                    (rect.x0-x0)/unit,
                    (rect.y0-179.7)/unit,
                    rect.width/unit,rect.height/unit))
                tone=SHADES[round(fill[0],2)]
                original.append((*fields,tone))
        assert len(original)==9,(chapter,len(original))
        assert sorted(original)==sorted(drawn[chapter]),(chapter,original,drawn[chapter])
    print("PASS: original PDF 27 source vector rectangles verified, with dimensions/shades")

def verify_other_geometry(data):
    s22=data["sol-s2-2.tex"]
    block=re.search(
        r"\\foreach \\ii/\\jj/\\hh/\\hl/\\hd in \{(.*?)\}\s*\{",s22,re.S)
    assert block
    heights=[tuple(map(int,m)) for m in re.findall(
        r"(\d+)/(\d+)/(\d+)/(\d+)/(\d+)",block.group(1))]
    assert len(heights)==25 and len({(x,y) for x,y,h,l,d in heights})==25
    grid={(x,y):h for x,y,h,l,d in heights}
    assert sum(grid.values())==55   # 5²+4²+3²+2²+1²
    assert set(grid)=={(x,y) for x in range(5) for y in range(5)}
    for x,y,h,left,down in heights:
        assert grid.get((x-1,y),0)==left
        assert grid.get((x,y-1),0)==down
    assert Counter(grid.values())[5]==1

    s25=data["sol-s2-5.tex"]
    centers=re.search(r"\\foreach \\xx/\\yy in \{(.*?)\}\s*\{",s25,re.S)
    assert centers
    coords=[tuple(map(int,z)) for z in re.findall(r"(\d+)/(\d+)",centers.group(1))]
    assert len(coords)>=40 and len(set(coords))==len(coords)
    assert "近似复绘" in s25  # 不把视觉推测误写为原版精确构型

    s26=data["sol-s2-6.tex"]
    for angles in ("90,210,330","0,60,120,180,240,300","30,150,270"):
        assert rf"\foreach \ang in {{{angles}}}" in s26
    assert isclose(sqrt(1.16**2+1.63**2),2.0,rel_tol=0.002)
    assert "蓝色为中心球" in s26
    print("PASS: S2.2 25 columns/55 cubes; S2.5 visible centers; S2.6 6+3+3")

def run(pdf=None):
    data=read_figures()
    rectangles=s31_rectangles(data["sol-s3-1.tex"])
    verify_other_geometry(data)
    if pdf:
        verify_pdf_original(pdf,rectangles)
    print("PASS: 5 figure environments and chapter 1–3 answer references")
    print("PASS: S3.1 three source-shaped brick layers, 9 bricks and 3 gaps each")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source-pdf",type=Path,default=None,
                   help="用户持有的原著英文PDF（不会上传仓库）")
    args=p.parse_args()
    run(args.source_pdf)
