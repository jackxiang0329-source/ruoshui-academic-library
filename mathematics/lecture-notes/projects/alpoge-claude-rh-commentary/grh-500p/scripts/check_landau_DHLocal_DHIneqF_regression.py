#!/usr/bin/env python3
"""Batch 17 limited numerical regression, NOT a Lean/kernel/GRH proof."""
from __future__ import annotations

import cmath
import math


def test_logarithmic_schwarz_bound() -> None:
    for R in (0.4, 1.0, 2.0):
        for a in (0.2+0.5j, 0.7-0.3j, -0.4+0.9j):
            A = abs(a)*R + 0.01
            for u in (0j, 0.1*R+0.2j*R, -0.3*R+0.4j*R):
                g = a*u
                assert abs(g) <= 2*A*abs(u)/(R-abs(u)) + 1e-12
                assert abs(a) <= 24*A/R


def test_local_zero_factorization() -> None:
    r = 1.0
    for roots in (
        (0.1+0.05j, 0.1+0.05j, 0.8+0.1j),
        (0.15+0j, -0.28+0.04j, 0.7+0j),
        (0.26-0.1j, 0.95-0.03j),
        (0.41+0.12j,),
    ):
        assert all(abs(z)>0 for z in roots)
        inside = [z for z in roots if abs(z)<=r/3]
        outside = [z for z in roots if abs(z)>r/3]
        B=math.prod((r+abs(z))/abs(z) for z in roots)
        nu=len(inside)  # Repeat roots count with multiplicity
        assert nu<=math.log(B)/math.log(2)+1e-12
        for s in (0.04+0.02j,-0.1+0j,0.0+0.15j):
            if any(abs(s-z)<1e-12 for z in roots):
                continue
            full=sum(1/(s-z) for z in roots)
            residues=sum(1/(s-z) for z in inside)
            regular=sum(1/(s-z) for z in outside)
            assert abs(full-residues-regular)<1e-10
            assert abs(regular)<=72*math.log(B)/r+1e-10


def test_shifted_pole_branches() -> None:
    beta=0.975
    delta=1-beta
    eta=0.05
    for j in range(1,11):
        for gamma in (0.03, 0.07, 0.20, 0.3, 1.0):
            s=1+eta+1j*gamma
            beta_in_disk=abs(beta-(26/25+1j*gamma))<=4/25
            for branch in ("principal", "quadratic", "other"):
                pole = branch in ("principal","quadratic")
                match = pole and beta_in_disk
                expr=(1/(s-1)**j if pole else 0) - (1/(s-beta)**j if match else 0)
                bound=j*delta/eta**(j+1)+8**j
                assert abs(expr)<=bound*(1+1e-10)
                if pole and not match:
                    assert abs(gamma)>=1/8


def test_logarithmic_height() -> None:
    for M in (3,5,19,100):
        for T in (2,3.2,10,100):
            ell=math.log(M*T)
            assert ell>1
            for t in (0,0.7*T,T,-T):
                assert math.log(M*(abs(t)+2))<=2*ell+1e-12


if __name__=="__main__":
    test_logarithmic_schwarz_bound()
    test_local_zero_factorization()
    test_shifted_pole_branches()
    test_logarithmic_height()
    print("Batch17 numerical checks passed; not a mathematical, Lean or XeLaTeX certification.")
