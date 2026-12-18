#!/usr/bin/env python3
"""核验 PD095、ZM096 和全书/抽样共用导航门禁。"""
from pathlib import Path
import sys
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from verify_pdf import navigation_targets

h,P,Q=s.symbols('h P Q',real=True)
k=4*s.sin(h/2)**2*(1-s.cos(h/2))
assert s.limit(k/h**4,h,0)==s.Rational(1,8)
assert s.trigsimp((P*s.cos(h/4)-Q*s.sin(h/4))**2 +
                  (P*s.cos(h/4)+Q*s.sin(h/4))**2 -
                  2*(P**2*s.cos(h/4)**2+Q**2*s.sin(h/4)**2))==0
import mpmath as m
m.mp.dps=50
tested=0
for j in range(1,30):
    H=m.pi*j/15
    b=3*H/4
    l=4*m.sin(H/2)**2*(1-abs(m.cos(H/2)))
    for p,q in ((0,1),(1,0),(1,1),(-3,2),(m.mpf('0.1'),-4)):
        fun=lambda x:p*m.cos(x-b)+q*m.sin(x-b)
        actual=m.quad(fun,[0,H])**2+m.quad(fun,[H/2,3*H/2])**2
        target=l*(p*p+q*q)
        assert actual>=target-m.mpf('1e-44')
        if j==15 or (j<15 and p==0) or (j>15 and q==0):
            assert abs(actual-target)<m.mpf('1e-44')
        tested+=1
p,q,u,v,up,vp,a,b=s.symbols('p q u v up vp a b',real=True)
assert s.expand(u*(-p*vp-q*v)-(-p*up-q*u)*v+p*(u*vp-up*v))==0
assert s.expand(2*a*b+2*b*(-p*b-q*a) -(2*(1-q)*a*b-2*p*b*b))==0
# Nonconstant coefficients with known independent solutions y=exp(-x^2/2)*sin(x) and cosine.
x=s.symbols('x',real=True)
sine=s.exp(-x*x/2)*s.sin(x)
cosine=s.exp(-x*x/2)*s.cos(x)
for y in (sine,cosine):
    assert s.simplify(s.diff(y,x,2)+2*x*s.diff(y,x)+(x*x+2)*y)==0
assert s.simplify(sine*s.diff(cosine,x)-s.diff(sine,x)*cosine)==-s.exp(-x*x)
for j in range(-8,8):
    lo,hi=j*s.pi,(j+1)*s.pi
    assert sine.subs(x,lo)==0 and sine.subs(x,hi)==0
    assert s.sign(cosine.subs(x,lo))==-s.sign(cosine.subs(x,hi))
    assert cosine.subs(x,(lo+hi)/2)==0

full={'q:TK001':{'page':0},'a:TK001':{'page':2},'q:PD095':{'page':1},'a:PD095':{'page':3},'other':{'page':4}}
sample={'TK001'}
def refused(names,wanted,*,sample_only):
    try:
        navigation_targets(names,5,wanted,sample_only=sample_only)
    except ValueError:
        return
    raise AssertionError((names,wanted,sample_only))
assert len(navigation_targets(full,5,{'TK001','PD095'})[0])==4
found,wanted=navigation_targets(full,5,sample,sample_only=True)
assert len(found)==4 and wanted=={'q:TK001','a:TK001'}
assert max(v['page'] for k,v in found.items() if k.startswith('a:'))==3
assert len(navigation_targets({k:full[k] for k in wanted},5,sample,sample_only=True)[0])==2
refused(full,sample,sample_only=False)
refused({k:v for k,v in full.items() if k!='a:TK001'},sample,sample_only=True)
refused({**full,'q:XX123':{'page':1}},sample,sample_only=True)
refused({**full,'a:PD095':{'page':7}},sample,sample_only=True)
print(f'PD095: {tested} independent quadratures and sharp threshold/limit; ZM096: differential identities and 16 interlacings; shared PDF target gates: 7 cases')
