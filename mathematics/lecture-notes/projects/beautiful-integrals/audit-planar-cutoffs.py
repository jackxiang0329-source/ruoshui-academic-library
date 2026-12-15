from collections import Counter
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    err=abs(x-y)/max(1,abs(y)); worst=max(worst,err)
    assert err<m.mpf('1e-28'),(kind,err)
    checks[kind]+=1
for k in (1,2,4):
    direct=m.quad(lambda x:4*x*m.exp(-x*x)*m.log(x),[0,1])+m.quad(lambda t:m.exp(-t)*m.log(t),[1,m.inf])
    check('exponential cutoff log moment',direct/k,-m.euler/k)
    for b in (1,2,3):
        direct=m.quad(lambda x:b*(1-x)**(b-1)*(m.log(x)-m.log1p(-x)),[0,m.mpf('.5'),1])/k
        check('rational cutoff log moment',direct,(-m.euler-m.digamma(b))/k)
for k in (1,2,4):
    for c in map(m.mpf,['.5','3']):
        # u^k=t; difference of exponentials, using expm1 near zero
        f=lambda t:m.exp(-min(1,c**(-k))*t)*(-m.expm1(-abs(1-c**(-k))*t))*m.sign(c-1)/t/k
        check('relative cutoff scale',m.quad(f,[0,1,m.inf]),m.log(c))
# W(r)=r for r<1; W(r)=2/r+3/r^2 thereafter.
for z in map(m.mpf,['.25','.5','1']):
    for ell in (0,1,2):
        actual=m.quad(lambda r:r**(1-z)*(-m.log(r))**ell,[0,1])+m.quad(lambda t:(2*m.exp(-z*t)+3*m.exp(-(z+1)*t))*(-t)**ell,[0,m.inf])
        exact=m.factorial(ell)/(2-z)**(ell+1)+(-1)**ell*m.factorial(ell)*(2/z**(ell+1)+3/(1+z)**(ell+1))
        check('Mellin model derivatives',actual,exact)
# Last iterated-log variable: exact model integral from 1 to T.
for p in map(m.mpf,['-1','.5','1','2']):
    for T in (4,10):
        check('iterated log model',m.quad(lambda u:u**(-p),[1,T]),m.log(T) if p==1 else (T**(1-p)-1)/(1-p))
print(dict(checks)); print('total',sum(checks.values()),'max scaled error',m.nstr(worst,12))
