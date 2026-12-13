from collections import Counter
from fractions import Fraction as Q
from itertools import product
import mpmath as m
m.mp.dps=45
C=Counter(); worst=m.mpf(0)
def eq(tag,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); assert e<m.mpf('1e-33'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def ck(tag,b):
    assert b,tag; C[tag]+=1
for a,b in [(m.mpf(1),m.mpf(2)),(m.mpf('.3'),m.mpf(4))]:
    for beta in map(m.mpf,['1.2','1.5','1.9']):
        s=(b**beta-a**beta)/(b-a); c=(s/beta)**(1/(beta-1))
        D=lambda x:x**beta-a**beta-s*(x-a)
        p=lambda x:1-2*D(x)/D(c)
        xs=[a,c,b]; w=m.lu_solve(m.matrix([[x**k for x in xs] for k in [0,1,beta]]),m.matrix([1,0,0]))
        ck('interior node',a<c<b)
        for x,y in zip(xs,[1,-1,1]):eq('alternation',p(x),y)
        ck('weight signs',w[0]>0 and w[1]<0 and w[2]>0)
        eq('dual equality',sum(map(abs,w)),p(0))
        for j in range(21):ck('dual feasible',abs(p(a+(b-a)*j/20))<=1+m.mpf('1e-40'))
# Allocate samples using rounded-up proportional shares, compare exact variance bound.
for ws in [(Q(3),Q(-2)),(Q(5),Q(-5),Q(1)),(Q(1,2),Q(-3,2),Q(2))]:
    S=sum(map(abs,ws)); k=len(ws)
    for N in [k+1,k+5,k+17]:
        r=[-(-(N-k)*abs(w)//S) for w in ws]
        r[0]+=N-sum(r)
        v=sum(w*w/n for w,n in zip(ws,r))
        ck('allocation lower bound',v>=S*S/N)
        ck('allocation upper bound',v<=S*S/(N-k))
# Gauss-Legendre discrete weighted norm equals continuous norm.
for q in range(1,5):
    nodes, masses=m.gauss_quadrature(q+1,'legendre')
    for a,b in [(m.mpf(1),m.mpf(2)),(m.mpf('.5'),m.mpf(3))]:
        y0=-(a+b)/(b-a); xs=[(a+b+(b-a)*t)/2 for t in nodes]; mu=[u*(b-a)/2 for u in masses]
        V=lambda x:sum((2*k+1)*m.legendre(k,y0)*m.legendre(k,(2*x-a-b)/(b-a))/(b-a) for k in range(q+1))
        w=[u*V(x) for x,u in zip(xs,mu)]
        for k in range(q+1):eq('quadrature moment',sum(wj*x**k for wj,x in zip(w,xs)),int(k==0))
        eq('quadrature minimum norm',sum(wj**2/u for wj,u in zip(w,mu)),sum((2*k+1)*m.legendre(k,y0)**2/(b-a) for k in range(q+1)))
print(dict(C));print('total',sum(C.values()),'max normalized residual',m.nstr(worst,14))
