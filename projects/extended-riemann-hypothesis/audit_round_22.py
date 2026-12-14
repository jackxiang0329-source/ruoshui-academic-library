"""Finite regression checks of section 7, not an independent proof of ERH."""
from itertools import combinations, product
from math import comb, exp, sinh, cosh, log1p
from pathlib import Path
from fractions import Fraction
import re,sys
from collections import Counter
counts=Counter()
# Two-variable coefficient shift, exact integer coefficients.
for u,v in product(range(7),repeat=2):
 for a,b in product(range(u+1),range(v+1)):
  for z,w in product(range(-2,3),repeat=2):
   # Form product of linear factors directly, using polynomial multiplication.
   def mul_lin(n,x):
    c=[1]
    for _ in range(n):
     d=[0]*(len(c)+1)
     for i,y in enumerate(c): d[i]+=x*y;d[i+1]+=y
     c=d
    return c
   assert mul_lin(u,z)[a]*mul_lin(v,w)[b]==comb(u,a)*comb(v,b)*z**(u-a)*w**(v-b)
   counts['coefficient_shift']+=1
# Negative binomial finite coefficient via stars and bars / recurrence.
for n in range(1,13):
 coeff=[1]+[0]*20
 for _ in range(n):
  coeff=[sum(coeff[:i+1]) for i in range(21)]
 for d,x in enumerate(coeff):
  assert x==comb(n+d-1,d)
  counts['weak_compositions']+=1
# Exact finite graph rank in multiple characteristics.
def rank(a,p):
 a=[list(row) for row in a]; n=len(a); m=len(a[0]) if n else 0;r=0
 for j in range(m):
  i=next((i for i in range(r,n) if a[i][j]%p),None)
  if i is None: continue
  a[r],a[i]=a[i],a[r]; k=pow(a[r][j]%p,-1,p);a[r]=[x*k%p for x in a[r]]
  for i in range(r+1,n):
   c=a[i][j]%p;a[i]=[(x-c*y)%p for x,y in zip(a[i],a[r])]
  r+=1
 return r

def forest_rank(n,es):
 parent=list(range(n))
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 r=0
 for i,j in es:
  x,y=root(i),root(j)
  if x!=y:parent[x]=y;r+=1
 return r
for n in range(2,6):
 es=list(combinations(range(n),2))
 for mask in range(1<<len(es)):
  e=[x for i,x in enumerate(es) if mask>>i&1]; r=forest_rank(n,e)
  a=[[int(v==i)-int(v==j) for v in range(n)] for i,j in e]
  for p in (2,3,5,7):
   assert rank(a,p)==r;counts['graph_rank']+=1
# Mask increment: append a new path or identify its endpoints as an independent cycle.
for k in range(1,7):
 for old_connected in (False,True):
  old=[(0,1)] if old_connected else []
  nodes=[0]+list(range(2,k+1))+[1]
  path=list(zip(nodes,nodes[1:]))
  for mask in range(1<<k):
   e=[x for i,x in enumerate(path) if mask>>i&1]
   expanded=forest_rank(k+1,old+e)-forest_rank(k+1,old)
   dummy=forest_rank(k+1,[(i if i!=1 else 0,j if j!=1 else 0) for i,j in e])
   assert expanded-dummy==int(mask==(1<<k)-1 and not old_connected)
   counts['mask_rank']+=1
# Maximum-weight basis and threshold integral on a fixed rank-2 list.
forms=[(1,0),(0,1),(1,1),(1,2)]
for p in (2,3,5,7):
 for w in product(range(-1,4),repeat=4):
  best=max(sum(w[i] for i in ij) for ij in combinations(range(4),2) if rank([forms[i] for i in ij],p)==2)
  floor=min(w); ceil=max(w)
  integral=sum(rank([forms[i] for i in range(4) if w[i]>=b],p) for b in range(floor+1,ceil+1))
  assert best==2*floor+integral;counts['basis_threshold']+=1
# Projection tails, hyperbolic expression and radial monotonicity (floating point).
for t in (0.25,0.5,1,2,4,8):
 for s in (.125,.25,.5,1,2,4,8):
  assert 1/(4*t*t*sinh(s/(2*t))**2)<=1/s**2*(1+1e-12)
  assert 1/(t*(exp(s/t)-1))<=1/s*(1+1e-12)
  counts['projection_bound']+=1
prev=1.
for k in range(1,201):
 y=k/20
 ratio=y**3*cosh(y)/sinh(y)**3
 assert 0<ratio<=prev+1e-12
 assert y*(3+2*sinh(y)**2)-3*sinh(y)*cosh(y)>=-1e-12
 z=exp(-2*y)
 assert abs(ratio-(2*y)**3*z*(1+z)/(2*(1-z)**3))<1e-10
 prev=ratio;counts['radial_ratio']+=1
# Recover finite field labels from powers.
for p in (2,3,5,7,11,13,17,19):
 for a,z in product(range(p),repeat=2):
  assert (1-pow((z-a)%p,p-1,p))%p==int(a==z)
  val=(1-sum(comb(p-1,k)*pow(z,k,p)*pow(-a,p-1-k,p) for k in range(p)))%p
  assert val==int(a==z);counts['finite_decode']+=1
# Source structure.
s=Path(sys.argv[1]).read_text(); c=s.split(r'\paperchapter{对称代数中的压强与掩蔽}')[1].split(r'\paperchapter{')[0]
assert len(re.findall(r'\\subsection\{',c))==7
assert set(re.findall(r'\\tag\{7\.(\d+)\}',c))=={'1','2','3'}
assert set(re.findall(r'\\stmt\{原文[^{}]*?7\.(\d+)',c))=={str(i) for i in range(1,15)}
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
for k,v in counts.items():print(f'{k}: {v}')
print('total:',sum(counts.values()),'all finite checks passed; structure passed')
