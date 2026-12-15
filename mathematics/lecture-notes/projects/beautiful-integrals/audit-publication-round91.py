"""Finite one-dimensional checks of pole subtraction and zero-mode removal."""
import mpmath as mp
mp.mp.dps = 50
tol = mp.mpf('1e-32')
checks = 0
maxerr = mp.mpf(0)
def equal(a,b):
    global checks,maxerr
    err=abs(a-b)/max(1,abs(b))
    assert err < tol, (a,b,err)
    maxerr=max(maxerr,err); checks+=1
def check(ok):
    global checks
    assert ok
    checks+=1
# Mellin integrals over [T,infinity), via individual incomplete Gamma terms.
def term(rate,s,T):
    return mp.gammainc(s,rate*T,mp.inf)/rate**s
for ar,lr in [('0.2','1'),('0.4','2'),('0.1','0.7')]:
    a,L=mp.mpf(ar),mp.mpf(lr); D=1/mp.sqrt(L); r=mp.mpf('.5')
    rates1=[mp.pi*L*(n+a)**2 for n in range(-10,11)]
    rates2=[mp.pi*n*n/L for n in range(1,11)]
    c1=mp.pi*L*min(a,1-a)**2; c2=mp.pi/L
    # Upper bounds using a Gaussian geometric majorant, rather than truncated H1,H2.
    H1=mp.exp(-c1)+2*mp.exp(-mp.pi*L/4)/(1-mp.exp(-mp.pi*L/4))
    H2=2*mp.exp(-c2)/(1-mp.exp(-c2))
    def tails(s,T):
        return sum(term(v,s,T) for v in rates1)+2*D*sum(mp.cos(2*mp.pi*n*a)*term(v,r-s,T) for n,v in enumerate(rates2,1))
    for s in (mp.mpf('0.2'),mp.mpf('0.8'),mp.mpc('1.1','0.7'),mp.mpc('-0.3','0.4')):
        ref=(mp.pi*L)**(-s)*mp.gamma(s)*(mp.zeta(2*s,a)+mp.zeta(2*s,1-a))-D/(s-r)
        equal(tails(s,1),ref)
        q=max(0,mp.re(s)-1,r-mp.re(s)-1)
        for T in (2,4,8):
            if T>=max(1,2*q/c1,2*q/c2):
                B=2*T**q*(H1*mp.exp(-c1*(T-1))/c1+D*H2*mp.exp(-c2*(T-1))/c2)
                check(abs(tails(s,T))<=B+tol)
# Relative zero-mode removal, using Poisson on (0,1) and direct spectrum on (1,infty).
for raw in ('0.0001','0.01','0.1','0.25','0.5'):
    a=mp.mpf(raw); x=mp.pi*a
    def small(t):
        if not t: return mp.pi*a*a
        dual=2*sum((mp.cos(2*mp.pi*k*a)-1)*mp.exp(-mp.pi*k*k/t) for k in range(1,9))/mp.sqrt(t)
        return (dual-mp.expm1(-mp.pi*t*a*a))/t
    lo=mp.quad(small,[0,mp.mpf('.25'),mp.mpf('.5'),1])
    hi=sum(mp.e1(mp.pi*(n+a)**2)-mp.e1(mp.pi*n*n) for n in range(-10,11) if n)
    val=lo+hi
    ref=2*mp.log(x/mp.sin(x))
    equal(val,ref)
    check(0<val<=x*x/(3*(1-x*x/6))+tol)
    check(val>=2*(x*x/6-x**4/120)-tol)
    equal(4*mp.sin(x)**2/a**2,4*mp.pi**2*mp.exp(-val))
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,10)}')
