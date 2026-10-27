#!/usr/bin/env python3
"""Slinko Appendix C/Chapter 11 later solutions: exact, offline arithmetic regressions.

Scope: §2.3.1 through §3.1.5 examples and source structure.
Not a full mathematical proof review, GAP interpreter compatibility test, or PDF check.
"""
from math import comb, factorial, gcd, isclose, lcm, pi, sqrt
from pathlib import Path
import re
from merged_tex import from_chapters, verify_bundle

ROOT = Path(__file__).resolve().parents[1]


def verify() -> None:
    # 2.3.1: The huge original integer really equals 113**311.
    exercise = (ROOT / "chapters/ch2_3_1.tex").read_text(encoding="utf-8")
    prefix = "321659159907959608"
    assert prefix in exercise
    suffix = exercise.split(prefix, 1)[1].split(r"\end{verbatim}", 1)[0]
    original_n = int(prefix + "".join(re.findall(r"\d+", suffix)))
    assert original_n == 113**311
    n = 400
    # Central binomial coefficient has the correct base-2 entropy rate.
    lhs = comb(n, n//2)
    rhs = 2**n / sqrt(pi * n/2)
    assert abs(lhs / rhs - 1) < 0.01

    # 2.3.2: square-and-multiply costs, and source index correction.
    value = 1234567
    assert bin(value) == "0b100101101011010000111"
    assert value.bit_length() == 21
    assert value.bit_count() == 11
    assert (value.bit_length()-1) + (value.bit_count()-1) == 30

    # 2.4.1: RSA textbook examples.
    assert pow(97, 17, 143) == 15
    assert pow(3861, -1, 11200) == 6141
    assert 137*151 == 20687
    assert pow(17179, -1, 20400) == 19
    assert pow(353, 19, 20687) == 8419
    assert pow(183, 1003, 24613) == 20719
    assert pow(1003, -1, 24300) == 23767
    assert pow(16935, 23767, 24613) == 135

    # 2.4.2: Original 15 RSA plaintext blocks and published factorization.
    p, q = 163841, 187963
    assert p*q == 30796045883
    assert (p-1)*(q-1) == 30795694080
    assert pow(48611, -1, (p-1)*(q-1)) == 20709535691

    # 2.4.3: Two critical Miller-Rabin source errata.
    assert 561 == 3*11*17
    assert [pow(7, k, 561) for k in (35,70,140,280,560)] == [241,298,166,67,1]
    assert (pow(7,280,561) + 1) % 17 == 0
    assert (pow(7,280,561) - 1) % 17 != 0
    assert [pow(2, k, 294409) for k in (36801,73602,147204)] == [512,262144,1]
    assert (5-1)**(5-1) % 5**2 == 1+5  # (p-1)^(p-1) != 1 mod p^2.

    # 2.5: Diffie-Hellman shared key and RSA signature.
    p = 100140889442062814140434711571
    assert pow(13,123456789,p) == 49776677612066280125182950089
    assert pow(92639204398732276532642490482,123456789,p) == 16685041818541498009742672048
    pB, qB, eB = 8495789457893457345793, 98763457697834568934613, 87697
    phi = (pB-1)*(qB-1)
    dB = pow(eB,-1,phi)
    assert dB == 259959042568078902255663939554592635205071473
    nB=pB*qB
    m=pow(119570441441889749705031896557386843883475475,dB,nB)
    sig=pow(443682430493102486978079719507596795657729083,dB,nB)
    assert m == 1234567890000000000987654321
    assert pow(sig,1571,171024704183616109700818066925197841516671277) == m

    # 3.1.4 Josephus elimination count and permutation order.
    circle=list(range(1,42))
    killed=[]
    index=0
    while circle:
        index=(index+2) % len(circle)
        killed.append(circle.pop(index))
    assert killed[-1] == 31
    seen=set()
    lengths=[]
    for i in range(1,42):
        if i not in seen:
            j=i
            k=0
            while j not in seen:
                seen.add(j)
                j=killed[j-1]
                k+=1
            lengths.append(k)
    assert sorted(lengths) == [2,2,4,10,23]
    assert lcm(*lengths) == 460

    # 3.1.5 perfect out-shuffle of 104 cards, order 12.
    assert min(k for k in range(1,100) if pow(2,k,105)==1) == 12

    # 3.1.7: fifteen-puzzle parity *with blank displacement*.
    def permutation_sign(values):
        parity = sum(values[i] > values[j]
                     for i in range(len(values))
                     for j in range(i+1, len(values))) % 2
        return -1 if parity else 1

    q1_left  = [14,10,13,12,6,11,9,8,7,3,5,1,4,15,2,16]
    q1_right = [10,14,13,12,6,11,9,8,7,3,5,1,4,15,2,16]
    q2_left  = [1,3,2,4,6,5,7,8,9,13,15,11,14,10,12,16]
    q2_right = [13,16,5,3,9,2,7,10,1,15,14,8,12,11,6,4]
    assert [permutation_sign(v) for v in
            (q1_left,q1_right,q2_left,q2_right)] == [-1,1,1,-1]
    blank_index = q2_right.index(16)
    blank_dist = abs(blank_index//4 - 3) + abs(blank_index%4 - 3)
    assert blank_dist == 5 and permutation_sign(q2_right) == (-1)**blank_dist

    # Every newly added chapter source is registered and structurally balanced.
    names = ["ch11_2_3_1","ch11_2_3_2","ch11_2_4_1",
             "ch11_2_4_2","ch11_2_4_3","ch11_2_5",
             "ch11_3_1_1","ch11_3_1_3","ch11_3_1_4","ch11_3_1_5",
             "ch11_3_1_6","ch11_3_1_7"]
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    for name in names:
        if name.startswith("ch11_2_"):
            assert r"\input{chapters/ch11_2.tex}" in main
        elif name.startswith("ch11_3_"):
            assert r"\input{chapters/ch11_3.tex}" in main
        else:
            assert rf"\input{{chapters/{name}.tex}}" in main
        source = from_chapters(ROOT, name+".tex")
        assert source.count(r"\[") == source.count(r"\]")
        stack=[]
        for verb, env in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}",source):
            if verb=="begin":
                stack.append(env)
            else:
                assert stack and stack.pop()==env, name
        assert not stack, name
    verify_bundle(ROOT, "ch11_2.tex")
    verify_bundle(ROOT, "ch11_3.tex")
    print("Slinko Chapter 11 batch 2 math/source regressions: passed")


if __name__ == "__main__":
    verify()
