"""Finite independent checks for triangular-kernel spectral identities; not interval certification."""
import mpmath as m
from itertools import product
from math import factorial
m.mp.dps=45
counts={}
maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-32')); maxerr=max(maxerr,e)
def w(k): return (k+m.mpf('.5'))*m.pi
def tail(p,N): return m.zeta(p,N+m.mpf('.5'))/m.pi**p
for N in (1,2,5,20):
    S=tail(2,N); a=N+m.mpf('.5')
    check('HS tail bounds',1/(m.pi**2*a)<S<(1/a**2+1/a)/m.pi**2)
    equal('HS total minus partial',S,m.mpf('.5')-m.fsum(1/w(k)**2 for k in range(N)))
for k,x in product(range(5),map(m.mpf,('0','.2','.7','1'))):
    equal('eigenfunction integration',m.quad(lambda t:m.cos(w(k)*t),[0,1-x]),(-1)**k*m.cos(w(k)*x)/w(k))
# Entringer triangle: independently count alternating permutations.
row=[1]; E=[1]
for n in range(1,15):
    new=[0]*(n+1)
    for j in range(1,n+1): new[j]=new[j-1]+row[n-j]
    row=new; E.append(row[-1])
for n in range(1,15):
    p=n+1; exact=m.mpf(E[n])/factorial(n)
    spec=2*(tail(p,0) if n%2 else m.dirichlet(p,[0,1,0,-1])*(2/m.pi)**p)
    equal('Entringer vs spectral',exact,spec)
    for N in (1,3,8):
        P=2*m.fsum((-1)**(k*(n-1))/w(k)**p for k in range(N)); R=exact-P
        if n%2:
            check('positive chain tail',0<R<=2*(1/w(N)**p+(N+m.mpf('.5'))**(1-p)/(m.pi**p*(p-1))))
        else:
            check('alternating chain tail',0<(-1)**N*R<2/w(N)**p)
for z in (m.mpf('0'),m.mpf('.7'),m.mpf('2'),m.mpf('-2'),m.mpc('1','.5'),-m.pi/2):
    A=m.cos(z)/(1-m.sin(z)) if abs(1-m.sin(z))>m.mpf('.01') else (1+m.sin(z))/m.cos(z)
    f=lambda x:A*m.cos(z*x)-m.sin(z*x)
    for x in map(m.mpf,('0','.2','.8','1')):
        equal('resolvent integral equation',f(x),1+z*m.quad(f,[0,1-x]))
for r in range(2,15):
    V=tail(r,0) if r%2==0 else m.dirichlet(r,[0,1,0,-1])*(2/m.pi)**r
    equal('cycle vs Entringer',V,m.mpf(E[r-1])/(2*factorial(r-1)))
for N,z in product((1,3,10), (m.mpf('.5'),m.mpf('2'),m.mpc('1','.4'),m.pi/2)):
    P=m.fprod(1-z*z/w(k)**2 for k in range(N)); q=abs(z)**2/w(N)**2
    B=abs(z)**2*tail(2,N)/(1-q)
    check('determinant product bound',abs(m.cos(z)-P)<=abs(P)*m.expm1(B)+m.mpf('1e-42'))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
