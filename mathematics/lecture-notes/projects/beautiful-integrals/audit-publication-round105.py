"""Finite regression checks for weighted Robin Green operators."""
import mpmath as m
from itertools import product
m.mp.dps=50
counts={}; maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-35')); maxerr=max(maxerr,e)
def D(a,z): return m.hyp0f1(a/2,-z/4)
def F(a,t): return t*D(a+2,-t)/(a*D(a,-t))
for a,c in product(map(m.mpf,('.5','1','2','4','7')),map(m.mpf,('-1','-.2','0','.7'))):
    g=lambda x: -m.log(x) if a==2 else (1-x**(2-a))/(2-a)
    # Diagonal integral and the ordered half of the square, with x=u^4.
    tr=m.quad(lambda u:4*u**(4*a-1)*(g(u**4)+c),[0,1])
    tr2=2/a*m.quad(lambda u:4*u**(8*a-1)*(g(u**4)+c)**2,[0,1])
    equal('Robin diagonal trace',tr,(m.mpf('.5')+c)/a)
    equal('Robin square trace',tr2,(m.mpf('.5')+2*c)/(a*a*(a+2))+c*c/(a*a))
for a,c,d in product(map(m.mpf,('.5','2','5')),map(m.mpf,('-1','0','.7')),map(m.mpf,('-.3','0','2'))):
    # In the normalized constant direction the rank-one difference has this eigenvalue.
    equal('rank one norm',abs((c-d)*m.quad(lambda u:4*u**(4*a-1),[0,1])),abs(c-d)/a)
for a,c,z,N in product(map(m.mpf,('.5','2','5')),map(m.mpf,('-1','0','.7')),(m.mpf('3'),m.mpc('2','3'),m.mpf('-8')),(5,12)):
    b=lambda n:(-z/4)**n/(m.factorial(n)*m.rf(a/2,n))
    P=m.fsum((1+2*n*c)*b(n) for n in range(N+1))
    Q=abs(z)*(1+2*(N+2)*abs(c))/(4*(N+2)*(a/2+N+1)*(1+2*(N+1)*abs(c)))
    exact=D(a,z)-c*z/a*D(a+2,z)
    check('Robin determinant tail',Q<1 and abs(exact-P)<=abs(b(N+1))*(1+2*(N+1)*abs(c))/(1-Q)+m.mpf('1e-45'))
for a in map(m.mpf,('.5','2','5')):
    roots=[]
    for c in map(m.mpf,('-2','-1','-.2','-.05')):
        lo=m.mpf(0); hi=m.mpf(1)
        while F(a,hi)<-1/c: hi*=2
        for _ in range(180):
            mid=(lo+hi)/2
            if F(a,mid)<-1/c: lo=mid
            else: hi=mid
        tau=(lo+hi)/2; roots.append(tau)
        equal('negative pole equation',F(a,tau),-1/c)
        check('negative pole lower bound',tau>a/abs(c))
        if abs(c)>1/(a+2):
            check('negative pole upper bound',tau<a/(abs(c)-1/(a+2)))
        equal('Bessel negative pole',m.sqrt(tau)*m.besseli(a/2,m.sqrt(tau))/m.besseli(a/2-1,m.sqrt(tau)),-1/c)
    check('negative pole monotonicity',all(x<y for x,y in zip(roots,roots[1:])))
for a,t in product(map(m.mpf,('.5','1','2','4','7')),map(m.mpf,('0','.1','1','10'))):
    w=lambda x:D(a,-t*x*x)/D(a,-t)
    h=m.quad(lambda u:4*u**(4*a-1)*w(u**4),[0,1])
    norm=m.quad(lambda u:4*u**(4*a-1)*w(u**4)**2,[0,1])
    equal('boundary mean',h,D(a+2,-t)/(a*D(a,-t)))
    equal('relative derivative',norm,m.diff(lambda q:F(a,q),t))
    check('strict F concavity',m.diff(lambda q:F(a,q),t,2)<0)
    for c in map(m.mpf,('-.2','.7')):
        if abs(1+c*F(a,t))>m.mpf('.01'):
            equal('log absolute derivative',c*norm/(1+c*F(a,t)),m.diff(lambda q:m.log(abs(1+c*F(a,q))),t))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
