"""Finite positive spectral sums and exact simplex spline moments."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

spectral=0
for a in range(1,6):
    for b in range(1,6):
        for v in range(1,9):
            lam=[F(1+v),F(4+v),F(9+v)]
            weights=[a,b,a+b]
            M=[sum(F(w)/t**(k+1) for w,t in zip(weights,lam)) for k in range(8)]
            for k in range(6):
                assert M[k]>0 and M[k]*M[k+2]>M[k+1]**2
                spectral+=1

def h(nodes,r):
    a=[1]+[0]*r
    for x in nodes:
        for k in range(1,r+1):
            a[k]+=x*a[k-1]
    return a[r]

moments=jumps=0
for n in range(3,7):
    for c in combinations(range(-3,5),n):
        coeff=[F(n-1) / __import__('math').prod(x-y for y in c if y!=x) for x in c]
        for r in range(6):
            # Integrate y^r(c_i-y)^(n-2) over [min(c),c_i].
            actual=sum(q*sum(F(comb(r,j)*x**(r-j)*(-1)**j*(x-c[0])**(n-1+j),n-1+j) for j in range(r+1)) for x,q in zip(c,coeff))
            expected=F(factorial(r)*factorial(n-1),factorial(n+r-1))*h(c,r)
            assert actual==expected,(c,r,actual,expected)
            moments+=1
        for i,x in enumerate(c):
            left=sum(q*(-1)**(n-2)*factorial(n-2) for y,q in zip(c,coeff) if y>=x)
            right=sum(q*(-1)**(n-2)*factorial(n-2) for y,q in zip(c,coeff) if y>x)
            expected=F((-1)**(n-1)*factorial(n-1),__import__('math').prod(x-y for y in c if y!=x))
            assert right-left==expected!=0
            jumps+=1
print(f'I427 finite spectral inequalities: {spectral}; I503 exact moments: {moments}; exact jumps: {jumps}')
