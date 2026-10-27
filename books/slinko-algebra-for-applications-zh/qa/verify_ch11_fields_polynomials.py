#!/usr/bin/env python3
"""Independent stdlib regression checks: Slinko Chapter 11 §§4.1–5.1.

Covers concrete finite-field arithmetic, polynomial identities, primitive
elements, ElGamal decrypts, and TeX structure. This is not a complete
proof audit and does not attest successful PDF compilation or GAP execution.
"""
from math import gcd
from pathlib import Path
import re
from merged_tex import from_chapters, source_position, verify_bundle

ROOT = Path(__file__).resolve().parents[1]


def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d*d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def pmul(a, b, p):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j]+x*y) % p
    return out


def trim(coeff):
    while len(coeff) > 1 and coeff[-1] == 0:
        coeff.pop()
    return coeff


def peval(c, x, p):
    ans = 0
    for a in reversed(c):
        ans = (ans*x+a) % p
    return ans


def interpolate(p, nodes, values):
    n = len(nodes)
    A = [[pow(x,j,p) for j in range(n)] + [v % p]
         for x,v in zip(nodes,values)]
    for j in range(n):
        k = next(k for k in range(j,n) if A[k][j] % p)
        A[k], A[j] = A[j], A[k]
        t = pow(A[j][j], -1, p)
        A[j] = [(x*t)%p for x in A[j]]
        for i in range(n):
            if i != j:
                t = A[i][j]
                A[i] = [(x-t*y)%p for x,y in zip(A[i],A[j])]
    result = [A[i][-1] for i in range(n)]
    assert all(peval(result,x,p)==v%p for x,v in zip(nodes,values))
    return result


def gf2mul(a,b):
    out=0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def check():
    # §4.1.1 field and matrix inverse data.
    assert (2**2 - 3) == 1
    A = [[3,1,4],[1,2,1],[4,1,4]]
    B = [[4,0,1],[0,2,2],[1,2,0]]
    assert all(sum(A[i][k]*B[k][j] for k in range(3))%5 == (i==j)
               for i in range(3) for j in range(3))
    assert [sum(B[i][j]*[1,2,4][j] for j in range(3))%5
            for i in range(3)] == [3,2,0]

    # §4.1.3 finite fields and their cardinalities.
    for p in (670726099,12347,54323,192837481,1237):
        assert prime(p), p
    assert 449873499879757801 == 670726099**2
    assert 449873475733618561 == 12347**2*54323**2

    # §4.2.1 element orders and §4.2.2 multiplicative subgroup orders.
    assert 183618 == 18*101**2
    assert 131726 == 14*97**2
    assert 127308 == 12*103**2
    assert 1018264646281 == 97**2*101**2*103**2
    assert 192837480 % 11561 == 0
    assert 192837480 // 11561 == 16680
    assert 192837480 % 58380 != 0
    for p in (2,3,5,7):
        for m in range(1,8):
            for n in range(1,15):
                assert ((p**n-1)%(p**m-1)==0) == (n%m==0)

    # §4.2.4 primitive elements, discrete logs over F17.
    assert sum(gcd(k,1236)==1 for k in range(1236)) == 408
    powers = [pow(3,k,17) for k in range(1,17)]
    assert powers == [3,9,10,13,5,15,11,16,14,8,7,4,12,2,6,1]
    log = [next(k for k in range(16) if pow(3,k,17)==z)
           for z in range(1,17)]
    assert log == [0,14,1,12,5,15,11,10,2,3,7,13,4,9,6,8]

    # §4.3 ElGamal original seven ciphertext blocks.
    p=123456789987654353003
    cipher = [
        (83025882561049910713,66740266984208729661),
        (117087132399404660932,44242256035307267278),
        (67508282043396028407,77559274822593376192),
        (60938739831689454113,14528504156719159785),
        (5059840044561914427,59498668430421643612),
        (92232942954165956522,105988641027327945219),
        (97102226574752360229,46166643538418294423),
    ]
    expected = [
        19244117112225192941,16191522142944411631,
        22224125164116222533,15282944412628192319,
        30193215411522152315,24302941141124131541,
        16252841182531282943,
    ]
    assert 42*pow(pow(30,5,53),-1,53)%53 == 12
    assert pow(30,-5,53) == 23
    assert [c2*pow(pow(c1,5191,p),-1,p)%p for c1,c2 in cipher]==expected

    # §5.1.1 mod7 division and mod5 roots/factors.
    assert trim([(x+y)%7 for x,y in zip(
        pmul([1,2,3],[0,2,4],7)+[0]*2,[4,1,0,0,0]
    )]) == [4,3,1,0,5]
    f5 = [1,2,2,2,1]
    factor = pmul(pmul([1,1],[1,1],5), pmul([2,1],[3,1],5),5)
    assert factor==f5
    assert [peval(f5,x,5) for x in range(5)]==[1,3,0,0,0]

    # §5.1.2 independently solved Vandermonde systems.
    assert interpolate(7,[1,2,3],[1,1,2]) == [2,2,4]
    assert interpolate(7,[1,3,4],[3,2,1]) == [3,6,1]
    assert interpolate(7,[1,2,3,5],[3,2,2,1]) == [6,5,5,1]
    assert interpolate(13,[1,2,3,5],[5,7,0,3]) == [9,1,4,4]
    assert sum([6,4,5,5])%7==6

    # §5.1.3 reducibility. A linear polynomial x is an important
    # counterexample to the source's unrestricted assertion 1(a).
    assert peval([0,1],0,3)==0
    assert all(peval([2,2,0,1],j,3)!=0 for j in range(3))
    assert peval([1,2,0,2,1],1,3)==0
    assert all(peval([1,1,1,1,1],j,3)!=0 for j in range(3))
    assert gf2mul(0b111,0b1101)==0b100011

    # §5.1.4 Euclidean algorithm and extended Bezout in F2[x].
    f=(1<<7)|1
    g=(1<<3)|(1<<2)|(1<<1)|1
    assert gf2mul(1<<1,f)^gf2mul((1<<5)|(1<<4)|(1<<1)|1,g)==0b11

    # Input chain, order, and LaTeX display/environment balance.
    ids = [
        "ch11_4_1_1","ch11_4_1_2","ch11_4_1_3",
        "ch11_4_2_1","ch11_4_2_2","ch11_4_2_4","ch11_4_3",
        "ch11_5_1_1","ch11_5_1_2","ch11_5_1_3","ch11_5_1_4",
    ]
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    offsets=[source_position(ROOT, name+".tex") for name in ids]
    assert offsets==sorted(offsets)
    for name in ids:
        s=from_chapters(ROOT, name+".tex")
        assert s.count(r"\[")==s.count(r"\]"),name
        assert not re.search(r"\\boxed(?!\{)",s),name
        stk=[]
        for action,env in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}",s):
            if action=="begin":
                stk.append(env)
            else:
                assert stk and stk.pop()==env,name
        assert not stk, (name,stk)
    verify_bundle(ROOT, "ch11_4.tex")
    verify_bundle(ROOT, "ch11_5.tex")
    print("Slinko Chapter 11 §§4.1–5.1 exact field/polynomial QA passed")


if __name__ == "__main__":
    check()
