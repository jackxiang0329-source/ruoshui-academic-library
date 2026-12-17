#!/usr/bin/env python3
"""TK040: verify the threshold with independent bracket solving and Taylor identities."""
import sympy as S
import mpmath as mp
x,l,d,u=S.symbols("x l d u",positive=True)
checks=0
def eq(a,b):
    global checks
    assert S.simplify(a-b)==0,(a,b)
    checks+=1
H=x*(1-l*S.log(x))
eq(S.diff(H,x,2),-l/x)
eq(H.subs(x,1),1)
eq(H.subs(x,S.exp(1/l)),0)
eq(S.series(d/((1+d)*S.log(1+d)),d,0,2).removeO(),1-d/2)
eq(S.series(u*S.exp(-u),u,0,3).removeO(),u-u*u)
eq(S.series(1-S.exp(-u),u,0,3).removeO(),u-u*u/2)
mp.mp.dps=90
def threshold(l):
    # Solve x(1-l log x)=1 on the decreasing branch in the original variable.
    E=mp.exp(1/l)
    lo,hi=E/mp.e,E
    f=lambda x:x*(1-l*mp.log(x))
    for i in range(345):
        z=(lo+hi)/2
        if f(z)>1: lo=z
        else: hi=z
    r=(lo+hi)/2
    assert abs(f(r)-1) < mp.mpf('1e-65')
    return r,E,f
for v in ("0.04","0.1","0.22","0.49","0.67","0.8","0.95","0.99","0.999999"):
    l=mp.mpf(v);r,E,f=threshold(l)
    below=(1+r)/2; above=(r+E)/2
    assert 1<f(below)<below<r<above and 0<f(above)<1
    assert mp.mpf("0.3")<f(mp.mpf("0.3"))<1
    for point in (mp.mpf("0.3"),below,above):
        for i in range(8):
            new=f(point)
            assert 0<new<E
            if point<1:
                assert point<new<1
            point=new
            checks+=1
    checks+=2
for v in ("0.9999","0.999999","0.99999999"):
    l=mp.mpf(v);r,_,_=threshold(l)
    assert abs((r-1)/(1-l)-2)<8*(1-l)
    checks+=1
for v in ("0.05","0.035","0.025","0.02"):
    l=mp.mpf(v);r,E,_=threshold(l)
    assert abs(l*l*E*(E-r-1/l)-mp.mpf('0.5'))<mp.mpf('1e-6')
    checks+=1
print(f"TK040：{checks} 项符号及高精度有限检查通过")
