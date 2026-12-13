import mpmath as m
m.mp.dps = 32
beta = m.pi/2
errors = {'Levy': [], 'moments': [], 'scaled_Levy': []}
def k(x,l):
    return 1/(2*m.sinh(x)) - (1/(2*m.sinh(x/l)) if l else 0)
def density(v,r):
    b=m.sqrt(1-r*r)
    return b*m.cosh(v)/(m.pi*(m.cosh(v)**2-r*r))
def exponent(t,l):
    return -2*m.quad(lambda x: 2*m.sin(t*x/2)**2*k(x,l)/x,[0,1,8,m.inf])
for r in map(m.mpf,['0','.4','.8']):
    a=m.asin(r); l=abs(a)/beta; theta=m.acos(r)
    logphi=lambda t:m.log(m.cosh(a*t))-m.log(m.cosh(beta*t))
    for t in map(m.mpf,['.2','1','3']):
        e=abs(exponent(t,l)-logphi(t)); errors['Levy'].append(e); assert e<m.mpf('1e-26')
    for p in map(m.mpf,['.5','1','2']):
        direct=2*m.quad(lambda v:v**p*density(v,r),[0,1,8,m.inf])
        w=m.exp(1j*theta)
        closed=4*m.gamma(p+1)/m.pi*m.im(m.polylog(p+1,w)-m.polylog(p+1,w*w)/2**(p+1))
        e=abs(direct-closed);errors['moments'].append(e);assert e<m.mpf('1e-26')
    for h in map(m.mpf,['.3','.8']):
        t=m.mpf('1.3')
        val=-2*m.quad(lambda x:2*m.sin(t*x/2)**2*(k(x,l)-k(x/h,l))/x,[0,1,8,m.inf])
        e=abs(val-logphi(t)+logphi(h*t));errors['scaled_Levy'].append(e);assert e<m.mpf('1e-26')
        assert all(k(x,l)>k(x/h,l) for x in map(m.mpf,['.001','.1','1','10']))
for name,seq in errors.items(): print(name,len(seq),m.nstr(max(seq),12))
