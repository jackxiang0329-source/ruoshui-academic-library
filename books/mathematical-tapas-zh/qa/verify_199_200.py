#!/usr/bin/env python3
"""Focused arithmetic checks for Tapas 199-200 (not a full proof)."""
from fractions import Fraction as Q
from math import inf


def check_199():
    # For diagonal M with positive eigenvalues a<=b, the tangent
    # Hessian test at the b-eigenvector gives (2a-b)/||x||.
    for a,b in [(Q(1),Q(1)),(Q(1),Q(3,2)),(Q(1),Q(2))]:
        assert a<=b<=2*a and 2*a-b>=0
    for a,b in [(Q(1),Q(3)),(Q(2),Q(5))]:
        assert b>2*a and 2*a-b<0
    print('Tapa199 extremal-eigenvalue Hessian sign examples passed')


def f(x,y):
    return 0 if x*y>=0 else inf


def check_200():
    # The extended-valued example in the original source is separately
    # convex because every horizontal or vertical effective domain is
    # a ray or all R, and is positively homogeneous for t>0.
    for x,y in [(-3.,-2.),(0.,-2.),(1.,-1.),(2.,3.),(0.,0.)]:
        for t in (Q(1,3),Q(2),Q(5)):
            assert f(float(t)*x,float(t)*y)==f(x,y)*float(t)
    assert f(1,0)==0 and f(0,-1)==0
    assert f(Q(1,2),Q(-1,2))==inf
    # This midpoint violation means F is not jointly convex.
    print('Tapa200 source extended-real separately convex counterexample passed')


if __name__=='__main__':
    check_199()
    check_200()
    print('Finite checks only; original theorems require full proofs.')
