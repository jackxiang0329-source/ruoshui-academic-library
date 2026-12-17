#!/usr/bin/env python3
"""XZ027：三点权重、同一数据的两个极端与步长优化。"""
import sympy as S
from itertools import product
a,b,x,M,e,h=S.symbols("a b x M e h",positive=True)
w=[-b/(a*(a+b)),(b-a)/(a*b),a/(b*(a+b))]
X=[-a,0,b]
checks=0
def eq(u,v):
    global checks
    assert S.simplify(u-v)==0,(u,v)
    checks+=1
for j in range(4):
    expected=[0,1,0,a*b][j]
    eq(sum(c*S.sympify(z)**j for c,z in zip(w,X)),expected)
eq(S.diff(x*(x+a)*(x-b),x).subs(x,0),-a*b)
eq(-w[0]+w[1]+w[2],2*b/(a*(a+b)))
eq(-w[0]-w[1]+w[2],2*a/(b*(a+b)))
eq(S.diff(M*h*h/6+e/h,h), (M*h**3/3-e)/h**2)
vals=(S.Rational(1,5),S.Rational(1,3),S.Rational(2,3),S.Integer(1))
d=S.Rational(3,17);m=S.Rational(5,2)
for A,B in product(vals,repeat=2):
    pts=(-A,0,B); W=[c.subs({a:A,b:B}) for c in w]
    y=(S.Rational(-4,9),S.Rational(3,5),S.Rational(7,11))
    base=S.interpolate(list(zip(pts,y)),x)
    Q=S.interpolate([(z,d*S.sign(c)) for z,c in zip(pts,W)],x)
    g=Q-m*x*(x+A)*(x-B)/6
    center=sum(c*z for c,z in zip(W,y))
    rad=m*A*B/6+d*2*max(A,B)/(min(A,B)*(A+B))
    for sign in (-1,1):
        f=base+sign*g
        eq(S.diff(f,x).subs(x,0),center+sign*rad)
        eq(S.diff(f,x,3),-sign*m)
        for p,v in zip(pts,y):
            assert abs(f.subs(x,p)-v)<=d
            checks+=1
    assert (sum(abs(c) for c in W)*S.sqrt(A*B)==1)==(A==B)
    checks+=1
for E, optimum in [(S.Rational(1,81),S.Rational(1,3)),(S.Rational(1,3),S.Integer(1)),(S.Integer(1),S.Integer(1))]:
    eq(S.Min(1,(3*E)**S.Rational(1,3)),optimum)
    R=lambda u:u*u/6+E/u
    for j in range(1,13):
        z=S.Rational(j,12)
        assert R(z)>=R(optimum) and (R(z)==R(optimum))==(z==optimum)
        checks+=1
print(f"XZ027：{checks} 项符号及精确有理数有限检查通过")
