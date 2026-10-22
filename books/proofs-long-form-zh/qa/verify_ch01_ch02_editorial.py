#!/usr/bin/env python3
"""Editorial QA of original PDF mathematical claims in chapters 1 and 2.
Finite checks supplement, but do not replace, full proofs or source collation.
"""
from collections import defaultdict
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path

BOOK=Path(__file__).resolve().parent.parent

def domino_tilings(n):
    states={0:1}
    for row in range(n):
        nxt=defaultdict(int)
        for occupied,ways in states.items():
            def fill(col,mask,vertical):
                while col<n and mask & (1<<col):col+=1
                if col==n:
                    nxt[vertical]+=ways
                    return
                if col+1<n and not mask&(1<<(col+1)):
                    fill(col+1,mask|(3<<col),vertical)
                if row+1<n:
                    fill(col+1,mask|(1<<col),vertical|(1<<col))
            fill(0,occupied,0)
        states=nxt
    return states.get(0,0)

def first_chapter():
    assert (domino_tilings(2),domino_tilings(4),domino_tilings(8))==(2,36,12988816)
    color=lambda x,y:(x+y)%2
    remaining=[color(x,y) for x in range(8) for y in range(8)
               if (x,y) not in {(0,7),(7,0)}]
    assert sorted([remaining.count(0),remaining.count(1)])==[30,32]
    assert [1+comb(n,2)+comb(n,4) for n in range(1,7)]==[1,2,4,8,16,31]
    for n in range(1,8):
        for s in combinations(range(1,2*n+1),n+1):
            assert any(y%x==0 for x,y in combinations(s,2))
    for n in range(1,10):
        odd=range(1,3*n+1,2)
        for s in combinations(odd,n+1):
            assert any(y%x==0 for x,y in combinations(s,2))
    for s in combinations(range(10),7):
        assert any((x+y)%10==0 or (x-y)%10==0 for x,y in combinations(s,2))
    # Ex 1.23: suit, pair, triple, quadruple, full-house thresholds.
    assert (4*4+1,13+1,2*13+1,3*13+1,max(2*13,4+12)+1)==(17,14,27,40,27)
    m=((9,4,5),(10,3,-2),(6,9,7))
    totals=[sum(r) for r in m]+[sum(m[i][j] for i in range(3)) for j in range(3)]
    totals += [sum(m[i][i] for i in range(3)),sum(m[i][2-i] for i in range(3))]
    assert totals==[18,11,22,25,16,10,19,14] and len(set(totals))==8
    for n in (2,3):
        for a in product((-1,0,1),repeat=n*n):
            totals=[sum(a[i*n:(i+1)*n]) for i in range(n)]
            totals += [sum(a[i*n+j] for i in range(n)) for j in range(n)]
            totals += [sum(a[i*(n+1)] for i in range(n)),
                       sum(a[(i+1)*(n-1)] for i in range(n))]
            assert len(set(totals)) < 2*n+2
    # Original PDF pp. 15-16: hair-count pigeonhole example.
    # A qualitative "essentially everyone" is not a quantified population bound.
    hair_bins = 199999-50000+1
    assert hair_bins == 150000
    assert (300000-1)//hair_bins+1 == 2  # 300,000 do not force a triple.
    assert (300001-1)//hair_bins+1 == 3  # Sharp minimum.
    assert (380000-1)//hair_bins+1 == 3
    assert 380000-300001 == 79999  # Maximum exceptions permitted.
    # Ex 1.17 is literally false for 19 collinear interior points.
    pts=[(.1+.28*i,1) for i in range(19)]
    assert all(0<x<6 and 0<y<4 for x,y in pts)
    assert all((b[0]-a[0])*(c[1]-a[1])==(b[1]-a[1])*(c[0]-a[0])
               for a,b,c in combinations(pts,3))
    print("Ch1: 8x8 tilings, 31 regions, 28 problems, integer and geometry edge cases: PASS")

def second_chapter():
    for a in range(-50,51):
        for m in range(1,17):
            q,r=divmod(a,m)
            assert a==m*q+r and 0<=r<m
    for a,b,m in product(range(1,14),range(1,14),range(1,5)):
        assert gcd(m*a,m*b)==m*gcd(a,b)
    assert pow(3,302,28)==9
    for a,b,c in product(range(-12,13),repeat=3):
        if a*a+b*b==c*c:
            assert a%3==0 or b%3==0
    for n in range(1,70):
        assert (pow(4,n,3)-1)%3==0
    for p in (2,3,5,7,11,13,17,19,23,29):
        for a in range(-50,51):
            if a%p:assert pow(a,p-1,p)==1
    assert (2*0)==(1*0)==0 and (1%2)!=0
    print("Ch2: division, gcd, Fermat, 3^302, Pythagorean residues: PASS")

def source_checks():
    a=(BOOK/"chapters/ch01-exercises.tex").read_text()
    b=(BOOK/"chapters/ch02-exercises.tex").read_text()
    c=(BOOK/"chapters/ch02-3.tex").read_text()
    assert a.count(r"\begin{qexercise}")==28
    assert b.count(r"\begin{qexercise}")==30
    for phrase in ("原题严密性问题","四点的","拉姆齐理论导论","书名和作者后均有问号"):
        assert phrase in a,phrase
    assert r"换用\textbf{模 $4$}" in c
    hair=(BOOK/"chapters/ch01-2.tex").read_text()
    assert "严格计数所需的附加假设" in hair
    assert r"$300\\,001$" in hair and r"$79\\,999$" in hair
    assert "真实城市中的人数" in hair
    print("Ch1/Ch2 source fidelity annotations and exercise counts: PASS")

if __name__=="__main__":
    first_chapter()
    second_chapter()
    source_checks()
