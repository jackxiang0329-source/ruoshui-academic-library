"""Finite regressions for triple Bessel scale limits and lower Mellin poles."""
import mpmath as mp
mp.mp.dps = 55
tol = mp.mpf('1e-36')
checks = 0
maxerr = mp.mpf(0)
def check(ok):
    global checks
    assert ok
    checks += 1
def equal(a,b):
    global maxerr
    err=abs(a-b)/max(1,abs(b))
    assert err<tol,(a,b,err)
    maxerr=max(maxerr,err)
    check(True)
# Half orders: sinh and exponential give an independent exact Laplace kernel.
for ar,br in [('1','2'),('0.5','0.8')]:
    a,b=map(mp.mpf,(ar,br)); c0=a+b
    C0=mp.sqrt(mp.pi/(2*c0))/(2*mp.pi*mp.sqrt(a*b))
    for er in ('0.1','0.01','1e-4','1e-8'):
        e=mp.mpf(er); c=c0+e
        C=mp.sqrt(mp.pi/(2*c))/(2*mp.pi*mp.sqrt(a*b))
        for alpha in map(mp.mpf,('-0.5','0','0.5','1.5','3')):
            def kernel(t):
                if not t: return mp.mpf(0)
                return t**(alpha-1)*mp.exp(-e*t)*mp.expm1(-2*a*t)*mp.expm1(-2*b*t)
            J=C*mp.quad(kernel,[0,1,1/e,mp.inf])
            if alpha==0:
                ref=C*mp.log((e+2*a)*(e+2*b)/(e*(e+2*a+2*b)))
                check(abs(J-C0*mp.log(1/e))<10*C0)
            else:
                ref=C*mp.gamma(alpha)*(e**(-alpha)-(e+2*a)**(-alpha)-(e+2*b)**(-alpha)+(e+2*a+2*b)**(-alpha))
                if alpha>0:
                    lead=C*mp.gamma(alpha)*e**(-alpha)
                    check(0<lead-J<=C*mp.gamma(alpha)*((e+2*a)**(-alpha)+(e+2*b)**(-alpha)))
            equal(J,ref)
    # Simple lower pole: alpha -> -2, with positive scale gap.
    e=mp.mpf('.2'); c=c0+e
    C=mp.sqrt(mp.pi/(2*c))/(2*mp.pi*mp.sqrt(a*b))
    residue=4*a*b*C
    for dr in ('0.01','1e-4','1e-8'):
        d=mp.mpf(dr); alpha=-2+d
        ref=C*mp.gamma(alpha)*(e**(-alpha)-(e+2*a)**(-alpha)-(e+2*b)**(-alpha)+(e+2*a+2*b)**(-alpha))
        check(abs(d*ref-residue)<20*d*residue)
# Direct local Bessel comparisons for the zero-end principal parts.
for nu,eta,mu in [(0,0,0),(mp.mpf('.5'),mp.mpf('1.25'),0),(0,0,1),(mp.mpf('.5'),mp.mpf('.5'),mp.mpf('.75'))]:
    a,b,c=map(mp.mpf,('0.7','1.1','2.4'))
    A=(a/2)**nu*(b/2)**eta/(mp.gamma(nu+1)*mp.gamma(eta+1))
    for tr in ('1e-3','1e-5','1e-8'):
        t=mp.mpf(tr)
        P=mp.besseli(nu,a*t)*mp.besseli(eta,b*t)*mp.besselk(mu,c*t)
        if mu==0:
            err=abs(P/(A*t**(nu+eta))+mp.log(t)-mp.log(2/c)+mp.euler)
            check(err<20*t*t*(1+abs(mp.log(t))))
        else:
            lead=A*2**(mu-1)*mp.gamma(mu)*c**(-mu)
            check(abs(P*t**(mu-nu-eta)/lead-1)<20*t**min(1,mu))
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,10)}')
