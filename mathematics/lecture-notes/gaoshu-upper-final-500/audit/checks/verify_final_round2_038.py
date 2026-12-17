#!/usr/bin/env python3
"""PD064：符号检验导数和极值，再独立高精度积分验证跨周期拼接。"""
import sympy as S
import mpmath as M

c,t=S.symbols('c t',positive=True)
derivative=c*(1+t*t)/(1+c*c*t*t)-1
assert S.cancel(derivative-(c-1)*(1-c*t*t)/(1+c*c*t*t))==0
assert S.simplify(derivative.subs(t,1/S.sqrt(c)))==0
M.mp.dps=45
checks=2
pi=M.pi
for e in map(M.mpf, ['0.03125','0.125','0.5','2','12']):
    C=M.sqrt(e*e+4)/e
    def f(x):
        return e*M.sqrt(e*e+4)/(e*e+4*M.sin(x/2)**2)
    def F(x):
        k=M.floor((x+pi)/(2*pi))
        u=x-2*k*pi
        if abs(abs(u)-pi)<M.mpf('1e-41'):
            return x
        return 2*k*pi+2*M.atan(C*M.tan(u/2))
    for k in range(-3,4):
        for p in ['-0.5','-0.45','-0.001','0','0.113','0.49','0.5']:
            u=2*pi*M.mpf(p)
            assert abs(2*k*pi+M.quad(f,[0,u/4,u])-F(2*k*pi+u))<M.mpf('1e-36')
            checks+=1
        h=M.mpf('1e-14')
        edge=(2*k+1)*pi
        for d in (-h,h):
            assert abs((F(edge+d)-F(edge))/d - f(edge))<M.mpf('1e-24')
            checks+=1
    u=2*M.atan(1/M.sqrt(C))
    upper=pi-4*M.atan(1/M.sqrt(C))
    assert abs(F(u)-u-upper)<M.mpf('1e-40')
    assert abs(F(-u)+u+upper)<M.mpf('1e-40')
    checks+=2
    for j in range(-120,121):
        u=pi*j/120
        assert abs(F(u)-u)<=upper+M.mpf('1e-42')
        checks+=1
for e in map(M.mpf,['0.001','0.0001','0.00001']):
    for j in range(-30,31):
        y=M.mpf(j)/5
        val=2*M.atan(M.sqrt(e*e+4)/e*M.tan(e*y/2))
        assert abs(val-2*M.atan(y))<3*e*e
        checks+=1
print(f"PD064：{checks} 项符号与高精度有限检查通过")
