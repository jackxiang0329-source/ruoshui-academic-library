#!/usr/bin/env python3
"""XZ024 与 XZ026：用不同推导验证速度、转向及全局峰。"""
from itertools import product
import sympy as S
import mpmath as mp
a,b,x,A,B=S.symbols("a b x A B",positive=True)
t=S.symbols("t",real=True)
checks=0
def eq(l,r):
    global checks
    assert S.simplify(l-r)==0,(l,r)
    checks+=1
# 用原坐标的速度向量行列式独立检验（转向率取绝对值）。
v=S.Matrix([1+a*S.cos(t),1-a*S.cos(t)])
w=v.diff(t)
eq(S.trigsimp(v.dot(v)),2*(1+a*a*S.cos(t)**2))
eq(S.det(S.Matrix.hstack(v,w)),2*a*S.sin(t))
sq=a*a*S.sin(t)**2/(2*(1+a*a*S.cos(t)**2)**3)
for j in range(-8,9):
    eq(sq.subs(t,S.pi/2+j*S.pi),a*a/2)
    eq(sq.subs(t,j*S.pi),0)
for j in range(1,36):
    c=S.Rational(j,36)
    assert S.expand((1+c*a*a)**3-(1-c)).is_positive
    checks+=1
# 直接微分，不以解答中的对数方程作为计算输入。
R=(S.sqrt(x*x+b*b)-b)/(S.sqrt(x*x+a*a)-a)
E=b/S.sqrt(x*x+b*b)-a/S.sqrt(x*x+a*a)
eq(x*S.diff(R,x)/R,E)
r=S.sqrt(A*B*(A+B))
D=A*A+A*B+B*B
eq(r*r+A**3,A*D)
eq(r*r+B**3,B*D)
eq(E.subs({a:A**S.Rational(3,2),b:B**S.Rational(3,2)}).subs(x,r),(B-A)/S.sqrt(D))
eq(A*(x*x+B**3)-B*(x*x+A**3),(B-A)*(r*r-x*x))
mp.mp.dps=55
for lo,ratio in product(("0.02","0.7","1","5","40"),("1.0001","1.09","2","19","500")):
    a0=mp.mpf(lo);b0=a0*mp.mpf(ratio)
    A0=a0**(mp.mpf(2)/3);B0=b0**(mp.mpf(2)/3)
    h=mp.sqrt(A0*B0*(A0+B0))
    R0=lambda u:(mp.sqrt(u*u+b0*b0)-b0)/(mp.sqrt(u*u+a0*a0)-a0)
    e=lambda u:u*mp.diff(R0,u)/R0(u)
    p=(B0-A0)/mp.sqrt(A0*A0+A0*B0+B0*B0)
    assert abs(e(h)-p) < mp.mpf("1e-38"), (lo,ratio,e(h),p)
    checks+=1
    for scale in ("0.01","0.5","0.99","1.01","2","100"):
        assert e(h*mp.mpf(scale))<p
        checks+=1
print(f"XZ024/XZ026：{checks} 项符号及高精度有限检查通过")
