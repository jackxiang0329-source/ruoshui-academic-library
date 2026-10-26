"""Aksoy 2024 QC, figures 3.13 and 3.15--3.20: exact algebra checks.
Finite tests verify identities/selected examples, not the full mathematical proof.
"""
from fractions import Fraction
from math import cos, sin, pi, exp, isclose
import sympy as sp

checks = 0

def verify(statement, label):
    global checks
    assert statement, label
    checks += 1

x, y = sp.symbols('x y', real=True)
r2 = x*x + y*y
X, Y, U = x/(1+r2), y/(1+r2), r2/(1+r2)
verify(sp.cancel(X**2 + Y**2 + (U-sp.Rational(1,2))**2 - sp.Rational(1,4)) == 0,
       'stereographic image lies on sphere')
verify(sp.cancel((1-U)*x-X) == 0, 'projection line x coordinate')
verify(sp.cancel((1-U)*y-Y) == 0, 'projection line y coordinate')
for a in range(-4,5):
    for b in range(-4,5):
        xx, yy = Fraction(a,3), Fraction(b,4)
        d = 1+xx*xx+yy*yy
        XX, YY, UU = xx/d, yy/d, (xx*xx+yy*yy)/d
        verify(XX*XX+YY*YY+(UU-Fraction(1,2))**2 == Fraction(1,4), 'sphere sample')
        verify((1-UU)*xx == XX and (1-UU)*yy == YY, 'collinear sample')
for a in [-2., -1., 0., 0.5, 2.]:
    for t in [-pi, -pi/2, 0., pi/3, pi]:
        w = exp(a)*complex(cos(t),sin(t))
        verify(isclose(abs(w),exp(a),rel_tol=1e-13), 'vertical-line circle')
        verify(abs(w)>0, 'exponential never zero')
for b in [-2.,-1.,0.,1.,2.]:
    for a in [-3.,-1.,0.,2.]:
        w = exp(a)*complex(cos(b),sin(b))
        verify(isclose((w/abs(w)).real,cos(b),abs_tol=1e-13) and
               isclose((w/abs(w)).imag,sin(b),abs_tol=1e-13), 'horizontal-line ray')
verify(-pi < pi <= pi, 'top of half-open fundamental strip included')
verify(not (-pi < -pi <= pi), 'bottom of half-open fundamental strip excluded')
print(f'PASS: {checks} exact/sampled mathematical assertions')
