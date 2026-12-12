# 第197章独立分段求积，运行需要 mpmath
import mpmath as m
m.mp.dps = 32
C = m.euler + m.log(2*m.pi)
def f(x):
    if x%1==0: return 0
    return m.loggamma(x % 1) - m.log(2*m.pi)/2
def integral(g, *cuts):
    return m.quad(g, sorted({0, 1, *(x for x in cuts if 0<x<1)}))
def R(a,b,h):
    return integral(lambda x:f(a*x+h)*f(b*x),
                    *[(j-h)/a for j in range(a+1)],
                    *[m.mpf(j)/b for j in range(b)])
errors=[]
def check(x,y):
    errors.append(abs(x-y))
    assert errors[-1]<1e-20, (x,y)
for q in [2,3,5]:
    check(integral(lambda x:f(x)*(.5-(q*x%1)),*[m.mpf(j)/q for j in range(q)]),
          (integral(lambda x:f(x)*(.5-x))+m.log(q)/12)/q)
for a,b in [(1,1),(1,2),(3,2),(2,3)]:
    u,v=C+m.log(a),C+m.log(b)
    check(R(a,b,m.mpf(0)),((m.pi**2/4+u*v)*m.zeta(2)-(u+v)*m.diff(m.zeta,2)+m.diff(m.zeta,2,2))/(2*m.pi**2*a*b))
    h=m.mpf(1)/(4*b)
    check(R(a,b,h)-R(a,b,-h),m.log(m.mpf(b)/a)*m.catalan/(2*m.pi*a*b))
print(len(errors),max(errors))
for k in [2,3,4,5,6]:
    h=m.mpf(10)**(-k)
    L=-m.log(h)
    D=integral(lambda x:(f(x+h)-f(x))**2,1-h)
    ratio=abs(D-h*(L**2+2*L+2+m.pi**2/3))/(h*h*(1+L))
    print(k,ratio)
    assert ratio<10
