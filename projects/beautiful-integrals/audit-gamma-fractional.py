# 第199章分段求积与 Laplace-Beta 标量检查
import mpmath as m
m.mp.dps=25
for p in [1.5,2,3]:
    K=m.gamma(p+1)*m.zeta(p)
    for k in [2,3]:
        h=m.mpf(10)**(-k)
        N=m.quad(lambda x:abs(m.loggamma(x+h)-m.loggamma(x))**p,[0,h,1-h])
        err=abs(N/(h*K)-1)
        print(p,k,err)
        assert err < m.mpf('0.05')
for s in map(m.mpf,['.1','.2','.3','.4']):
    J=m.quad(lambda u:u**(2*s-1)/(1+u*u),[0,1,m.inf])/m.gamma(1+2*s)
    exact=m.pi/(2*m.gamma(1+2*s)*m.sin(m.pi*s))
    err=abs(J/exact-1)
    print(s,err)
    assert err<m.mpf('2e-6')
