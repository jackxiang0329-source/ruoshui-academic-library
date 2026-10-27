#!/usr/bin/env python3
"""Independent arithmetic/source regression: Slinko Chapter 11 §§5.2–6.2.

Native Python finite-field arithmetic, Shamir interpolation, access structures,
linear row spans and source-order checks. This is not an end-to-end GAP run or
XeLaTeX compilation and does not certify every proof in the book.
"""
from itertools import combinations
from math import gcd
from pathlib import Path
import re
from merged_tex import from_chapters, source_position, verify_bundle

ROOT = Path(__file__).resolve().parents[1]


def gf2mul(a, b, modulus):
    acc = 0
    while b:
        if b & 1:
            acc ^= a
        a <<= 1
        b >>= 1
    while acc.bit_length() >= modulus.bit_length():
        acc ^= modulus << (acc.bit_length()-modulus.bit_length())
    return acc


def gf2powers(a, modulus, n):
    result = [1]
    for _ in range(n):
        result.append(gf2mul(result[-1], a, modulus))
    return result


def gf9mul(a, b):
    a0, a1 = a % 3, a // 3
    b0, b1 = b % 3, b // 3
    return ((a0*b0+a1*b1) % 3) + 3*((a0*b1+a1*b0+a1*b1) % 3)


def interpolation(p, nodes, values):
    n = len(nodes)
    aug = [[pow(x,j,p) for j in range(n)]+[y] for x,y in zip(nodes,values)]
    for j in range(n):
        pivot = next(k for k in range(j,n) if aug[k][j]%p)
        aug[j],aug[pivot] = aug[pivot],aug[j]
        u = pow(aug[j][j],-1,p)
        aug[j] = [(x*u)%p for x in aug[j]]
        for i in range(n):
            if i == j:
                continue
            u = aug[i][j]
            aug[i] = [(x-u*y)%p for x,y in zip(aug[i],aug[j])]
    return [row[-1] for row in aug]


def rank(rows, p):
    if not rows:
        return 0
    A = [[x % p for x in row] for row in rows]
    n = len(A)
    m = len(A[0])
    k = 0
    for j in range(m):
        piv = next((i for i in range(k,n) if A[i][j]),None)
        if piv is None:
            continue
        A[k],A[piv] = A[piv],A[k]
        inv = pow(A[k][j],-1,p)
        A[k] = [(x*inv)%p for x in A[k]]
        for i in range(n):
            if i!=k:
                fac = A[i][j]
                A[i] = [(x-fac*y)%p for x,y in zip(A[i],A[k])]
        k += 1
        if k == n:
            break
    return k


def spans(rows, target, p):
    return rank(rows,p) == rank(rows+[target],p)


def verify():
    # §5.2.1: Extended Euclidean inverse in GF(32).
    f = 0b101001    # x^5+x^3+1
    beta = 0b1111   # x^3+x^2+x+1
    inv = 0b11111   # x^4+x^3+x^2+x+1
    assert gf2mul(beta,inv,f) == 1

    # §5.2.1: GF(9) where x^2 = x+1.
    a = 7           # 1+2x
    vals = [1]
    for _ in range(8):
        vals.append(gf9mul(vals[-1],a))
    assert vals == [1,7,8,3,2,5,4,6,1]
    assert {vals[k] for k in (1,3,5,7)} == {7,3,5,6}
    term1 = vals[(4+3*7-6*5+2)%8]
    term2 = vals[(5*5)%8]
    assert (term1+term2)%3 == 0 and ((term1//3)+(term2//3))%3 == 0

    # §5.2.2: quotient x^4+x+1, original exponent/coordinate typos.
    first = 0b10011
    assert gf2powers(0b111,first,4) == [1,7,6,1,7]
    assert gf2powers(0b011,first,4) == [1,3,5,15,2]

    # §5.2.2: quotient x^4+x^3+1, complete power table.
    second = 0b11001
    table = gf2powers(0b10,second,15)
    assert table == [1,2,4,8,9,11,15,7,14,5,10,13,3,6,12,1]
    assert len(set(table[:15]))==15
    assert gf2powers(table[5],second,2) == [1,11,10]
    assert gf2mul(table[3],table[2],second)==table[5]
    assert gf2mul(0b1111,0b1111,second) != 0
    assert gf2mul(0b1111,0b1111,second) == table[12]
    assert table[100 % 15] ^ 0b10 ^ 1 == 0b1001
    assert table[6] == 0b1111
    assert (table[100 % 15] ^ 0b10 ^ 1) ^ (0b1000 ^ 0b10 ^ 1)==0b10

    # §5.3.2: x(2x+1) permutes Z/(2^n).
    for n in range(1,11):
        modulus=1 << n
        images={x*(2*x+1)%modulus for x in range(modulus)}
        assert len(images)==modulus

    # §6.1.2: Shamir secret and other participants' shares.
    assert interpolation(7,[1,2,4],[4,4,0]) == [5,2,4]
    assert interpolation(31,[1,5,7],[16,7,22])[0] == 7
    coeff = interpolation(97,[1,2,4,6],[56,40,22,34])
    assert coeff == [55,23,44,31]
    assert sum(v*pow(3,j,97) for j,v in enumerate(coeff))%97 == 96
    assert sum(v*pow(5,j,97) for j,v in enumerate(coeff))%97 == 4

    # §6.2.1: projection on users {1,2}, recovered secret 0 iff same share.
    T = [
        [0,0,0,1,1,2,2],[0,0,0,2,2,1,1],
        [0,1,1,2,2,0,0],[0,1,1,0,0,2,2],
        [0,2,2,0,0,1,1],[0,2,2,1,1,0,0],
        [1,0,1,1,2,2,0],[1,0,2,2,1,1,0],
        [1,1,2,2,0,0,1],[1,1,0,0,2,2,1],
        [1,2,0,0,1,1,2],[1,2,1,1,0,0,2],
    ]
    assert all(row[0] == (row[1] != row[2]) for row in T)
    assert [(r[0],r[1],r[3],r[5]) for r in (T[0],T[6])] == [
        (0,0,1,2),(1,0,1,2)]

    # §6.2.2 #1: minimal authorized pairs over GF11.
    h = [(1,0),(1,1),(2,-2),(3,3),(4,-4)]
    authorized = [pair for pair in combinations(range(1,5),2)
                  if spans([h[j] for j in pair],h[0],11)]
    assert authorized == [(1,2),(1,4),(2,3),(3,4)]

    # §6.2.2 #5: access checks for 5 players, reconstruct secret 29.
    h31=[(1,0,0,0),(1,2,3,0),(1,3,3,0),(11,5,2,0),
         (0,1,1,2),(0,6,1,1)]
    assert not spans([h31[j] for j in (1,2,3)],h31[0],31)
    assert spans([h31[j] for j in (1,4,5)],h31[0],31)
    assert [(h31[1][k]+3*h31[4][k]-6*h31[5][k])%31
             for k in range(4)] == [1,0,0,0]
    assert (2+3*10-6*16)%31 == 29

    # §6.2.2 #9: genuine source counterexample at n=3.
    # All pairs authorized, all singletons unauthorized: (2,3)-Shamir.
    sh_target=[1,0]
    sh_shares=[[1,1],[1,2],[1,3]]
    assert all(spans(list(combo),sh_target,5)
               for combo in combinations(sh_shares,2))
    assert not any(spans([v],sh_target,5) for v in sh_shares)

    # New source files are integrated in their original order and balanced.
    ids = ["ch11_5_2_1","ch11_5_2_2","ch11_5_3_2",
           "ch11_6_1_1","ch11_6_1_2","ch11_6_2_1",
           "ch11_6_2_2_a","ch11_6_2_2_b","ch11_6_2_3"]
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    positions=[source_position(ROOT, id+".tex") for id in ids]
    assert positions==sorted(positions)
    for id in ids:
        s=from_chapters(ROOT, id+".tex")
        assert s.count(r"\[")==s.count(r"\]"),id
        assert not re.search(r"\\boxed(?!\{)",s),id
        stack=[]
        for op,tag in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}",s):
            if op=="begin":
                stack.append(tag)
            else:
                assert stack and stack.pop()==tag,id
        assert not stack,id

    verify_bundle(ROOT, "ch11_5.tex")
    verify_bundle(ROOT, "ch11_6.tex")
    print("Slinko Chapter 11 GF and ideal sharing QA: passed")


if __name__ == "__main__":
    verify()
