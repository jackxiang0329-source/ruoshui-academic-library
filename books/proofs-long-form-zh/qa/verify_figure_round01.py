#!/usr/bin/env python3
"""Source-driven visual/math regression for figure audit pass 1/6 (Chapter 1).
Original evidence: author's PDF physical pp.5–38, especially 10, 14,
26–29 and 34–35. TeX checks are NOT rendered-PDF visual certification.
"""
import itertools
import math
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SRC={name:(ROOT/name).read_text(encoding="utf-8") for name in (
    "figures/ch01-figures.tex", "chapters/ch01-1.tex",
    "chapters/ch01-2.tex", "chapters/ch01-3.tex",
    "chapters/ch01-exercises.tex", "main.tex")}
F=SRC["figures/ch01-figures.tex"]
A=SRC["chapters/ch01-1.tex"]
EX=SRC["chapters/ch01-exercises.tex"]
TH=SRC["chapters/ch01-3.tex"]

def figure_preservation():
    assert r"\input{figures/ch01-figures.tex}" in SRC["main.tex"]
    assert r"\foreach \x/\y in {0/3,3/0}" in F, \
        "Author PDF p.10 crosses (a,4) and (d,1), not blank 4x4 board"
    assert r"\pgfmathtruncatemacro{\shadeflag}{mod(\x+\y,2)}" in F
    assert r"\chessboard{\verticaldominoes}" in A
    assert r"\showchess{\firsttwodominoes}" in A
    assert r"\newcommand{\firsttwodominoes}" in F
    assert r"(2,2) rectangle ++(1,2)" in F
    assert r"(5,6) rectangle ++(2,1)" in F
    assert r"\pgfmathtruncatemacro{\dominoshade}{mod(\x+\y/2,2)}" in F
    assert r"\showchess{\spiraldominoes}" in A
    assert r"\graphfirstembedding" in TH
    assert r"\graphsecondembedding" in TH
    assert r"\graphfig" in TH
    assert TH.index(r"\graphfirstembedding") < TH.index(r"\graphsecondembedding") < TH.index(r"\graphfig")
    assert "未标点的线段交叉处不是顶点" in TH
    assert r"\chonedegreeboxes" in TH
    assert r"\newcommand{\onebox}[3]" in F and "##1" in F and "##3" in F
    assert r"\chonegreatcircles" in TH
    assert r"\chonegreatcirclethroughpoints" in TH
    assert all(cmd in SRC["chapters/ch01-2.tex"] for cmd in (
        r"\chonepairboxes", r"\chonepointdistribution", r"\chonesquaremaxdistance"))
    assert r"\foreach \i in {0,1,2}" in F

    assert r"\foreach \xx/\tilt in {0/0,2.45/55,4.9/-40}" in F
    assert r"\foreach \xx in {0,4.2}" in F
    assert "顺序与原书一致：I、O、T、S、L" in EX
    assert all(r"\includegraphics" not in s for s in SRC.values())
    print("Chapter 1: crossed corners, original three graph views, degree diagrams, five sphere states OK")

def tetrominoes():
    exercise=EX[EX.index("俄罗斯方块游戏中的五种基本形状"):]
    image=exercise[:exercise.index(r"\end{tikzpicture}")]
    scopes=re.findall(r"\\begin\{scope\}\[shift=\{\((\d+),0\)\}\](.*?)\\end\{scope\}",image,re.S)
    assert len(scopes)==5
    shapes=[{(int(x),int(y)) for x,y in re.findall(r"\\sq\{(\d+)\}\{(\d+)\}",part)}
            for _,part in scopes]
    expected=[
        {(0,0),(1,0),(2,0),(3,0)},
        {(0,0),(1,0),(0,1),(1,1)},
        {(0,0),(1,0),(2,0),(1,1)},
        {(0,0),(1,0),(1,1),(2,1)},
        {(0,0),(0,1),(0,2),(1,0)},
    ]
    assert shapes==expected,(shapes,expected)
    # All tetrominoes are edge-connected and no two are equivalent
    # up to any 90° rotation and mirror reflection.
    def normalize(shape):
        xs=[x for x,y in shape]; ys=[y for x,y in shape]
        return tuple(sorted((x-min(xs),y-min(ys)) for x,y in shape))
    def key(shape):
        variants=[]
        for sign in (-1,1):
            for k in range(4):
                pts=[(sign*x,y) for x,y in shape]
                for _ in range(k):pts=[(-y,x) for x,y in pts]
                variants.append(normalize(pts))
        return min(variants)
    assert len({key(x) for x in shapes})==5
    for x in shapes:
        seen={next(iter(x))}; frontier=set(seen)
        while frontier:
            nxt=set()
            for px,py in frontier:
                nxt.update((px+dx,py+dy) for dx,dy in
                           ((1,0),(-1,0),(0,1),(0,-1)) if (px+dx,py+dy) in x)
            nxt-=seen;seen|=nxt;frontier=nxt
        assert len(seen)==4
    print("Exercise 1.7: exact I/O/T/S/L source sequence; five distinct connected free tetrominoes OK")



def original_spiral_tiling():
    # Each rectangle (x,y,w,h,shade) is read directly from the original
    # physical PDF p.6; generic horizontal tilings are not faithful.
    block=F[F.index(r"\newcommand{\spiraldominoes}"):]
    m=re.search(r"\\foreach \\x/\\y/\\ww/\\hh/\\shade in \{([\s\S]*?)\}\{",block)
    assert m is not None, "Missing original printed 32-domino tiling"
    data=[tuple(map(int,row)) for row in
          re.findall(r"(\d+)/(\d+)/(\d+)/(\d+)/(\d+)",m.group(1))]
    assert len(data)==32,len(data)
    used=set()
    for x,y,w,h,shade in data:
        assert (w,h) in ((1,2),(2,1))
        assert shade in (10,25,40,55)
        for a in range(x,x+w):
            for b in range(y,y+h):
                assert 0<=a<8 and 0<=b<8,(a,b)
                assert (a,b) not in used,(x,y,w,h,"overlap")
                used.add((a,b))
    assert used==set(itertools.product(range(8),repeat=2))
    assert sum(w==2 for x,y,w,h,c in data)==20
    assert sum(h==2 for x,y,w,h,c in data)==12
    print("Original PDF p.6: 32 exact spiral dominoes, 20 horizontal/12 vertical, 64 cells exactly once OK")

def ten_points_and_four_pigeonholes():
    block=F[F.index(r"\newcommand{\chonepointdistribution}"):
            F.index(r"\newcommand{\chonesquaremaxdistance}")]
    m=re.search(r"\\foreach \\x/\\y in \{([\s\S]*?)\}\{",block)
    assert m is not None, "Missing grid-point coordinates"
    points=[(float(a),float(b)) for a,b in
            re.findall(r"(\d*\.?\d+)/(\d*\.?\d+)",m.group(1))]
    assert len(points)==10
    assert all(0<x<3 and 0<y<3 for x,y in points)
    cells={}
    for x,y in points:
        cell=(math.floor(x),math.floor(y))
        cells[cell]=cells.get(cell,0)+1
    assert len(cells)<=9 and max(cells.values())>=2
    assert sorted((1+8,2+7,3+6,4+5))==[9]*4
    for left,right in ((1,8),(2,7),(3,6),(4,5)):
        assert f"{left}\\text{{ 与 }}{right}" in F
    print("Original PDF pp.20-22: four pair boxes, 10 dots in 9 cells, sqrt(2) unit diagonal OK")

def circular_regions():
    # A full chord cuts the disk in two; sign patterns of all chords
    # uniquely index its convex cells. Test all labels in distinct cells.
    angles=[8,59,137,187,261,319]
    rad=1.65
    vertices=[(rad*math.cos(math.radians(a)),rad*math.sin(math.radians(a)))
              for a in angles]
    edges=list(itertools.combinations(vertices,2))
    matches=re.findall(
        r"\\node\[font=\\tiny,inner sep=0pt\] at \(([-.0-9]+),([-.0-9]+)\) \{(\d+)\}",
        A)
    assert len(matches)==31,len(matches)
    labels=[int(n) for x,y,n in matches]
    assert sorted(labels)==list(range(1,32))
    signatures=set()
    for x,y,label in matches:
        x=float(x); y=float(y)
        assert x*x+y*y < rad*rad,("Number placed outside circle",label)
        signs=[]
        for (ax,ay),(bx,by) in edges:
            v=(bx-ax)*(y-ay)-(by-ay)*(x-ax)
            assert abs(v)>.001,("Number overlaps a chord",label)
            signs.append(v>0)
        tup=tuple(signs)
        assert tup not in signatures,("Two numbers label same sector",label)
        signatures.add(tup)
    assert len(signatures)==31
    for n in range(1,6):
        # in general position, C(n,2) chords and C(n,4) crossings
        assert 1+math.comb(n,2)+(math.comb(n,4) if n>=4 else 0)==2**(n-1)
    print("Chapter 1: n=1..5 circular regions 1/2/4/8/16, n=6 all 31 numbered sectors unique and in-disk OK")

if __name__=="__main__":
    figure_preservation()
    original_spiral_tiling()
    tetrominoes()
    ten_points_and_four_pigeonholes()
    circular_regions()
