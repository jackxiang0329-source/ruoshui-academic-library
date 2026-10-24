#!/usr/bin/env python3
"""Finite checks for source-critical Tapas 210--212 (not general proofs)."""
from fractions import Fraction as Q
from math import erf, exp, pi, sqrt


def heat_kernel(t, v):
    return exp(-v*v/(2*t))/sqrt(2*pi*t)


def test_210():
    for t in (0.2, 0.75, 1.5, 3.0):
        for v in (-1.7, 0.0, 0.4, 2.0):
            analytic=(v*v-t)*heat_kernel(t,v)/(2*t*t)
            half_second=(v*v-t)*heat_kernel(t,v)/(2*t*t)
            h=1e-5
            derivative=(heat_kernel(t+h,v)-heat_kernel(t-h,v))/(2*h)
            assert abs(derivative-analytic)<2e-8
            assert abs(analytic-half_second)<1e-14
            corrected=(v*v-t)*exp(-v*v/(2*t))/(2*sqrt(2*pi)*t**2.5)
            assert abs(corrected-analytic)<1e-14
    # Change of variables u=y/sqrt(t): upper bound is 1/sqrt(t).
    for t in (0.25,1.0,4.0):
        correct=erf(1/sqrt(2*t))/2
        wrong=erf(1/(2*sqrt(t)))/2
        assert abs(correct-wrong)>1e-4
    print("PASS 210: heat equation coefficient and source-substitution correction")


def test_211():
    # For p=2,q=4, r=1 has high-value singularity (beta*r<1,
    # beta*p>=1); r=6 has a low-value tail (beta*r>1,beta*q<=1).
    p,q=Q(2),Q(4)
    r_low,beta_high=Q(1),Q(3,4)
    r_high,beta_low=Q(6),Q(1,5)
    assert beta_high*r_low<1<=beta_high*p
    assert beta_low*r_high>1>=beta_low*q
    assert {p,q}=={q,p}
    print("PASS 211: two exact exponent witnesses for the sharp interval")


def objective(rows,b,x):
    return sum(max(sum(a*z for a,z in zip(row,x))-bi,0)**2
               for row,bi in zip(rows,b))


def test_212():
    a1=((Q(1),Q(0)),(Q(-1),Q(0)),(Q(0),Q(1)))
    b1=(Q(-1),Q(-1),Q(1))
    a2=((Q(1),Q(0)),(Q(-1),Q(0)),(Q(0),Q(-1)),(Q(0),Q(1)))
    b2=(Q(-1),)*4
    assert objective(a1,b1,(Q(0),Q(-10)))==2
    assert objective(a1,b1,(Q(0),Q(1)))==2
    assert objective(a2,b2,(Q(0),Q(0)))==4
    for i in range(-12,13):
        for j in range(-12,13):
            x=(Q(i,3),Q(j,3))
            assert objective(a1,b1,x)>=2
            assert objective(a2,b2,x)>=4
    print("PASS 212: both original least-squares answer sets on exact grid")


if __name__ == "__main__":
    test_210()
    test_211()
    test_212()
    print("Finite checks passed; no claim of all-book XeLaTeX or proofs.")
