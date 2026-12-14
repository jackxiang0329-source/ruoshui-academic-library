"""Finite regression checks for the dependency audit, not a proof of ERH."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from math import cos, sin, pi, sqrt, hypot
import re, sys

counts=Counter()
def check(name, condition):
    assert condition, name
    counts[name]+=1

def all_subgroups(moduli):
    ambient=tuple(product(*(range(m) for m in moduli)))
    zero=tuple(0 for _ in moduli)
    def add(a,b): return tuple((x+y)%m for x,y,m in zip(a,b,moduli))
    cyclic={}
    for a in ambient:
        orbit={zero}; x=a
        while x!=zero:
            orbit.add(x); x=add(x,a)
        cyclic[a]=orbit
    start=frozenset([zero]); seen={start}; queue=[start]
    while queue:
        H=queue.pop()
        for a in ambient:
            if a in H: continue
            C=frozenset(add(x,y) for x in H for y in cyclic[a])
            if C not in seen: seen.add(C); queue.append(C)
    return seen

def matrix_rank(A,p):
    A=[list(row) for row in A]; r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]; u=pow(A[r][j]%p,-1,p)
        A[r]=[(x*u)%p for x in A[r]]
        for i in range(r+1,len(A)):
            c=A[i][j]%p
            if c: A[i]=[(x-c*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r

for moduli in [(2,2,2),(3,3,3),(4,4),(6,2)]:
    n=len(moduli)
    for C in all_subgroups(moduli):
        # Also check a fixed affine translate, including nonsplit finite abelian groups.
        for shift in [tuple(0 for _ in moduli),tuple(m-1 for m in moduli)]:
            D={tuple((x+y)%m for x,y,m in zip(c,shift,moduli)) for c in C}
            for mask in range(1<<n):
                S=[i for i in range(n) if mask>>i&1]; U=[i for i in range(n) if not mask>>i&1]
                pairs={(tuple(c[i] for i in S),tuple(c[i] for i in U)) for c in D}
                left=sorted({x for x,y in pairs}); right=sorted({y for x,y in pairs})
                r=Q(len(left)*len(right),len(D))
                neighborhoods={frozenset(y for u,y in pairs if u==x) for x in left}
                check('coset_blocks',r==len(neighborhoods) and all(a==b or a.isdisjoint(b) for a in neighborhoods for b in neighborhoods))
                M=[[int((x,y) in pairs) for y in right] for x in left]
                for p in [2,3,5]: check('cut_rank',matrix_rank(M,p)==r)
for d in range(1,1000):
    delta=Q(d,10**6); xi=delta/1000; a=Q(1,2)-delta
    for C in (12,50,60):
        eps=1-(2+C*xi)*a
        check('exponent_margin',eps==(2-Q(C,2000))*delta+Q(C,1000)*delta**2 and eps>0)
for x,y in product(range(-4,5),repeat=2):
    if x==y==0: continue
    N=16384
    v=sum(abs(x*cos((i+.5)*2*pi/N)+y*sin((i+.5)*2*pi/N)) for i in range(N))*2*pi/N/4
    check('polar_normalization',abs(v-hypot(x,y))<1e-6)
for n,R,U,L in product(range(1,7),range(5),range(5),range(5)):
    H=Q(9); J=H-L; budget=Q(7); Jlow=J+budget-U; Jplus=Jlow+R
    check('excess_identity',Q(Jplus-H-budget,n)==Q(R-U-L,n))

p=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex'); s=p.read_text()
assert s.count('\\paperchapter{')==20
assert len(re.findall(r'\\item\[\{\[[^\]]+\]\}\]',s))==40
assert '核心论证的依赖审计（第一阶段）' in s and 'd\\mu/2' in s
assert '达到最大、最小条件的活跃面片' not in s
assert 'Artin $L$ 函数的零点与极点。' in s
print(dict(counts)); print('total',sum(counts.values())); print('structure PASS')
