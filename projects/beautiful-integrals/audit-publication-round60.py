"""Exact finite models for spectral and moment certificates."""
from fractions import Fraction as F
from itertools import product, permutations

spectral = 0
for a,b,c,d in product(range(5), repeat=4):
    if a < b or c < d:
        continue
    for u,v in [(3,4),(5,12),(8,15),(0,1),(1,0)]:
        q=F(u*u,u*u+v*v)
        trace=a*(q*c+(1-q)*d)+b*((1-q)*c+q*d)
        hs=a*a+b*b+c*c+d*d-2*trace
        assert (a-c)**2+(b-d)**2<=hs
        assert trace<=a*c+b*d
        spectral+=2

moments=0
for a,b in [(F(1),F(3)),(F(1,2),F(5,2)),(F(2),F(7))]:
    xs=[a+(b-a)*F(i,4) for i in range(5)]
    for counts in product(range(3), repeat=5):
        N=sum(counts)
        if not N:
            continue
        ps=[F(c,N) for c in counts]
        E=lambda f:sum(p*f(x) for p,x in zip(ps,xs))
        m,s=E(lambda x:x),E(lambda x:x*x)
        if m in (a,b):
            continue
        t=(s-a*m)/(m-a); u=(b*m-s)/(b-m)
        w=(m-a)/(t-a); z=(b-m)/(b-u)
        assert a<=u<=m<=t<=b
        assert (1-w)*a*a+w*t*t==s and z*u*u+(1-z)*b*b==s
        moments+=2
        for f in [lambda x:-x**3,lambda x:-x**4,lambda x:1/x,lambda x:1/(x+2)]:
            assert z*f(u)+(1-z)*f(b)<=E(f)<=(1-w)*f(a)+w*f(t)
            moments+=1
        assert (1-w)*(-a**3)+w*(-t**3)-E(lambda x:-x**3)==E(lambda x:(x-a)*(x-t)**2)
        assert E(lambda x:-x**3)-(z*(-u**3)+(1-z)*(-b**3))==E(lambda x:(b-x)*(x-u)**2)
        moments+=2
print(f'Spectral: {spectral}; moments: {moments}; total: {spectral+moments}')
