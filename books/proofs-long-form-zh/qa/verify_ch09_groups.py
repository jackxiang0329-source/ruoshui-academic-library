#!/usr/bin/env python3
"""Final section of Proofs: independent finite group-theory checks.
No bounded computation substitutes for general proofs or LaTeX visual review.
"""
from itertools import permutations, product
from pathlib import Path
from source_fragments import original_text, check_consolidated
import re

BASE = Path(__file__).resolve().parent.parent
SECTION = [BASE/"chapters"/"ch09-group-1.tex",
           BASE/"chapters"/"ch09-group-2.tex"]
FIGURE = BASE/"figures"/"ch09-group-triangles.tex"

def source_structure():
    combined=""
    for path in [*SECTION,FIGURE]:
        s=path.read_text(encoding="utf8") if path==FIGURE else original_text(path.name)
        combined+=s
        stack=[]
        for how,name in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}",s):
            if how=="begin":stack.append(name)
            else:assert stack and stack.pop()==name,(path,name)
        assert not stack,(path,stack)
    assert len(re.findall(r"\\begin\{definition\}",combined))==1
    assert len(re.findall(r"\\begin\{proposition\}",combined))==1
    assert r"\label{def:ch09-group}" in combined
    assert r"\label{prop:ch09-group-identity-unique}" in combined
    assert combined.count(r"\grouptriangle{")==6
    assert all(x in combined for x in ("\\mathrm{GL}_2",r"\mathbb Z_6",
        r"\circ",r"\underbrace"))
    main=(BASE/"main.tex").read_text(encoding="utf8")
    check_consolidated(9)
    assert main.count(r"\input{chapters/ch09.tex}") == 1
    assert r"\input{chapters/ch09-group-1.tex}" not in main
    assert r"\input{chapters/ch09-group-2.tex}" not in main
    print("Group source structure, labels and six TikZ triangles: OK")

def compose(p,q):
    """p after q: tuple of images of 1,2,3."""
    return tuple(p[i-1] for i in q)

def group_properties(elements,op,ident):
    E=set(elements)
    assert ident in E
    assert all(op(a,b) in E for a,b in product(E,repeat=2))
    assert all(op(a,ident)==a==op(ident,a) for a in E)
    assert all(any(op(a,b)==ident==op(b,a) for b in E) for a in E)
    assert all(op(op(a,b),c)==op(a,op(b,c))
               for a,b,c in product(E,repeat=3))
    assert len([e for e in E if all(op(a,e)==a==op(e,a) for a in E)])==1

def math_group_properties():
    Z6=tuple(range(6))
    group_properties(Z6,lambda a,b:(a+b)%6,0)
    assert {1,2,3,4,5,(6%6)} == set(Z6)
    G=list(permutations((1,2,3)))
    unit=(1,2,3);r=(2,3,1);f=(2,1,3)
    group_properties(G,compose,unit)
    g1=unit;g2=r;g3=compose(r,r);g4=f
    g5=(1,3,2);g6=(3,2,1)
    assert (g1,g2,g3,g4,g5,g6)==(
        unit,r,compose(r,r),f,compose(f,r),compose(f,compose(r,r)))
    assert compose(r,compose(r,r))==unit
    assert compose(f,f)==unit
    assert compose(compose(r,r),compose(f,r))==compose(f,compose(r,r))
    assert compose(compose(r,r),f)==compose(f,r)
    # D6 generators enumerate exactly six and cannot form cyclic group.
    assert len({unit,r,compose(r,r),f,compose(f,r),
                compose(f,compose(r,r))})==6
    for a in G:
        generated=set()
        v=unit
        for _ in range(1,7):
            v=compose(v,a)
            generated.add(v)
        assert len(generated)<6
    # Nonabelian: r f != f r; versus Z6 addition commutative.
    assert compose(r,f)!=compose(f,r)
    assert all((a+b)%6==(b+a)%6 for a,b in product(Z6,repeat=2))
    print("S3, D6, Z6 axioms, six-element correspondence, nonabelian: OK")

if __name__=="__main__":
    source_structure()
    math_group_properties()
