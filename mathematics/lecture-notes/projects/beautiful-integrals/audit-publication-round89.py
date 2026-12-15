"""Finite regression of dimension subtraction and four-dimensional threshold."""
import mpmath as mp
mp.mp.dps=50
tol=mp.mpf('1e-32')
checks=0
maxerr=mp.mpf(0)
def check(ok):
    global checks
    assert ok
    checks+=1
def equal(a,b):
    global maxerr
    err=abs(a-b)/max(1,abs(b))
    assert err<tol,(a,b,err)
    maxerr=max(maxerr,err)
    check(True)
for mr,nr in [('1','1'),('1','3'),('0.2','2')]:
    m,n=map(mp.mpf,(mr,nr)); M=m+n; A=M*M; g=4*m*n; u0=n/M
    w=lambda u:u*(1-u)
    D0=lambda u:u*m*m+(1-u)*n*n
    D=lambda u,z:D0(u)+w(u)*z
    rho=lambda t:mp.sqrt(t*(t+g))/(A+t)
    T=min(A,g); C=mp.sqrt(g)/A
    L=mp.sqrt(2)*(1/(2*g)+1/A)
    E=2*C*L*mp.sqrt(T)+1/T+2*C/mp.sqrt(T)
    # threshold log integral, split at its sole zero; exact antiderivative
    base=2*(mp.log(M)+u0*mp.log(u0)+(1-u0)*mp.log(1-u0)-1)-mp.quad(lambda u:mp.log(D0(u)),[0,1])
    for dr in ('0.1','0.001','1e-6','1e-10'):
        delta=T*mp.mpf(dr); z=-A+delta
        # evaluate D near threshold without subtracting nearly equal terms
        Dt=lambda u:M*M*(u-u0)**2+w(u)*delta
        F=mp.quad(lambda u:mp.log(Dt(u)/D0(u)),[0,u0,1])
        diff=delta*mp.quad(lambda v:2*mp.sqrt(v*v+g)/((A+v*v)*(v*v+delta)),[0,mp.sqrt(delta),mp.sqrt(T),mp.inf])
        equal(F-base,diff)
        derivative=mp.quad(lambda u:w(u)/Dt(u),[0,u0,1])
        equal(derivative,mp.quad(lambda v:2*v*v*mp.sqrt(v*v+g)/((A+v*v)*(v*v+delta)**2),[0,mp.sqrt(delta),mp.sqrt(T),mp.inf]))
        check(abs(diff-mp.pi*C*mp.sqrt(delta))<=delta*E+tol)
        check(abs(derivative-mp.pi*C/(2*mp.sqrt(delta)))<=E+tol)
    for z in (-A/2,mp.mpf(0),A,3*A):
        F=mp.quad(lambda u:mp.log(D(u,z)/D0(u)),[0,1])
        for k in map(mp.mpf,('0.25','0.01','1e-6')):
            diff=mp.gamma(k)*mp.quad(lambda u:D0(u)**(-k)*(-mp.expm1(-k*mp.log(D(u,z)/D0(u)))),[0,1])
            # exact divided-difference integral, using expm1 above, compare original powers
            raw=mp.gamma(k)*mp.quad(lambda u:D0(u)**(-k)-D(u,z)**(-k),[0,1])
            equal(diff,raw)
            # pointwise bound for gamma(1+k)*D^{-k}-1 on a compact segment
            lo=min(m*m,n*n)*(1 if z>=0 else 1+z/A)
            hi=max(m*m,n*n)+max(z,0)/4
            H=max(abs(mp.log(lo)),abs(mp.log(hi)))
            bound=abs(mp.gamma(1+k)-1)*mp.exp(k*H)+k*H*mp.exp(k*H)
            check(abs(diff-F)<=abs(z)*bound/(6*lo)+tol)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized error={mp.nstr(maxerr,10)}')
