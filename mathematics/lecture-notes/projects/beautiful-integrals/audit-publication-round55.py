"""Chebyshev coefficient bounds and logarithmic Stieltjes recovery checks."""
from fractions import Fraction as F
from math import prod
import mpmath as mp


def cheb(N):
    out=[[1], [1,-2]]
    for j in range(1,N):
        q=[0]*(j+2)
        for i,c in enumerate(out[j]):
            q[i]+=2*c
            q[i+1]-=4*c
        for i,c in enumerate(out[j-1]): q[i]-=c
        out.append(q)
    return out[:N+1]


exact=0
for n,p in enumerate(cheb(80)):
    assert sum(abs(c) for c in p)<=7**n
    assert sum(p)==(-1)**n
    assert p[0]==1
    exact+=3

mp.mp.dps=100
numerical=0
for N in (8,16,24,32,40):
    a=mp.mpf(1)/64
    theta=[mp.pi*(j+mp.mpf('.5'))/(N+1) for j in range(N+1)]
    nodes=[a*(1-mp.cos(t))/2 for t in theta]
    cosines=[[mp.cos(i*t) for t in theta] for i in range(N+1)]
    for i in range(N+1):
        for j in range(i+1):
            v=sum(x*y for x,y in zip(cosines[i],cosines[j]))
            want=(N+1)/(2 if i else 1) if i==j else 0
            assert abs(v-want)<mp.mpf('1e-90')
            numerical+=1
    polys=cheb(N)
    for x in (mp.mpf(1)/7,mp.mpf(2)/3,mp.mpf(1)):
        eps=mp.mpf(64)**(-N)
        vals=[1/(1+t*x)+(-1)**j*eps for j,t in enumerate(nodes)]
        coeff=[sum(v*c for v,c in zip(vals,row))*(1 if i==0 else 2)/(N+1) for i,row in enumerate(cosines)]
        for k in range(1,N//8+1):
            recovered=(-1)**k*sum(coeff[i]*polys[i][k] for i in range(k,N+1))/a**k
            bound=2*(N+1)*7**N*a**(-k)*(eps+a**(N+1))
            assert abs(recovered-x**k)<=bound
            numerical+=1
        m=N//8
        assert 7**N*(7*64)**m*64**(-N)<=2**(-N)
        numerical+=1

kernel=0
for L in range(2,21):
    # Fourier coefficients of |sum exp(ij theta)|^4 by convolution.
    c={j:L-abs(j) for j in range(1-L,L)}
    d={j:sum(v*c.get(j-i,0) for i,v in c.items()) for j in range(2-2*L,2*L-1)}
    assert d[0]==F(L*(2*L*L+1),3)
    assert sum(d.values())==L**4
    assert all(d[j]==d[-j] and d[j]>=0 for j in d)
    assert max(d)==2*(L-1)
    kernel+=4
print(f'Exact polynomial checks: {exact}; high-precision DCT/recovery: {numerical}; Jackson kernel: {kernel}; total: {exact+numerical+kernel}')
