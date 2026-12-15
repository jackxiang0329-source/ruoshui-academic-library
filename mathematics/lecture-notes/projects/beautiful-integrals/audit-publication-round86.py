"""Finite regressions for F2 radial boundary rates and F3 separated vertices."""
import mpmath as mp
from math import comb
mp.mp.dps = 65
tol = mp.mpf('1e-45')
checks = 0
maxerr = mp.mpf(0)
def check(ok):
    global checks
    assert ok
    checks += 1
def equal(a,b):
    global checks,maxerr
    err=abs(a-b)/max(1,abs(b))
    assert err < tol,(a,b,err)
    maxerr=max(maxerr,err)
    checks+=1
# With a=c=1 and integer b,d, the radial density is a polynomial
# convolution on three intervals, independent of the Appell implementation.
for b,d,us in [(1,1,'0.5'),(1,2,'0.3'),(2,3,'0.4')]:
    u=mp.mpf(us); v=1-u; B=b+d
    C=b*d*mp.beta(b,d)/u**b/v**d
    def density(r):
        lo=max(mp.mpf(0),r-v); hi=min(u,r)
        if hi<=lo: return mp.mpf(0)
        return b*d/u**b/v**d*sum((-1)**j*comb(d-1,j)*r**(d-1-j)*(hi**(b+j)-lo**(b+j))/(b+j) for j in range(d))
    equal(mp.quad(density,[0,u,v,1]),1)
    for rho in [B-mp.mpf('.5'),B-1,B-mp.mpf('1.5'),mp.mpf(B),B+mp.mpf('.5'),B+2]:
        for ds in ('0.1','0.01','1e-4','1e-8'):
            delta=mp.mpf(ds); tau=1-delta
            points=sorted(set([mp.mpf(0),delta,u,v,mp.mpf(1)]))
            H=mp.quad(lambda r:density(r)/(delta+tau*r)**rho,points)
            check(H>0)
            if b==d==1:
                if rho==2:
                    ref=mp.log((1-tau*u)*(1-tau*v)/delta)/(tau*tau*u*v)
                elif rho==1:
                    f=lambda t:t*mp.log(t)
                    ref=(f(1)-f(1-tau*u)-f(1-tau*v)+f(delta))/(tau*tau*u*v)
                else:
                    ref=(1-(1-tau*u)**(2-rho)-(1-tau*v)**(2-rho)+delta**(2-rho))/(tau*tau*u*v*(1-rho)*(2-rho))
                equal(H,ref)
            if rho<B:
                gamma=B-rho
                # Remove the zero-end singularity on r<u analytically.
                H0=C*u**gamma/gamma+mp.quad(lambda r:density(r)/r**rho,[u,v,1])
                J=-mp.log(delta) if gamma==1 else (1-delta**(gamma-1))/(gamma-1)
                bound=C*(delta**gamma/gamma+rho*delta*J)
                check(-tol<=H0-H<=bound+tol)
            elif rho>B:
                lead=C*tau**(-B)*delta**(B-rho)*mp.beta(B,rho-B)
                error=C*tau**(-rho)*u**(B-rho)/(rho-B)
                check(-tol<=lead-H<=error+tol*max(1,abs(lead)))
            else:
                T=tau*u/delta
                if T>=1:
                    local=C*mp.quad(lambda r:r**(B-1)/(delta+tau*r)**B,[0,delta,u])
                    check(abs(local*tau**B/C-mp.log(T))<=1/mp.mpf(B)+B+tol)
                    check(-tol<=H-local<=u**(-B)*tau**(-B)+tol)
# F3 with uniform Dirichlet weight and both exponents equal to 2.
# Integrate the second coordinate explicitly, compare with a rational identity.
for ds in ('0.2','0.1','0.01','1e-4','1e-8','1e-12'):
    delta=mp.mpf(ds); tau=1-delta
    H=2*mp.quad(lambda t:(1-t)/((1-tau*t)**2*(delta+tau*t)),[0,delta,mp.mpf('.5'),1-delta,1])
    # Partial fractions in s=1-tau*t give the exact expression.
    ref=4*mp.log(1/delta)/(tau*tau*(1+delta)**2)-2/(tau*(1+delta))
    equal(H,ref)
    check(abs(H-4*mp.log(1/delta))<10)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized error={mp.nstr(maxerr,10)}')
