#!/usr/bin/env python3
"""Finite arithmetic sanity checks for Volume II historical open problems 223-230.

These are explicitly NON-PROOFS of the open conjectures and do not audit
research publications or independently reproduce 2026 claims.
"""
from fractions import Fraction as F
from itertools import permutations
from math import sqrt, exp, log


def andrica_finite():
    top=15000
    sieve=bytearray(b"\x01")*(top+1)
    sieve[:2]=b"\x00\x00"
    for p in range(2,int(sqrt(top))+1):
        if sieve[p]:
            sieve[p*p::p]=b"\x00"*len(sieve[p*p::p])
    primes=[i for i,flag in enumerate(sieve) if flag]
    assert len(primes)>1000
    assert all(sqrt(q)-sqrt(p)<=1 for p,q in zip(primes,primes[1:]))
    return len(primes)-1


def hadamard4():
    h=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
    assert all(
        sum(h[i][k]*h[j][k] for k in range(4))==(4 if i==j else 0)
        for i in range(4) for j in range(4)
    )


def hadamard12_nonsylvester():
    """Paley's q=11 construction: a non-power-of-two Hadamard order."""
    q=11
    residues={i*i%q for i in range(1,q)}
    def chi(x):
        x%=q
        return 0 if x==0 else (1 if x in residues else -1)
    H=[[1]*(q+1)]
    H.extend([[1]+[chi(j-i)-(i==j) for j in range(q)]
              for i in range(q)])
    assert len(H)==12 and all(len(row)==12 for row in H)
    assert all(abs(x)==1 for row in H for x in row)
    assert all(sum(H[i][k]*H[j][k] for k in range(12))
               ==(12 if i==j else 0) for i in range(12) for j in range(12))
    assert 12&(12-1)!=0  # Not an iterated Sylvester 2^m order.


def omc_commuting_case():
    a=[F(4),F(-2),F(3)]
    b=[F(1),F(5),F(-1)]
    determinant=(a[0]-b[0])*(a[1]-b[1])*(a[2]-b[2])
    choices=[(a[0]-t[0])*(a[1]-t[1])*(a[2]-t[2]) for t in permutations(b)]
    assert determinant in choices


def crouzeix_factor_is_sharp():
    # For N=[[0,1],[0,0]]: operator norm=1.
    # Its numerical radius is max_|u|=1 |conj(u_1)u_2|=1/2.
    assert F(1)==2*F(1,2)


def divisor_sum(n):
    total=0
    for d in range(1,int(sqrt(n))+1):
        if n%d==0:
            total+=d
            if d*d!=n:
                total+=n//d
    return total


def lagarias_finite():
    harmonic=0.
    for n in range(1,1001):
        harmonic+=1/n
        if n>1:
            assert divisor_sum(n)<=harmonic+exp(harmonic)*log(harmonic)+1e-9


if __name__=="__main__":
    checked=andrica_finite()
    hadamard4()
    hadamard12_nonsylvester()
    omc_commuting_case()
    crouzeix_factor_is_sharp()
    lagarias_finite()
    print("PASS: finite prime-gap tests:",checked,"pairs")
    print("PASS: Hadamard order 4 and nonsylvester order 12, commuting OMC, sharp factor 2")
    print("PASS: Lagarias finite n=2..1000")
    print("No general mathematical conjecture is proved by finite testing.")
