#!/usr/bin/env python3
import sympy as s
x,t,r=s.symbols('x t r',real=True)
n=s.symbols('n',positive=True,integer=True)
Q=s.Rational
checks=[]
def eq(name,a,b):
 assert s.simplify(a-b)==0,(name,a,b)
 checks.append(name)
eq('compound limit',s.limit((s.sqrt(1+s.sin(x)**2)-1)/x**2,x,0),Q(1,2))
eq('relative area error',2*Q(1,500)+Q(1,500)**2,Q(1001,250000))
eq('cube-root derivative',s.diff(x**Q(1,3),x).subs(x,8),Q(1,12))
eq('cube-root curvature',-s.diff(x**Q(1,3),x,2).subs(x,8),Q(1,144))
eq('antiderivative',s.diff(-1/x,x),1/x**2)
eq('gamma integral',s.integrate(x**5*s.exp(-3*x*x),(x,0,s.oo)),Q(1,27))
eq('square section volume',s.integrate(4*(4-x*x),(x,-2,2)),Q(128,3))
u=2*s.exp(3*t)+s.exp(t);v=2*s.exp(3*t)-s.exp(t)
eq('system u',s.diff(u,t),2*u+v);eq('system v',s.diff(v,t),u+2*v)
eq('system initial u',u.subs(t,0),3);eq('system initial v',v.subs(t,0),1)
eq('Jordan system',s.diff(t*s.exp(t),t),t*s.exp(t)+s.exp(t))
eq('line coplanarity',s.Matrix([1,0,1]).dot(s.Matrix([1,1,0]).cross(s.Matrix([0,1,-1]))),0)
e=[1-Q(9,7),2-Q(9,7)-Q(2,7),2-Q(9,7)-3*Q(2,7)]
eq('residual sum',sum(e),0);eq('residual moment',e[1]+3*e[2],0);eq('residual norm',sum(i*i for i in e),Q(2,7))
eq('parameter first derivative',s.integrate(x,(x,0,1)),Q(1,2));eq('parameter second derivative',s.integrate(-x*x,(x,0,1)),-Q(1,3))
eq('Stokes direct',s.integrate(s.cos(t)**2,(t,0,2*s.pi)),s.pi)
eq('Fourier cosine coefficient',2/s.pi*s.integrate(x*x*s.cos(n*x),(x,0,s.pi)),4*(-1)**n/n**2)
for name in checks:print('PASS',name)
print(f'{len(checks)} V8 symbolic checks passed.')
