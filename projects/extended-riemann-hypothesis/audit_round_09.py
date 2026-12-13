"""Finite regression checks for section 11; not a proof of the theorem."""
from pathlib import Path
from math import comb, log, exp, e
from fractions import Fraction
from itertools import product
import re, sys
p=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
s=p.split(r'\paperchapter{幂次的激活不等式}',1)[1].split(r'\paperchapter{从素数超额到精确标签}',1)[0]
assert re.findall(r'\\tag\{(11\.\d+)\}',s)==[f'11.{i}' for i in range(1,10)]
assert re.findall(r'\\stmt\{(?:引理|定理|推论)(11\.\d+)',s)==['11.1','11.2','11.3']
# Exact polynomial coefficient, by elementary multiplication.
count=0
for a,b,z in product(range(7),range(5),range(-2,3)):
    pol=[1]
    for _ in range(a):
        q=[0]*(len(pol)+1)
        for i,c in enumerate(pol): q[i]+=z*c; q[i+1]+=c
        pol=q
    pol=[0]*b+pol
    for j in range(a+b+3):
        k=a+b-j
        target=comb(a,k)*z**k if 0<=k<=a else 0
        assert (pol[j] if j<len(pol) else 0)==target
        count+=1
print('coefficient checks',count)
# Vandermonde product bound (including zeros and endpoints).
count=0
for a,b in product(range(9),repeat=2):
    for k,l in product(range(a+1),range(b+1)):
        assert comb(a,k)*comb(b,l)<=comb(a+b,k+l)
        count+=1
print('Vandermonde product bounds',count)
# Concavity maximum and linear majorant, numerical regression.
count=0
for D,R in product([.25,1,4,16],[-2,-.5,0,.5,2,5]):
    for k in [0,D/100,D/2,D,2*D,D*exp(-R)]:
        val=k*log(e*D/k)-R*k if k else 0
        assert val<=D*exp(-R)+1e-10*max(1,D*exp(-R))
        count+=1
print('entropy majorants',count)
# Exact weighted local contribution in example 3.
assert (Fraction(1,3)*6+Fraction(2,3)*9)*Fraction(1,4)==2
# Projection tail inequality at fixed t.
from math import expm1
count=0
for t,s0 in product([1,2,10,100,10000],[.01,.1,1,2,5]):
    assert 1/(t*expm1(s0/t))<=1/s0+1e-10
    count+=1
print('tail inequalities',count)
print('All finite checks passed; no independent proof claimed.')
