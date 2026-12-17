#!/usr/bin/env python3
"""TK095：符号反代和各类端点的独立积分检查。"""
import sympy as S
import mpmath as M

p=S.symbols('p',real=True)
assert S.simplify(S.diff(p/S.sqrt(1+p*p),p)-(1+p*p)**(-S.Rational(3,2)))==0
x,l=S.symbols('x l', positive=True)
s=l*(x*x-2*x)
v=s/S.sqrt(1-s*s)
assert S.simplify(S.diff(v,x)-2*l*(x-1)/(1-s*s)**S.Rational(3,2))==0
M.mp.dps=48
checks=2
for l in map(M.mpf,['0.02','0.2','0.47','0.9','0.99','1','1.01','1.2','2','10','90']):
    if l<1:
        r=1+M.sqrt(1+1/l)
        sign=1
    else:
        r=1-M.sqrt(1-1/l)
        sign=-1
    def slope(t):
        s=l*t*(t-2)
        return s/M.sqrt(1-s*s)
    assert abs(l*r*(r-2)-sign)<M.mpf('1e-43')
    checks+=1
    for j in range(1,100):
        t=r*j/100
        y=slope(t)
        assert abs(y/M.sqrt(1+y*y)-l*t*(t-2))<M.mpf('1e-43')
        checks+=1
    for j in (8,10,12):
        d=M.mpf(10)**(-j)
        tail=M.quad(slope,[r-d,r-d/2])
        if l!=1:
            C=sign/M.sqrt(4*l*abs(r-1))
            expected=C*2*(1-1/M.sqrt(2))
            assert abs(tail/M.sqrt(d)-expected)<M.mpf('2e-5')
        else:
            assert abs(tail+M.log(2)/M.sqrt(2))<M.mpf('1e-15')
        checks+=1
print(f"TK095：{checks} 项符号和高精度有限检查通过")
