# 第200章数值抽检（需 mpmath）
import mpmath as m
m.mp.dps=35
C=m.euler+m.log(2*m.pi); A=m.pi/2
c=m.log(2*m.pi)/2
F=lambda x:m.loggamma(x%1)-c
cases=[[(1,1,m.mpf('0')),(2,2,m.mpf('0.25'))],[(1,1,m.mpf('0')),(1,1,m.mpf('.5')),(-1,2,m.mpf('0'))],[(2,3,m.mpf('.2')),(-1,2,m.mpf('.4'))]]
errors=[]
for terms in cases:
    for k in [1,2,3,6]:
        direct=sum(w*m.quad(lambda x:(m.loggamma(x)-c)*m.exp(-2j*m.pi*(k/n)*x),[0,.5,1])*m.exp(2j*m.pi*k*t/n) for w,n,t in terms if k%n==0)
        spec=sum(w*n*m.exp(2j*m.pi*k*t/n)*(A-1j*(C+m.log(m.mpf(k)/n)))/(2*m.pi*k) for w,n,t in terms if k%n==0)
        errors.append(abs(direct-spec)); assert errors[-1]<m.mpf('1e-30')
for x in map(m.mpf,['.03','.17','.32','.61','.89']):
    err=abs(F(x)+F(x+m.mpf('.5'))-F(2*x)-(m.mpf('.5')-(2*x)%1)*m.log(2))
    errors.append(err); assert err<m.mpf('1e-30')
ratios=[]
for delta in map(m.mpf,['.01','.001','.0001']):
    s=(1-delta)/2
    M=2*m.pi*(2*m.pi)**(2*s)/(m.gamma(1+2*s)*m.sin(m.pi*s))
    E=M*2**(2*s)*m.log(2)**2*m.zeta(1+delta)/(2*m.pi**2)
    ratio=abs(delta*E/(4*m.log(2)**2)-1)
    ratios.append(ratio); assert ratio<3*delta
print('identity checks',len(errors),'max abs',m.nstr(max(errors),10))
print('critical ratio errors',*[m.nstr(r,10) for r in ratios])
