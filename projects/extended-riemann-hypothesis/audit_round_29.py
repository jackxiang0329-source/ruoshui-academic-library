"""Section 14 finite regression; not a proof of the digit theorem or ERH."""
from itertools import product
from fractions import Fraction as Q
from math import exp, expm1, log, sqrt, lcm, floor, ceil
from pathlib import Path
import re, sys
counts={}
def tick(key): counts[key]=counts.get(key,0)+1
# Exact profile and aperture: independently evaluate three support functions.
for L in [20,25,50,100,200]:
 for t in (Q(i,200) for i in range(300,701)):
  a=L*(2-t); b=L*(t-3); h=max(0,a,b)
  F=min(1,max(0,2-a),max(0,2-b))
  assert F==min(1,max(0,2-h)) and 0<=F<=1
  if 2<=t<=3: assert F==1
  if F>0: assert Q(19,10)<=t<=Q(31,10)
  if h<=Q(3,4): assert F==1 and min(1,2-a,2-b)>=1
  tick('profile/mark interval')
# Quadrature on the two taper intervals; weights as in the source.
for L in [20,25,50,100,200,500,1000,10000]:
 excess=0.0
 for lo,hi in [(2-2/L,2),(3,3+2/L)]:
  step=(hi-lo)/8192
  excess+=sum(min(1,max(0,2-L*max(0,2-t,t-3)))/(2*(1+t*t)**1.5)*step for t in (lo+(i+.5)*step for i in range(8192)))
 assert 0<excess<=2/L
 tick('taper integral')
# Mixed unit multipliers, three-share digit recursion.  Exhaust all free
# choices of two shares for small cyclic groups, compare against exact sum.
for q,N,m in [(2,3,1),(3,3,1),(2,4,2),(3,2,1)]:
 mod=q**N
 for signs in product((-1,1),repeat=N-m):
  beta={j:signs[j-m]*q**j for j in range(m,N)}
  def decode(x):
   low=x%q**m; d=[]; x-=low
   for j in range(m,N):
    assert x%beta[j]==0
    u=(x//beta[j])%q; d.append(u); x-=beta[j]*u
   assert x%mod==0
   return low,d
  # Two output/digit patterns, all choices of the two free shares.
  for y,os in [(0,[q-1]*(N-m)),(mod-1,[j%q for j in range(m,N)])]:
   w=(y-sum(beta[j]*os[j-m] for j in range(m,N)))%mod
   found=set()
   for x1,x2 in product(range(mod),repeat=2):
    low1,d1=decode(x1); low2,d2=decode(x2); low3=(y-low1-low2)%q**m
    u=[low1,low2,low3]; past=0
    for j in range(m,N):
     numerator=y-past-sum(u); assert numerator%beta[j]==0
     C=(numerator//beta[j])%q; k=j-m
     d3=(C-os[k]-d1[k]-d2[k])%q
     for i,a in enumerate([d1[k],d2[k],d3]): u[i]+=beta[j]*a
     past+=beta[j]*os[k]
    r=tuple(x%mod for x in u)
    assert r[:2]==(x1,x2) and sum(r)%mod==w
    found.add(r); tick('successive share bijection')
   assert len(found)==mod**2
# Non-invertible forward correction; negative unit multipliers included.
for q in [2,3,5,7]:
 for N in range(2,6):
  for i in range(1,N):
   for j in range(i,N):
    for si,sj,o,k in product([-1,1],[-1,1],range(q),range(-2,3)):
     bi=si*q**i; bj=sj*q**j; a=bj//bi
     z=bi*o+k*q**N
     assert (a*z-bj*o)%q**N==0
     tick('scaled free correction')
# Common lane count and baseline additivity per read.
for ns in product(range(1,9),repeat=3):
 n=lcm(*ns)
 assert all(n%i==0 for i in ns)
 for q in [2,3,5]:
  m,N=3,8
  assert q**(2*m)*q**(2*(N-m))==q**(2*N)
  assert abs(n*m*log(q)+n*(N-m)*log(q)-n*N*log(q))<1e-10
  tick('lane/baseline accounting')
# Double-order cancellation using exact rational values; no assumed equality
# of a0 and a1.  Includes possibly zero final bound.
for a0,a1,D in product(range(9),range(9),range(9)):
 a0,a1,D=Q(a0,8),Q(a1,8),Q(D,8)
 d=D+a0-a1
 if d<0: continue
 assert d+a1==a0+D and d>=D-a1
 tick('two-order increment')
# Geometric carry tail identity and normalized error, finite real arithmetic.
for q,d,L in product([2,3,5,7],[1,2,3,4],range(1,31)):
 c=log(q)/d
 exact=exp(-c*L)/(-expm1(-c))
 finite=sum(exp(-c*r) for r in range(L,L+400))
 assert finite<=exact*(1+1e-12) and abs(finite/exact-1)<1e-11
 tick('geometric tail')
# Finite exponent comparisons: explicit thresholds, not an asymptotic proof.
for u,C in product(range(4,21),range(1,5)):
 if u>C: assert u*u>C*u
 assert u*u/exp(u)<1
 tick('three-block exponent checks')
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
a=s.index(r'\paperchapter{各数位的组装}'); b=s.index(r'\paperchapter{',a+20); ch=s[a:b]
assert ch.count(r'\subsection{')==4
assert ch.count(r'\stmt{')==3
assert re.findall(r'\\tag\{14\.(\d+)\}',ch)==list(map(str,range(1,9)))
assert len(re.findall(r'\\textbf\{例[4-8]（',ch))==5
assert ch.count(r'\begin{tabular}')==2
for k,v in counts.items(): print(k,v)
print('total',sum(counts.values()),'all finite checks and structure passed')
