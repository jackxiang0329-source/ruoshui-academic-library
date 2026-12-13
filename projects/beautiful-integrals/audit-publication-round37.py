"""Exact rational checks of integer allocation gaps and scalar Jensen sharpness."""
from fractions import Fraction as F
from itertools import product
allocation = sharpness = 0
for a in product(range(1,6), repeat=3):
    S=sum(a); p=[F(x,S) for x in a]
    for N in range(2*S,2*S+20):
        x=[N*t for t in p]; n=[int(t) for t in x]
        for j in sorted(range(3),key=lambda j:x[j]-n[j],reverse=True)[:N-sum(n)]:
            n[j]+=1
        assert sum(n)==N and all(abs(nj-xj)<1 and nj>=xj/2 for nj,xj in zip(n,x))
        gap=sum(F(aj*aj,nj) for aj,nj in zip(a,n))-F(S*S,N)
        assert gap==F(S*S,N*N)*sum((nj-xj)**2/nj for nj,xj in zip(n,x))
        assert 0<=gap<=F(2*S*S,N**3)*sum(1/t for t in p)
        allocation+=3
for alpha in range(1,6):
    for L in range(alpha+1,alpha+6):
        for k in range(2,22):
            h=F(L-alpha,k)
            for a,b in ((F(L),L-h),(F(alpha),alpha+h)):
                M=(a+b)/2; var=(a-b)**2/4
                ratio=((1/a+1/b)/2-1/M)/(var/M**2)
                assert ratio==(1/a+1/b)/2
                assert F(1,L)<ratio<F(1,alpha)
                sharpness+=2
print(f'I963 exact allocation assertions: {allocation}; I977 exact scalar assertions: {sharpness}')
