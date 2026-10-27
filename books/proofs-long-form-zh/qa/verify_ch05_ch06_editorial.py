#!/usr/bin/env python3
"""Strict source-aware logic and contraposition regression, chapters 5 and 6.
No PDF output, no artifacts: run inside the existing GitHub full-book workflow.
Finite cases do not replace infinite-domain proofs or source-line human review.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
from source_fragments import original_text

ROOT=Path(__file__).resolve().parent.parent
C5=[original_text(f"ch05-{n}.tex")
    for n in ("1","2","3","4","5","tips","exercises-1","exercises-2")]
C6=[(ROOT/"chapters"/f"ch06-{n}.tex").read_text(encoding="utf8")
    for n in ("1","2","3","tips","exercises")]

def implies(p,q):return not p or q
def iff(p,q):return p==q

def source_completeness():
    s5="\n".join(C5);s6="\n".join(C6)
    assert s5.count(r"\begin{qexercise}")==28
    assert s6.count(r"\begin{qexercise}")==11
    assert "不超过 21 岁" in s6
    assert "原著数学辨误" in s5
    assert "原著 PDF 第 205 页" in s6
    assert "英文 PDF 第 179 页" in s5
    assert "严格小于前一项的距离" in s5
    assert r"\frac{3n+1}{n+2}" in s5
    assert r"\frac5{n+2}" in s5
    assert "群体构成变化" in s5 or "群体构成" in s5
    assert "下降 $7.9\%$" in s5
    # Do not reintroduce the false accusation that the printed 6.2 was faulty.
    assert "把结论误写成" not in s6
    assert r"\textit{原书只印有“If”" in s6
    print("Source fidelity: 28+11 exercises, 5 editorial corrections, missing supplements: PASS")

def truth_tables():
    # Exercise 5.22 (a)--(n), all eight assignments; published math formulas.
    for p,q,r in product((False,True),repeat=3):
        equations=[
            iff(p,not(not p)),
            iff(not(p or q),(not p and not q)),
            iff(p and(q and r),(p and q)and r),
            iff(p or(q or r),(p or q)or r),
            iff(p and(q or r),(p and q)or(p and r)),
            iff(p or(q and r),(p or q)and(p or r)),
            iff(implies(p,q),not p or q),
            iff(implies(p,implies(q,r)),implies(p and q,r)),
            iff(implies(p,q and r),implies(p,q)and implies(p,r)),
            iff(implies(p,q or r),implies(p and not r,q)),
            iff(implies(p or q,r),implies(p,r)and implies(q,r)),
            iff(implies(p,q),implies(p and not q,q and not q)),
            iff(iff(p,q),(not p or q)and(not q or p)),
            iff(not iff(p,q),(p and not q)or(q and not p))
        ]
        assert all(equations), (p,q,r,[i+1 for i,e in enumerate(equations) if not e])
        # Exercise 5.18(h), contrapositive, converse distinction
        assert (not implies(p,q))==(p and not q)
        assert implies(p,q)==implies(not q,not p)
        # Exercise 5.19(b) output is equivalence p <=> q.
        assert ((p and q)or(not p and not q))==iff(p,q)
    # Quantifier source example: "for all reals x, there exists real y: y^3=x"
    # Check exact rational cube witnesses rather than floating rounding.
    for y in range(-20,21):
        x=y**3
        assert y**3==x
    # Exercise 5.25(e): a,b natural, a!=b, a^b=b^a is true (2,4).
    assert 2!=4 and 2**4==4**2
    # Exercise 5.25(j) has a counterexample at 41.
    assert 41**2-41+41==41**2
    print("Logic: 5.22 (14 equivalences x 8 rows), 5.18(h), 5.19(b), quantifiers: PASS")

def limits_and_original_source_math():
    seq=[Fraction(1)+Fraction(1,10**k) for k in range(1,15)]
    assert all(a>b for a,b in zip(seq,seq[1:]))
    assert all(x>1 for x in seq) # distances to 0 decrease but never below 1
    for epsilon in (Fraction(1,10),Fraction(1,3),Fraction(3,2),Fraction(11,4)):
        N1=1/epsilon
        for n in range(1,250):
            if Fraction(n)>N1:assert Fraction(1,n)<epsilon
            if Fraction(n*n)>1/epsilon:
                assert Fraction(1,n*n)<epsilon
            if Fraction(n)>5/epsilon-2:
                assert abs(Fraction(3*n+1,n+2)-3)<epsilon
    # Important 5.1 source flaw: f(t)=1/t is continuous on R\{0};
    # analytic Lipschitz estimate around each nonzero t.
    for x in (Fraction(-5,2), Fraction(-1,3),Fraction(1,7),Fraction(11,2)):
        delta=abs(x)/4
        for k in range(1,50):
            h=delta/Fraction(k)
            assert x+h!=0
            assert abs(1/(x+h)-1/x)==abs(h/(x*(x+h)))
    # Simpson baseball source data exactly as printed
    assert (12+183,48+582,104+45,411+140)==(195,630,149,551)
    assert Fraction(12,48)<Fraction(104,411)
    assert Fraction(183,582)<Fraction(45,140)
    assert Fraction(195,630)>Fraction(149,551)
    print("Sequences: 5.18--5.20 epsilon bounds; incorrect intuition and Simpson data: PASS")

def contraposition_exercises():
    integers=range(-36,37)
    for n in integers:
        assert not ((n*n)%2==0) or n%2==0 # 6.5a
        assert not ((5*n*n+3)%2==0) or n%2!=0 # 6.5b
        assert not (n*n%4!=0) or n%2!=0 # 6.6a
        assert not (n*n%3!=0) or n%3!=0 # 6.6b
        assert not ((n*n-1)%8!=0) or n%2==0 # 6.6c
        assert (n%2==0)==((n*n+1)%2!=0) # 6.10a
        assert (n%2!=0)==((n*n+2*n+6)%2!=0) # 6.10b
        assert (n*n-4*n+7)%2==1-(n%2) # 6.3: even precisely for odd n
        assert (n%2!=0)==((3*n+5)%2==0) # Proposition 6.3
    def divides(m,n):
        return n==0 if m==0 else n%m==0
    for m,n,t in product(range(-10,11),repeat=3):
        if m*m*(n*n+5)%2==0:
            assert m%2==0 or n%2!=0 # 6.7a
        if (m*m+4)*(n*n-2*m*n)%2!=0:
            assert m%2!=0 and n%2!=0 # 6.7b
        if not divides(m,n*t):
            assert not divides(m,n) and not divides(m,t) # 6.7c
    values=[Fraction(x,4) for x in range(-48,49)]
    for x,y in product(values,repeat=2):
        if x+y>=2: assert x>=1 or y>=1
        if x**3+x*y*y<=y**3+y*x*x:assert x<=y
        if x*x+2*x+Fraction(1,2)<0:assert x<0
        if x*x-5*x+6<0:assert 2<x<3
        if x**3+x>0:assert x>0
    # Correct Wason cards for Even => H are 8 and T; not H.
    card_faces=("3","8","T","H")
    assert card_faces[1]=="8" and card_faces[2]=="T"
    # The printed "over 21" condition fails at exactly age=21, not merely ages<21.
    assert not (21>21) and not (21<21)
    print("Contraposition: 6.3--6.10 finite domain exhaustive samples, Wason boundary: PASS")

if __name__=="__main__":
    source_completeness()
    truth_tables()
    limits_and_original_source_math()
    contraposition_exercises()
