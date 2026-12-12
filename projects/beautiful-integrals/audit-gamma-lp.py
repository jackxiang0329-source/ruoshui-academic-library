# 第198章分段求积抽检（需 mpmath）
import mpmath as m
m.mp.dps = 28
f = m.loggamma
for p in [1, 1.5, 2, 3, 4]:
    for k in [2, 3, 4]:
        h = m.mpf(10)**(-k)
        L = -m.log(h)
        D = m.quad(lambda t: abs(f(h*t)-f(1-h+h*t))**p*h, [0,1])
        D += m.quad(lambda x: abs(f(x+h)-f(x))**p, [0,h,1-h])
        if p == 1:
            exact = 2*(m.quad(f,[0,h])-m.quad(f,[1-h,1]))
            err = abs(D-exact)
            ratio = abs(D-2*h*(L+1))/h**2
            assert err < m.mpf('1e-20') and ratio < 2
            print(p,k,err,ratio)
        else:
            main = m.gammainc(p+1,L,m.inf)+h*m.gamma(p+1)*m.zeta(p)
            denom = h**p if p<2 else h**2*(1+L**(p-1))
            ratio = abs(D-main)/denom
            assert ratio < 10
            print(p,k,ratio)
