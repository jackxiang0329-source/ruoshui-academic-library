#!/usr/bin/env python3
"""PD038: exact finite-difference identities and periodic decomposition samples."""
from fractions import Fraction as Q
import sympy as S
x=S.symbols('x', real=True)
a,b,c=S.symbols('a b c', real=True)
n=0
def eq(lhs,rhs):
    global n
    assert S.simplify(lhs-rhs)==0,(lhs,rhs)
    n+=1
P=a*S.sin(2*S.pi*x)+b*S.cos(4*S.pi*x)
F=x*x+c*x+P
G=x*x+x*S.sin(2*S.pi*x)
def delta(f):
    return f.subs(x,x+1)-f
def second(f):
    return f.subs(x,x+1)-2*f+f.subs(x,x-1)
eq(second(F),2)
eq(delta(F-x*x),c)
eq(second(G),2)
eq(delta(G-x*x),S.sin(2*S.pi*x))
k=S.symbols('k',integer=True)
eq(S.diff(G,x,2).subs(x,k+S.Rational(1,4)),2-4*S.pi**2*(k+S.Rational(1,4)))
eq(S.diff(F,x,2).subs(x,x+k),S.diff(F,x,2))
eq(S.diff(G,x,2).subs(x,x+k)-S.diff(G,x,2),-4*S.pi**2*k*S.sin(2*S.pi*x))
# Arbitrary point data on a quarter-grid, repeated with period 1.
for j in range(-8,9):
    for k in range(4):
        x0=Q(j)+Q(k,4)
        for slope in (Q(-7,3),0,Q(5,4)):
            def value(t):
                p=(Q(2,7),Q(-5,9),Q(1,8),Q(-2,3))[int(4*t)%4]
                return t*t+slope*t+p
            eq(value(x0+1)-2*value(x0)+value(x0-1),2)
            eq((value(x0+1)-(x0+1)**2)-(value(x0)-x0*x0),slope)
print(f'第二十一批：{n} 项符号恒等式和精确有限检查通过。')

