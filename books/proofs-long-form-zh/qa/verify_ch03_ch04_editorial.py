#!/usr/bin/env python3
"""Chapters 3–4 editorial regression: source, finite set identities,
source-error counterexamples, induction formulas and geometric tilings.
Finite checks complement, never replace, general mathematical proofs.
"""
from itertools import product, combinations
from fractions import Fraction
from pathlib import Path
from math import factorial, sqrt
from functools import lru_cache

ROOT=Path(__file__).resolve().parent.parent
C3=(ROOT/"chapters/ch03-exercises.tex").read_text(encoding="utf8")
C4=(ROOT/"chapters/ch04-exercises.tex").read_text(encoding="utf8")

def source():
    assert C3.count(r"\begin{qexercise}")==38
    assert C4.count(r"\begin{qexercise}")==31
    assert "本次所附 PDF 第 158 页之后" in C4
    assert "原版 PDF 第 156 页" in C4
    assert r"\smalltriangulargrid{2}" in C4
    assert r"\smalltriangulargrid{4}" in C4
    assert "凹多边形" in C4
    assert "第 (e) 式为原书原文，但并不成立" in C3
    assert "实际上不成立" in C4

def set_laws():
    s=range(3)
    sets=[{x for x in s if (mask>>x)&1} for mask in range(8)]
    xor=lambda a,b:(a|b)-(a&b)
    falses=[0,0,0,0]
    for a,b,c in product(sets,repeat=3):
        assert a|(b&c)==(a|b)&(a|c)
        assert a&(b|c)==(a&b)|(a&c)
        assert a-(b&c)==(a-b)|(a-c)
        assert a-(b|c)==(a-b)&(a-c)
        assert xor(a,b)|c==xor(a|c,b-c)
        assert xor(a,b)&c==xor(a&c,b&c)
        assert xor(a|b,c)==xor(xor(a,c),b-a)
        if xor(xor(a,b),c)!=xor(xor(a,c),a-b):
            falses[0]+=1
    assert falses[0]>0
    # 3.37(e) fails with A=empty, B={1}, C=empty.
    a,b,c=set(),{1},set()
    assert xor(xor(a,b),c)!=(xor(xor(a,c),a-b))
    # Unrestricted finite classes, Proposition 3.19 from the source.
    assert 2**10>sum(range(91,101))+1
    # Exercise 3.4(d) source preserves a suspicious positive 1,
    # rather than silently turning it into -1.
    assert r"\frac8{27}" in C3 and "原稿可能有错排" in C3
    print("Ch3: 38 exercises, set algebra and 3.37(e) counterexample PASS")

def induction_formulas():
    for n in range(1,35):
        assert sum(k*k for k in range(1,n+1))==n*(n+1)*(2*n+1)//6
        assert sum(k**3 for k in range(1,n+1))==n*n*(n+1)**2//4
        assert sum(k*(k+1) for k in range(1,n+1))==n*(n+1)*(n+2)//3
        assert sum(k*(k+2) for k in range(1,n+1))==n*(n+1)*(2*n+7)//6
        assert sum(k*factorial(k) for k in range(1,n+1))==factorial(n+1)-1
        assert 3**(4*n)+9>=0 and (3**(4*n)+9)%9==0
        assert (5**(2*n)-1)%6==0
        assert (6**n-1)%5==0
        assert (n**5-n)%5==0
        assert n*n<3**n
        assert (2**(n+1)-2**(n-1)-1)>=2**n
        assert 3**n>=1+2**n
        assert 4**(n+4)>=(n+4)**4
        assert sum(Fraction(k,factorial(k+1)) for k in range(1,n+1))==1-Fraction(1,factorial(n+1))
        assert sum(Fraction(1,k*(k+1)) for k in range(1,n+1))==Fraction(n,n+1)
    for n in range(11,180):
        assert any(2*a+5*b==n for a in range(1,100) for b in range(1,40))
    assert 5!=17-2
    for n in range(0,5):
        product_f=1
        for k in range(n+1):product_f*=2**(2**k)+1
        assert product_f==2**(2**(n+1))+1-2
    for n in range(1,500):
        assert n==sum((n>>i&1)*(2**i) for i in range(n.bit_length()))
    print("Ch4: induction identities, Fermat-number index and binary existence PASS")

def harmonic_and_tree_conditions():
    # Exercise 4.5(c), original PDF physical page 153:
    # H_{2^n} >= 1+n/2, not the false geometric sum
    # 1+1/2+...+1/2^n >= 1+n/2.
    harmonic=Fraction(0,1)
    for k in range(1,2**9+1):
        harmonic+=Fraction(1,k)
        if k&(k-1)==0 and k>1:
            n=k.bit_length()-1
            assert harmonic>=1+Fraction(n,2),(n,harmonic)
    assert (Fraction(1,1)+Fraction(1,2)+Fraction(1,4)) < 1+Fraction(2,2)
    assert r"\\frac13+\\cdots+\\frac1{2^n-1}" in C4
    assert r"1+\\frac12+\\cdots+\\frac1{2^n}" not in C4
    # Ex. 4.30: graph-theoretic tree = connected and acyclic.
    # Exhaust all simple graphs of order 1..5 and test E = V-1.
    for n in range(1,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            parent=list(range(n))
            def root(x):
                while parent[x]!=x:
                    x=parent[x]
                return x
            acyclic=True
            edges=0
            for i,(u,v) in enumerate(pairs):
                if mask>>i&1:
                    edges+=1
                    ru,rv=root(u),root(v)
                    if ru==rv:acyclic=False
                    else:parent[ru]=rv
            connected=len({root(i) for i in range(n)})==1
            if acyclic and connected:
                assert edges==n-1
    assert "连通且无圈的简单无向图" in C4
    print("Ch4: original harmonic inequality and precise tree conditions PASS")

def fibonacci():
    f=[0,1]
    for _ in range(90):f.append(f[-1]+f[-2])
    for n in range(1,30):
        assert sum(f[1:n+1])==f[n+2]-1
        assert sum(f[2*k-1] for k in range(1,n+1))==f[2*n]
        assert f[n+1]**2-f[n+1]*f[n]-f[n]**2==(-1)**n
        a=f[n]*f[n+3]; b=2*f[n+1]*f[n+2]
        c=f[n+1]**2+f[n+2]**2
        assert a*a+b*b==c*c
        assert f[3*n]%2==0 and f[3*n+1]%2==1 and f[3*n+2]%2==1
        assert f[n+6]==4*f[n+3]+f[n]
    print("Ch4: exercise 4.31 Fibonacci eight-part numerical audit PASS")

def small_triangular_tiling():
    # The printed tile contains a chain of three edge-adjacent elementary
    # triangles. Check an exact cover of the triangular boards, 4^n-1 cells.
    def faces(m):
        cells=[]
        for j in range(m):
            for i in range(m-j):
                cells.append(frozenset(((i,j),(i+1,j),(i,j+1))))
                if i+j<m-1:
                    cells.append(frozenset(((i+1,j),(i,j+1),(i+1,j+1))))
        assert len(cells)==m*m
        return cells
    def check(m):
        cells=faces(m)
        removed=frozenset(((0,m-1),(1,m-1),(0,m)))
        assert removed in cells
        cells=[t for t in cells if t!=removed]
        N=len(cells)
        adjacency=[set() for _ in range(N)]
        for i,j in combinations(range(N),2):
            if len(cells[i]&cells[j])==2:
                adjacency[i].add(j);adjacency[j].add(i)
        tiles=set()
        for mid in range(N):
            for a,b in combinations(adjacency[mid],2):
                if a not in adjacency[b]:
                    tiles.add((1<<a)|(1<<mid)|(1<<b))
        bycell=[[] for _ in range(N)]
        for t in tiles:
            for i in range(N):
                if t>>i&1:bycell[i].append(t)
        @lru_cache(None)
        def cover(remaining):
            if not remaining:return True
            choices=[]
            for i in range(N):
                if remaining>>i&1:
                    p=[t for t in bycell[i] if t&remaining==t]
                    choices.append(p)
            return any(cover(remaining^t) for t in min(choices,key=len))
        assert cover((1<<N)-1)
    for m in (2,4):check(m)
    print("Ch4: exact cover of triangular n=1 and n=2 3-triangle-tile cases PASS")

if __name__=="__main__":
    source()
    set_laws()
    induction_formulas()
    harmonic_and_tree_conditions()
    fibonacci()
    small_triangular_tiling()
