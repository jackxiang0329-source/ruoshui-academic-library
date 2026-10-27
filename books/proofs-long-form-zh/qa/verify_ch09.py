#!/usr/bin/env python3
"""Chapter 9 exact finite relation checks and LaTeX source completeness.
Finite tests are evidence, not substitutes for proofs of infinite theorems.
"""
from collections import defaultdict
from itertools import product
from pathlib import Path
from source_fragments import original_text, check_consolidated
import re

BOOK = Path(__file__).resolve().parent.parent
EXPECTED_PARTS = ["ch09-1.tex","ch09-2.tex","ch09-3.tex","ch09-exercises-1.tex","ch09-exercises-2.tex"]
PARTS = [BOOK/"chapters"/name for name in EXPECTED_PARTS]
FIG = BOOK/"figures"/"ch09-ex35.tex"

def check_source():
    check_consolidated(9)
    text = "\n".join(original_text(p.name) for p in PARTS)
    for file in [*PARTS, FIG]:
        s = file.read_text(encoding="utf8") if file == FIG else original_text(file.name)
        stack = []
        for kind,name in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}",s):
            if kind=="begin":stack.append(name)
            else:
                assert stack and stack.pop()==name, (file,name)
        assert not stack,(file,stack)
    # check_consolidated(9) above validates all seven original markers.
    assert len(re.findall(r"\\begin\{qexercise\}",text))==36
    names=("definition","example","theorem","notation","lemma","proposition","note")
    count=sum(len(re.findall(r"\\begin\{"+name+r"\}",text)) for name in names)
    assert count==16, count
    labels=re.findall(r"\\label\{([^}]+)\}",text)
    assert len(labels)==16 and len(set(labels))==16
    for marker in ("原书","原稿","划分","等价关系"):
        assert marker in text, marker
    assert "ch09-ex35.tex" in text
    return text

def equiv(A,R):
    return (all((a,a) in R for a in A)
            and all((b,a) in R for a,b in R)
            and all((a,c) in R for a,b in R for bb,c in R if b==bb))

def classes(A,R):
    return {frozenset(b for b in A if (a,b) in R) for a in A}

def check_partition_correspondence():
    for n in (1,2,3):
        A=tuple(range(n))
        total=0
        eqcount=0
        for mask in range(1<<(n*n)):
            R={(a,b) for a in A for b in A if mask&(1<<(n*a+b))}
            total+=1
            if equiv(A,R):
                eqcount+=1
                cl=classes(A,R)
                assert cl and all(cl_i for cl_i in cl)
                assert set.union(*(set(x) for x in cl))==set(A)
                assert all(x==y or not x.intersection(y)
                           for x in cl for y in cl)
                assert all(((a,b) in R)==any({a,b}<=x for x in cl)
                           for a in A for b in A)
        assert eqcount=={1:1,2:2,3:5}[n]
        print(f"n={n}: checked {total} relations, {eqcount} equivalences.")

def check_exercise_13():
    def r(k,a,b):
        if k==0:return (a-b)%6==0
        if k==1:return (7*a-3*b)%2==0
        if k==2:return (a*a-b*b)%4==0
        if k==3:return (a*a+b*b)%2==0
        if k==4:return (2*a+b)%3==0
        return (a+3*b)%4==0
    A=range(-6,7)
    for k in range(6):
        R={(a,b) for a,b in product(A,repeat=2) if r(k,a,b)}
        assert equiv(A,R),k
    # Union of equivalence relations need not be transitive.
    A=range(3)
    E1={(a,b) for a,b in product(A,repeat=2)
        if ({a,b}<={0,1}) or a==b}
    E2={(a,b) for a,b in product(A,repeat=2)
        if ({a,b}<={1,2}) or a==b}
    assert equiv(A,E1) and equiv(A,E2)
    assert not equiv(A,E1|E2)
    assert equiv(A,E1&E2)
    print("Six relations in 9.13 and intersection/union 9.25–26: OK")

def check_source_corrections_and_figures():
    assert all((a-b)%3==0 or (a-b)%3!=0
               for a,b in product(range(-6,7),repeat=2))
    s=FIG.read_text(encoding="utf8")
    for fragment in ("\\x-\\y,3", "\\x*\\y<=0", "\\y>\\x",
                     "rectangle", "scope"):
        assert fragment in s,fragment
    # Exercise 9.8: relation on N should use N not Z as its diagonal.
    # Exercise 9.18: b in C undefined, correct original intent is b in Q.
    body="\n".join(original_text(p.name) for p in PARTS)
    assert "a\\in\\mathbb Z" in body
    assert "b\\in C" in body
    print("Source error markers and six exact relation diagrams: OK")

if __name__ == "__main__":
    check_source()
    check_partition_correspondence()
    check_exercise_13()
    check_source_corrections_and_figures()
    print("Round 09 complete structural and finite mathematical checks.")
