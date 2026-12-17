#!/usr/bin/env python3
"""PD056: derivative identities, exact parameter witnesses and equality examples."""
from fractions import Fraction as Q
import sympy as sp

x, q = sp.symbols("x q", positive=True)
a = sp.symbols("a", real=True)
f = sp.Function("f")
ratio = f(q*x)/f(x)
n = 0

def check(condition):
    global n
    assert condition
    n += 1

check(sp.cancel(x*sp.diff(ratio,x)/ratio
                - (q*x*sp.Subs(sp.diff(f(x), x), x, q*x)/f(q*x)
                   - x*sp.diff(f(x),x)/f(x))) == 0)
F = x*x+a*x+1
check(sp.cancel(sp.diff(x*sp.diff(F,x)/F,x)-(a*x*x+4*x+a)/F**2) == 0)
check(sp.expand(F-(x-1)**2-(a+2)*x) == 0)
check(sp.diff(F,x,2) == 2)
check(sp.factor((a*x*x+4*x+a).subs(x,-a/8)) == a*(a**2+32)/64)

def fun(a,x):
    return x*x+a*x+1

def E(a,x):
    return x*(2*x+a)/fun(a,x)

for a in map(lambda k: Q(k,16), range(-31,49)):
    for x in (Q(1,128),Q(1,4),Q(1),Q(5,2),Q(7)):
        check(fun(a,x)>0)
    if a < 0:
        x = -a/32
        for q in (Q(2),Q(3),Q(4)):
            check(E(a,q*x)<E(a,x))
    else:
        for x in (Q(1,8),Q(2,3),Q(5,2)):
            for q in (Q(2),Q(3),Q(4)):
                check(E(a,q*x)>E(a,x))

for p in range(-4,5):
    for q in (Q(5,4),Q(2),Q(7,3)):
        for x in (Q(2,5),Q(7,5),Q(7)):
            check(3*(q*x)**p/(3*x**p)==q**p)

# A finite exact witness to failure of the question's universal claim.
a, q, u, v = -1, Q(2), Q(1,32), Q(1,16)
check(fun(a,q*u)/fun(a,u)>fun(a,q*v)/fun(a,v))

print(f"第十九批：{n} 项符号恒等式和精确有理数检查通过。")

