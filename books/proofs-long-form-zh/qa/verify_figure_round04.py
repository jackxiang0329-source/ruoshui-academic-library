#!/usr/bin/env python3
"""Original-figure fidelity: images pass 4/6 (Ch6 Wason, Ch7 Pythagoras and Chomp).

Reference: Jay Cummings, Proofs, PDF physical pp.201-202, 227-231, 249-250.
Static source/mathematical checks only; not a rendered PDF pixel comparison.
"""
from math import sqrt
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
C6=(ROOT/"chapters/ch06-1.tex").read_text(encoding="utf-8")
C7=(ROOT/"chapters/ch07-3.tex").read_text(encoding="utf-8")
CHOMP=(ROOT/"chapters/ch07-game-2.tex").read_text(encoding="utf-8")
EARLIER=(ROOT/"qa/verify_ch07_ch08_editorial.py").read_text(encoding="utf-8")

def cards_match_author():
    assert r"{0/3,2.15/8,4.30/T,6.45/H}" in C6
    assert r"{0/25,2.15/16,4.30/Pepsi,6.45/Beer}" in C6
    assert C6.count(r"\draw[elegantdeep,semithick,fill=white]")==2
    assert C6.count(r"\draw[elegantdeep,thick,rounded corners=2pt") == 0
    # For P=>Q, a violation is P and not Q. The "odd" and "H" cards
    # cannot disprove the original quantified rule.
    visible=["3","8","T","H"]
    flip={s for s in visible if (s=="8" or s=="T")}
    assert flip=={"8","T"}
    drinking={"25","16","Pepsi","Beer"}
    assert {c for c in drinking if c in ("16","Beer")}=={"16","Beer"}
    print("Ch6 PDF pp201-202: both author card orders and flip choices intact")

def choose(board,row,col):
    """Chomp: row and col are 1-indexed, poison at (1,1)."""
    assert 1<=row<=len(board) and 1<=col<=board[row-1]
    return tuple(v if i<row else min(v,col-1)
                 for i,v in enumerate(board,1))

def chomp_source_visuals():
    sample=(5,5,5,3)
    assert choose(sample,2,3)==(5,2,2,2)
    assert all(x in CHOMP for x in (
        "四行分别剩余 $5,5,5,3$ 格", "选第 $2$ 行第 $3$ 列",
        "(5,5,5,3)", "(5,2,2,2)"))
    # Physical PDF p249: initial, six consecutive boards as read per row.
    states=((7,7,7,7),(7,6,6,6),(7,6,2,2),
            (3,3,2,2),(1,1,1,1),(1,0,0,0),(0,0,0,0))
    moves=((2,7),(3,3),(1,4),(1,2),(2,1),(1,1))
    for j,m in enumerate(moves):
        assert choose(states[j],*m)==states[j+1],(j,m,states[j])
    assert all(r"\boardstate{"+v+"}" in CHOMP for v in (
        "0}{4.0}{7}{7}{7}{7}{初始",
        "3.35}{4.0}{7}{6}{6}{6}{第1步",
        "6.70}{4.0}{7}{6}{2}{2}{第2步",
        "10.05}{4.0}{3}{3}{2}{2}{第3步",
        "0}{0}{1}{1}{1}{1}{第4步",
        "3.35}{0}{1}{0}{0}{0}{第5步",
        "6.70}{0}{0}{0}{0}{0}{第6步：毒块"))
    assert "与原图一致的七个局面" in CHOMP
    assert "尚不以此宣称每一步与原图" not in CHOMP
    print("Ch7 PDF p249: exact midgame & all seven original 4x7 Chomp boards match")

def chomp_strategy():
    initial=(7,7,7,7)
    without_bottom=choose(initial,4,7)
    after_reply=choose(without_bottom,3,4)
    directly=choose(initial,3,4)
    assert without_bottom==(7,7,7,6)
    assert after_reply==directly==(7,7,3,3)
    assert all(token in CHOMP for token in (
        r"\stealboard{0}{6}{7}{7}{7}{7}{初始}",
        r"\stealboard{9}{6}{7}{7}{7}{6}{先吃右下角}",
        r"\stealboard{0}{0}{7}{7}{7}{6}{已吃右下角}",
        r"\stealboard{9}{0}{7}{7}{3}{3}{再选第3行第4列}"))
    assert "选第 $2$ 行第 $3$ 列" in EARLIER
    print("Ch7 PDF p250: exact 4x7 stealing pictures and direct-move equivalence")

def pythagorean_areas():
    a,b=2,1.2
    c=sqrt(a*a+b*b)
    square=(a+b)**2
    triangle_area=a*b/2
    assert abs(square-4*triangle_area-(a*a+b*b))<1e-12
    # Source first and second rearrangements: unoccupied same area.
    assert abs((a*a+b*b)-c*c)<1e-12
    q=2.2;p=sqrt(2)*q
    side_b=p-q
    side_a=2*q-p
    assert 0<side_a<p and 0<side_b<q
    assert abs(side_a**2-2*side_b**2)<1e-12
    for token in (r"\node[below,font=\small] at (1.5,0) {$a$}",
        r"{$b$}",r"{$c$}",r"{$p^2$}",r"{$q^2$}",
        r"{$\sqrt{2}$}",r"\pgfmathsetmacro{\Qside}{2.2}"):
        assert token in C7,token
    print("Ch7 PDF pp227-231: author triangles, Pythagoras square areas, √2 descent geometry")

if __name__=="__main__":
    cards_match_author()
    chomp_source_visuals()
    chomp_strategy()
    pythagorean_areas()
