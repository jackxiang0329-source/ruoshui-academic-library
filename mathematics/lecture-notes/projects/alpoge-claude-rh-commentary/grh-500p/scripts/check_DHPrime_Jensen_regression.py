#!/usr/bin/env python3
"""Batch16 finite checks. These do not prove RH, GRH, Lean correctness or Jensen."""
from __future__ import annotations
import cmath
import math

def factorial(k: int) -> int:
    return math.factorial(k)

def test_discrete_gamma() -> None:
    for lam in (0.03, 0.1, 0.25, 0.8, 1.0):
        for k in range(0, 16):
            lhs = sum((v+1)**(k+1)*math.exp(-lam*v) for v in range(0, 3000))
            rhs = math.exp(2) * factorial(k+1)/lam**(k+2)
            assert lhs <= rhs * (1+1e-10), (lam,k,"first")
            for v0 in (0, 4, 10, 30):
                lhs2 = sum((v+1)**(k+2)*math.exp(-(lam+0.5)*v)
                           for v in range(v0, 800))
                rhs2 = 64*math.exp(2.25)*math.exp(-v0/4)*factorial(k+1)/lam**(k+1)
                assert lhs2 <= rhs2*(1+1e-10), (lam,k,v0,"second")

def test_mertens_20() -> None:
    size=4000
    lamb=[0.0]*(size+1)
    for p in range(2,size+1):
        if any(p%d==0 for d in range(2,math.isqrt(p)+1)):
            continue
        n=p
        while n<=size:
            lamb[n]=math.log(p)
            n*=p
    running=0
    for n in range(2,size+1):
        running+=lamb[n]/n
        assert running<=20*math.log(n)+1e-9

def test_jensen_polynomial() -> None:
    # 4 polynomial zero configurations, r=1; conservative uniform B.
    for roots in (
        [0.12+0.10j,0.4+0.2j],
        [0.20+0.02j,0.20+0.02j,0.9-0.1j],
        [0.75+0j,0.3+0.1j],
        [0.1+0.2j,0.85-0.3j,0.95+0j],
    ):
        # |prod(z-root)| / |prod(-root)| <= prod((1+abs(root))/abs(root))
        B=math.prod((1+abs(z))/abs(z) for z in roots)
        weighted_count=sum(abs(z)<=1/3 for z in roots)
        assert weighted_count <= math.log(B)/math.log(2)+1e-10

if __name__ == "__main__":
    test_discrete_gamma()
    test_mertens_20()
    test_jensen_polynomial()
    print("Batch16 finite regression passed; no mathematical or Lean proof certification.")
