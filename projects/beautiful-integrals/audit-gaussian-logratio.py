import mpmath as m
m.mp.dps=35
pi=m.pi
# Independent polar quadrature: X=R cos(theta), Y=R cos(theta-alpha).
def moment(p,q,r):
    a=m.acos(r)
    cuts=sorted(set([m.mpf(0),pi/2,pi,(a+pi/2)%pi]))
    f=lambda x: abs(m.cos(x))**p*abs(m.cos(x-a))**q
    return 2**((p+q)/2)*m.gamma(1+(p+q)/2)/pi*m.quad(f,cuts)
def exact(p,q,r):
    return 2**((p+q)/2)*m.gamma((p+1)/2)*m.gamma((q+1)/2)/pi*m.hyp2f1(-p/2,-q/2,m.mpf('.5'),r*r)
def ratio(s,r):
    b=m.sqrt(1-r*r)
    return m.quad(lambda x: x**s*b/pi*(1/((x-r)**2+b*b)+1/((x+r)**2+b*b)),[0,1,m.inf])
def closed(s,r): return m.cos(s*m.asin(r))/m.cos(pi*s/2)
# Nonnegative powers avoid rounded quadrature nodes at algebraic singularities.
errs=[]; rs=[]; cov=[]; cum=[]
for r in map(m.mpf,['-.6','0','.8']):
    for p,q in [(m.mpf('.5'),m.mpf('1.2')),(m.mpf('2'),m.mpf('.7'))]:
        e=abs(moment(p,q,r)-exact(p,q,r)); errs.append(e);assert e<m.mpf('1e-28')
    for s in map(m.mpf,['-.4','.3','.65']):
        e=abs(ratio(s,r)-closed(s,r));rs.append(e);assert e<m.mpf('1e-11')
    a=m.asin(r)
    vals=[]
    for k in [2,4]:
        vals.append(m.quad(lambda x: m.log(x)**k*m.sqrt(1-r*r)/pi*(1/((x-r)**2+1-r*r)+1/((x+r)**2+1-r*r)),[0,1,m.inf]))
    e=abs(vals[0]-(pi*pi/4-a*a));cov.append(e);assert e<m.mpf('1e-25')
    e=abs(vals[1]-3*vals[0]**2-2*((pi/2)**4-a**4));cum.append(e);assert e<m.mpf('1e-25')
for name,seq in [('joint moments',errs),('ratio Mellin',rs),('log ratio variance',cov),('fourth cumulant',cum)]:
    print(name,len(seq),'max abs',m.nstr(max(seq),12))
