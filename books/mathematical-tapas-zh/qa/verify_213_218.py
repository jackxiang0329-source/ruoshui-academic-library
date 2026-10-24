#!/usr/bin/env python3
"""Finite exact checks of Tapa 213--218. NOT a proof of general results."""
from fractions import Fraction as Q
from itertools import product
from math import exp, pi, sqrt


def check_213():
    # For f(x)=||x||^2/2, the unique gradient flow is x(t)=exp(-t)*x0.
    x0 = (3.0, -4.0)
    for t in (0, 0.2, 1, 3, 9):
        z = tuple(v*exp(-t) for v in x0)
        grad_sq = sum(v*v for v in z)
        assert abs(grad_sq - 25*exp(-2*t)) < 1e-12
    assert abs(25/2 - (0.5*sum(v*v for v in x0))) < 1e-12
    print('213: exactly solvable coercive gradient-flow witness OK')


def check_214():
    # For S={-1,1}, d_S(x)^2=min((x+1)^2,(x-1)^2).
    # At x=0 its right directional derivative is -2*abs(d).
    for d in (-3, -1, 0, 1, 3):
        h = Q(1, 100000)
        value = min((h*d+1)**2, (h*d-1)**2)
        finite_diff = (value - 1)/h
        predicted = min(2*d, -2*d)
        assert abs(finite_diff-predicted) <= Q(9,10000)
    print('214: nonconvex nearest-point Danskin directional derivatives OK')


def check_215():
    # q_h=1/h on (t,t+h], q_(h/2)=2/h on (t,t+h/2].
    for h in (Q(1,10),Q(1,100),Q(1,1000)):
        distance = (h/2)*abs(Q(1,h)-Q(2,h)) + (h/2)*Q(1,h)
        assert distance == 1
    print('215: all L1 difference-quotient gaps equal 1 OK')


def check_216():
    # Adding alpha * sum(x_i^2) shifts ALL original values by n*alpha.
    n, alpha = 3, Q(7,4)
    A = ((Q(2),Q(1),Q(0)),(Q(1),Q(-1),Q(1)),(Q(0),Q(1),Q(4)))
    values=[]
    for x in product((-1,1), repeat=n):
        q = sum(A[i][j]*x[i]*x[j] for i in range(n) for j in range(n))
        shifted = q + alpha*sum(v*v for v in x)
        assert shifted-q == n*alpha
        values.append((q,shifted))
    assert max(z[1] for z in values)-max(z[0] for z in values) == n*alpha
    print('216: SDP comment correctly distinguishes objective shift from argmax OK')


def check_217():
    # Equality in the SHARP inequality is attained by f(x)=1/(a^2+x^2).
    for a in (0.5, 1.0, 3.0):
        mass=pi/a
        I=pi/(2*a**3)
        J=pi/(2*a)
        sharp=sqrt(2*pi)*(I*J)**0.25
        original=sqrt(8)*(I*J)**0.25
        assert abs(mass-sharp) < 1e-12
        assert mass < original
    print('217: sharp sqrt(2*pi) equality, original sqrt(8) strict OK')


def forbidden(n):
    while n and n%4 == 0:
        n//=4
    return n%8 == 7


def check_218():
    # Finite arithmetic verification; theorem's general proof is external.
    squares={x*x for x in range(40)}
    triple={a+b+c for a in squares for b in squares for c in squares if a+b+c<=300}
    for n in range(301):
        assert (n in triple) == (not forbidden(n)),n
    assert forbidden(7) and forbidden(28) and 7 not in triple and 28 not in triple
    assert 41 in triple and 41 == 4**2+5**2
    print('218: Legendre complement for n=0..300 and original 41 example OK')


if __name__ == '__main__':
    check_213();check_214();check_215();check_216();check_217();check_218()
    print('All focused regressions passed; whole-book and full general proofs not claimed.')
