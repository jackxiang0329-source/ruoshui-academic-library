"""Finite exact / numerical regression tests for the revised Section 3.
These checks do not establish the analytic number-theoretic theorems or ERH.
Requires Python 3; no third-party packages.
"""
from fractions import Fraction as Q
from itertools import product,permutations
from math import erf, sqrt, floor, ceil
from pathlib import Path
from collections import Counter
import re,sys
counts=Counter()
def mul(a,b): return tuple(a[i] for i in b)
def inv(a): return tuple(a.index(i) for i in range(len(a)))
def conj(g,x): return mul(mul(inv(g),x),g)
for n in (3,4):
 G=list(permutations(range(n)))
 for x in G:
  c=Counter(conj(g,x) for g in G)
  for y in G:
   assert Q(c[y],len(G))==(Q(1,len(c)) if y in c else 0)
   counts['conjugacy']+=1
# Cyclotomic orthogonality in the cyclic group, computed using the exact
# order of the ratio (the geometric sum is n for ratio 1, zero otherwise).
from math import gcd
for n in range(2,21):
 for a,k in product(range(n),repeat=2):
  order=n//gcd(n,(k-a)%n)
  # If the ratio has order r>1, all its r powers occur equally often.
  histogram=Counter((j*(k-a))%n for j in range(n))
  assert len(histogram)==order and set(histogram.values())=={n//order}
  assert (order==1)==(k==a)
  counts['cyclic']+=1
# Truncated Gaussian convolution with 1_[0,b]; its periodization equals 1.
def cdf(x,R,sigma):
 x=min(R,max(-R,x)); e=erf(R/(sqrt(2)*sigma))
 return (erf(x/(sqrt(2)*sigma))+e)/(2*e)
for b,R,sigma in product((.5,1.,2.5),(1.,3.,6.),(.3,1.,2.)):
 for j in range(-4,9):
  x=b*j/8
  k0=floor((-R-x)/b)-2;k1=ceil((R+b-x)/b)+2
  vals=[cdf(x+k*b,R,sigma)-cdf(x+k*b-b,R,sigma) for k in range(k0,k1+1)]
  assert min(vals)>=-1e-15 and abs(sum(vals)-1)<2e-12
  counts['periodization']+=1
# Exact perturbed mesh and single/double trims.
for shifts in product((Q(-1,10),Q(0),Q(1,10)),repeat=6):
 cuts=[i+shifts[i] for i in range(6)]+[6+shifts[0]]
 trim=Q(1,100);net=Q(1,1000)
 for a,b in zip(cuts,cuts[1:]):
  assert Q(4,5)<=b-a<=Q(6,5)
  assert b-a-4*trim>0
  assert a+2*trim-net>=a+trim and b-2*trim+net<=b-trim
  counts['mesh']+=1
# Parameter comparisons used in the proof; rational arithmetic.
for den in range(1001,1200):
 delta=Q(1,den);xi=delta/1000;a=Q(1,2)-delta
 assert 1/a+2*xi<8 and a*xi<7*delta
 assert -6*delta+a*xi<0 and -delta<0 and 2-2*a>0
 # m^(2xi) cancels from D^2 / (max w * total w * M^2)
 assert 2*(-1+xi)-2*xi==-2
 counts['parameters']+=1
# Gaussian integer balanced generators and nearest-integer representatives.
def gm(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def near(num,den): return (2*num+den-1)//(2*den) # ties down for integer num/den
beta=(1,0)
for j in range(7):
 if j: beta=gm(beta,(2,1))
 D=beta[0]**2+beta[1]**2
 assert D==5**j
 def rep(x):
  u,v=gm(x,(beta[0],-beta[1]));z=gm(beta,(near(u,D),near(v,D)))
  r=(x[0]-z[0],x[1]-z[1]);assert 2*(r[0]**2+r[1]**2)<=D
  return r
 for x in product(range(-8,9),repeat=2):
  r=rep(x)
  for shift in ((-2,-1),(-1,2),(0,0),(1,-2),(2,1)):
   h=gm(beta,shift);assert rep((x[0]+h[0],x[1]+h[1]))==r
   counts['representatives']+=1
src=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
a=src.index('\\paperchapter{持续');b=src.index('\\paperchapter{',a+10);ch=src[a:b]
assert len(re.findall(r'\\subsection\{',ch))==6
assert sorted(map(int,re.findall(r'\\tag\{3\.(\d+)\}',ch)))==list(range(1,11))
for name in ('定理3.1','定义3.2','引理3.3','命题3.4','引理3.5'):
 assert '\\stmt{原文'+name in ch
assert '第1—3节已进行第一轮逐段审校' in src
assert '表2.2（续）' not in src
print(dict(counts));print('six subsections, five numbered statements, ten numbered formulas: PASS')
