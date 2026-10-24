#!/usr/bin/env python3
"""Exact arithmetic regression for Volume II Tapas 221--222.

Checks explicit algebra and selected examples, not a full proof of the general
uniform boundedness principle or a replacement for source-page inspection.
"""
from fractions import Fraction as Q
from math import sin, cos


def test_221_quadratic():
    # f(x,y)=(x^2+4y^2)/2, gradient Lipschitz constant L=4.
    L = Q(4)
    x = [Q(3), Q(-2)]
    history = []
    fn = lambda v: (v[0]**2 + 4*v[1]**2)/2
    for _ in range(12):
        gradient = (x[0], 4*x[1])
        n2 = gradient[0]**2 + gradient[1]**2
        y = [x[0]-gradient[0]/L, x[1]-gradient[1]/L]
        lhs, rhs = fn(x), fn(y)
        assert rhs <= lhs - n2/(2*L)  # (3-1)
        assert n2 <= 2*L*(lhs-rhs)    # (3-2)
        assert rhs <= L/2*(sum(v*v for v in x)-sum(v*v for v in y))  # (8)
        history.append(n2)
        x=y
    f0=Q(25,2)
    assert sum(history) <= 2*L*(f0-fn(x))           # (4)
    assert min(history) <= 2*L*f0/len(history)     # (5) squared
    assert fn(x) <= L/(2*len(history))*Q(13)       # (6)
    # Non-convex but 1-smooth, bounded below: f(t)=1-cos(t).
    t=2.7
    for _ in range(15):
        new_t=t-sin(t)
        assert 1-cos(new_t) <= 1-cos(t)-sin(t)**2/2 + 1e-12
        t=new_t
    print('Tapa 221: exact quadratic (3-1)--(9), bounded nonconvex descent passed')


def test_222_constants():
    # Source image prints 4**n (not 4*n); its last lower bound diverges.
    for n in range(1,30):
        lower=(Q(2,3)-Q(1,2))*Q(4**n,3**n)
        assert lower==Q(1,6)*Q(4,3)**n
        assert sum(Q(1,3**k) for k in range(n+1,n+35)) < Q(1,2*3**n)
    # Lemma (9): a diagonal operator on a normed space.
    for x in [(Q(2),Q(-3)),(Q(0),Q(0))]:
        for r in (Q(1,5),Q(2)):
            plus=(x[0]+r,x[1]); minus=(x[0]-r,x[1])
            norm=lambda v: max(abs(5*v[0]),abs(v[1]))
            assert max(norm(plus),norm(minus)) >= r*5
    # First lemma (8): uniform bound on B(x0,r) gives operator bound.
    for a in (Q(1),Q(-7),Q(9,2)):
        for c,r in ((Q(1),Q(1,2)),(Q(-2),Q(3))):
            K=abs(a)*(abs(c)+r)
            assert abs(a) <= 2*K/r
    print('Tapa 222: exact exponential 4^n versus 3^n, tail, and ball lemmas passed')


if __name__ == '__main__':
    test_221_quadratic()
    test_222_constants()
    print('Focused mathematical regression passed. No whole-book PDF assertion.')
