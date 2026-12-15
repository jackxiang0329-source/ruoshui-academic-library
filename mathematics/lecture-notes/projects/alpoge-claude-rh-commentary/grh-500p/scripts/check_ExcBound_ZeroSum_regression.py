#!/usr/bin/env python3
"""Batch19 finite numerical sanity checks; NOT a proof / Lean kernel / PDF build."""
from __future__ import annotations
import math


def log_layer_bound(a: float, b: float, c2: float, cZ: float,
                    A1: float, theta: float, ell: float,
                    L: float, w: float, n: int) -> None:
    c = cZ / (4*(A1+2))
    K0 = (A1+2)*(a+1+2/c2) + 4*(A1+2)*(b+1)/cZ
    Y = K0*ell*math.log(ell+2) + 1
    lhs = (b+1)*math.log(L) - w*Y/L
    rhs = (b+1)*math.log(A1+2) -(a+math.log(2))*(n-1) + math.log(theta) - c*Y/ell
    assert lhs <= rhs + 1e-8, (a,b,c2,cZ,A1,theta,n,lhs,rhs)


def test_layer_pointwise() -> None:
    ncases=0
    for a in (1, 2, 24):
        for b in (0, 3, 10):
            for c2 in (0.01, 0.1):
                for cZ in (0.01, 0.05):
                    for A1 in (1, 2):
                        ell=math.log(8)
                        L=math.log(8*(8**A1+3))
                        for theta in (1., 0.4):
                            for n in (1,2,5):
                                w=max(cZ, c2*math.log(1/theta), n-1)
                                log_layer_bound(a,b,c2,cZ,A1,theta,ell,L,w,n)
                                ncases+=1
    print("pointwise level cases:",ncases)


def test_exceptional_theta() -> None:
    ncases=0
    for M in (8, 16, 100, 1000):
        for A1 in (1, 2):
            ell=math.log(M*(M**A1+3))
            eta0=min(0.04/2, 0.005/(A1+2))
            for N in (0, 1, 3, 7):
                for lam in (1e-12, 1e-7, 0.0002):
                    etaM=min(1,lam*math.log(M))
                    theta=min(1, lam*ell**N/0.005)
                    # This formula only applies in the near-region exception and
                    # after the easy λ ell ≥ c1 case has been excluded.
                    if lam*ell >= 0.005:
                        theta=1.
                    assert eta0*theta <= etaM*ell**N+1e-12, (M,A1,N,lam,theta)
                    ncases+=1
    print("exceptional weight cases:",ncases)


def test_log_density_and_absorption() -> None:
    cases=0
    for M in (8, 16, 400):
        logM=math.log(M)
        for A1 in (1,2,4):
            L=math.log(M*(M**A1+3))
            assert 2 <= logM <= L <= (A1+2)*logM+1e-12
            for n in range(0,11):
                c=0.01
                logY=(2*n/c)*logM*math.log(logM+2)
                # Work in the log domain, without exponentiating huge y.
                assert n*math.log(logM)-(c/2)*logY/logM <= 1e-9
                cases+=1
    print("scale and exponential-absorption cases:",cases)


def test_unit_bins() -> None:
    for roots in (
        {"a":[(0.01,2),(0.02,1),(2.2,3)],"b":[(1.01,1),(3.51,2)]},
        {"a":[(1.2,1),(1.8,1), (2.9,2)],"b":[(0.2,1)]}
    ):
        total = sum(mult for points in roots.values() for _,mult in points)
        cell_count={0:0,1:0}
        K=0
        for points in roots.values():
            cells={}
            for height,mult in points:
                k=math.floor(height)
                cells[k]=cells.get(k,0)+mult
            K=max(K,*cells.values())
            for k in cells:
                cell_count[k%2]+=1
        R=max(cell_count.values())
        assert total <= 2*R*K


if __name__=="__main__":
    test_layer_pointwise()
    test_exceptional_theta()
    test_log_density_and_absorption()
    test_unit_bins()
    print("Batch19 regression passed: diagnostic only, NOT proof certification.")
