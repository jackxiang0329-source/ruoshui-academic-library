#!/usr/bin/env python3
"""Finite checks of local algebra and inequalities used in ACH audit; not proof verification."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, log, log2, floor, ceil, isclose
from pathlib import Path
import sys

counts = Counter()
def check(name, condition):
    assert condition, name
    counts[name] += 1

# Weighted zero-sum shift and common mixture bound (exact rationals).
for weights in product((Q(1,3),Q(1,2),Q(1),Q(2)), repeat=3):
    for a in product(range(-2,3), repeat=3):
        total = sum(w*x for w,x in zip(weights,a))
        if total >= 0:
            continue
        eta = -total/(2*sum(weights))
        b = [-7*(x+2*eta) for x in a]
        check('unit_shift', sum(w*x for w,x in zip(weights,b)) == 0)
for eta in (Q(1,7),Q(1,2),Q(1),Q(3)):
    for C in range(11):
        alpha = eta/(2*(C+eta))
        for j in range(21):
            t = alpha*j/20
            check('mixture', -(1-t)*eta+t*C <= -eta/2)

# Grouping word types: sum of multinomial weights equals the original power.
for n in range(1,11):
    for a,b,c in product(range(1,5), repeat=3):
        val = sum(comb(n,i)*comb(n-i,j)*a**i*b**j*c**(n-i-j)
                  for i in range(n+1) for j in range(n-i+1))
        check('word_types', val == (a+b+c)**n)

# Entropy maximum, and weighted folding identity, numerical tolerance.
def soft(a,w):
    m=max(a)
    return m+w*log(sum(exp((x-m)/w) for x in a))
for a,b,w in product(range(-4,5),range(-4,5),(0.5,1,2,4)):
    t=1/(1+exp((b-a)/w))
    h=-t*log(t)-(1-t)*log(1-t)
    check('entropy', isclose(t*a+(1-t)*b+w*h,soft([a,b],w),abs_tol=1e-12))
for a in product(range(-2,3),repeat=3):
    for w,lam,s in product((0.5,1,2),(0.25,1,2),range(1,5)):
        W=w+s*lam/2
        Z=soft(a,W)
        p=[exp((x-Z)/W) for x in a]
        check('weighted_folding',isclose(soft([x-s*lam/2*log(t) for x,t in zip(a,p)],w),Z,abs_tol=1e-11))

# Binary label sandwich using integer bit lengths, without float rounding.
for q in range(2,65):
    for k in range(1,25):
        v=q**k; lo=v.bit_length()-1; hi=lo+(v != 1<<lo)
        check('binary_sandwich',(1<<lo)<=v<=(1<<hi) and hi-lo<=1)

# Unbiased rounding: E[X]=x, variance x(1-x) for the fractional part.
for d in range(2,65):
    for j in range(d+1):
        p=Q(j,d)
        check('rounding',p==p*1+(1-p)*0 and p*(1-p)**2+(1-p)*p*p==p*(1-p))

# Exact local norm envelope lower-bound exponent for selected integer powers:
# (sum a_i) <= (sum a_i^(1/k))^k, using a_i=b_i^k.
for k in range(1,8):
    for b in product(range(5),repeat=3):
        check('envelope_bound',sum(x**k for x in b)<=sum(b)**k)

s=Path(sys.argv[1]).read_text()
assert s.count('\\paperchapter{')==20
assert s.count('\\item[{[')==40
for key in ('阿代尔比较的条件性证明审计','lem:Aheight','lem:Aenvelope','lem:Alabels','未关闭的高度证明义务'):
    assert key in s
for k,v in counts.items(): print(k,v)
print('TOTAL',sum(counts.values()))
