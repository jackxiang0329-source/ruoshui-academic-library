"""第七八章数值回归；不代替证明。"""
from math import sin,cos,sqrt,gcd
checks=0
def ck(a,b):
    global checks
    assert abs(a-b)<=1e-8*(1+abs(a)+abs(b)),(a,b)
    checks+=1
for j in range(1,101):
    R=3+j*.01
    r=.3+(j%13)*.08
    d=(R-r)*(.05+.008*(j%90))
    B=d*d+R*R-r*r
    t=2*d*R*R/(B+sqrt(B*B-4*d*d*R*R))
    A=R/(R*R-t*t)
    C=r/(r*r-(t-d)**2)
    ck(-t/(t*t-R*R),(d-t)/((d-t)**2-r*r))
    ck(((A-C)/(A+C))**2,((R-r)**2-d*d)/((R+r)**2-d*d))
for j in range(1,201):
    u=sin(j*.31)
    v=sqrt(1-u*u)
    b=.1*v+.7*v*(j%11)/11
    k=.45*sqrt(1-b*b)*cos(j)
    rho=(1-b*b-k*k)/(2*b)
    delta=.2*sin(j)
    ck(((u-k)*delta-rho*(v-b))*((u+k)*delta-rho*(v+b)),(u*u-k*k)*delta*delta-2*rho*(u*v-b*k)*delta+rho*rho*(v*v-b*b))
for q in range(1,36):
    for t in range(1,36):
        if gcd(q,t)==1:
            ck(1/sqrt(1/(2*(q+t)**2)),1/sqrt(1/(2*q*q))+1/sqrt(1/(2*t*t)))
print(f"第七八章有限回归：{checks}次通过")
