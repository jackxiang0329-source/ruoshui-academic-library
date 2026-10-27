#!/usr/bin/env python3
"""Chapter 7 mathematical regression: source counts, exact square constraints,
finite Chomp games, and division arithmetic. Does not certify a PDF or proofs."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from source_fragments import original_text, check_consolidated
from math import factorial, gcd
import re

ROOT = Path(__file__).resolve().parent.parent
PARTS = [ROOT / "chapters" / ("ch07-" + s + ".tex")
         for s in ("1", "2", "3", "4", "5", "tips",
                   "exercises", "game-1", "game-2")]


def check_source():
    check_consolidated(7)
    body = "\n".join(original_text(p.name) for p in PARTS)
    count = lambda name: len(re.findall(r"\\begin\{" + name + r"\}", body))
    assert count("qexercise") == 16
    assert count("proposition") == 6, count("proposition")
    assert count("theorem") == 3, count("theorem")
    assert count("proposition") + count("theorem") == 9
    assert r"\ref{thm:division}" in body
    assert r"\ref{thm:fta-existence}" in body
    assert "m(q'-q)" in body
    assert "当 $r=0$ 时" in body
    for path in PARTS:
        s = original_text(path.name)
        stack = []
        for k, e in re.findall(r"\\(begin|end)\{([a-zA-Z*]+)\}", s):
            if k == "begin":
                stack.append(e)
            else:
                assert stack and stack.pop() == e, (path, e)
        assert not stack, (path, stack)
    print("Chapter 7: nine results, sixteen exercises, nine TeX parts.")


def verify_integer_results():
    assert 59*509 == 30031
    assert 19*97*277 == 510511
    for m in range(1, 30):
        for a in range(-80, 81):
            q, r = divmod(a, m)
            assert a == m*q+r and 0 <= r < m
            assert not any(a == m*qq+rr and 0 <= rr < m
                           for qq in range(q-3, q+4) if qq != q
                           for rr in range(0,m))
    for p in range(-100,101):
        for q in range(1,50):
            if p*p == 2*q*q:
                assert False, "Irrationality counterexample"
    for a,b in product(range(-20,21),repeat=2):
        if (15*a+35*b) == 1:
            assert False
    print("Euclid, division algorithm, irrationality spot-checks passed.")


def exact_rref_inconsistent(matrix):
    mat = [[Fraction(v) for v in row] for row in matrix]
    nvars = len(mat[0])-1
    pivot = 0
    for col in range(nvars):
        found = next((i for i in range(pivot,len(mat))
                      if mat[i][col]),None)
        if found is None:continue
        mat[pivot],mat[found]=mat[found],mat[pivot]
        factor=mat[pivot][col]
        mat[pivot]=[v/factor for v in mat[pivot]]
        for i in range(len(mat)):
            if i != pivot and mat[i][col]:
                factor=mat[i][col]
                mat[i]=[mat[i][j]-factor*mat[pivot][j]
                        for j in range(nvars+1)]
        pivot+=1
    return any(all(not v for v in row[:nvars]) and row[-1]
               for row in mat)


def check_magic_square():
    # PDF page 244 grid: [1,2,3,_],[_,4,5,6],
    #                    [7,_,8,_],[_,9,_,10].
    fixed={0:1,1:2,2:3,5:4,6:5,7:6,8:7,10:8,13:9,15:10}
    rows=[]
    for i in range(4):
        row=[0]*18
        for j in range(4):row[4*i+j]=1
        row[16]=-1
        rows.append(row)
    for j in range(4):
        row=[0]*18
        for i in range(4):row[4*i+j]=1
        row[16]=-1
        rows.append(row)
    for diag in ((0,5,10,15),(3,6,9,12)):
        row=[0]*18
        for k in diag:row[k]=1
        row[16]=-1
        rows.append(row)
    for k,v in fixed.items():
        row=[0]*18
        row[k]=1
        row[17]=v
        rows.append(row)
    assert exact_rref_inconsistent(rows)
    print("Exercise 7.15: original four-by-four grid is exactly inconsistent.")


@lru_cache(None)
def winning_chomp(state):
    # Rows top to bottom; state[i] = number of remaining cells in row i.
    # The poison square at row 0, column 0 loses immediately when selected.
    for row, length in enumerate(state):
        for col in range(length):
            if row == 0 and col == 0:
                continue
            after=tuple((size if i<row else min(size,col))
                        for i,size in enumerate(state))
            if not winning_chomp(after):
                return True
    return False


def check_chomp_and_progressions():
    assert winning_chomp((1,)) is False
    for m in range(1,5):
        for n in range(1,6):
            if (m,n)!=(1,1):
                assert winning_chomp((n,)*m),(m,n)
    for k in range(2,13):
        d=factorial(k)
        progression=[1+i*d for i in range(k)]
        assert all(gcd(x,y)==1 for x,y in combinations(progression,2))
    print("Chomp initial rectangles 1x1 to 4x5 and long coprime AP checked.")


if __name__ == "__main__":
    check_source()
    verify_integer_results()
    check_magic_square()
    check_chomp_and_progressions()
