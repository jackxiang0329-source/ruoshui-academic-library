"""Finite regression checks for Section 2.4--2.8; not a proof of ERH."""
from fractions import Fraction as Q
from itertools import product
from math import comb, log
from pathlib import Path
import re,sys
counts={}
for q,m in product((2,3,5,7),range(1,4)):
    triples=list(product(range(q**m),range(q),range(q)))
    for c,d in [(lambda v,b:v,0),(lambda v,b:(v-b)%q,1)]:
        pairs={(u,c(v,b)) for u,v,b in triples}
        labels={(u,c(v,b),u+q**m*v) for u,v,b in triples}
        assert len({u for u,v,b in triples})==q**m
        assert len(pairs)==q**(m+1)
        assert len(labels)==q**(m+1+d)
        counts['rank table']=counts.get('rank table',0)+1
for q in (2,3,5,7):
    for m in range(1,4):
        for u,v,b in product(range(q**m),range(q),range(q)):
            w=u+q**m*(v-b);y=u+q**m*v
            assert y==w+q**m*b
            assert w%(q**(m+1))==u+q**m*((v-b)%q)
            counts['digit identity']=counts.get('digit identity',0)+1
for p in (2,3,5,7,11,13,17,19):
    a=[1,p,1];d={}
    for j,k in product(range(3),repeat=2):
        key=(j+k,j);d[key]=d.get(key,0)+a[j]*a[k]
    assert sum(d[(2,j)] for j in range(3))==p*p+2
    assert [d[(2,j)] for j in range(3)]==[1,p*p,1]
    counts['polynomial isolation']=counts.get('polynomial isolation',0)+1
for l in range(1,81):
    for k in range(1,l+1):
        assert log(comb(l,k)) <= k*(1+log(l/k))+1e-10
        counts['binomial upper bound']=counts.get('binomial upper bound',0)+1
for t in range(1,11):
    eps=Q(t,100)
    for a,e1 in product([Q(j,100) for j in range(101)],[-eps,0,eps]):
        if a==1:continue
        e2=(Q(1,2)-a*(1+e1))/(1-a)
        if abs(e2)<=eps:
            assert abs(a-Q(1,2))<=eps
            counts['slope constraint']=counts.get('slope constraint',0)+1
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
c=s.split(r'\paperchapter{经典黎曼猜想情形的证明概要}',1)[1].split(r'\paperchapter{持续的素数加权和超额}',1)[0]
assert re.findall(r'\\tag\{2\.(\d+)\}',c)==[str(i) for i in range(1,15)]
assert len(re.findall(r'\\subsection\{',c))==8
for t in ['图2.1','图2.2','图2.3','表2.1','表2.2','证明依赖核查表']:assert t in c
for k,v in counts.items():print(f'{k}: {v} passed')
print('Section 2: 8 subsections, all 14 equation tags and figure/table markers present')
