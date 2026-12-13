"""Finite regressions for section 1 and sections 2.1--2.3; not a proof of ERH."""
import itertools, math, re, sys
from pathlib import Path

def vp(n,p):
    assert n
    n=abs(n); a=0
    while n%p==0: n//=p; a+=1
    return a
primes=(2,3,5,7,11)
a=0
for M in range(2,7):
    for ys in itertools.combinations(range(9),M+1):
        d=math.prod(y-x for x,y in itertools.combinations(ys,2))
        for p in primes:
            assert vp(d,p)>=sum(j//p for j in range(1,M+1))
            a+=1
b=0
for q in primes:
    for k in range(1,4):
        m=q**k
        for v,c in itertools.product(range(q),repeat=2):
            u=(v-c)%q
            # Work modulo q before multiplication by q^m, avoiding huge integers.
            assert (v-pow(u,m,q))%q==c
            assert (u+c)%q==v
            b+=1
c=0
for g in range(21):
    for r in range((g+1)**2+1,(g+1)**2+21):
        Q=r*r; a0=r-1; b0=r+2*g
        assert min(a0,b0,a0*r+b0)>2*g-2
        assert (r-g)*(r+g+1)-(Q+g+1)==r-(g+1)**2>0
        assert a0*r+b0==Q+2*g
        assert 1+a0+b0*r==Q+(2*g+1)*r
        c+=1
x=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
ch1=x.split(r'\paperchapter{引言}',1)[1].split(r'\paperchapter{经典黎曼猜想情形的证明概要}',1)[0]
assert sorted(map(int,re.findall(r'\\tag\{1\.(\d+)\}',ch1)))==list(range(1,15))
assert all(s in ch1 for s in ['表1.1','原文例1.3','原文定理1.1','原文推论1.2','[QRH','[Alp]','[AlpS]','[Twe','[Ax, Liu]'])
ch2=x.split(r'\paperchapter{经典黎曼猜想情形的证明概要}',1)[1].split(r'\paperchapter{持续的素数加权和超额}',1)[0]
assert sorted(map(int,re.findall(r'\\tag\{2\.(\d+)\}',ch2)))==[1,2,3,4,6,7,8]
print(f'Vandermonde valuations: {a}; digit congruences: {b}; RR dimensions: {c}; structure: PASS. Section 2.5 formula pending.')
