#!/usr/bin/env python3
"""PD003: nonnegative increments, sampled partial sums and extremal ratios."""
from fractions import Fraction as Q

checks=0
def check(p):
    global checks
    assert p
    checks+=1
patterns=[
    [3**k for k in range(1,9)],
    [k*k for k in range(1,61)],
    [2**k+k for k in range(1,12)],
    [1,2,3,25,26,27,65,72,256,257,500,2001],
]
for samples in patterns:
    L=Q(7,4)
    for early in (False,True):
        S=[Q(0)]*(samples[-1]+1)
        for p,q in zip(samples,samples[1:]):
            S[p]=L*p
            for j in range(p+1,q):
                S[j]=L*(q if early else p)
        S[samples[-1]]=L*samples[-1]
        check(all(S[s]/s==L for s in samples))
        check(all(left<=right for left,right in zip(S,S[1:])))
        for p,q in zip(samples,samples[1:]):
            for j in range(p,q):
                check(L*Q(p,q)<=S[j]/j<=L*Q(q,p))
            if q>p+1:
                j=p+1 if early else q-1
                check(S[j]/j==L*Q(q if early else p,j))
for k in (5,10,25,50):
    for gap in (2,3,5):
        p=gap**k;q=gap*p;L=Q(7,4)
        slow=L*Q(p,q-1)
        fast=L*Q(q,p+1)
        check(Q(0)<slow-L/gap<L/p)
        check(Q(0)<L*gap-fast<L*gap/p)
print(f"PD003：{checks} 项精确有理数有限检查通过")
