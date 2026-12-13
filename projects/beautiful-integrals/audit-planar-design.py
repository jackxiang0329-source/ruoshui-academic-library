from collections import Counter
from fractions import Fraction as F
from itertools import product
import mpmath as m
m.mp.dps=50
C=Counter(); worst=m.mpf(0)
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-37'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def ck(tag,b):
    assert b,tag; C[tag]+=1
def phi(x,q): return m.matrix([x**k for k in range(q+1)])
def info(xs,ps,q):
    return sum((p*phi(x,q)*phi(x,q).T for x,p in zip(xs,ps)),m.zeros(q+1))
for q in range(1,6):
    xs=[(3-m.cos(m.pi*j/q))/2 for j in range(q+1)]
    for target in map(m.mpf,['-1','0','.5']):
        w=[m.fprod((target-y)/(x-y) for k,y in enumerate(xs) if k!=j) for j,x in enumerate(xs)]
        rho=sum(map(abs,w)); ps=[abs(wj)/rho for wj in w]; v=phi(target,q)
        G=info(xs,ps,q); u=m.lu_solve(G,v)
        eq('c optimal variance',(v.T*u)[0],rho**2)
        for j,x in enumerate(xs):eq('c contact',(phi(x,q).T*u)[0],rho*(-1)**j)
        for mix in map(m.mpf,['.1','.4']):
            ys=xs+[m.mpf('1.37')]; pp=[(1-mix)*p for p in ps]+[mix]
            H=info(ys,pp,q); z=m.lu_solve(H,v)
            p=lambda x:(-1)**q*m.chebyt(q,2*x-3)
            gap=sum(t*((phi(x,q).T*z)[0]-rho*p(x))**2+rho**2*t*(1-p(x)**2) for x,t in zip(ys,pp))
            eq('variance gap',(v.T*z)[0]-rho**2,gap)
            vals=[(phi(x,q).T*m.lu_solve(H,phi(x,q)))[0] for x in map(m.mpf,['-2','-1','0','.5','1'])]
            ck('left prediction monotonic',all(a>b for a,b in zip(vals,vals[1:])))
# Quadratic D-optimal design sensitivity on [-1,1].
G=info([-1,0,1],[m.mpf(1)/3]*3,2)
for j in range(41):
    x=m.mpf(j)/20-1; v=phi(x,2)
    eq('D sensitivity',(v.T*m.lu_solve(G,v))[0],3-m.mpf(9)/2*x*x*(1-x*x))
# Exact determinant comparisons for rational three-point quadratic designs.
for x in [F(-3,4),F(-1,4),F(0),F(1,4),F(3,4)]:
    for a,b in product(range(1,5),repeat=2):
        c=10-a-b; det=F(a*b*c,1000)*4*(1-x*x)**2
        ck('exact determinant bound',det<=F(4,27))
print(dict(C));print('total',sum(C.values()),'max normalized residual',m.nstr(worst,15))
