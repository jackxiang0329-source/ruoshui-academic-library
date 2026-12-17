#!/usr/bin/env python3
"""TK056：独立求解端点与初值约束，再验证精确振幅。"""
from math import factorial
from fractions import Fraction as Q
import sympy as S

x=S.symbols('x')
checks=0
for m in range(3,19):
    a=(-1)**(m+1)*S.Rational(factorial(2*m),factorial(3*m))
    coeff = S.symbols(f'b0:{3*m}')
    poly=S.Poly(S.Rational(factorial(2*m),factorial(3*m))*x**(3*m)+sum(b*x**j for j,b in enumerate(coeff)),x)
    # Solve the constraint system directly, without using the factorization.
    ds=[poly]
    for _ in range(m+1):
        ds.append(ds[-1].diff())
    constraints=[ds[j].eval(e) for j in range(m+1) for e in [-1,1]]
    constraints.extend(ds[j].eval(0) for j in range(m-2))
    sol=S.solve(constraints,coeff)
    f=S.Poly(a*x**(m-2)*(1-x*x)**(m+1),x)
    assert len(sol)==3*m and S.Poly(poly.as_expr().subs(sol),x)==f
    assert ds[m].LC()==1 and ds[m].degree()==2*m
    assert ds[m+1].eval(-1).subs(sol)!=0 and ds[m+1].eval(1).subs(sol)!=0
    checks+=4
    D=Q(m-2,3*m)
    peak=D**(m-2)*(1-D)**(2*m+2)
    for n in range(301):
        y=Q(n,300)
        val=y**(m-2)*(1-y)**(2*m+2)
        assert val<=peak and (val==peak)==(y==D)
        checks+=1
print(f"TK056：{checks} 项独立符号与有理数有限检查通过")
