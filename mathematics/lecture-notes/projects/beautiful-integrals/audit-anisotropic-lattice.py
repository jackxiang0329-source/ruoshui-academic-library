import mpmath as m
m.mp.dps=32
pi=m.pi
# After integrating one angle exactly, use independent 1-D quadrature.
def logavg(a,b,t):
    def integrand(u):
        x=t+4*a*m.sin(u)**2
        return m.log(b)+2*m.asinh(m.sqrt(x/(4*b)))
    return 2/pi*m.quad(integrand,[0,pi/4,pi/2])
def G(a,b,t):
    return 2/pi*m.quad(lambda u:1/m.sqrt((t+4*a*m.sin(u)**2)*(t+4*b+4*a*m.sin(u)**2)),[0,m.sqrt(t/(4*a)),pi/4,pi/2])
def closed(a,b,t):
    D=(t+4*a)*(t+4*b)
    return 2/(pi*m.sqrt(D))*m.ellipk(16*a*b/D)
errs=[]
for a,b in [(m.mpf(1),m.mpf(1)),(m.mpf(2),m.mpf(3)),(m.mpf('.125'),m.mpf(5))]:
    r=m.sqrt(a/b)
    ti=m.quad(lambda v:m.atan(v)/v,[0,r])
    errs.append(abs(logavg(a,b,0)-(m.log(b)+4/pi*ti)))
    for t in [m.mpf('.01'),m.mpf(2)]:
        errs.append(abs(G(a,b,t)-closed(a,b,t)))
    diff=m.diff(lambda u:logavg(a*m.exp(u),b*m.exp(-u),0),0)
    errs.append(abs(diff-(4/pi*m.atan(r)-1)))
    for t in [m.mpf('1e-4'),m.mpf('1e-6')]:
        const=64*a*b/(a+b)
        err=abs(4*pi*m.sqrt(a*b)*G(a,b,t)-m.log(const/t))
        print('critical',a,b,t,m.nstr(err,10))
        assert err < m.mpf('.004')
assert max(errs)<m.mpf('1e-27')
print('identities',len(errs),'max error',m.nstr(max(errs),10))
