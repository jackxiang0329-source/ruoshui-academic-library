#!/usr/bin/env python3
"""TK052：闭式根、拼接常数及临界常数的符号和高精度检查。"""
import sympy as S
import mpmath as mp
x,a,d,t=S.symbols('x a d t',positive=True)
A=1+S.sqrt(2);c=A-2;K=1+A*A
checks=0
def eq(u,v):
    global checks
    assert S.simplify(u-v)==0,(u,v)
    checks+=1
numer=-(a-2)*x*x+2*x-a
eq(S.diff(S.log(1+x*x)-a*S.log(1+x),x),numer/((1+x*x)*(1+x)))
for sig in (-1,1):
    eq(numer.subs(x,(1+sig*S.sqrt(1-a*(a-2)))/(a-2)),0)
eq(numer.subs(a,A-d),-c*(x-A)**2+d*(1+x*x))
eq(K*c,2*S.sqrt(2))
eq(S.integrate(1-t*t,(t,-1,1)),S.Rational(4,3))

mp.mp.dps=75
A=1+mp.sqrt(2)
c=A-2; K=1+A*A; D=mp.sqrt(K/c)
ref=8*D/(3*(1+A))
for p in ("2.025","2.08","2.16","2.25","2.39"):
    a=mp.mpf(p)
    v=mp.sqrt(1-a*(a-2))
    u,w=(1-v)/(a-2),(1+v)/(a-2)
    phi=lambda x:mp.log1p(x*x)-a*mp.log1p(x)
    g=lambda x:2*x/(1+x*x)-a/(1+x)
    for x in (u/2,(u+w)/2,2*w):
        nodes=[0]+[y for y in (u,w) if y<x]+[x]
        raw=mp.quad(lambda z:abs(g(z)),nodes)
        closed=-phi(x) if x<u else phi(x)-2*phi(u) if x<w else -phi(x)+2*(phi(w)-phi(u))
        assert abs(raw-closed)<mp.mpf("1e-65"),(p,x,raw,closed)
        checks+=1
for scale in ("1e-3","1e-5","1e-7","1e-10","1e-15","1e-22"):
    delta=mp.mpf(scale)
    a=A-delta
    u,w=[(1+j*mp.sqrt(1-a*(a-2)))/(a-2) for j in (-1,1)]
    for j,y in [(-1,u),(1,w)]:
        assert abs((y-A)/mp.sqrt(delta)-j*D)<15*mp.sqrt(delta)
        checks+=1
    work=2*mp.quad(lambda x:((-(a-2)*x*x+2*x-a)/((1+x*x)*(1+x))),[u,w])
    assert abs(work/(ref*delta**(mp.mpf(3)/2))-1)<4*mp.sqrt(delta),(scale,work)
    checks+=1
print(f"TK052：{checks} 项符号及高精度有限检查通过")
