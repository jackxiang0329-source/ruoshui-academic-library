"""Finite regression for the dimension-dependent two-point threshold."""
import mpmath as mp
mp.mp.dps = 60
tol = mp.mpf('1e-35')
checks = 0
maxerr = mp.mpf(0)
def check(ok):
    global checks
    assert ok
    checks += 1
def equal(a,b):
    global maxerr
    err = abs(a-b)/max(1,abs(b))
    assert err < tol, (a,b,err)
    maxerr = max(maxerr,err)
    check(True)
for mr,nr in [('1','1'),('0.3','2'),('3','0.8')]:
    m,n = map(mp.mpf,(mr,nr)); M=m+n; A=M*M; g=4*m*n; u0=n/M
    T=min(A,g)
    for kr in ('1','0.75','0.5','0.25'):
        k=mp.mpf(kr); beta=mp.mpf('.5')-k
        K=mp.mpf(2) if k==1 else mp.beta(1-k,1-k)/mp.gamma(1-k)
        C=K*g**beta*A**(k-1)
        L=mp.sqrt(2)*(abs(beta)/g+abs(k-1)/A)
        Q=K*(1+g/T)**max(beta,0)
        # t=v^4 removes the strongest threshold endpoint singularity.
        def spec(delta):
            def f(v):
                if not v: return mp.mpf(0)
                t=v**4
                return 4*K*v**(4*beta+3)*(t+g)**beta*(t+A)**(k-1)/(t+delta)
            pts=[0,T**mp.mpf('.25'),mp.inf] if delta==0 else sorted(set([mp.mpf(0),delta**mp.mpf('.25'),T**mp.mpf('.25')]))+[mp.inf]
            return mp.quad(f,pts)
        def param(delta):
            if delta==0:
                return mp.gamma(k)*M**(-2*k)*(u0**(1-2*k)+(1-u0)**(1-2*k))/(1-2*k)
            return mp.gamma(k)*mp.quad(lambda u:(M*M*(u-u0)**2+delta*u*(1-u))**(-k),[0,u0,1])
        if beta>0:
            B0=param(0); equal(spec(0),B0)
        for dr in ('0.01','1e-4','1e-8','1e-12'):
            delta=T*mp.mpf(dr); J=spec(delta)
            equal(J,param(delta)); check(J>0)
            if beta<0:
                lead=C*mp.beta(1+beta,-beta)*delta**beta
                bound=C*L*T**(beta+1)/(beta+1)+Q*T**(-k)/k+C*T**beta/(-beta)
                check(abs(J-lead)<=bound+tol)
            elif beta==0:
                lead=C*mp.log(T/delta)
                bound=C*L*T+Q*T**(-k)/k+C*mp.log1p(delta/T)
                check(abs(J-lead)<=bound+tol)
                equal(J,2*mp.sqrt(mp.pi)/mp.sqrt(A-delta)*mp.atanh(mp.sqrt(A-delta)/M))
            else:
                lead=C*mp.beta(beta,1-beta)*delta**beta
                bound=delta*(C*L*T**beta/beta+Q*T**(-k-1)/(k+1)+C*T**(beta-1)/(1-beta))
                check(0<B0-J)
                check(abs(B0-J-lead)<=bound+tol)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,10)}')
