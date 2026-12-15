"""Exact projective moments and dyadic extrapolation noise certificates."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def beta_int(a,b):
    # Integrate t^a (1-t)^b by its finite binomial expansion.
    return sum(F((-1)**j*comb(b,j),a+j+1) for j in range(b+1))


projective=0
for n in range(1,6):
    for alpha in product(range(3),repeat=n+1):
        # Stick-breaking simplex coordinates; the Jacobian gives n-j-1.
        v=F(factorial(n))
        for j in range(n):
            v*=beta_int(alpha[j],sum(alpha[j+1:])+n-j-1)
        assert v==F(factorial(n)*prod(factorial(a) for a in alpha),factorial(n+sum(alpha)))
        projective+=1


noise=0
for k,p in product(range(1,11),range(1,15)):
    a=[F(1,2**i) for i in range(p)]
    Q=[F(1)]
    for i in range(1,p): Q.append(Q[-1]*(1-F(1,2**i)))
    weights=[prod((-b/(x-b) for j,b in enumerate(a) if j!=i),start=F(1)) for i,x in enumerate(a)]
    for i,w in enumerate(weights):
        r=p-1-i
        assert w==F((-1)**r,2**(r*(r+1)//2))/(Q[i]*Q[r])
        noise+=1
    c={}
    for i,w in enumerate(weights):
        for j in range(k+1):
            l=j*2**(p-1-i)
            c[l]=c.get(l,F(0))+w*a[i]**(-k)*(-1)**j*comb(k,j)
    G=sum(abs(v) for l,v in c.items() if l)
    assert Q[-1]>=F(1,4)
    assert c[1]==-k*2**(k*(p-1))/Q[-1]
    assert k*2**(k*(p-1))/Q[-1]<=G
    assert G<=F(16*2**k*2**(k*(p-1)),1)/(1-F(1,2**(k+1)))
    assert sum(c.values())==0
    assert sum(v*(1 if v>=0 else -1) for l,v in c.items() if l)==G
    noise+=6


adaptive=0
for k,L in product(range(1,9),range(1,129)):
    p=1
    while p*(p-1)//2<L: p+=1
    eps=F(1,2**L)
    H=[1]+[0]*p
    for j in range(1,k+1):
        for r in range(1,p+1): H[r]+=j*H[r-1]
    D=F(H[p],2**(p*(p-1)//2))
    assert D*F(1,k)**p<=eps*comb(k+p-1,p)
    assert p<=L+1 and p*(p-1)//2>=L
    adaptive+=2
print(f'Projective exact moments: {projective}; noise assertions: {noise}; adaptive bias assertions: {adaptive}; total: {projective+noise+adaptive}')
