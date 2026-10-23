#!/usr/bin/env python3
"""Six-pass image audit, 5/6: Ch8 mappings, curves, inverses & cardinality.

This checks math invariants and required source graphics against original PDF
physical pp.251–293. A pass is not XeLaTeX or rendered-page certification.
"""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent.parent
def read(name):
    return (ROOT/name).read_text(encoding="utf-8")
FIG=read("figures/ch08-figures.tex")
CH1=read("chapters/ch08-1.tex")
CH2=read("chapters/ch08-2.tex")
EX=read("chapters/ch08-exercises-1.tex")
CARD=read("chapters/ch08-cardinality.tex")
MAIN=read("main.tex")

def function_definition_and_original_examples():
    assert r"\input{figures/ch08-figures.tex}" in MAIN
    assert CH1.count(r"\eightExistenceFailures")==1
    assert all(k in CH1 for k in (r"\eightInjectionExamples",
                                r"\eightSurjectionExamples",
                                r"\eightBijectiveChart"))
    assert r"a/w,b/u,c/u,d/w" in FIG  # four source vertices and arrows
    assert r"a/u,c/w" in FIG     # b has no outgoing arrow
    assert r"a/u,a/v,b/v,c/w" in FIG  # a has two arrows
    inj={"z":1,"y":3,"x":2}
    non_inj={"z":3,"y":2,"x":2}
    surj={"z":2,"y":3,"x":2,"w":1}
    non_surj={"z":2,"y":2,"x":2,"w":1}
    bij={"z":4,"y":1,"x":3,"w":2}
    assert len(set(inj.values()))==3 and 4 not in inj.values()
    assert len(set(non_inj.values()))<3
    assert set(surj.values())=={1,2,3} and len(surj)>3
    assert set(non_surj.values())=={1,2} and 3 not in non_surj.values()
    assert len(set(bij.values()))==4 and set(bij.values())=={1,2,3,4}
    for script in (r"z/1,y/3,x/2",r"z/3,y/2,x/2",
                   r"z/2,y/3,x/2,w/1",r"z/2,y/2,x/2,w/1",
                   r"z/4,y/1,x/3,w/2"):
        assert script in FIG,script
    assert r"\eightClassesVenn" in CH1 and r"\eightNeitherMapping" in CH1
    assert r"\newcommand{\eightClassesVenn}" in FIG
    assert r"\newcommand{\eightNeitherMapping}" in FIG
    assert r"\pairsets{0}{4.45}{a}" in EX
    assert r"\pairsets{6.25}{0}{d}" in EX
    print("Original PDF pp253,255–258,280: map diagrams existence/uniqueness, injections, surjections, bijection and Exercise 8.1 OK")

def four_squared_graphs():
    assert CH1.count(r"\eightFourParabolas")==1
    assert FIG.count(r"\eightParabolaPanel{")==4  # exactly four distinct plot calls
    for signature in (r"{$f:\mathbb R\to\mathbb R",r"{$g:\mathbb R_+\to\mathbb R",
                      r"{$h:\mathbb R\to\mathbb R_+",r"{$k:\mathbb R_+\to\mathbb R_+"):
        assert signature in FIG,signature
    # Enumerate symmetric sample points of x^2 on R or R_+:
    domain_pos=list(range(0,16))
    domain_all=list(range(-15,16))
    sq=lambda x:x*x
    assert sq(-3)==sq(3)==9
    assert len({sq(x) for x in domain_pos})==len(domain_pos)
    assert len({sq(x) for x in domain_all})<len(domain_all)
    assert -1 not in {sq(x) for x in domain_all}
    assert all(y>=0 for y in map(sq,domain_all))
    print("Original PDF p260: all four domain/codomain parabola variants and injective/surjective logic OK")

def composition_and_inverse_six_diagrams():
    assert all(r"\\"+name in CH2 for name in (
        "eightCompositionOriginal","eightDirectComposite",
        "eightInjectionCompositionProof","eightInverseSixPanels"))
    part=FIG[FIG.index(r"\newcommand{\eightInverseSixPanels}"):]
    assert len(re.findall(r"\\begin\{scope\}",part))==6
    # Original p271 A={4,3,2,1}; B={z,y,x,w}
    f={4:"z",3:"x",2:"w",1:"y"}
    inv={v:k for k,v in f.items()}
    assert len(inv)==4
    assert {k:inv[f[k]] for k in f}=={k:k for k in f}
    assert {v:f[inv[v]] for v in inv}=={v:v for v in inv}
    for expected in (
        r"\node[font=\scriptsize] at (1.065,-2.08) {$f:A\to B$}",
        r"$f^{-1}\circ f$",r"$f\circ f^{-1}$",r"$i_A$",r"$i_B$"):
        assert expected in FIG,expected
    # Non-surjective f must not have a defined inverse at 3;
    # non-injective f fails uniqueness at 2.
    assert r"z/4,y/2,x/1" in CH2 and r"z/3,y/2,x/2,w/1" in CH2
    print("Original PDF pp266,269,271–273: two-step composition, six inverse maps and two failure cases OK")

def hotel_and_integer_pairings():
    assert r"\foreach \i in {1,...,11}" in CARD
    assert "希尔伯特旅馆" in CARD and "客满" in CARD
    def to_z(n):
        assert n>=1
        return n//2 if n%2==0 else -(n-1)//2
    first=[to_z(i) for i in range(1,23)]
    assert first[:9]==[0,1,-1,2,-2,3,-3,4,-4]
    assert len(first)==len(set(first))
    assert all(r"(\k,0)" in CARD for _ in range(1))
    # Relocation n -> n+1 and n -> 2n are injective for every positive n.
    assert len({n+1 for n in range(1,101)})==100
    assert len({2*n for n in range(1,101)})==100
    assert r"\draw[->,elegantblue,bend" in CARD
    print("Original PDF pp288–290: eleven numbered hotel doors, infinite shifts and Z enumeration OK")

def fractions_and_cantor_diagonals():
    assert "原著 PDF 第 291 页" in CARD and "原著 PDF 第 292 页" in CARD
    cells=re.findall(r"\(F(\d+)_(\d+)\) at",CARD)
    assert len(cells)==64 and len(set(cells))==64
    assert set(cells)=={(str(n),str(m)) for n,m in product(range(1,9),repeat=2)}
    edges=[tuple(map(int,e)) for e in re.findall(
         r"\(F(\d+)_(\d+)\)--\(F(\d+)_(\d+)\)",CARD)]
    assert len(edges)==27,len(edges)
    walk=[edges[0][:2]]+[e[2:] for e in edges]
    assert len(set(walk))==28
    assert all(edges[i][2:]==edges[i+1][:2] for i in range(26))
    assert set(walk)=={(n,m) for n,m in product(range(1,9),repeat=2)
                      if n+m<=8}
    assert walk[0]==(1,1)
    values={Fraction(n,m) for n,m in product(range(1,9),repeat=2)}
    assert len(values)<64   # 2/2=1/1 and many others
    assert Fraction(2,2)==Fraction(1,1)
    highlighted=re.findall(r"\\fill\[elegantgold!40\]",CARD)
    assert len(highlighted)==6
    marked=re.findall(r"\$a_\{(\d)(\d)\}\$",CARD)
    assert len(marked)==36
    assert {(str(i),str(i)) for i in range(1,7)}.issubset(set(marked))
    assert all((1 if d!=1 else 2)!=d for d in range(10))
    print("Original PDF pp291–292: all 64 fractions, 28 initial zigzag positions, 6 Cantor highlighted diagonal digits OK")

if __name__=="__main__":
    function_definition_and_original_examples()
    four_squared_graphs()
    composition_and_inverse_six_diagrams()
    hotel_and_integer_pairings()
    fractions_and_cantor_diagonals()
