#!/usr/bin/env python3
"""第二十七轮关键式检查，不替代全称证明。"""
import sympy as S
x,t,u,s,v,d,a,r,delta=S.symbols('x t u s v d a r delta',positive=True)
checks=[]
def eq(name,lhs,rhs):
    assert S.simplify(lhs-rhs)==0,name
    checks.append(name)
assert S.limit(-3/(2*S.sqrt(x)),x,0,dir='+') == -S.oo; checks.append('PD030-right-second-quotient')
eq('PD030-right-derivative',S.diff(-x-x**S.Rational(3,2),x),-1-S.Rational(3,2)*S.sqrt(x))
eq('PD032-derivative',S.diff(x*x+x**3*S.sin(1/x),x)/x,2+3*x*S.sin(1/x)-S.cos(1/x))
eq('PD032-Peano',S.limit(x*S.sin(1/x),x,0,dir='+'),0)
eq('PD033-primitive-test',S.integrate(((x+t)**3-(x-t)**3)/(2*t),(x,0,1)),1+t*t)
eq('PD041-square',S.diff(S.sqrt(1+x*x),x,2),(1+x*x)**(-S.Rational(3,2)))
eq('PD041-root',S.diff((1+x*x)**S.Rational(1,4),x,2),(2-x*x)/(4*(1+x*x)**S.Rational(7,4)))
f=x*x*(1-x)**2
eq('PD080-derivative',S.diff(f,x,2),2-12*x+12*x*x)
for k in (0,1):
    eq('PD080-boundary-'+str(k),f.subs(x,k),0)
    eq('PD080-derivative-boundary-'+str(k),S.diff(f,x).subs(x,k),0)
eq('PD080-negative',S.diff(f,x,2).subs(x,S.Rational(1,2)),-1)
eq('PD087-volume1',S.pi*S.integrate(1,(x,-1,1)),2*S.pi)
eq('PD087-volume2',S.pi*S.integrate(S.Rational(1,4),(x,-2,2)),S.pi)
eq('ZM090-regularization',r*r/(r+delta)-(r-delta),delta**2/(r+delta))
print(f'{len(checks)}/{len(checks)} 通过')
