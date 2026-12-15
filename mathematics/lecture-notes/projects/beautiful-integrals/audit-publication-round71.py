"""Exact stop-loss oscillation and Lipschitz-CDF stability checks."""
from fractions import Fraction as F
from itertools import product


def certificate(p, q):
    n = len(p)
    h = F(1, n)
    slopes = [(a-b)/h for a,b in zip(p,q)]
    d = [F(0)]
    for s in slopes:
        d.append(d[-1]+h*s)
    assert d[-1] == 0
    D = [F(0)]*(n+1)
    for i in range(n-1,-1,-1):
        D[i] = D[i+1]-h*(d[i]+d[i+1])/2
    extrema = D[:]
    for i,s in enumerate(slopes):
        if s and 0 < -d[i]/s < h:
            u = -d[i]/s
            extrema.append(D[i]+d[i]*u+s*u*u/2)
    M = max(map(abs,slopes))
    K = max(map(abs,d))
    osc = max(extrema)-min(extrema)
    eps = max(map(abs,extrema))
    return M,K,osc,eps,min(extrema),max(extrema)


checks = 0
masses = [tuple(F(v,6) for v in x) for x in product(range(7),repeat=4) if sum(x)==6]
for p,q in product(masses,repeat=2):
    M,K,osc,eps,lo,hi = certificate(p,q)
    assert K*K <= M*osc
    assert K*K <= 2*M*eps
    checks += 2
    if lo==0 or hi==0:
        assert osc==eps and K*K<=M*eps
        checks += 1
    if M==0:
        assert K==osc==eps==0
        checks += 1
# Alternating triangles: uniformly bounded densities, sharp oscillation
# inequality under convex order, and sharp square-root exponent.
for N in range(2,82,2):
    slopes = [F((-1)**j * sign) for j in range(N) for sign in (1,-1)]
    p = [(1+s/2)/ (2*N) for s in slopes]
    q = [(1-s/2)/ (2*N) for s in slopes]
    assert sum(p)==sum(q)==1 and min(p+q)>=F(1,4*N)
    M,K,osc,eps,lo,hi = certificate(p,q)
    assert M==1 and K==F(1,2*N)
    assert osc==eps==F(1,4*N*N) and lo==0
    assert K*K==M*osc
    w1 = F(1,4*N)
    assert 4*w1*w1==osc
    checks += 5
print(f'Stop-loss Lipschitz-CDF: {checks} exact assertions passed')
