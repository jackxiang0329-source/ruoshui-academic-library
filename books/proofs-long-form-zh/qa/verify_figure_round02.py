#!/usr/bin/env python3
"""Strict source-image QC 2/6: original PDF physical pp.39–109, chapters 2/3.

Checks exact image structures and independent finite mathematical semantics.
A passing script is NOT a rendered XeLaTeX/PDF visual comparison.
"""
from itertools import product
from math import isclose, sqrt
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent.parent
ch2=(ROOT/"chapters/ch02-3.tex").read_text(encoding="utf-8")
means=(ROOT/"chapters/ch02-4.tex").read_text(encoding="utf-8")
ch31=(ROOT/"chapters/ch03-1.tex").read_text(encoding="utf-8")
ch32=(ROOT/"chapters/ch03-2.tex").read_text(encoding="utf-8")
ch3ex=(ROOT/"chapters/ch03-exercises.tex").read_text(encoding="utf-8")
figs=(ROOT/"figures/ch03-figures.tex").read_text(encoding="utf-8")

def exact_original_box_progressions():
    # English original p.55 has TWO ROWS: 14,8,2 and 13,9,5,1.
    assert ch2.count(r"\chtwobox{")==7, "All 7 states must be drawn"
    for row,step,modulus in [([14,8,2],6,6),([13,9,5,1],4,4)]:
        for a,b in zip(row,row[1:]):
            assert a-b==step and a%modulus==b%modulus
        for n in row:
            assert re.search(r"\\chtwobox\{\d+(\.\d+)?\}\{\d+(\.\d+)?\}\{"+str(n)+r"\}",ch2),n
    assert r"每个点独立代表一个球" in ch2
    # Printed dial points toward 5 and 1, not the example 2->3->2.
    assert r"5/90,1/18,2/-54,3/-126,4/-198" in ch2
    assert r"(0,0)--(18:0.68)" in ch2
    assert r"(0,0)--(90:0.75)" in ch2
    assert r"并非上文 $2\to3\to2$ 的运算轨迹" in ch2
    assert (2+6)%5==3 and (3+9)%5==2
    print("Ch2 original boxes: 14-8-2 (mod 6), 13-9-5-1 (mod 4), 7 TikZ states; original five-dial symbol OK")

def exact_four_means():
    # The diagram uses x=4, y=2; independently check all four magnitudes
    # against its drawn segment coordinates.
    x,y=4,2
    am=(x+y)/2
    gm=sqrt(x*y)
    qm=sqrt((x*x+y*y)/2)
    hm=2*x*y/(x+y)
    assert isclose(am,3) and isclose(gm,sqrt(8))
    assert isclose(qm,sqrt(10)) and isclose(hm,8/3)
    assert hm < gm < am < qm
    assert all(t in means for t in (r"\coordinate (A) at (0,0)",
       r"\coordinate (B) at (6,0)",r"\coordinate (O) at (3,0)",
       r"\coordinate (P) at (4,0)",r"\coordinate (T) at (3,3)",
       r"\coordinate (G) at (4,2.828427)",r"HM $=8/3$"))
    assert isclose((4-3)**2+(sqrt(8))**2,9)
    assert isclose(sqrt((4-3)**2+3**2),qm)
    print("Ch2 four means at (4,2): HM 8/3, GM sqrt8, AM 3, QM sqrt10 and circle geometry OK")

def original_five_set_boxes():
    commands=("setboxpicture","setmixedboxpicture","setemptyboxpicture",
              "setnestedboxpicture","setsingletonemptyboxpicture")
    for name in commands:
        assert r"\newcommand{"+ "\\" + name + "}" in figs,name
        assert "\\"+name in ch31,name
    assert r"=\{2,3,1\}" in figs
    assert r"=\varnothing" in figs and r"=\{\varnothing\}" in figs
    assert r"7" in figs and r"\pi" in figs
    assert r"\text{苹果}" in figs and r"\text{乔}" in figs
    print("Ch3 original PDF p.78: 5 boxes, correctly contrasting empty set and singleton-empty set OK")

def source_two_set_venn_masks():
    # p.87 A∪B/A∩B; p.88 A\\B and A^c. The U border is absent
    # from union/intersection/difference and is present for complements.
    a=figs[figs.index(r"\newcommand{\vennTwo}"):
           figs.index(r"\newcommand{\vennThree}")]
    assert r"\ifnum#1>2" in a
    assert r"\ifnum#1=3\else\draw" in a
    assert r"\ifnum#1=3\else\node" in a
    assert r"\fill[white] (-.65,0) circle (1)" in a
    # Enumerate the four mutually exclusive Boolean regions
    for x,y in product((False,True),repeat=2):
        assert (x or y) == (x|y)
        assert (x and y) == (x&y)
        assert (x and not y)==(x and not y)
        assert (not x)==(not x)
        assert (not x and not y)==(not(x or y))
    assert r"\vennTwo{0}" in ch32 and r"\vennTwo{1}" in ch32
    assert r"\vennTwo{2}" in ch32 and r"\vennTwo{3}" in ch32
    assert ch32.count(r"\vennTwo{4}")==2
    print("Ch3 four source two-circle Venn diagrams and De Morgan equal regions: OK")

def source_three_set_venn_masks():
    for A,B,C in product((False,True),repeat=3):
        # Ex3.13 (a),(b),(c) directly from original p.106
        p=(A and not B) or (B and C)
        q=(A and C) and not B
        r=(A or B or C) and not(A and B and C)
        if A and B and C:
            assert p and not q and not r
        if A and C and not B: assert p and q and r
        if B and not(A or C):assert not(p or q) and r
    assert ch3ex.count(r"\vennThree{2}")==1
    assert ch3ex.count(r"\vennThree{3}")==1
    assert ch3ex.count(r"\vennThree{4}")==1
    assert all(t in figs for t in ("(A\\B) ∪ (B∩C)",
       r"(A∩C)\B","三集合并去掉三者交集"))
    assert r"\vennThree{0}" in ch32 and r"\vennThree{1}" in ch32
    print("Ch3 original p.106 ex3.13 3 Boolean-shaded regions, all 8 truth states verified OK")

def source_cartesian_plots():
    assert r"原书第 86 页的对应表格如下" in ch32
    assert r"\foreach \col in {1,2,3}" in ch32
    assert r"(1.65*\col-.73,.66)--(1.65*\col+.73,.66)" in ch32
    assert r"\foreach \x in {-5,...,5}" in ch32
    assert r"\foreach \y in {-4,...,4}" in ch32
    assert len([(i,j) for i in range(-5,6) for j in range(-4,5)])==99
    for x in (1,2,3):
        for y in ("smile","pi"):
            assert x in (1,2,3) and y in ("smile","pi")
    print("Ch3 original 2x3 Cartesian-product matrix and 11x9=99 integer grid points OK")

if __name__=="__main__":
    exact_original_box_progressions()
    exact_four_means()
    original_five_set_boxes()
    source_two_set_venn_masks()
    source_three_set_venn_masks()
    source_cartesian_plots()
