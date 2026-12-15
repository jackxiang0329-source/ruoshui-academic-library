from fractions import Fraction as F
from collections import Counter
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    err=abs(x-y)/max(1,abs(y)); worst=max(worst,err)
    assert err<m.mpf('1e-32'),(kind,err)
    checks[kind]+=1
# Rational tangent basis (not normalized): B columns l_j e_m-l_m e_j.
for signed in [(1,-2,-3),(2,-3,-4),(3,-1,-5),(1,2,-3,-4),(1,2,-4,-5),(1,-2,-3,-4,-5)]:
    l=list(map(m.mpf,signed)); c=-sum(l); assert c>0
    n=len(l); B=m.matrix(n,n-1)
    for j in range(n-1): B[j,j]=-l[-1]; B[n-1,j]=l[j]
    H=m.diag(l); G=B.T*B
    check('restricted determinant',m.det(B.T*H*B)/m.det(G),m.fprod(l)*(-c)/sum(x*x for x in l))
# exact product-box small-ball volume by independent integration in positive p.
for h in map(m.mpf,['0.5','1','2']):
    for e in map(m.mpf,['0.01','0.03','0.05']):
        def section(theta):
            w=e*m.cos(theta)
            if w<=0:return m.mpf(0)
            # integrate length in q for positive p, split at w/h
            area=4*(m.quad(lambda p:h,[0,w/h])+m.quad(lambda p:w/p,[w/h,h]))
            return area*e*m.cos(theta)
        direct=m.quad(section,[-m.pi/2,0,m.pi/2])
        exact=2*m.pi*e**2*(m.log(h*h/e)+m.log(2)+m.mpf('.5'))
        check('product saddle volume',direct,exact)
# Local quadratic cone mass: integrate positive and negative radial squares
for p,q in [(1,2),(2,2),(2,3),(3,3)]:
    a=m.mpf(p)/2;b=m.mpf(q)/2
    # density at zero in radial-square unit box
    direct=m.quad(lambda v:2*v**(2*(a+b-2)+1),[0,1])
    check('cone diagonal integrability',direct,1/(a+b-1))
print(dict(checks));print('total',sum(checks.values()),'max scaled error',m.nstr(worst,10))
