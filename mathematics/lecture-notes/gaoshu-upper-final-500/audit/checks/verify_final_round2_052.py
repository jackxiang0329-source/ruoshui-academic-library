#!/usr/bin/env python3
"""第52批：尖点一致展开/锐值与幂对数有限截断交叉检查。"""
import mpmath as mp
mp.mp.dps = 80

def err(n,x):
    m=max(x,1-x)
    return m*mp.expm1(mp.log1p(((1-m)/m)**n)/n)

for n in (2,7,51,230,1200):
    previous=err(n,mp.mpf(".5"))
    assert abs(previous-(mp.power(2,mp.mpf(1)/n)-1)/2)<mp.mpf("1e-72")
    for i in range(1,40):
        x=mp.mpf(".5")+mp.mpf(i)/80
        this=err(n,x)
        assert 0 < this < previous
        assert abs(this-err(n,1-x))<mp.mpf("1e-72")
        previous=this

for y in map(mp.mpf,("-3","-1.5","-.2","0",".2",".6","1.5","3")):
    L=mp.log(2*mp.cosh(2*y))
    first=L/2-abs(y)
    second=L*L/4-y*y
    for n in (200,2000,20000):
        v=err(n,mp.mpf(".5")+y/n)
        assert abs(n*v-first)<8/mp.mpf(n)
        assert abs(n*n*(v-first/n)-second)<40/mp.mpf(n)

for q in (-4,-2,-1.1):
    q=mp.mpf(str(q))
    for power in (9,15,22):
        n=mp.mpf(10)**power
        L=mp.log(n)
        integral=mp.quad(lambda t: t*(mp.log(mp.e+n*t)/L)**q,[0,1/mp.sqrt(n),mp.mpf(".05"),1])
        assert abs(L*(integral-mp.mpf(".5"))+q/4)<(q*q+abs(q))/L
    for b in (q,q-1,q-2):
        for N,M in ((3,25),(19,83),(50,150)):
            K=lambda x:mp.log(x)**b/x
            area=((mp.log(M))**(b+1)-(mp.log(N))**(b+1))/(b+1)
            defect=mp.fsum(K(k) for k in range(N,M))-area
            assert 0<defect<K(N)
print("第52批通过：195组尖点单调与对称、24组二阶过渡、9次窄峰积分及27组有限尾段夹逼。")

