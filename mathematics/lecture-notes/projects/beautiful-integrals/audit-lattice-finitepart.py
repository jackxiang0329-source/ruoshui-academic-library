import mpmath as m
m.mp.dps=45
# d=1: exact meromorphic Z from the beta integral, H by independent angle quadrature.
nu=m.mpf('.5')
def Z(a,s):
    return (4*a)**(-s)*m.gamma(nu-s)/(m.sqrt(m.pi)*m.gamma(1-s))
def c(a,n):
    return m.rf(nu,n)/(2*m.pi*m.sqrt(a)*m.factorial(n)*(4*a)**n)
def H(a,p,t):
    return 2/m.pi*m.quad(lambda x:(t+4*a*m.sin(x)**2)**(-p),[0,m.sqrt(t/(4*a)),m.mpf('.2'),m.pi/2])
def fp(a,p,n):
    e=m.mpf('1e-17')
    return (Z(a,p-e)-c(a,n)/e+Z(a,p+e)+c(a,n)/e)/2
critical=[]; regular=[]; cusp=[]; mellin=[]
for a in map(m.mpf,['.7','2']):
    for n in [0,1,2]:
        p=nu+n; t=m.mpf('1e-8')
        leading=sum(c(a,j)*m.beta(nu+j,n-j)*t**(j-n) for j in range(n))
        target=fp(a,p,n)-c(a,n)*(m.digamma(p)+m.euler)
        err=abs(H(a,p,t)-leading-c(a,n)*m.log(1/t)-target)
        critical.append(err); assert err<m.mpf('1e-6')
    for p in map(m.mpf,['.8','1.2','1.8']):
        t=m.mpf('1e-12'); k=int(m.floor(p-nu))
        leading=sum(c(a,j)*m.beta(nu+j,p-nu-j)*t**(nu+j-p) for j in range(k+1))
        err=abs(H(a,p,t)-leading-Z(a,p));regular.append(err);assert err<m.mpf('.001')
    p=m.mpf('.25'); t=m.mpf('1e-10')
    ratio=(H(a,p,t)-Z(a,p))/t**(nu-p)
    expected=c(a,0)*m.gamma(nu)*m.gamma(p-nu)/m.gamma(p)
    err=abs(ratio-expected);cusp.append(err);assert err<m.mpf('1e-5')
    p=m.mpf('1.1'); z=m.mpf('.8')
    def hf(t): return t**(-p)*m.hyp2f1(p,nu,1,-4*a/t)
    val=m.quad(lambda v: m.exp(z*v)*hf(m.exp(v)),[-m.inf,-5,0,5,m.inf])
    err=abs(val-m.beta(z,p-z)*Z(a,p-z));mellin.append(err);assert err<m.mpf('1e-12')
for name,vals in [('critical',critical),('regular',regular),('cusp',cusp),('mellin',mellin)]:
    print(name,len(vals),m.nstr(max(vals),12))
