#!/usr/bin/env python3
"""Finite independent checks for Mathematical Tapas II 196--198.
These tests do not replace the full mathematical arguments or book PDF QA.
"""
from fractions import Fraction as Q
from math import exp, sqrt


def convex_envelope_examples():
    # For (x^2-1)^2, g=[max(x^2-1,0)]^2. Verify supporting
    # convexity inequalities and first-derivative continuity at ±1.
    g=lambda x:max(x*x-1,0)**2
    gprime=lambda x:4*x*(x*x-1) if x*x>1 else 0
    assert gprime(Q(1))==gprime(Q(-1))==0
    grid=[Q(k,4) for k in range(-16,17)]
    for a in grid:
        assert g(a) <= (a*a-1)**2
        for b in grid:
            for lam in (Q(1,4),Q(1,2),Q(3,4)):
                assert g(lam*a+(1-lam)*b) <= lam*g(a)+(1-lam)*g(b)
    # Smooth higher dimensional counterexample majorizes |x|.
    for x in (-3., -0.5, 0., 0.5, 3.):
        for y in (-10.,-2.,0.,2.,10.):
            assert sqrt(x*x+exp(-y*y))+1e-13 >=abs(x)
    print('Tapa196 finite convexity and lower-envelope tests passed')


def optimum_197():
    f=lambda x:(x*x-1)**2
    g=lambda x:max(x*x-1,0)**2
    assert f(Q(0))>g(Q(0))
    assert f(Q(-1))==f(Q(1))==g(Q(-1))==g(Q(1))==0
    # The original continuous, non-smooth comment: ±3/2 are
    # strict local minima, but f(0) is lower.
    t=lambda x: abs(x) if abs(x)<=1 else (2-abs(x) if abs(x)<=Q(3,2) else abs(x)-1)
    for p in (Q(-3,2),Q(3,2)):
        assert t(p)==Q(1,2)>t(Q(0))
        for step in (Q(-1,100),Q(1,100)):
            assert t(p+step)>t(p)
    print('Tapa197 original stationary/contact and nonsmooth local minima passed')


def boundary_198():
    # The source author's point (0,0) is an interior point of the
    # closed unit ball in the proposed union, hence not on its boundary.
    assert 0*0+0*0<1
    # Cusp U={(x,y):x>0,|y|<x^2}; S=R^2\U is closed.
    # For an interior cusp point, distance to S is <=x^2-|y|
    # <=x^2<=norm(q)^2. Thus Frechet derivative is zero at origin.
    for x in (Q(1,100),Q(1,10),Q(1,2)):
        for factor in (Q(0),Q(1,2),Q(3,4)):
            y=factor*x*x
            upper=x*x-abs(y)
            assert upper>=0 and upper<=x*x<=x*x+y*y
            norm=sqrt(float(x*x+y*y))
            assert float(upper)/norm <=norm+1e-12
    # Squared distance to the convex upper halfspace y>=0 has
    # Frechet derivative 0 at its boundary and gradient (0,2y) outside.
    d2=lambda y:min(y,0)**2
    for y in (-1.,-0.25,0.,0.25,1.):
        h=1e-6
        numeric=(d2(y+h)-d2(y-h))/(2*h)
        exact=2*min(y,0)
        assert abs(numeric-exact)<2e-6
    print('Tapa198 original interior error, cusp boundary and convex distance checks passed')


if __name__=='__main__':
    convex_envelope_examples()
    optimum_197()
    boundary_198()
    print('Focused arithmetic checks passed; no whole-book acceptance implied.')
