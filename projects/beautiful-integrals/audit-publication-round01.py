from fractions import Fraction as Q
from itertools import product
from collections import Counter
C=Counter()
def ck(tag,ok):
    assert ok,tag
    C[tag]+=1
for m in range(2,5):
    x=[Q(j,m) for j in range(m+1)]
    p=[Q(j+1,sum(range(1,m+2))) for j in range(m+1)]
    for y in x+[Q(1,2*m)]:
        H=[[ (abs(a-y)+abs(b-y)-abs(a-b))/2 for b in x] for a in x]
        theta=sum(p[i]*p[j]*H[i][j] for i,j in product(range(m+1),repeat=2))
        g=[sum(p[j]*H[i][j] for j in range(m+1))-theta for i in range(m+1)]
        R=[[H[i][j]-theta-g[i]-g[j] for j in range(m+1)] for i in range(m+1)]
        ck('projection centered',sum(w*v for w,v in zip(p,g))==0)
        ck('degenerate kernel',all(sum(p[j]*R[i][j] for j in range(m+1))==0 for i in range(m+1)))
        v1=sum(w*v*v for w,v in zip(p,g))
        v2=sum(p[i]*p[j]*R[i][j]**2 for i,j in product(range(m+1),repeat=2))
        pairdist=sum(p[i]*p[j]*abs(x[i]-x[j]) for i,j in product(range(m+1),repeat=2))
        for n in range(2,5):
            eu=ev=eu2=Q(0)
            for z in product(range(m+1),repeat=n):
                w=Q(1)
                for i in z: w*=p[i]
                u=sum(H[z[i]][z[j]] for i in range(n) for j in range(i+1,n))*Q(2,n*(n-1))
                v=sum(H[i][j] for i in z for j in z)/n**2
                eu+=w*u; ev+=w*v; eu2+=w*u*u
            ck('unbiased U',eu==theta)
            ck('V bias',ev-theta==pairdist/(2*n))
            ck('variance decomposition',eu2-eu**2==4*v1/n+2*v2/(n*(n-1)))
print(dict(C)); print('TOTAL',sum(C.values()))
