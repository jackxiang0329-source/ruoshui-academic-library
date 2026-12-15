from collections import Counter
from fractions import Fraction as F
from math import factorial
import mpmath as mp
mp.mp.dps=45
C=Counter(); worst=mp.mpf(0)
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<mp.mpf('1e-33'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def check(tag,ok):
    assert ok,tag; C[tag]+=1
def weights(xs):
    out=[]
    for j,x in enumerate(xs):
        w=F(1)
        for k,y in enumerate(xs):
            if k!=j:w*= -y/(x-y)
        out.append(w)
    return out
for q in range(1,6):
    xs=[F(j+1) for j in range(q+1)]; ws=weights(xs)
    for i in range(2*(q+1)+1):
        t=F(i,2)
        K=sum(w*max(x-t,0)**q for x,w in zip(xs,ws))/factorial(q)
        check('exact Peano sign',(-1)**q*K>=0)
    mass=sum(w*x**(q+1) for x,w in zip(xs,ws))/factorial(q+1)
    prod=F(1)
    for x in xs:prod*=x
    check('exact Peano mass',mass==(-1)**q*prod/factorial(q+1))
for a in map(mp.mpf,['.5','2']):
    for M in map(mp.mpf,['.1','3']):
        for d in map(mp.mpf,['.01','1']):
            b=a+2*mp.sqrt(d/M)
            J=lambda x:M*a*x/2+d*(a+x)/(x-a)
            eq('optimal two-node value',J(b),M*a*a/2+d+2*a*mp.sqrt(M*d))
            for c in [mp.mpf('.5'),mp.mpf('1.7')]:
                check('two-node comparison',J(a+c*(b-a))>J(b))
for q in range(1,5):
    for beta in [mp.mpf(q)+mp.mpf('.25'),mp.mpf(q)+mp.mpf('.75')]:
        xs=list(map(mp.mpf,range(1,q+3))); ex=[0]+list(range(1,q+1))+[beta]
        V=mp.matrix([[x**k for x in xs] for k in ex]); rhs=mp.matrix([1]+[0]*(q+1))
        w=mp.lu_solve(V,rhs)
        for k,y in zip(ex,rhs):eq('fractional moment',sum(wj*x**k for wj,x in zip(w,xs)),y)
        check('first omitted integer moment',abs(sum(wj*x**(q+1) for wj,x in zip(w,xs)))>mp.mpf('1e-10'))
for q in range(1,5):
    for a,b in [(mp.mpf(1),mp.mpf(2)),(mp.mpf('.5'),mp.mpf(3))]:
        y0=-(a+b)/(b-a)
        W=lambda x:sum((2*k+1)*mp.legendre(k,y0)*mp.legendre(k,(2*x-a-b)/(b-a))/(b-a) for k in range(q+1))
        for k in range(q+1):eq('Legendre moment',mp.quad(lambda x:W(x)*x**k,[a,b]),int(k==0))
        eq('Legendre minimum norm',mp.quad(lambda x:W(x)**2,[a,b]),sum((2*k+1)*mp.legendre(k,y0)**2/(b-a) for k in range(q+1)))
print(dict(C));print('total',sum(C.values()),'max normalized residual',mp.nstr(worst,14))
