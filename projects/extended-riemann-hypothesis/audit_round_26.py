"""Finite regression checks of Section 11. Not an independent proof of ERH."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, log, isclose
from pathlib import Path
import re, sys
counts=Counter()
# Direct polynomial multiplication, against the binomial activation identity.
for a,b,z in product(range(11),range(6),range(-3,4)):
    coeff=[1]
    for _ in range(a):
        new=[0]*(len(coeff)+1)
        for j,c in enumerate(coeff):new[j]+=z*c;new[j+1]+=c
        coeff=new
    coeff=[0]*b+coeff
    for e in range(a+b+2):
        k=a+b-e
        assert (coeff[e] if e<len(coeff) else 0)==(comb(a,k)*z**k if 0<=k<=a else 0)
        counts['activation coefficient']+=1
# Vandermonde: individual summands are bounded by the full coefficient.
for a,b in product(range(15),repeat=2):
    for k,l in product(range(a+1),range(b+1)):
        assert comb(a,k)*comb(b,l)<=comb(a+b,k+l)
        counts['Vandermonde']+=1
    for n in range(a+b+1):
        assert sum(comb(a,j)*comb(b,n-j) for j in range(max(0,n-b),min(a,n)+1))==comb(a+b,n)
        counts['Vandermonde sum']+=1
# Upper bound for all possible binomial frequencies; entropy tangent (11.7).
for D in range(1,101):
    for k in range(1,D+1):
        assert log(comb(D,k))<=k*log(exp(1)*D/k)+1e-12
        counts['binomial bound']+=1
for D,R,j in product([Q(1,10),Q(1,2),Q(1),Q(5),Q(20)],range(-5,6),range(101)):
    d=float(D); k=d*j/100
    term=k*log(exp(1)*d/k) if k else 0
    assert term<=R*k+d*exp(-R)+1e-12*max(1,d*exp(-R))
    counts['entropy tangent']+=1
# For f raised by eps, sum of positive-read increment and dummy increment is at most eps.
for f,g,eps in product(range(-8,9),range(-8,9),[Q(1,10),Q(1,2),Q(1),Q(2)]):
    h=lambda f,g:max(0,min(f,g))+max(f,g)
    assert 0<=h(f+eps,g)-h(f,g)<=eps
    counts['read/dummy increment']+=1
# Envelope decreases: select a facet from the newly minimizing clause, not old one.
for vals in product(range(-1,4),repeat=4):
    old=[vals[:2],vals[2:]]; w=min(map(max,old)); eplus=max(0,w)
    for sig in product([Q(0),Q(1,3),Q(2,3)],repeat=4):
        new=[tuple(old[i][j]-sig[2*i+j] for j in range(2)) for i in range(2)]
        emin=max(0,min(map(max,new)))
        if eplus>emin:
            i=min(range(2),key=lambda i:max(new[i]));j=max(range(2),key=lambda j:old[i][j]);A=old[i][j];sigma=sig[2*i+j]
            assert 0<eplus==w<=A<=emin+sigma and sigma>0 and A-w<=max(sig)
            counts['lowered facet witness']+=1
# Common translation leaves dummy unchanged, shifts activation reward only.
for f,g,g0,u in product(range(-3,4),repeat=4):
    assert max(f+u,g+u)-(g0+u)==max(f,g)-g0
    counts['dummy invariance']+=1
# Projection tail: use expm1 for numerical stability at large scales.
from math import expm1
for s,t in product([.01,.1,.5,1,2,10,100],[.01,.1,1,10,100,10000]):
    if s/t<700: assert 1/(t*expm1(s/t))<=1/s+1e-12*max(1,1/s)
    counts['projection tail']+=1
# Exact conservation of normalized local weights in finite model extensions.
for w,a,b,c in product([Q(1,2),Q(1,3),Q(2,5)],range(1,6),range(1,6),range(1,6)):
    d=a+b+c
    assert sum(w*Q(j,d) for j in (a,b,c))==w
    counts['local weights']+=1
assert (0.1+60*exp(-6))/30<0.0083
path=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex');s=path.read_text();a=s.index(r'\paperchapter{幂次的激活不等式}');b=s.index(r'\paperchapter{',a+20);c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==3
assert all(c.count(r'\tag{11.'+str(i)+'}')==1 for i in range(1,10))
assert len(re.findall(r'\\stmt\{',c))==3
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
for k,v in counts.items():print(f'{k}: {v}')
print('total:',sum(counts.values()),'all finite checks passed; structure passed')
