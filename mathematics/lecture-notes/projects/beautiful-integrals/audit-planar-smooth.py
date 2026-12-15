from collections import Counter, defaultdict
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); worst=max(worst,e)
    assert e<m.mpf('1e-30'),(kind,e)
    checks[kind]+=1
for k in range(1,7):
    val=m.quad(lambda t:m.cos(t)**(2*k),[0,m.pi/2])*2/m.pi/m.factorial(2*k)
    check('radial Taylor coefficient',val,1/(4**k*m.factorial(k)**2))
for k in range(3):
    for t in map(m.mpf,['.05','.2']):
        direct=m.quad(lambda r:r*m.exp(-r*r)*(m.exp(-t*r*r)-sum((-t*r*r)**j/m.factorial(j) for j in range(k+1))),[0,1,3,m.inf])
        exact=((-t)**(k+1))/(2*(1+t))
        check('Gaussian heat remainder',direct,exact)
for lengths in [(1,1,1,1,1),(1,2,3,4,5),(1,1,2,2,3),(2,3,5,7,11,13)]:
    coeff={0:m.mpc(1)}
    for a in lengths:
        nxt=defaultdict(complex)
        for f,c in coeff.items():
            for sign in (-1,1):nxt[f+sign*a]+=c*m.exp(-sign*1j*m.pi/4)/2
        coeff=nxt
    mean=sum(abs(c)**2 for c in coeff.values())
    assert mean>0
    direct=m.quad(lambda r:m.fprod(m.cos(a*r-m.pi/4)**2 for a in lengths),[j*m.pi/32 for j in range(33)])/m.pi
    check('positive spectral mean',direct,mean)
for beta in map(m.mpf,['.5','1','1.5']):
    for h in map(m.mpf,['.1','.01']):
        split=h*m.quad(lambda r:r**(-beta),[1,1/h])+m.quad(lambda v:2*v**(2*beta-1),[0,m.sqrt(h)])
        exact=h*m.log(1/h)+h if beta==1 else h*((1/h)**(1-beta)-1)/(1-beta)+h**beta/beta
        check('spectral split',split,exact)
print(dict(checks));print('total',sum(checks.values()),'max scaled error',m.nstr(worst,10))
