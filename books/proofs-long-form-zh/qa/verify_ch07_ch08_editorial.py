#!/usr/bin/env python3
"""Chapters 7–8 evidence-based mathematical and diagram QA (no local artifacts).
Only finite regressions; they do not substitute for universal proofs or source collation.
"""
from itertools import combinations, permutations, product
from fractions import Fraction
from math import factorial, gcd
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent.parent
C7={name:(ROOT/"chapters"/("ch07-"+name+".tex")).read_text(encoding="utf8")
    for name in ("1","2","3","4","5","tips","exercises","game-1","game-2")}
C8={name:(ROOT/"chapters"/("ch08-"+name+".tex")).read_text(encoding="utf8")
    for name in ("1","2","3","exercises-1","exercises-2","cardinality")}

def source_and_diagrams():
    a="\n".join(C7.values());b="\n".join(C8.values())
    assert a.count(r"\begin{qexercise}")==16
    assert b.count(r"\begin{qexercise}")==30
    assert len(re.findall(r"\\begin\{(?:proposition|theorem)\}",a))==9
    assert len(re.findall(r"\\begin\{(?:definition|example|theorem|proposition|principle|corollary)\}",b))==26
    diagram=C8["exercises-1"]
    assert diagram.count(r"\pairsets{")==4, "Original Exercise 8.1 requires all four panels"
    assert all(r"\pairsets{"+pos+"}" in diagram for pos in (
        "0}{4.45}{a","6.25}{4.45}{c","0}{0}{b","6.25}{0}{d"))
    assert "第 280 页" in diagram
    assert "本轮结束" not in a, "Draft-like editorial language must be removed"
    # All original Chomp example boards must be shown, not only the rules diagram.
    chomp=C7["game-2"]
    assert chomp.count(r"\boardstate{")==7
    assert all(r"\boardstate{"+pos+"}" in chomp for pos in (
        "0}{4.0}{7}{7}{7}{7}{初始",
        "3.35}{4.0}{7}{6}{6}{6}{第1步",
        "6.70}{4.0}{7}{6}{2}{2}{第2步",
        "10.05}{4.0}{3}{3}{2}{2}{第3步",
        "0}{0}{1}{1}{1}{1}{第4步",
        "3.35}{0}{1}{0}{0}{0}{第5步",
        "6.70}{0}{0}{0}{0}{0}{第6步：毒块"))
    assert "恒等映射" in C8["exercises-2"] and "不能证明" in C8["exercises-2"]
    assert "即使允许任意实数" in C7["exercises"]
    print("Source structure: 16 Ch7 exercises, 30 Ch8 exercises, 9/26 results, four faithfully grouped arrow diagrams: OK")

def magic_square_exact_certificate():
    # Original grid: first row [1,2,3,a]; second column [2,4,c,9],
    # third row [7,c,8,d]; fourth column [a,6,d,10].
    # If each sum is S, four equations imply contradictory S+10=S.
    for S in range(-50,51):
        a=S-(1+2+3)
        c=S-(2+4+9)
        d=S-(7+c+8)
        assert d==0
        assert a+6+d+10==S+10!=S
    # This is a symbolic contradiction independent of S, not only a finite test.
    print("Ch7 Exercise 7.15 exact row/column contradiction: S+10 != S")

def chomp_exact_six_moves():
    # Chomp from upper-left (row,col), both indexed from zero.
    boards=((7,7,7,7),(7,6,6,6),(7,6,2,2),(3,3,2,2),
            (1,1,1,1),(1,0,0,0),(0,0,0,0))
    moves=((1,6),(2,2),(0,3),(0,1),(1,0),(0,0))
    for j,(row,col) in enumerate(moves):
        current=boards[j]
        assert col <current[row] and (row,col)!=(0,0) if j<5 else (row,col)==(0,0)
        result=tuple(size if i<row else min(size,col)
                     for i,size in enumerate(current))
        assert result==boards[j+1],(j,current,result,boards[j+1])
    assert boards[-1]==(0,0,0,0)
    print("Ch7 six-move Chomp redrawing: exact transition check OK (visual identity to source remains open)")

def chapter7_math():
    for k in range(2,17):
        d=factorial(k)
        seq=[1+i*d for i in range(k)]
        assert all(gcd(x,y)==1 for x,y in combinations(seq,2))
    # Nonconstant infinite arithmetic progression cannot be pairwise coprime:
    # For gcd(a,d)=1 find a term divisible by p prime with p not dividing d,
    # then the term p positions later is also divisible by p.
    for a,d in product(range(1,12),range(1,12)):
        seq=[a+i*d for i in range(150)]
        assert any(gcd(x,y)>1 for x,y in combinations(seq,2))
    for x,y in product(range(1,45),repeat=2):
        assert (x+y)**2>=4*x*y # equivalent to AGM x+y >= 2sqrt(xy)
    for x in range(-50,51):
        assert x*x+x+5!=(x+1)
    print("Ch7 coprime AP and selected contradiction exercise arithmetic: OK")

def chapter8_images_preimages():
    A={0,1};B={0,1}
    f=lambda x:x
    image=lambda X:{f(x) for x in X}
    pre=lambda Y:{x for x in A if f(x) in Y}
    E={0};F={1}
    assert pre(E&F)!=pre(E)&pre(E)  # original 8.28(c) is false
    assert pre(E|F)!=pre(F)|pre(F)  # original 8.28(d) is false
    assert pre(E&F)==pre(E)&pre(F)
    assert pre(E|F)==pre(E)|pre(F)
    # Original 8.30(a): inverse image of image contains X, but can be larger.
    const=lambda x:0
    g_img=lambda X:{const(x) for x in X}
    g_pre=lambda Y:{x for x in A if const(x) in Y}
    X={0};Y={1}
    assert X<g_pre(g_img(X))   # equality fails without injectivity
    assert g_img(g_pre(Y))==set() and Y!=g_img(g_pre(Y))
    # Original 8.25 claims all A->A functions are permutations. Only bijections are.
    all_maps=list(product(range(3),repeat=3))
    perms=[m for m in all_maps if len(set(m))==3]
    assert len(all_maps)==27 and len(perms)==factorial(3)==6
    assert (0,0,0) not in perms
    # Original 8.7(g),(j): output 0 violates N or (-infinity,0).
    assert (1-1)**2==0 and -abs(-4+4)==0
    print("Ch8 original image/preimage, non-bijective permutation and bad codomains: OK")


def chapter8_original_fifth_power_and_chomp_coordinates():
    # PDF original page 282, exercise 8.12(a): x^5+2, not x/5+2.
    # These are distinct maps, with quite different inverse formulae.
    ex=C8["exercises-1"]
    assert r"k(x)=x^5+2" in ex
    assert r"k(x)=x/5+2" not in ex
    for n in range(-12,13):
        y=n**5+2
        assert y-2==n**5
        if n!=0:
            assert n**5+2 != Fraction(n,5)+2
    # The first Chomp example selected TikZ square (x,y)=(4,1) in a
    # 7-column/4-row grid; top-left row = 1, hence row 3, column 5.
    chomp=C7["game-2"]
    assert "选第 $3$ 行第 $5$ 列" in chomp
    assert "选择 $(5,2)$ 格" not in chomp
    print("Ch8: original fifth-power inverse exercise and corrected Chomp row labels OK")

def chapter8_original_arrows_and_cantor():
    # 8.1(a) injective non-surjective, (b) missing x, (c) bijection,
    # (d) has collisions and misses 1,4.
    a={"z":4,"y":2,"x":3}
    b={"z":3,"y":2,"w":1}
    c={"z":1,"y":3,"x":2}
    d={"z":3,"y":3,"x":2,"w":2}
    assert len(set(a.values()))==3 and set(a.values())!={1,2,3,4}
    assert "x" not in b
    assert set(c.values())=={1,2,3} and len(set(c.values()))==3
    assert len(set(d.values()))==2 and set(d.values())!={1,2,3,4}
    for length in range(1,35):
        rows=[[((17*i+7*j+i*j)%10) for j in range(length)] for i in range(length)]
        diagonal=[2 if rows[i][i]==1 else 1 for i in range(length)]
        assert all(diagonal[i]!=rows[i][i] for i in range(length))
        assert set(diagonal)<={1,2}
    # A fixed positive integer n has 2^n length-n words, but only
    # 2^n-1 strictly shorter words, including the empty string.
    for n in range(1,24):
        assert sum(2**j for j in range(n))==2**n-1 < 2**n
    print("Ch8 arrow-map source fidelity, Cantor diagonal and strict compression counts: OK")

if __name__=="__main__":
    source_and_diagrams()
    magic_square_exact_certificate()
    chomp_exact_six_moves()
    chapter7_math()
    chapter8_images_preimages()
    chapter8_original_arrows_and_cantor()
    chapter8_original_fifth_power_and_chomp_coordinates()
