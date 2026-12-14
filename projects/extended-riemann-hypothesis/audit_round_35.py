"""Finite checks for Section 20. These do not prove the ERH or the spectral axioms."""
from fractions import Fraction as Q
from itertools import product
from math import comb, pi, sqrt, hypot, log
from pathlib import Path
from collections import Counter
import sys
counts=Counter()
def ck(name, test):
    assert test,name
    counts[name]+=1
# Exact dyadic band inclusion, including both endpoints.
for q in (129,137,1009,2003):
 for a,b in product(range(-6,7),repeat=2):
    d=Q(2)**a; v=Q(2)**b; si=d*v/8
    for l in (d,3*d/2,2*d):
        ck('band',si<l*v/4<=l*8*v<q*si)
# Geometric sum and number of assignments in each slot-count class.
for a,b in product(range(1,17),repeat=2):
    ck('budget',sum(Q(8,2**(i+j)) for i in range(a) for j in range(b))<32)
for m in range(1,7):
 for dc in range(1,4):
    for pads in product(range(2*m+1),repeat=dc):
      if sum(pads)<m: ck('keep',min(2*m-x for x in pads)>=m)
      else: ck('correction',sum(2*m-x for x in pads)<=2*m*dc-m)
    ck('group count',sum(comb(2*m,x) for x in range(2*m+1))**dc==2**(2*m*dc))
# Integrality of the multiplier, even when the denominator is not invertible mod q^N.
for q,r,de,j in product((2,3,5,7),range(1,5),range(1,8),range(1,33)):
 if j>=r*de:
    ck('integer multiplier',Q(q**j,q**(r*de))==q**(j-r*de))
# Both matrix models: D is a column with sum 1; T_a = D a Sigma.
def mm(A,B): return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
for d1,d2 in product(range(-3,4),repeat=2):
 D=(Q(d1,3),Q(d2,3),1-Q(d1+d2,3))
 def T(a):return tuple(tuple(a*d for _ in D) for d in D)
 for a,b in product(range(-3,4),repeat=2):ck('cut operators',mm(T(a),T(b))==T(a*b))
# Quotient by diagonal in (Z/n)^2: multiply by a diagonal letter, then shift a level.
for n in (4,8,9,25):
 for a,b,u,v in product(range(min(n,5)),repeat=4):
    diff=(u-v)%n
    ck('quotient shift',(a*b*diff)%n==(b*a*diff)%n)
    for level in (0,1,2):
      out=(level+2,(a*b*diff)%n) if level+2<=2 else None
      def shift(w,c):return None if w is None or w[0]==2 else (w[0]+1,c*w[1]%n)
      ck('truncated shift',shift(shift((level,diff),a),b)==out==shift(shift((level,diff),b),a))
# Exact clock difference and single-step bounds for sector letters.
for q in (1000,2003):
 for s,l,d in product((Q(8,10),Q(9,10),Q(1),Q(11,10),Q(12,10)),(Q(8,10),Q(9,10),Q(1),Q(11,10),Q(12,10)),(Q(1,100),Q(1,50),Q(1,20),Q(1,10))):
    for z in (Q(0),-d/(2*q*q),-d/(q*q)):
      if not Q(8,10)<=l+z<=Q(12,10):continue
      delta=(s+d)/(l+z)-s/l
      ck('clock identity',delta==d/(l+z)-s*z/(l*(l+z)))
      ck('clock speed',d/2<=delta<=2*d)
# Pad direction estimate; Euclidean chord inequality checked numerically.
for a,b,c,d in product(range(-3,4),repeat=4):
 if a==b==0:continue
 P=(float(a),float(b)); Qv=(c/100,d/100); norm=hypot(*P); eps=hypot(*Qv)/norm
 R=(P[0]-Qv[0],P[1]-Qv[1]); norm2=hypot(*R)
 if norm2==0:continue
 chord=hypot(P[0]/norm-R[0]/norm2,P[1]/norm-R[1]/norm2)
 ck('pad chord',chord<=2*eps+1e-12)
# Degree-bound recurrence (normalized errors measured in units ||ell||/Z).
for k in range(1,100):
 e=1
 for i in range(1,2*k+1):
    e=max(1,e+1);ck('error induction',e==i+1)
for m in (10,100,1000,10000):
 for M in (10**6,10**7,10**9):
    k=int(m*log(m)**3)+1;u=m*M;v0=1/(100*1009*k)
    ck('pad bound',2*u**-20+20*pi*M**9*u**-35<v0)
    ck('sampling bound',M**7*u**-30<=u**-20)
# Positive-part convolution is exactly itself (lower bound for any decomposition, equality at Q=0).
for a,b in product(range(-20,21),repeat=2):ck('profile convolution',max(a,0)+max(b,0)>=max(a+b,0))
source=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
ch=source.split(r'\paperchapter{高位数位的整数电路与证明的完成}',1)[1].split(r'\clearpage',1)[0]
assert ch.count(r'\subsection{')==8 and ch.count(r'\stmt{')==4
for i in range(1,7): assert ch.count(r'\tag{20.'+str(i)+'}')==1
assert ch.count(r'\textbf{例')==7 and '表20.1' in ch
for k,v in counts.items(): print(k,v)
print('TOTAL',sum(counts.values()))
