"""2D lattice resolvent / squared resolvent and sharp grid-data stability."""
from fractions import Fraction as F
from itertools import product
from math import sin, pi, fsum
import mpmath as mp
mp.mp.dps = 50


def closed(a,b,t):
    A=(t+4*a)*(t+4*b)
    m=16*a*b/A
    return 2*mp.ellipk(m)/(mp.pi*mp.sqrt(A)), (2*t+4*(a+b))*mp.ellipe(m)/(mp.pi*A**mp.mpf('1.5')*(1-m))


pairs=((1,1),(1,2),(F(1,4),3),(3,F(1,4)))
# Actual two-angle integral: periodic midpoint quadrature on the reduced square.
n=512
s2=[sin(pi*(i+0.5)/(2*n))**2 for i in range(n)]
direct=0
for (a,b),t in product(pairs,('0.05','0.2','1')):
    af,bf,tf=float(a),float(b),float(t)
    v=[1/(tf+4*af*x+4*bf*y) for x in s2 for y in s2]
    got=(fsum(v)/n**2, fsum(z*z for z in v)/n**2)
    want=closed(mp.mpf(af),mp.mpf(bf),mp.mpf(t))
    for x,y in zip(got,want):
        assert abs(x-y)<=mp.mpf('1e-10')*abs(y), (a,b,t,x,y)
        direct+=1
# Independent one-angle quadrature after elementary integration in the other angle.
reduced=0
for (a,b),t0 in product(pairs,('0.00000001','0.0001','0.01','0.3')):
    a,b,t=mp.mpf(float(a)),mp.mpf(float(b)),mp.mpf(t0)
    def f(x,p):
        u=t+4*a*mp.sin(x)**2
        return 1/mp.sqrt(u*(u+4*b)) if p==1 else (u+2*b)/(u*(u+4*b))**mp.mpf('1.5')
    want=closed(a,b,t)
    for p,y in enumerate(want,1):
        got=2/mp.pi*mp.quad(lambda x:f(x,p),[0,mp.sqrt(t/(4*a)),mp.pi/4,mp.pi/2])
        assert abs(got-y)<=mp.mpf('1e-38')*abs(y), (a,b,t,p,got,y)
        reduced+=1


def calls(p):
    N=len(p)-1
    return [sum(p[k]*F(k-j,N) for k in range(j+1,N+1)) for j in range(N+1)]


def transport(p,q):
    N=len(p)-1
    return sum(abs(sum(p[:j+1])-sum(q[:j+1])) for j in range(N))/N


grid=sharp=0
for N in range(1,9):
    basis=[tuple(F(int(i==k)) for i in range(N+1)) for k in range(N+1)]
    measures=basis+[tuple((x+2*y)/3 for x,y in zip(basis[k],basis[k+1])) for k in range(N)]
    for p,q in product(measures,repeat=2):
        e=[x-y for x,y in zip(calls(p),calls(q))]
        delta=max(map(abs,e)); w=transport(p,q)
        assert w==sum(abs(e[j+1]-e[j]) for j in range(N))
        assert w<=(2*N-1)*delta
        grid+=2
    # Alternating node discrepancies saturate the sharp Lipschitz constant.
    p=[F(1,N+1)]*(N+1); c=calls(p); delta=F(1,16*N*(N+1))
    d=[v+(-1)**j*delta if j<N else v for j,v in enumerate(c)]
    s=[N*(d[j+1]-d[j]) for j in range(N)]
    q=[1+s[0]]+[s[j]-s[j-1] for j in range(1,N)]+[-s[-1]]
    assert all(x>=0 for x in q) and sum(q)==1 and calls(q)==d
    assert transport(p,q)==(2*N-1)*delta
    sharp+=2
print(f'2D quadrature: {direct}; reduced quadrature: {reduced}; exact grid: {grid}; sharpness: {sharp}; total: {direct+reduced+grid+sharp}')
