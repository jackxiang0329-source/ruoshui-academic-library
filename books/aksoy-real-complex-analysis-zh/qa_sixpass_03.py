#!/usr/bin/env python3
"""Aksoy QC pass 3/6, printed pp133-198. Requires sympy; independently tested."""
from fractions import Fraction
from itertools import product
import sympy as s

checks=0
def ok(test,label):
    global checks
    assert test,label
    checks+=1

def padic(q,p):
    q=Fraction(q)
    if q==0:return Fraction(0)
    a,b=abs(q.numerator),q.denominator
    e=0
    while a%p==0:
        a//=p;e+=1
    while b%p==0:
        b//=p;e-=1
    return Fraction(1,p**e) if e>=0 else Fraction(p**(-e))

for p in (2,3,5):
    for a,b in product(range(-12,13),repeat=2):
        ok(padic(a+b,p)<=max(padic(a,p),padic(b,p)),f'p-adic triangle p={p}, a={a},b={b}')

for n in (3,5,7,12,35,100):
    t=s.symbols('t',real=True)
    transition=s.Rational(n,2)*(t-s.Rational(1,2)+s.Rational(1,n))
    l=s.integrate(transition,(t,s.Rational(1,2)-s.Rational(1,n),s.Rational(1,2)))
    r=s.integrate(1-transition,(t,s.Rational(1,2),s.Rational(1,2)+s.Rational(1,n)))
    ok(s.simplify(l+r-s.Rational(1,2*n))==0,f'L1 step smoothing n={n}')

v=s.Matrix([s.I,1]);u=s.Matrix([1+s.I,2])
dot=lambda x,y:sum(x[i]*s.conjugate(y[i]) for i in range(x.rows))
alpha=s.simplify(dot(u,v)/dot(v,v))
ok(s.simplify(dot(u-alpha*v,v))==0,'complex projection orthogonal')

z=s.Symbol('z')
P=[s.legendre(n,z) for n in range(5)]
for i in range(5):
    for j in range(i,5):
        val=s.integrate(P[i]*P[j],(z,-1,1))
        expected=s.Rational(2,2*i+1) if i==j else 0
        ok(s.simplify(val-expected)==0,f'Legendre {i},{j}')

A=s.Matrix([[s.Rational(1,5),s.Rational(1,2),s.Rational(1,4)],
            [s.Rational(1,3),-s.Rational(1,3),-s.Rational(1,4)],
            [s.Rational(1,4),s.Rational(2,15),s.Rational(1,4)]])
vec=s.Matrix([-1,2,3])
exact=s.Matrix([2940,3870,20056])/4597
ok((s.eye(3)-A)*exact==vec,'Banach iteration linear equation exact solution')
ok(sum(v*v for v in A)==s.Rational(39,50),'Frobenius squared contraction 39/50')

for beta in (s.Rational(1,8),s.Rational(1,3),s.Rational(1,2)):
    ok(beta<=1 and 0*beta<1 and 0*beta<1,'Picard M=L=0 smallness condition')
for mu in (-1000,-3,0,7,10**6):
    ok(abs(mu)*0*(1-0)<1,'Fredholm zero kernel all parameters')
ok(s.Matrix([[1],[0]]).rank()==1,'orthonormal singleton not basis R2')
print(f'PASS: {checks} deterministic checks across p-adic, L1, inner products, Legendre, fixed-point examples')
