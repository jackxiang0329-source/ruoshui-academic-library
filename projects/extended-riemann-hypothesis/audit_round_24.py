"""Finite checks of Section 9; not a proof of ERH or the pressure inequality."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import factorial, comb, gcd
from pathlib import Path
import re,sys
counts={}
def vp(n,p):
    if not n: return float('inf')
    n=abs(n); r=0
    while n%p==0:n//=p;r+=1
    return r
def vq(x,p):
    return vp(x.numerator,p)-vp(x.denominator,p) if x else float('inf')
def mu(n):
    r=1;d=2
    while d*d<=n:
        if n%d==0:
            n//=d;r=-r
            if n%d==0:return 0
        d+=1
    return -r if n>1 else r
# Legendre's formula by direct factorial valuation and base-p digits.
k=0
for p in (2,3,5,7,11,13):
    for j in range(301):
        u=j;s=0
        while u:s+=u%p;u//=p
        assert Q(j,p-1)-vp(factorial(j),p)==Q(s,p-1);k+=1
counts['Legendre digit sum']=k
# Multinomial exchange, suppress common pi^j and S^{nj} x^j.
k=0
for d,r1,r2,r3 in product(range(13),range(7),range(7),range(4)):
    R=r1+r2+r3;j=d-R
    if j<0:continue
    lhs=Q((-1)**R,factorial(j)); rhs=Q((-1)**R*factorial(d),factorial(j)*factorial(r1)*factorial(r2)*factorial(r3))*Q(factorial(r1)*factorial(r2)*factorial(r3),factorial(d))
    assert lhs==rhs;k+=1
counts['row/tap exchange']=k
# Artin-Hasse logarithm coefficient, and independent recursive exponential coefficients.
k=0;h=0
for p in (2,3,5,7,11,13):
    N=120
    coeff=[Q(0)]*(N+1);power=1
    while power<=N:coeff[power]=Q(1,power);power*=p
    for n in range(1,N+1):
        assert sum((Q(mu(d),n) for d in range(1,n+1) if n%d==0 and d%p),Q(0))==coeff[n];k+=1
    E=[Q(1)]
    for n in range(1,N+1):
        E.append(sum((i*coeff[i]*E[n-i] for i in range(1,n+1)),Q(0))/n)
        assert vq(E[n],p)>=0;h+=1
counts['Artin-Hasse log coefficients']=k
counts['Artin-Hasse integrality']=h
# Dwork exponential coefficients: e(pi(Z-Z^p)) = sum a_n pi^n Z^n.
# -pi = pi^p/p, so a_n = sum 1/(i! j! p^j) with i+pj=n.
k=0;h=0
for p in (2,3,5,7,11,13):
    dp=Q(p-1,p*p)
    for j in range(2,13):
        D=Q(p**j-1,p-1)-j-p**j*dp
        assert D>=0 and (j!=2 or D==0)
        assert Q(p**(j+1)-1,p-1)-(j+1)-p**(j+1)*dp-D==(2*p-1)*p**(j-2)-1;k+=1
    for n in range(121):
        a=sum((Q(1,factorial(n-p*j)*factorial(j)*p**j) for j in range(n//p+1)),Q(0))
        assert Q(n,p-1)+vq(a,p)>=n*dp;h+=1
counts['Dwork slope recurrence']=k
counts['Dwork exact coefficients']=h
# Check exponent charge and valuation for multiples of p and corrected pth powers.
k=0
for p in (2,3,5,7,11,13):
    dp=Q(p-1,p*p)
    for n in range(1,p+1):
        for j in range(51):
            assert j+Q(j,p-1)-vp(factorial(j),p)>=n*j*dp;k+=1
counts['valuation charge']=k
# Paired-row phase identity at integer samples.
k=0
for S,u,v,x,y,eta in product(range(-2,3),repeat=6):
    a,b=1,2
    assert -(u-S**a*x)*(v-S**b*y*eta)+S**(a+b)*x*y*eta==-u*v+S**a*x*v+S**b*y*eta*u
    k+=1
counts['paired phase']=k
# Uniform error of perturbed envelope; all data exact rational.
k=0
for minus,plus,L1,L2,beta,eps in product(range(4),range(6),range(-1,6),range(-1,6),(Q(1,2),Q(1)),(Q(1,8),Q(1,2))):
    B=max(minus,min(L1,minus+beta),min(L2,minus+2*beta))
    Q1=min(plus,L1,minus+beta);Q2=min(plus,L2,minus+2*beta)
    aug=max(minus,Q1,Q2);pert=max(minus,Q1-eps,Q2-eps/2)
    assert max(0,plus-aug)==max(0,plus-B)
    assert 0<=max(0,plus-pert)-max(0,plus-B)<=eps;k+=1
counts['envelope error']=k
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text();c=s.split(r'\paperchapter{Frobenius 与乘积压强}',1)[1].split(r'\paperchapter{',1)[0]
assert len(re.findall(r'\\subsection\{',c))==4
assert sorted(re.findall(r'\\tag\{9\.(\d+)\}',c))==list('123456')
assert len(re.findall(r'\\stmt\{原文',c))==4
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
for name,n in counts.items():print(name,n)
print('total',sum(counts.values()),'finite checks passed; structure passed')
