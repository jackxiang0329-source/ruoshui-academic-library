#!/usr/bin/env python3
"""第26轮关键式及构造反例核验；不替代一般证明。"""
import sympy as S
x,t,C,k,B,p,R,z = S.symbols('x t C k B p R z', positive=True)
checks=[]
def eq(name,l,r):
    assert S.simplify(l-r)==0,name
    checks.append(name)
eq('PD020-residual',(-C)-2*(-C),C)
eq('PD026-derivative',S.diff(x*S.diff(S.log(x)+C*x,x),x),C)
eq('PD042-Newton',(-S.log(4))-(S.Rational(1,4)-1)/S.Rational(1,4),3-S.log(4))
f=lambda x:S.exp(x)-x-1
eq('PD042-descent-failure',f(3-S.log(4))-f(-S.log(4)),(S.exp(3)-13)/4)
eq('PD048-logarithmic-derivative',S.diff(S.log(x**p),x)*x,p)
eq('PD048-counterexample', S.limit(x*S.diff(S.log(x**2*S.log(2+x)),x),x,S.oo),2)
for n in range(1,6):
    eq(f'PD058-{n}',sum((-1)**(n-j)*S.binomial(n,j)*(x+j*t)**n for j in range(n+1)),S.factorial(n)*t**n)
eq('ZM024-counterexample', S.diff(C*x**3+x**4*S.sin(1/x),x)/x**2,3*C+4*x*S.sin(1/x)-S.cos(1/x))
eq('ZM065-quadratic',k**2-2*C*k+C,k**2-C*(2*k-1))
for n in range(1,5):
    eq(f'ZM065-power-{n}',x*S.integrate((B*t**(n-1))**2,(t,0,x)),S.Rational(n*n,2*n-1)*S.integrate(B*t**(n-1),(t,0,x))**2)
c=S.sqrt(2)/2
A=S.pi-4*S.asin(z)+4*z*S.sqrt(1-z*z)
eq('ZM092-section-join',A.subs(z,c),4*(1-c*c))
eq('ZM092-volume',2*S.integrate(A,(z,0,c))+8*S.integrate(1-z*z,(z,c,1)),16-8*S.sqrt(2))
print(f'{len(checks)}/{len(checks)} 通过')
