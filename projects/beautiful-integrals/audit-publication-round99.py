"""Finite independent regression checks for box integrals (not interval proofs)."""
import mpmath as m
from itertools import product
m.mp.dps=45
counts={}
maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-32')); maxerr=max(maxerr,e)
def J(A,B,C):
    return B*m.asinh(C/m.sqrt(A*A+B*B))+C*m.asinh(B/m.sqrt(A*A+C*C))-A*m.atan(B*C/(A*m.sqrt(A*A+B*B+C*C)))
for a,b in [(1,1),(1,2),(m.mpf('.5'),3)]:
    a,b=map(m.mpf,(a,b)); R=m.sqrt(a*a+b*b); l=min(a,b); c=m.atan(b/a)
    def rho(t): return a/m.cos(t) if t<c else b/m.sin(t)
    def ang(f): return m.quad(f,[0,c,m.pi/2])
    for z in map(m.mpf,('.2','1','3')):
        F=ang(lambda t:rho(t)**z)/z
        check('radial bounds',m.pi/2*l**z/z<=F<=m.pi/2*R**z/z)
        face=(a*m.quad(lambda y:(a*a+y*y)**((z-2)/2),[0,b])+b*m.quad(lambda x:(b*b+x*x)**((z-2)/2),[0,a]))/z
        equal('face vs radial',F,face)
    M=max(abs(m.log(l)),abs(m.log(R)))
    for z in (m.mpf('.2'),m.mpf('-.4'),m.mpc('.2','.3')):
        G=ang(lambda t:(rho(t)**z-1)/z)
        for N in (1,3,6):
            P=m.fsum(z**(k-1)*ang(lambda t:m.log(rho(t))**k)/m.factorial(k) for k in range(1,N+1))
            check('Laurent remainder',abs(G-P)<=m.pi/2*m.exp(abs(z)*M)*abs(z)**N*M**(N+1)/m.factorial(N+1))
    # Difference-density polar integral: compare algebraic forms and split at an interior radius.
    for s in map(m.mpf,('-.5','.5','1','1.5')):
        def inner(t):
            r=rho(t); u=m.cos(t)/a; v=m.sin(t)/b
            return r**(2-s)/(2-s)-(u+v)*r**(3-s)/(3-s)+u*v*r**(4-s)/(4-s)
        val=4/(a*b)*ang(inner)
        direct=4/(a*b)*ang(lambda t:rho(t)**(2-s)/(2-s)*(1-(m.cos(t)/a+m.sin(t)/b)*rho(t)*(2-s)/(3-s)+m.cos(t)*m.sin(t)/(a*b)*rho(t)**2*(2-s)/(4-s)))
        equal('distance radial polynomial',val,direct)
        e=l/2
        near=(2*m.pi*e**(2-s)/(2-s)-4*(1/a+1/b)*e**(3-s)/(3-s)+2/(a*b)*e**(4-s)/(4-s))/(a*b)
        outer=4/(a*b)*ang(lambda t:inner(t)-(e**(2-s)/(2-s)-(m.cos(t)/a+m.sin(t)/b)*e**(3-s)/(3-s)+m.cos(t)*m.sin(t)/(a*b)*e**(4-s)/(4-s)))
        equal('distance near plus exterior',val,near+outer)
for A,B,C in [(1,2,3),(2,1,1),(m.mpf('.2'),1,2)]:
    A,B,C=map(m.mpf,(A,B,C)); v=J(A,B,C)
    check('face potential bounds',B*C/m.sqrt(A*A+B*B+C*C)<v<B*C/A)
    equal('face derivative',m.diff(lambda x:J(A,x,C),B),m.asinh(C/m.sqrt(A*A+B*B)))
for a,s in product(map(m.mpf,('.5','1','3')),map(m.mpf,('-.5','.2','.8'))):
    equal('one-dimensional difference moment',2*a**(-s)/((1-s)*(2-s)),2/a**2*m.quad(lambda t:(a-t)*t**(-s),[0,a]) if s<m.mpf('.5') else 2*a**(-s)/(1-s)*m.quad(lambda w:1-w**(1/(1-s)),[0,1]))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
