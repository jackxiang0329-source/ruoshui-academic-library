#!/usr/bin/env python3
"""Exact independent arithmetic checks of Chapter 11, §§3.2.1–3.4.2.

Verifies selected source examples using native integer arithmetic, independently
of GAP. Does not certify all source proofs or a XeLaTeX PDF build.
"""
from math import gcd
from pathlib import Path
import re
from merged_tex import MERGED, from_chapters, verify_bundle

ROOT = Path(__file__).resolve().parents[1]
P = None  # point at infinity


def add(U, V, modulus, a):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    z, w = V
    if x == z and (y + w) % modulus == 0:
        return None
    if U == V:
        t = (3*x*x + a) * pow(2*y, -1, modulus) % modulus
    else:
        t = (w-y) * pow(z-x, -1, modulus) % modulus
    X = (t*t-x-z) % modulus
    Y = (t*(x-X)-y) % modulus
    return X, Y


def times(U, n, modulus, a):
    result = None
    while n:
        if n & 1:
            result = add(result, U, modulus, a)
        U = add(U, U, modulus, a)
        n >>= 1
    return result


def on_curve(U, modulus, a, b):
    if U is None:
        return True
    x,y = U
    return (y*y-x*x*x-a*x-b) % modulus == 0


def check():
    # §3.2.2, §3.2.3: integer and cyclic-group order formulas.
    n = 16427202
    assert [n//gcd(n,v) for v in (5,1331,594473)] == [16427202,12342,7986]
    n = 563744998038700032
    assert gcd(n,41670852902912) == 6455296
    assert n//gcd(n,41670852902912) == 87330619392
    assert [i for i in range(84) if 84//gcd(84,i)==7] == [12,24,36,48,60,72]
    assert [k for k in range(190) if 190//gcd(190,k)==19] == list(range(10,190,10))

    # §3.3.1: discriminants, finite curves, order 8 point.
    assert [(-4*a**3-27*11**2)%13 for a in (4,6)] == [0,3]
    assert times((4,2),2,7,1) == (6,5)
    assert add((1,1),(3,1),7,1) == (3,6)
    assert times((0,1),2,13,5) == (3,11)
    assert times((0,1),4,13,5) == (6,0)
    assert times((0,1),8,13,5) is None

    # §3.3.2: every single cell in the source's 6-point group table.
    elements = [None,(2,0),(3,2),(3,3),(4,1),(4,4)]
    expected = [
        [0,1,2,3,4,5],
        [1,0,4,5,2,3],
        [2,4,3,0,5,1],
        [3,5,0,2,1,4],
        [4,2,5,1,3,0],
        [5,3,1,4,0,2],
    ]
    for i,U in enumerate(elements):
        for j,V in enumerate(elements):
            assert add(U,V,5,0)==elements[expected[i][j]], (i,j)
    assert [(x*x)%17 for x in range(1,9)] == [1,4,9,16,8,2,15,13]
    assert (2012-2*(2011**0.5)) > 1922
    assert (2012+2*(2011**0.5)) < 2102

    # §§3.3.2, 3.4.1: original random-residue outputs and root.
    prime = 359334085968622831041960188598043661065388726959079837
    assert pow(153521494,(prime-1)//2,prime) == prime-1
    assert pow(199280309,(prime-1)//2,prime) == 1
    root = 286534778672701806664621728123564904392266164296221884
    assert pow(root,2,prime) == 199280309

    # §3.4.1: all three CHRISTMAS character-block points.
    assert all(on_curve(U,17487707,123,456) for U in [
        (1318281,15879309), (1929301,3765260), (2311294,6775980)])

    # §3.4.2: independent decryption of the twelve source ciphertext pairs.
    mod = 95701
    Q = (88134,77186)
    Qa = (27015,92968)
    original = [
        (1942,37617),(2341,44089),(2425,89535),(1225,46279),
        (1435,60563),(43410,66195),(3318,58656),(25413,63045),
        (1128,14737),(1541,72018),(3525,29201),(3145,46983)]
    ciphertext = [
        ((87720,6007),(59870,82101)),
        ((34994,7432),(36333,86213)),
        ((50702,2643),(33440,56603)),
        ((34778,12017),(81577,501)),
        ((93385,52237),(38536,21346)),
        ((63482,12110),(70599,87781)),
        ((16312,46508),(62735,69061)),
        ((64937,58445),(41541,36985)),
        ((40290,45534),(11077,77207)),
        ((64001,62429),(32755,18973)),
        ((81332,47042),(35413,9688)),
        ((5345,68939),(475,53184)),
    ]
    assert times(Q,373,mod,0) == Qa
    assert all(on_curve(U,mod,0,12345) for U in original)
    assert all(on_curve(U,mod,0,12345) for pair in ciphertext for U in pair)
    for plaintext, (c1,c2) in zip(original,ciphertext):
        shared = times(c1,373,mod,0)
        assert add(c2,(shared[0],(-shared[1])%mod),mod,0) == plaintext

    # Source registration and simple LaTeX delimiter balance.
    names = [
        "ch11_3_2_1","ch11_3_2_2","ch11_3_2_3","ch11_3_2_4",
        "ch11_3_3_1","ch11_3_3_2","ch11_3_3_3",
        "ch11_3_4_1","ch11_3_4_2",
    ]
    main = (ROOT/"main.tex").read_text(encoding="utf-8")
    assert r"\input{chapters/ch11_3.tex}" in main
    verify_bundle(ROOT, "ch11_3.tex")
    positions = [MERGED["ch11_3.tex"].index(name+".tex") for name in names]
    assert positions == sorted(positions)
    for name in names:
        s = from_chapters(ROOT, name+".tex")
        assert s.count(r"\[") == s.count(r"\]"), name
        stack = []
        for k, env in re.findall(r"\\(begin|end)\{([a-zA-Z*]+)\}",s):
            if k == "begin":
                stack.append(env)
            else:
                assert stack and stack.pop()==env, name
        assert not stack, (name,stack)
    print("Slinko Chapter 11 §§3.2–3.4 ECC/group arithmetic: passed")


if __name__ == "__main__":
    check()
