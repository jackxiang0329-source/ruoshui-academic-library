#!/usr/bin/env python3
"""Focused tests for Tapas 318/319. Mathematical proof remains in LaTeX.

The polynomial obstruction is exact; the eikonal finite checks are sanity
witnesses and do NOT prove rigidity over all differentiable functions.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import math

ROOT = Path(__file__).resolve().parents[1]


def check_math():
    # 318: test exact extremizers of affine unit-gradient functions on balls.
    gradients = ((F(1), F(0)), (F(0), F(1)),
                 (F(3, 5), F(4, 5)), (F(-5, 13), F(12, 13)))
    centers = ((F(0), F(0)), (F(3, 7), F(-2, 3)))
    for p, x, t in product(gradients, centers, (F(1, 4), F(2), F(13, 5))):
        assert sum(v*v for v in p) == 1
        f = lambda y: sum(p[i]*y[i] for i in range(2)) + F(7, 9)
        lo = tuple(x[i]-t*p[i] for i in range(2))
        hi = tuple(x[i]+t*p[i] for i in range(2))
        assert f(lo) == f(x)-t
        assert f(hi) == f(x)+t
        assert sum((lo[i]-x[i])**2 for i in range(2)) == t*t
    # The final global Lipschitz comparison can accommodate two different
    # gradients only when |p+q|=2; for unit vectors this forces p=q.
    for p, q in product(gradients, repeat=2):
        if p == q:
            assert sum((p[i]+q[i])**2 for i in range(2)) == 4
        else:
            assert sum((p[i]+q[i])**2 for i in range(2)) < 4

    # 319: integer/rational nonnegativity probes. The AM-GM proof in TeX
    # establishes this for ALL reals, unlike finite probes.
    for x, y, z in product(range(-4, 5), repeat=3):
        polynomial = z**6+x**4*y**2+x**2*y**4-3*x*x*y*y*z*z
        assert polynomial >= 0, (x,y,z)

    # A sum of squares of real cubics cannot have negative xyz^2 monomial
    # coefficient once the other zero coefficients force six monomials away.
    all_cubics = [(i,j,3-i-j) for i in range(4) for j in range(4-i)]
    banned = {(3,0,0),(0,3,0),(2,0,1),(0,2,1),(1,0,2),(0,1,2)}
    remaining = set(all_cubics)-banned
    assert remaining == {(2,1,0),(1,2,0),(1,1,1),(0,0,3)}
    target = (2,2,2)
    pairs = {(a,b) for a in remaining for b in remaining
             if tuple(a[k]+b[k] for k in range(3)) == target}
    assert pairs == {((1,1,1),(1,1,1))}
    for coeffs in product((-2,0,3), repeat=4):
        q = dict(zip(sorted(remaining), coeffs))
        from_q_squared = sum(q[a]*q[b] for (a,b) in pairs)
        assert from_q_squared >= 0
    print('PASS: 318 exact affine calibration witnesses; 319 AM-GM samples and monomial SOS obstruction')


def check_source():
    s = (ROOT/'chapters/volume1-problems-315-333.tex').read_text('utf8')
    anchors = ('严格证明（只使用原题的处处可微条件',
               'm_x(t)=f(x)-t',
               '不依赖梯度连续',
               '严格证明（Motzkin 多项式',
               '-3=[x^2y^2z^2]P',
               '不能表示为有限个实多项式的平方和')
    for anchor in anchors:
        assert anchor in s, ('missing proof anchor', anchor)
    print('PASS: 318 and 319 rigorous LaTeX proofs present')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--math-only', action='store_true')
    args = ap.parse_args()
    check_math()
    if not args.math_only:
        check_source()
    print('Finite witnesses, not a full-book mathematical or PDF validation.')
