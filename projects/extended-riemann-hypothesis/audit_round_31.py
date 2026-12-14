"""Finite checks of Section 16. They do not prove spectral extension or ERH."""
from itertools import product, permutations
from collections import Counter
from math import sqrt, sin, cos, pi, log
from fractions import Fraction as Q
from pathlib import Path
import re, sys
counts=Counter()
def rank(A,q):
    a=[list(r) for r in A]; k=0
    for j in range(len(a[0])):
        p=next((i for i in range(k,len(a)) if a[i][j]%q),None)
        if p is None: continue
        a[k],a[p]=a[p],a[k]; inv=pow(a[k][j]%q,-1,q)
        a[k]=[(x*inv)%q for x in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]; a[i]=[(x-c*y)%q for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a): break
    return k

def matprod(A,B,q):
    return tuple(sum(x*y for x,y in zip(a,b))%q for a in A for b in B)

def perfect(adj):
    match={}
    def augment(i,seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in match or augment(match[j],seen):
                match[j]=i; return True
        return False
    return all(augment(i,set()) for i in range(len(adj))) and len(match)==len(adj)

# Exhaustive small full-row-rank graphs; group action is proved in the text, not by enumeration.
for q,d,L in [(2,1,2),(2,1,3),(3,1,2),(5,1,2),(2,2,4)]:
    A=[]
    for v in product(range(q),repeat=d*L):
        M=tuple(v[i*L:(i+1)*L] for i in range(d))
        if rank(M,q)==d: A.append(M)
    tables=[[matprod(a,b,q) for b in A] for a in A]
    for v in product(range(q),repeat=d):
        C=tuple(x*y%q for x in v for y in v)
        adj=[[j for j,c in enumerate(row) if c==C] for row in tables]
        deg=len(adj[0]); assert deg>0
        for row in adj:
            assert len(row)==deg; counts['left_degree']+=1
        right=Counter(j for row in adj for j in row)
        for j in range(len(A)):
            assert right[j]==deg; counts['right_degree']+=1
        assert perfect(adj); counts['perfect_matching']+=1

# Left translate counting, with repetitions and distinct list indices.
for n in range(1,6):
    P=list(permutations(range(n)))
    for l in range(1,min(12,len(P)+4)):
        listing=[P[(i*i+3*i)%len(P)] for i in range(l)]
        cnt=Counter(tuple(g[p[i]] for i in range(n)) for g in P for p in listing)
        assert len(cnt)==len(P)
        for omega in P:
            assert cnt[omega]==l; counts['permutation_translate']+=1

# Convex-strip crossing and reflection, checked with exact rational squared lengths.
for x0,x1,y0,y1 in product(range(-3,4),range(-3,4),range(5),range(5)):
    if y0+y1==0: continue
    x=Q(y1*x0+y0*x1,y0+y1)
    assert min(x0,x1)<=x<=max(x0,x1)
    D2=(x1-x0)**2+(y0+y1)**2
    d0=(x-x0)**2+y0*y0; d1=(x-x1)**2+y1*y1
    assert d0==Q(y0,y0+y1)**2*D2 and d1==Q(y1,y0+y1)**2*D2
    counts['strip_reflection']+=1

# Support of a particular admissible K0 and K1 in Fig. 16.1.
K0=[(Q(0),Q(0)),(Q(-1),Q(1)),(Q(3,2),Q(3,2))]
K1=K0+[(Q(-18,5),Q(-6,5))]
def h(K,s,r): return max(x*s+y*r for x,y in K)
for s,r in product(range(-15,16),repeat=2):
    if s==r==0: continue
    a,b=h(K0,s,r),h(K1,s,r)
    z=max(0,2*s-b)-max(0,2*s-max(a,-s-r))
    if s<=0 or r>=-s: assert z==0
    elif r>=-3*s: assert z==-s-r
    else: assert z>=0
    counts['piecewise_support']+=1

# Reflection integral and omitted tail; numerical midpoint integration in angle.
for T in [1,1.01,1.1,1.5,2,3,5,10,20,100,1000]:
    from math import atan
    lo,hi=pi/4,atan(T); N=32768
    val=sum((sin(lo+(i+.5)*(hi-lo)/N)-cos(lo+(i+.5)*(hi-lo)/N))/2 for i in range(N))*(hi-lo)/N
    exact=(sqrt(2)-(T+1)/sqrt(T*T+1))/2
    assert abs(val-exact)<1e-8; counts['mirror_integral']+=1
    tail=(sqrt(2)-1)/2-exact
    assert -1e-14<=tail<=1/(2*T)+1e-14; counts['mirror_tail']+=1

# Fekete proof's block permutation count, independent of asymptotic argument.
from math import factorial
for k,l in product(range(1,5),repeat=2):
    P=list(permutations(range(k+l)))
    cnt=sum(all(p[i]<k for i in range(k)) for p in P)
    assert cnt==factorial(k)*factorial(l); counts['block_permutation']+=1

s=Path(sys.argv[1]).read_text()
a=s.index(r'\paperchapter{受控置换产生的反射增量}'); b=s.index(r'\paperchapter{',a+20); c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==4
assert len(re.findall(r'\\stmt\{原文',c))==9
assert set(re.findall(r'\\tag\{(16\.\d+)\}',c))=={'16.1','16.2','16.3'}
assert len(re.findall(r'\\textbf\{例[4-8]（',c))==5
assert '图16.1' in c
for k,v in counts.items(): print(f'{k}: {v}')
print('total:',sum(counts.values()),'all finite checks passed; structure passed')
