import sympy as s
from fractions import Fraction as F
import mpmath as m
x,a,b,u=s.symbols('x a b u', positive=True)
P=s.atan(x)-a*x/s.sqrt(1+x*x)-b*x*x/(1+x*x)
f=1/(1+x*x)-a/(1+x*x)**s.Rational(3,2)-2*b*x/(1+x*x)**2
h=s.asin(u)/u
checks=[s.simplify(s.diff(P,x)-f),s.simplify(s.diff(h,u)-(u/s.sqrt(1-u*u)-s.asin(u))/u**2),s.series(h,u,0,5).removeO()-1-u*u/6-3*u**4/40,s.series(s.diff(h,u),u,0,4).removeO()-u/3-3*u**3/10]
assert all(s.simplify(c)==0 for c in checks)
count=len(checks)
m.mp.dps=50
H=lambda t:m.asin(t)/t
D=lambda t:(t/m.sqrt(1-t*t)-m.asin(t))/t**2
for t in map(m.mpf,['0.001','0.01','0.1','0.3','0.7','0.95','0.999']):
    B=D(t); A=H(t)-B*t
    assert B>0; count+=1
    assert abs(m.asin(t)-A*t-B*t*t)<m.mpf('1e-45'); count+=1
    for v in map(m.mpf,['0.0001','0.02','0.2','0.5','0.8','0.99','0.9999']):
        assert H(v)-B*v>=A-m.mpf('1e-45'); count+=1
for ys in [[F(0),F(3,4),F(1,4),F(1)],[F(0),F(1,5),F(4,5),F(2,5),F(3,5),F(1)],[F(0),F(1,3),F(2,3),F(1)]]:
    D0=max(ys[i]-ys[j] for i in range(len(ys)) for j in range(i,len(ys)))
    hi=[max(ys[:i+1]) for i in range(len(ys))]; lo=[min(ys[i:]) for i in range(len(ys))]
    g=[(v+w)/2 for v,w in zip(hi,lo)]
    assert g[0]==0 and g[-1]==1; count+=1
    assert all(v<=w for v,w in zip(g,g[1:])); count+=1
    assert max(abs(v-w) for v,w in zip(g,ys))==D0/2; count+=1
    assert all(v-w<=D0 for v,w in zip(hi,lo)); count+=1
print(f'{count} assertions passed (symbolic identities, finite numerical and rational samples; not a substitute for general proofs).')
