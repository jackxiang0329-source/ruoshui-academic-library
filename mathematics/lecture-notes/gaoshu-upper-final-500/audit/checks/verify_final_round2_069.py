"""第69批：精确公式、锐例与历史档案可逆合并的回归。"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import re
import sympy as s

root=Path(__file__).resolve().parents[2]
x,t,u,a,b,c,p=s.symbols("x t u a b c p", real=True)
# XZ002 / XZ012: independent finite-term normalizations at all regimes.
for v,alpha,want in ((F(3,2),F(3,2),F(1,6)),(2,3,F(-1,3)),(3,5,F(-1,2))):
    lo=min(2*v-1,3*v-3)
    assert lo==alpha and (F(-1,2)*(2*v-1==lo)+F(1,6)*(3*v-3==lo))==want
for n in (8,16,32,64):
    q=((1+F(1,n))**n-(1-F(1,n))**n)/2
    assert q < (s.E-s.exp(-1))/2
# XZ030 / XZ032 and JS027: signed values, distinct and coincident jumps.
assert [F((-1)**k+2*2**k,3) for k in range(5)]==[1,1,3,5,11]
assert s.simplify(-s.exp(s.log(4)/3)+4*s.exp(-2*s.log(4)/3))==0
for A,C in ((2,1),(-4,4),(3,1),(1,4)):
    v=s.series(s.sqrt(1+A*x+C*x*x),x,0,5).removeO()
    assert v.coeff(x,4)==F((A*A-4*C)*(4*C-5*A*A),128)
for A,B in ((1,2),(1,1),(4,2),(-1,2)):
    k=s.Abs(x*x-A)-B*s.Abs(x-A)
    roots={s.Integer(A)}
    if A>0: roots.update((-s.sqrt(A),s.sqrt(A)))
    for r in roots:
        expected=(4*s.sqrt(A) if A>0 and r*r==A else 0)-(2*B if r==A else 0)
        assert s.limit((k-k.subs(x,r))/(x-r),x,r,dir="+")-s.limit((k-k.subs(x,r))/(x-r),x,r,dir="-")==expected
# XZ056 / XZ058 / XZ061 / XZ062 / XZ064 exact integration identities.
for m in (2,3,5,8):
    fn=lambda n:(n+1)*u**n-n*u**(n+1)
    assert s.factor(fn(m)-fn(m+1))==(m+1)*u**m*(u-1)**2
    assert s.diff(fn(m)-fn(m+1),u).subs(u,F(m,m+2))==0
    zz=s.symbols("z")
    assert s.expand((zz+1/zz)**(2*m)).coeff(zz,0)==s.binomial(2*m,m)
    assert s.expand((zz-1/zz)**(2*m)).coeff(zz,0)==(-1)**m*s.binomial(2*m,m)
assert s.series(s.log(1+u)/u,u,0,3).removeO().coeff(u,1)==F(-1,2)
assert s.series((1+c*t)**-1+t*(1+c*t)**-2,t,0,2).removeO().coeff(t,1)==1-c
assert s.series(s.sqrt(2-t),t,0,2).removeO().coeff(t,1)==-s.sqrt(2)/4
assert s.series(1/s.sqrt(2-t),t,0,2).removeO().coeff(t,1)==s.sqrt(2)/8
# PD005 / PD006 / PD011 / PD012 / PD015: realizations, order and sharp counterexamples.
for n in (2,4,12):
    xx=F(1,n+F(1,4))
    assert s.floor(1/xx)==n and 0<=F(1,n)-xx<=xx**2/(1-xx)
    assert s.sin(2*s.pi/xx)==1
for a1,b1 in ((0,F(1,3)),(-F(1,5),F(1,5)),(F(2,5),F(2,5))):
    eta=(a1+b1)/2+(b1-a1)*s.sin(t)/2
    assert s.simplify(eta.subs(t,s.pi/2))==b1 and s.simplify(eta.subs(t,-s.pi/2))==a1
for cc in (F(1,3),F(1,2),F(2,3)):
    assert 0<cc<1 and F(3,2)*F(1,3)==F(1,2)
roots=(-s.sqrt(1+x),-s.sqrt(1-x),s.sqrt(1-x),s.sqrt(1+x))
assert [s.expand(sum(r**k for r in roots)) for k in range(1,5)]==[0,4,0,4+4*x*x]
for d in (1,2,4):
    seq=lambda n:(-1)**(n//d)
    assert all(seq(n+d)+seq(n)==seq(n+3*d)+seq(n)==0 for n in range(1,12))
# PD040 / PD052 / PD067: normalized endpoint bounds and exact derivative/defect.
aa,bb=s.symbols('aa bb', positive=True)
rat=(aa-bb)/(2*(aa+bb))
assert s.simplify(s.diff(rat,aa)-bb/(aa+bb)**2)==0
assert s.simplify(s.diff(rat,bb)+aa/(aa+bb)**2)==0
fx=s.log(s.exp(x)+s.exp(-x))+a*x
assert s.simplify(s.diff(fx,x)-(s.exp(2*x)-1)/(s.exp(2*x)+1)-a)==0
for k in (1,2,3):
    f=x**(1+k)/(2**(1+k)-2)
    assert s.expand(f.subs(x,2*x)-2*f)==x**(1+k)
    assert s.integrate(f,(x,0,1))==F(1,(2**(1+k)-2)*(k+2))
# JS002 / JS012 / JS018: coefficients via symbolic rather than shared source.
b1=(1-p)/2
co=s.series(s.log(1+x+b1*x*x)/x-s.log(1+p*x)/(p*x),x,0,3).removeO()
assert s.simplify(co.coeff(x,2)+(2*p-1)*(p-1)/6)==0
lr=s.series(s.log(1+x)-2*s.log(1+x/2),x,0,4).removeO()
assert lr==-x*x/4+x**3/4
assert s.series(s.atan(x)*s.log(1+x*x)-3*(x-s.atan(x)),x,0,6).removeO()==-7*x**5/30
# JS042 / 044 / 046 / 048 / 050 / 057 / 062.
assert s.simplify(s.diff(x*s.atan(x)-s.log(1+x*x)/2,x)-s.atan(x))==0
D=(s.atan(x)-s.atan(x/a))/(a-1)
assert s.simplify(s.diff(D,x)-(a-x*x)/((1+x*x)*(a*a+x*x)))==0
fa=(s.exp(a*x)*(a*s.sin(x)-s.cos(x))+1)/(1+a*a)
assert s.simplify(s.diff(fa,x)-s.exp(a*x)*s.sin(x))==0
g=1-s.atan(x)/x-s.log(1+x*x)/2
assert s.series(-g/x**2,x,0,4).removeO()==F(1,6)-x*x/20
assert s.simplify(s.diff(-(1+b)*x/(2*(x*x-1))+(1-b)*s.log((x-1)/(x+1))/4,x)-(x*x+b)/(x*x-1)**2)==0
S=s.symbols("S",positive=True)
az=(1+S*S)/(1+4*S*S)
assert s.simplify(az/(1+S*S)-1/(1+4*S*S))==0
assert s.limit(az,S,0)==1 and s.limit(az,S,s.oo)==F(1,4)
assert s.series(s.log(1+x)/x,x,0,8).removeO().coeff(x,5)==F(-1,6)
# ZM002: the two quartic terms in the normalized recurrence cancel.
e=s.symbols('e')
d=8*e; mid=1+d*d/16
diff=s.series(mid-s.sqrt(mid*mid-d*d/4),e,0,6).removeO()
assert s.simplify(diff-8*e*e)==0
# ZM005 complete-grid finite certification of inverse and attaining signs.
for n,m in ((1,2),(1,5),(2,5),(3,6)):
    eps=[F(1,k+2) for k in range(m)]
    weights=[F(k*k+1) for k in range(1,m+1)]
    def value(bs):
        aa=[bs[0]]+[bs[k]-weights[k-1]/weights[k]*bs[k-1] for k in range(1,m)]
        assert all(sum(weights[i]*aa[i] for i in range(k+1))/weights[k]==bs[k] for k in range(m))
        return abs(sum(aa[n:m]))
    want=eps[m-1]+weights[n-1]/weights[n]*eps[n-1]+sum((1-weights[k]/weights[k+1])*eps[k] for k in range(n,m-1))
    assert max(value([s1*z for s1,z in zip(signs,eps)]) for signs in product((-1,1),repeat=m))==want
# ZM033 / ZM044 / ZM047 / ZM048 / ZM049 / ZM053.
W=x*x*(1-x)**2
assert s.diff(x*W,x,5)==120 and s.expand(s.diff(x*x*W,x,5))==720*x-240
P=x*x+x*s.sin(x)*s.cos(x)-2*s.sin(x)**2
assert s.trigsimp(s.diff(P,x,2)-4*s.sin(x)*(s.sin(x)-x*s.cos(x)))==0
assert s.trigsimp(s.diff((1/x-s.cot(x))/x,x)*x**3*s.sin(x)**2-P)==0
for n in range(2,7):
    fn=x*(n-x)*s.prod((x-k)**2 for k in range(1,n))
    assert s.degree(s.diff(fn,x,2),x)==2*n-2
ww=1-(s.sinh(a-x)+s.sinh(x))/s.sinh(a)
assert s.simplify(s.diff(ww,x,2)-ww)==-1 
for d1 in (F(5,6),F(7,6)):
    fn=x**4/12-d1*x**3/6+(d1/2-F(1,3))*x*x/2
    assert s.diff(fn,x).subs(x,0)==s.diff(fn,x).subs(x,1)==0
    assert -fn.subs(x,1)==(1-d1)/12
v,B=s.symbols('v B',positive=True)
assert s.integrate(v-B*t,(t,0,v/B))==v*v/(2*B)
# ZM074 / ZM077: exact integral factor and repeated tail derivative check.
assert s.simplify(s.integrate((1-t)*s.exp(t),(t,0,1))-(s.E-2))==0
P=s.sin(x); Q=-s.cos(x); S=-s.sin(x)
tail=-P/x-Q/x**2-2*S/x**3
assert s.simplify(s.diff(tail,x)+s.diff(P,x)/x-6*S/x**4)==0
# Assembly status and reversible snapshot guard.
ids=["XZ056","XZ058","XZ061","XZ062","PD067","JS012","ZM002","ZM044","ZM048","XZ032","XZ030","JS018","JS027","XZ002","XZ012","PD006","PD005","PD015","PD040","PD052","JS042","ZM033","ZM047","ZM049","ZM053","PD011","PD012","JS002","JS057","XZ064","ZM074","ZM077","JS062","JS044","JS046","JS048","JS050"]
registered={r[0]:r for r in (line.split('\t') for line in (root/'audit/final-review.tsv').read_text().splitlines()[1:])}
assert len(registered)==500 and all(r[4]!='需整改' for r in registered.values())
assert all(registered[id][4]=='初步复核符合' and registered[id][5]=='待全书比对' for id in ids+['ZM005'])
arc=root/'audit/imported-math-analysis'
merged=(arc/'candidates.md').read_bytes()
readme=(arc/'README.md').read_text()
assert set(p.name for p in arc.iterdir())=={'README.md','candidates.md'}
for n,h in re.findall(r'\| (6[3-7]) \| \x60([0-9a-f]{40})\x60',readme):
    raw=merged.split(f'<!-- imported-candidate-round:{n} -->\n'.encode(),1)[1].split(f'\n<!-- /imported-candidate-round:{n} -->\n'.encode(),1)[0]
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==h
    assert f'#第{n}轮原稿' in readme and f'/round{n}-candidate-replacements.md' in readme
assert len(re.findall(rb'<!-- imported-candidate-round:6[3-7] -->',merged))==5
print("第69批：参数极值、反演尺度、锐例、有限尾段与五件归档原稿完整性核对通过。")

