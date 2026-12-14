"""Exact interpolation bias, Stieltjes indistinguishability and simplex minima."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


bias=0
for N,power in product(range(1,13),(1,2,3)):
    t=[F(j,N)**power/2 for j in range(N+1)]
    card=[]
    for j in range(N+1):
        a=[F(1)]
        for i in range(N+1):
            if i!=j: a=mul(a,[-t[i]/(t[j]-t[i]),1/(t[j]-t[i])])
        card.append(a)
    E=[F(1)]
    for u in t[1:]: E=mul(E,[1,u])
    for k in range(1,N+1):
        w=[(-1)**k*a[k] for a in card]
        B=sum(E[N+1-r] for r in range(1,k+1))/prod(1+u for u in t)
        cap=sum(F(comb(N,r-1),3**(N-r+1)) for r in range(1,k+1))
        assert 0<B<=cap
        bias+=1
        for x in (F(0),F(1,5),F(2,3),F(1)):
            est=sum(v/(1+u*x) for u,v in zip(t,w))
            err=x**k-est
            exact=sum(E[N+1-r]*x**(N+1+k-r) for r in range(1,k+1))/prod(1+u*x for u in t)
            assert err==exact
            assert 0<=err<=B
            bias+=2
        eps=F(1,1000)
        noisy=sum(wj*(1/(1+tj)-(eps if wj>0 else -eps)) for tj,wj in zip(t[1:],w[1:]))+w[0]
        assert 1-noisy==B+eps*sum(abs(v) for v in w[1:])
        bias+=1

indist=0
for m,t in product(range(1,31),(F(0),F(1,100),F(1,2),F(1),F(3),F(100))):
    a=[F((-1)**j*comb(m,j),2**(m-1)) for j in range(m+1)]
    D=sum(v/(1+t*F(j,m)) for j,v in enumerate(a))
    exact=F(factorial(m),2**(m-1))*(t/m)**m/prod(1+j*t/m for j in range(m+1))
    assert D==exact
    assert 0<=D<=F(1,2**(m-1))
    assert sum(a)==0 and sum(abs(v) for v in a)==2
    assert sum(abs(sum(a[:j+1])) for j in range(m))/m==F(1,m)
    indist+=4

minimum=0
for m,r in product(range(2,26),range(1,6)):
    # Integrate the tail polynomial directly, with u=m*t.
    val=F(r,m**r)*sum(F((-1)**j*comb(m-1,j),r+j) for j in range(m))
    assert val==F(factorial(r)*factorial(m-1),m**r*factorial(m+r-1))
    minimum+=1
    for a,b in ((F(0),F(1)),(F(1,2*m),F(2,m)),(F(1,m),F(1,m))):
        tail=sum((-1)**j*comb(m,j)*max(F(0),1-m*a-j*(b-a))**(m-1) for j in range(m+1))
        assert 0<=tail<=max(F(0),1-m*a)**(m-1)
        minimum+=1
print(f'Interpolation exact bias: {bias}; Stieltjes indistinguishability: {indist}; simplex minimum: {minimum}; total: {bias+indist+minimum}')
