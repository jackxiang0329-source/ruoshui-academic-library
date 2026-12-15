import mpmath as m
m.mp.dps=32
pi=m.pi
errors=[]; asym=[]
def rho(a,b,q):
    return m.quad(lambda u: 2/(pi**2*m.sqrt((4*a-q*m.sin(u)**2)*(4*b-q*m.cos(u)**2))),[0,pi/2])
def coeff(a,b,n):
    c=1/(4*pi*m.sqrt(a*b))
    return c*sum(m.rf(m.mpf('.5'),j)**2*m.rf(m.mpf('.5'),n-j)**2/(m.factorial(j)*m.factorial(n-j)*m.factorial(n)*(4*a)**j*(4*b)**(n-j)) for j in range(n+1))
def R(a,b,t):
    D=(t+4*a)*(t+4*b)
    return 2/(pi*m.sqrt(D))*m.ellipk(16*a*b/D)
for a,b in [(m.mpf(1),m.mpf(2)),(m.mpf('.5'),m.mpf(3)),(m.mpf(2),m.mpf(2))]:
    c=coeff(a,b,0); c1=coeff(a,b,1)
    for q in [min(a,b)/3,min(a,b)]:
        exact=c/m.sqrt(1-q/(4*b))*m.appellf1(m.mpf('.5'),m.mpf('.5'),m.mpf('.5'),1,q/(4*a),-q/(4*b-q))
        err=abs(rho(a,b,q)-exact);print('appell',a,b,q,err,flush=True);errors.append(err);assert err<m.mpf('1e-27')
        err=abs(rho(a,b,q)-sum(coeff(a,b,n)*q**n for n in range(60)))
        errors.append(err);assert err<m.mpf('1e-27')
    # p=3: differentiate elliptic formula, compare two-term asymptotic.
    for t in [m.mpf('1e-4'),m.mpf('1e-5')]:
        H=m.diff(lambda x:R(a,b,x),t,2)/2
        target=c/(2*t*t)+c1/(2*t)
        ratio=abs(H-target)/(1+abs(m.log(t)))
        asym.append(ratio);assert ratio<1
    B=64*a*b/(a+b)
    for delta in [m.mpf('.01'),m.mpf('.001')]:
        # finite cutoff u=50; residual tail not certified
        residual=m.quad(lambda u:m.exp(-delta*u)*(R(a,b,m.exp(-u))-c*(m.log(B)+u)),[0,1,5,15,35,50])
        tail=m.quad(lambda v:v**(-1-delta)*R(a,b,1/v),[0,.5,1])
        M=m.sin(pi*delta)/pi*(c/delta**2+c*m.log(B)/delta+residual+tail)
        ratio=abs(M-c/delta-c*m.log(B))/delta
        asym.append(ratio);assert ratio<5
print('identities',len(errors),'max',m.nstr(max(errors),12))
print('asymptotic checks',len(asym),'max ratio',m.nstr(max(asym),12))
