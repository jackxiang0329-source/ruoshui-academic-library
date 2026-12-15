from fractions import Fraction as F
from collections import Counter
import mpmath as m
m.mp.dps=50
C=Counter(); worst=m.mpf(0)
def ck(tag,ok):
    assert ok,tag
    C[tag]+=1
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-40'),(tag,e)
    worst=max(worst,e); C[tag]+=1
# I985: exact triangular and affine solutions, including transitions.
for j in range(1,24):
    mu=F(j,24); q=min(mu,1-mu)
    if q<F(1,3):
        t=3*q; a=2/t; b=-2/t**2; h=t
        target=4/(9*q)
    else:
        a=4-6*q; b=12*q-6; h=F(1)
        target=1+12*(q-F(1,2))**2
    ck('density mass',a*h+b*h*h/2==1)
    ck('density mean',a*h*h/2+b*h**3/3==q)
    ck('density energy',a*a*h+a*b*h*h+b*b*h**3/3==target)
    ck('density positivity',min(a,a+b*h)>=0)
# I986: finite rational distributions, endpoint Hermite bounds.
for a,b in [(F(1),F(4)),(F(2),F(7)),(F(1,3),F(5,3))]:
    for j in range(1,8):
        xs=[a,a+(b-a)*F(j,8),b]; ws=[F(1,4),F(1,2),F(1,4)]
        mu=sum(w*x for w,x in zip(ws,xs)); s=sum(w*x*x for w,x in zip(ws,xs))
        t=(s-a*mu)/(mu-a); u=(b*mu-s)/(b-mu)
        w=(mu-a)/(t-a); z=(b-mu)/(b-u)
        val=sum(wi/xi for wi,xi in zip(ws,xs)); hi=(1-w)/a+w/t; lo=z/u+(1-z)/b
        ck('inverse moment bracket',lo<=val<=hi)
        ck('upper moments',(1-w)*a+w*t==mu and (1-w)*a*a+w*t*t==s)
        ck('lower moments',z*u+(1-z)*b==mu and z*u*u+(1-z)*b*b==s)
        for x in xs:
            # q_a-1/x=(x-a)(x-t)^2/(a*t^2*x)
            qa=(x*x-(a+2*t)*x+(2*a*t+t*t))/(a*t*t)
            qb=(x*x-(b+2*u)*x+(2*b*u+u*u))/(b*u*u)
            ck('Hermite upper',qa-1/x==(x-a)*(x-t)**2/(a*t*t*x))
            ck('Hermite lower',qb-1/x==(x-b)*(x-u)**2/(b*u*u*x))
# I987: exponential tilt, uniform base, moment-matching mixtures on finite set.
xs=list(map(m.mpf,[-2,0,1,3])); n=len(xs)
for th in map(m.mpf,['-3','-1','-.2','0','.2','1','3']):
    A=m.log(sum(m.exp(th*x) for x in xs)/n)
    p=[m.exp(th*x-A)/n for x in xs]; mu=sum(x*w for x,w in zip(xs,p))
    var=sum(w*(x-mu)**2 for x,w in zip(xs,p))
    eq('tilt mass',sum(p),1)
    eq('tilt derivative',m.diff(lambda t:m.log(sum(m.exp(t*x) for x in xs)/n),th),mu)
    eq('tilt curvature',m.diff(lambda t:m.log(sum(m.exp(t*x) for x in xs)/n),th,2),var)
    # vector (1,-3,2,0) preserves mass and first moment
    d=min(p)/8; q=[w+d*v for w,v in zip(p,[1,-3,2,0])]
    eq('matched mean',sum(x*w for x,w in zip(xs,q)),mu)
    D=lambda v,w:sum(a*m.log(a/b) for a,b in zip(v,w))
    eq('entropy gap',D(q,[m.mpf(1)/n]*n)-D(p,[m.mpf(1)/n]*n),D(q,p))
    ck('entropy positivity',D(q,p)>0)
# I988: cap-constrained extremizers compared with rational grid densities.
for M in [F(2),F(3),F(4)]:
    L=1/M
    for j in range(11):
        mu=L/2+(1-L)*F(j,10); c=mu-L/2; d=c+L
        u=L*(1-L/2-mu)/(1-L); v=L-u
        ck('cap feasibility',0<=c<=d<=1 and 0<=u<=1-v<=1)
        ck('cap min mean',M*(d*d-c*c)/2==mu)
        ck('cap max mean',M*(u*u+1-(1-v)**2)/2==mu)
        for k in range(2,7):
            lo=M*(d**(k+1)-c**(k+1))/(k+1)
            hi=M*(u**(k+1)+1-(1-v)**(k+1))/(k+1)
            ck('cap convex bracket',lo<=hi)
print(dict(C)); print('TOTAL',sum(C.values()),'MAX_NUMERIC_RESIDUAL',m.nstr(worst,15))
