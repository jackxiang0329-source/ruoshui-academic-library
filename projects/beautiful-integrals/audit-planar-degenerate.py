from collections import Counter
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    err=abs(x-y)/max(1,abs(y)); worst=max(worst,err)
    assert err<m.mpf('1e-30'),(kind,err)
    checks[kind]+=1

def surface(d): return 2*m.pi**(m.mpf(d)/2)/m.gamma(m.mpf(d)/2)
def volume(d,lam):
    if lam>=1:return m.mpf(0)
    lo=max(0,-1-lam); hi=1-lam
    # radial variable q=lo+(hi-lo)*v**2 removes q=0 square-root singularity
    def f(v):
        q=lo+(hi-lo)*v*v
        if v==0:
            return 2*m.sqrt(hi-lo)*m.sqrt(max(0,1-lam*lam)) if lo==0 and d==1 else m.mpf(0)
        return q**(m.mpf(d)/2-1)*m.sqrt(max(0,1-(lam+q)**2))*2*(hi-lo)*v
    return surface(d)*m.quad(f,[0,m.mpf('.5'),1])
for d in range(1,7):
    V=surface(d)/2*m.beta(m.mpf(d)/4,m.mpf('1.5'))
    check('model volume',volume(d,0),V)
    gaussian=m.sqrt(m.pi)*surface(d)*m.gamma(m.mpf(d)/4)/4
    check('Gaussian model coefficient',gaussian,V*m.gamma(1+(m.mpf(d)/2+1)/2))

def ball(a,b,e,lam):
    C=a+b; c=C+lam*e; lo=max(m.mpf(0),(-1-lam)*e); hi=(1-lam)*e
    def f(v):
        u=lo+(hi-lo)*v*v; r=C-u
        if v==0:
            if lo!=0:return m.mpf(0)
            return 2*m.sqrt(hi)*m.sqrt(C)/(m.pi*m.sqrt(2*a*b))*2/m.pi*m.asin(e*m.sqrt(max(0,1-lam*lam))/(2*m.sqrt(C*c)))
        radial=2*r/(m.pi*m.sqrt((r*r-(a-b)**2)*u*(C+r)))
        prob=2/m.pi*m.asin(m.sqrt(max(0,e*e-(lam*e+u)**2)/(4*r*c)))
        return radial*prob*2*(hi-lo)*v
    return m.quad(f,[0,m.mpf('.5'),1])
for a,b,lam in [(1,2,0),(2,3,0),(1,2,m.mpf('.5')),(1,2,m.mpf('-.5')),(2,3,m.mpf('-1.5')),(3,4,m.mpf('.75'))]:
    a,b,lam=map(m.mpf,(a,b,lam)); C=a+b
    target=m.sqrt(2)*volume(1,lam)/((2*m.pi)**2*m.sqrt(C*a*b))
    errs=[abs(ball(a,b,e,lam)/e**m.mpf('1.5')/target-1) for e in map(m.mpf,['.02','.005','.001'])]
    assert errs[2]<errs[1]<errs[0] and errs[2]<m.mpf('.005'),(a,b,lam,errs)
    checks['three-step crossover trend']+=1
print(dict(checks));print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,8))
