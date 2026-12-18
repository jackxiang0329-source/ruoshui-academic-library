#!/usr/bin/env python3
"""JS094 临界驻点及远端漂移、TK093 非零分支、审校入口回归。"""
from pathlib import Path
import re
import sympy as s
import mpmath as m
ROOT=Path(__file__).resolve().parents[2]
x,C,b,u=s.symbols('x C b u',real=True,nonzero=True)
Y=(1+x*x)*(C+s.atan(x))
assert s.simplify((1+x*x)*s.diff(Y,x)-2*x*Y-(1+x*x))==0
B=-s.atan(x)-1/(2*x)
assert s.simplify(s.diff(B,x)-(1-x*x)/(2*x*x*(1+x*x)))==0
assert s.simplify(s.diff(Y,x)-2*x*(C-B))==0
D=s.atan(u)-u/2
assert s.limit(D/u,u,0)==s.Rational(1,2)
assert s.limit((2*D-u)/(2*D**2*u),u,0)==-s.Rational(4,3)
m.mp.dps=70
B=lambda t:-m.atan(t)-1/(2*t)
peak=-m.pi/4-m.mpf('.5')
edge=-m.pi/2
assert peak>edge
def bisect(fun,l,r):
    fl,fr=fun(l),fun(r)
    assert fl*fr<0
    for _ in range(250):
        c=(l+r)/2
        fc=fun(c)
        if not fc:return c
        if fc*fl>0:l,fl=c,fc
        else:r,fr=c,fc
    return (l+r)/2
finite=0
for j in range(1,26):
    # Stage 1: exact edge and points below, one upper crossing of B.
    a=edge-m.mpf(j-1)/9
    l=bisect(lambda x:B(x)-a,m.mpf('1e-4'),m.mpf(1))
    assert l<1 and B(l/2)<a<B((1+l)/2)
    assert all(B(z)>a for z in (m.mpf(1),m.mpf(10),m.mpf('1e5')))
    # Stage 2: two distinct crossings for parameters strictly between the breakpoints.
    a=edge+(peak-edge)*j/26
    l=bisect(lambda x:B(x)-a,m.mpf('1e-4'),m.mpf(1))
    r=bisect(lambda x:B(x)-a,m.mpf(1),m.mpf('1e5'))
    assert l<1<r
    for z,sgn in ((l/2,1),((1+l)/2,-1),((1+r)/2,-1),(2*r,1)):
        assert m.sign(a-B(z))==sgn
    finite+=1
for d in (m.mpf('1e-3'),m.mpf('1e-5'),m.mpf('1e-8')):
    u0=bisect(lambda z:m.atan(z)-z/2-d,d,3*d)
    R=1/u0
    assert abs(d*R-m.mpf('.5'))<2*d*d
    assert abs((R-1/(2*d))/d+m.mpf(4)/3)<20*d*d
Y=2/(x*(1+2/b-(x-2)**2))
assert s.cancel(s.diff(Y,x)+Y/x-x*(x-2)*Y**2)==0
assert s.cancel(Y.subs(x,1)-b)==0
assert s.limit(Y.subs(b,-2)*(2-x)**2,x,2,dir='-')==-1
assert s.limit(x**2*Y.subs(b,s.Rational(2,3)),x,0,dir='+')==s.Rational(1,2)
u0=s.cancel(1/Y)
assert s.simplify(s.diff(u0/x,x)-(2-x))==0
# Audited historical URLs each retain a single maintained link.
hub=ROOT/'audit'/'history'/'README.md'
rules=(ROOT/'audit'/'README.md').read_text()
assert 'history/README.md#批次索引' in rules
assert hub.read_text().count('## 批次索引')==1
for name in ('final-review-round1.md','final-review-round2-01-20.md',
             'final-review-round2-21-40.md','final-review-round2-41-56.md'):
    assert name not in rules and hub.read_text().count(']('+name+')')==1
    assert (hub.parent/name).is_file()
assert (hub.parent/'../final-review-round2.md').is_file()
print(f'JS094: {finite} parameter pairs, three far-root checks and two exact limits; TK093: direct identities and poles; audit links verified')
