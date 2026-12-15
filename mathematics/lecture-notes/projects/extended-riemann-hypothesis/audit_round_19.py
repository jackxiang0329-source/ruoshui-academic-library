"""Finite regression tests for ERH Section 4; not a proof of its external premises."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import cos,sin,pi,log,exp,log1p,comb
from pathlib import Path
import re,sys
counts={}
# Exterior multiplication/contraction over Z, hence valid after reduction in any characteristic.
def L(i,S):
    if i in S: return None,0
    return tuple(sorted((*S,i))),(-1)**sum(j<i for j in S)
def D(j,S):
    if j not in S: return None,0
    return tuple(i for i in S if i!=j),(-1)**S.index(j)
def comp(A,i,B,j,S):
    T,c=B(j,S)
    if not c:return {}
    U,d=A(i,T)
    return {U:c*d} if d else {}
n=0
for q in range(2,9):
    for k in range(q+1):
        for S in combinations(range(q),k):
            for i,j in product(range(q),repeat=2):
                v=comp(D,j,L,i,S); w=comp(L,i,D,j,S)
                out={T:v.get(T,0)+w.get(T,0) for T in v.keys()|w.keys()}
                assert {T:x for T,x in out.items() if x}==({S:1} if i==j else {})
                n+=1
counts['exterior integer basis identities']=n
# Adjacent binomial ratios used in (4.6).
n=0
for q in range(2,65):
    for l in range(1,q):
        assert Q(comb(q,l+1),comb(q,l))==Q(q-l,l+1)
        assert Q(comb(q,l-1),comb(q,l))==Q(l,q-l+1)
        n+=1
counts['adjacent binomial ratios']=n
# Crossed endpoint saving and convex weights in (4.7).
n=0
for p00,p01,p10,p11 in product(range(-3,4),repeat=4):
    gamma=p01+p10-p00-p11
    if gamma<=0:continue
    c=Q(p00-p10+p01-p11,2)
    assert p11+c==p01-Q(gamma,2)
    assert p00-c==p10-Q(gamma,2)
    for t in (Q(1,4),Q(1,8),Q(1,16),Q(1,32)):
        w=(Q(1,2)-t,t,t,Q(1,2)-t)
        assert min(w)>=0 and sum(w)==1
        a=(p00,p01,p10,p11)
        upper=sum(x*y for x,y in zip(w,a))
        assert upper==Q(p00+p11,2)+t*gamma
        assert upper-t*Q(gamma,2)==Q(p00+p11,2)+t*gamma/2
        n+=1
counts['crossed endpoint convexity weights']=n
# Unimodular row/column operations in the Smith example; exact determinant and residue rank.
n=0
for p,a in product((2,3,5,7,11,13,17,19),range(1,10)):
    U=((1,1),(1,1+p**a)); Lm=((1,0),(-1,1)); Rm=((1,-1),(0,1))
    def mul(X,Y):return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    assert mul(mul(Lm,U),Rm)==((1,0),(0,p**a))
    assert (U[0][0]*U[1][1]-U[0][1]*U[1][0])==p**a
    assert all(x%p==1 for row in U for x in row)
    n+=1
counts['Smith reduction and residue rank']=n
# Soft maximum upper bound and o(a) gap, evaluated numerically.
n=0
for b,w in product((.125,.5,1,2,4),(0.25,.5,1,2)):
    prev=None
    for a in (1.,.5,.25,.125,.0625,.03125):
        gap=w*log1p(exp(-b/(2*a*w))) # after division by a
        assert 0<=gap<=w*exp(-b/(2*a*w))+1e-15
        if prev is not None:assert gap<=prev
        prev=gap;n+=1
counts['soft-gap slope checks (floating point)']=n
# Width integral: half arc length, translation invariant, segment length and square half perimeter.
n=0
for l in (.5,1,2,4):
    for u,v in ((0,0),(2,-3),(-4,1)):
        for pts,target in (([(u,v),(u+l,v)],l), ([(u,v),(u+l,v),(u,v+l),(u+l,v+l)],2*l)):
            N=8192
            value=pi/N*sum(max(x*cos(2*pi*(j+.5)/N)+y*sin(2*pi*(j+.5)/N) for x,y in pts) for j in range(N))
            assert abs(value-target)<2e-6
            n+=1
counts['width quadrature checks']=n
# Structure, not semantic verification.
s=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('main.tex')).read_text()
a=s.index(r'\paperchapter{张量泛函与乘积公式}');b=s.index(r'\paperchapter{',a+10);c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==5
assert sorted(re.findall(r'\\tag\{4\.(\d+)\}',c))==list('1234567')
assert len(re.findall(r'\\stmt\{原文(?:定义|定理|引理) 4\.',c))==4
assert 'W(S)+\\lambda/2' in c and 'Tychonoff' in c
print('\n'.join(f'{k}: {v} passed' for k,v in counts.items()))
print('5 subsections, 7 numbered equations, 4 numbered statements; passed')
