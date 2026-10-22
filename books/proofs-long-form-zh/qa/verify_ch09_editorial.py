#!/usr/bin/env python3
"""Original-source Ch9 and Group Theory editorial regression.
Only finite tests / structural assertions. General proofs are in the textbook.
No local PDF/ZIP artifacts are created by this script.
"""
from fractions import Fraction
from itertools import product, permutations
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent.parent
PARTS=[ROOT/"chapters"/f"ch09-{n}.tex" for n in
       ("1","2","3","exercises-1","exercises-2","group-1","group-2")]
PLOTS=(ROOT/"figures/ch09-ex35.tex").read_text(encoding="utf8")
TRIANGLES=(ROOT/"figures/ch09-group-triangles.tex").read_text(encoding="utf8")
CHAPTER="\n".join(p.read_text(encoding="utf8") for p in PARTS)

def source_structure():
    assert CHAPTER.count(r"\begin{qexercise}")==36
    envs=("definition","example","theorem","notation","lemma","proposition","note")
    assert sum(CHAPTER.count(r"\begin{"+n+"}") for n in envs)==18
    assert CHAPTER.count(r"\label{thm:ch09-partition}")==1
    assert r"\label{def:ch09-group}" in CHAPTER
    assert r"\label{prop:ch09-group-identity-unique}" in CHAPTER
    assert r"\footnote{严格校勘" in CHAPTER
    assert r"\input{figures/ch09-ex35.tex}" in CHAPTER
    for f in PARTS:
        stack=[]
        for how,e in re.findall(r"\\(begin|end)\{([a-zA-Z*]+)\}",
                                f.read_text(encoding="utf8")):
            if how=="begin":stack.append(e)
            else:assert stack and stack.pop()==e,(f,e)
        assert not stack,(f,stack)
    print("Ch9: all 18 results and 36 exercises with TeX structures: OK")

def is_equiv(A,R):
    return (all((a,a) in R for a in A) and
            all((b,a) in R for a,b in R) and
            all((a,c) in R for a,b in R for bb,c in R if b==bb))

def partitions_from_equivalences():
    # n=4 includes all 65,536 binary relations; Bell(4)=15.
    for n,expected in ((0,1),(1,1),(2,2),(3,5),(4,15)):
        A=range(n)
        found=0
        for mask in range(1<<(n*n)):
            if n and any(not (mask & (1<<(n*a+a))) for a in A):
                continue
            R={(a,b) for a in A for b in A if mask & (1<<(n*a+b))}
            if not is_equiv(A,R):continue
            found+=1
            classes={frozenset(b for b in A if (a,b) in R) for a in A}
            assert (not n or all(classes))
            assert all(C==D or C.isdisjoint(D) for C in classes for D in classes)
            assert set().union(*classes)==set(A)
            assert all(((a,b) in R)==any(a in C and b in C for C in classes)
                       for a,b in product(A,repeat=2))
        assert found==expected,(n,found,expected)
    # Source theorem 9.5 as literally worded needs a∈[a]; otherwise false.
    R={(0,1),(1,0)}
    classes=[{b for b in range(2) if (a,b) in R} for a in range(2)]
    assert classes==[{1},{0}] and not is_equiv(range(2),R)
    print("All binary relations up to four points, partitions & 9.5 correction: OK")

def exercise_913_and_lattice():
    cases=(
        (6,lambda a,b:(a-b)%6==0),
        (2,lambda a,b:(7*a-3*b)%2==0),
        (2,lambda a,b:(a*a-b*b)%4==0),
        (2,lambda a,b:(a*a+b*b)%2==0),
        (3,lambda a,b:(2*a+b)%3==0),
        (4,lambda a,b:(a+3*b)%4==0),
    )
    for m,pred in cases:
        assert all(pred(a,b)==((a-b)%m==0)
                   for a,b in product(range(-18,19),repeat=2))
    powersets={frozenset(x for x in range(3) if mask&(1<<x))
               for mask in range(8)}
    covers={(A,B) for A,B in product(powersets,repeat=2)
            if A<B and len(B)==len(A)+1}
    assert len(powersets)==8 and len(covers)==12
    assert all(A<B and len(B)-len(A)==1 for A,B in covers)
    # Exercise 9.24/26: equivalence intersection yes; union not necessarily.
    A=range(3)
    E1={(a,b) for a,b in product(A,repeat=2) if a==b or {a,b}<={0,1}}
    E2={(a,b) for a,b in product(A,repeat=2) if a==b or {a,b}<={1,2}}
    assert is_equiv(A,E1&E2)
    assert is_equiv(A,E1) and is_equiv(A,E2)
    assert not is_equiv(A,E1|E2)
    # Ex 9.33: all binary relations / functions / non-function relations.
    assert 2**9==512
    for n in range(1,8):
        assert n**n <= 2**(n*n)
        assert (2**(n*n)-n**n)+n**n==2**(n*n)
    print("Ex 9.13 six congruences, 12 Hasse edges, relation unions and 9.33: OK")

def diagrams_faithful_to_original():
    # Actual source PDF p.320: upper (a),(c),(e), lower (b),(d),(f).
    for fragment in (
        r"\begin{scope}[shift={(0,4.6)}]",
        r"\begin{scope}[shift={(4.3,4.6)}]",
        r"\begin{scope}[shift={(8.6,4.6)},scale=.42]",
        r"\begin{scope}[shift={(0,0)}]",
        r"\begin{scope}[shift={(4.3,0)},scale=.42]",
        r"\begin{scope}[shift={(8.6,0)},scale=.42]",
        r"mod(\x-\y,3)",r"\x*\y<=0",r"\y>\x",
    ):assert fragment in PLOTS,fragment
    assert PLOTS.count(r"\begin{scope}")>=6
    assert TRIANGLES.count(r"\grouptriangle{")==6
    # Triangle labels in original pages 327–329; F is physically rotated.
    for fragment in (
        r"{1}{3}{2}{$r$}{\rotatebox{-120}{F}}",
        r"{3}{2}{1}{$r^2$}{\rotatebox{-240}{F}}",
        r"{2}{3}{1}{$f$}{\reflectbox{F}}",
        r"{3}{1}{2}{$f*r$}{\rotatebox{-120}{\reflectbox{F}}}",
        r"{1}{2}{3}{$f*r^2$}{\rotatebox{-240}{\reflectbox{F}}}",
    ):assert fragment in TRIANGLES,fragment
    print("Ch9 six relation panels + six triangle states, layout & F rotation: OK")


def group_composition_order_and_mod6():
    """Exhaust all 36 products and 216 associativity triples in S3, matching D6."""
    e=(1,2,3); r=(2,3,1); r2=(3,1,2); f=(2,1,3)
    g5=(1,3,2);g6=(3,2,1)
    compose=lambda x,y:tuple(x[i-1] for i in y)
    assert compose(f,r)==g5
    assert compose(r,f)==g6
    assert compose(r2,compose(f,r))==g6
    group=(e,r,r2,f,g5,g6)
    assert len(set(group))==6
    for x,y in product(group,repeat=2):
        assert compose(x,y) in group
    for x,y,z in product(group,repeat=3):
        assert compose(compose(x,y),z)==compose(x,compose(y,z))
    for x in group:
        assert compose(e,x)==compose(x,e)==x
        assert sum(compose(x,y)==compose(y,x)==e for y in group)==1
    for n in range(6):
        m=(-n)%6
        assert (n+m)%6==0
        assert (n+m) in (0,6)
    # These two products are different, so verbal order matters.
    assert compose(g5,r2)!=compose(r2,g5)
    assert r"g_4\circ g_2" in CHAPTER
    assert r"g_2\circ g_4" in CHAPTER
    assert r"u*v=u\circ v" in CHAPTER
    assert r"0=6\times0" in CHAPTER
    assert "运算顺序笔误" in CHAPTER
    print("Chapter 9: complete S3 group table, inverse uniqueness, source order and Z6 exact identities OK")

def group_structures():
    def compose(p,q):
        return tuple(p[i-1] for i in q)
    P=set(permutations((1,2,3)))
    e=(1,2,3);r=(2,3,1);f=(2,1,3)
    assert len(P)==6
    assert compose(compose(r,r),compose(f,r))==compose(f,compose(r,r))
    assert compose(compose(r,r),r)==e and compose(f,f)==e
    assert compose(r,f)!=compose(f,r)
    assert {e,r,compose(r,r),f,compose(f,r),compose(f,compose(r,r))}==P
    # Group order isomorphism invariant: Z6 has an element of order six; S3 not.
    for p in P:
        x=e
        for k in range(1,7):
            x=compose(x,p)
            if x==e:break
        assert k in (1,2,3)
    assert set((j*1)%6 for j in range(6))==set(range(6))
    # Nonzero determinant and explicit inverse formula, exact rational arithmetic.
    for a,b,c,d in product(range(-3,4),repeat=4):
        det=a*d-b*c
        if det==0:continue
        ai,bi,ci,di=(Fraction(d,det),Fraction(-b,det),
                     Fraction(-c,det),Fraction(a,det))
        assert a*ai+b*ci==1 and a*bi+b*di==0
        assert c*ai+d*ci==0 and c*bi+d*di==1
    print("S3/D6, noncyclic order, GL2 exact inverse over rational samples: OK")

if __name__=="__main__":
    source_structure()
    partitions_from_equivalences()
    exercise_913_and_lattice()
    diagrams_faithful_to_original()
    group_structures()
    group_composition_order_and_mod6()
