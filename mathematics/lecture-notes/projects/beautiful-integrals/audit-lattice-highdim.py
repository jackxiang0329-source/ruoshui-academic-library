import mpmath as m
m.mp.dps=30
# coefficients for local density q^(d/2-1) sum c_n q^n

def coeff(a,N):
    v=[m.mpf(1)]+[m.mpf(0)]*N
    for x in a:
        w=[m.rf(m.mpf('.5'),j)**2/(m.factorial(j)*(4*x)**j) for j in range(N+1)]
        v=[sum(v[k]*w[j-k] for k in range(j+1)) for j in range(N+1)]
    d=m.mpf(len(a))/2
    return [v[j]/((4*m.pi)**d*m.sqrt(m.fprod(a))*m.gamma(d+j)) for j in range(N+1)]

def heat(a,t):
    return m.fprod(m.exp(-2*x*t)*m.besseli(0,2*x*t) for x in a)

def moment(a,p,t):
    return m.quad(lambda u:u**(p-1)*m.exp(-t*u)*heat(a,u),[0,1,10,100,1/t,m.inf])/m.gamma(p)
errs=[]; ratios=[]
for a in [[m.mpf(1),m.mpf(2),m.mpf(3)],[m.mpf('.5'),m.mpf(1),m.mpf(2),m.mpf(4)]]:
    nu=m.mpf(len(a))/2; c=coeff(a,2)
    for t in map(m.mpf,['100','500','1000']):
        approximation=sum(c[j]*m.gamma(nu+j)*t**(-nu-j) for j in range(3))
        ratio=abs(heat(a,t)-approximation)*t**(nu+3)
        ratios.append(ratio); assert ratio<1
    for t in map(m.mpf,['.01','.001']):
        p=nu+2
        h=moment(a,p,t)
        leading=c[0]*m.beta(nu,p-nu)*t**(nu-p)+c[1]*m.beta(nu+1,p-nu-1)*t**(nu+1-p)
        ratio=abs(h-leading-c[2]*m.log(1/t))
        ratios.append(ratio); assert ratio<1
# Jensen bound: two-dimensional integral via a one-angle reduction, t>0
for a,b,t in [(1,2,1),(1,4,2),(2,8,1)]:
    a,b,t=map(m.mpf,(a,b,t)); g=m.sqrt(a*b)
    def L(a,b):
        return 2/m.pi*m.quad(lambda u:m.log(b)+2*m.asinh(m.sqrt((t+4*a*m.sin(u)**2)/(4*b))),[0,m.pi/2])
    delta=L(a,b)-L(g,g); assert delta>0; errs.append(delta)
print('heat and critical checks',len(ratios),'max normalized residual',m.nstr(max(ratios),12))
print('strict Jensen tests',len(errs),'min gap',m.nstr(min(errs),12))
