"""第九十章有限坐标回归，不代替数学证明。"""
from math import sin,cos,sqrt,hypot
checks=0
ell=hyp=0
def ck(a,b):
    global checks
    assert abs(a-b)<=1e-8*(1+abs(a)+abs(b)),(a,b)
    checks+=1
for j in range(1,181):
    a,b=3+(j%7)*.1,1.2+(j%11)*.04
    c=sqrt(a*a-b*b)
    t=j*.087
    x,y=a*cos(t),a*sin(t)
    nx,ny=(x-c)/hypot(x-c,y),y/hypot(x-c,y)
    ck((nx*x+ny*y)**2,a*a*nx*nx+b*b*ny*ny)
    f=sqrt(a*a+b*b)
    n1,n2=(x-f)/hypot(x-f,y),y/hypot(x-f,y)
    ck((n1*x+n2*y)**2,a*a*n1*n1-b*b*n2*n2)
    la,mu=-j*.03,b*b+(a*a-b*b)*(.1+.8*(j%17)/17)
    X,Y=(a*a-la)*(a*a-mu)/(a*a-b*b),(b*b-la)*(mu-b*b)/(a*a-b*b)
    for l in (la,mu): ck(X/(a*a-l)+Y/(b*b-l),1)
    ck(la+mu,a*a+b*b-X-Y)
    ck(la*mu,a*a*b*b-b*b*X-a*a*Y)
    for off in (.15,.85,1.4):
        p=(a*cos(t),b*sin(t))
        q=(p[0]/(a*a),p[1]/(b*b))
        l=hypot(*q)
        v=((-q[0]*cos(off)-q[1]*sin(off))/l,(-q[1]*cos(off)+q[0]*sin(off))/l)
        dot=lambda a,b: sum(x*y for x,y in zip(a,b))
        eta=a*a*b*b*dot(v,q)**2
        n=(-v[1],v[0])
        ck(dot(n,p)**2,(a*a-eta)*n[0]**2+(b*b-eta)*n[1]**2)
        if eta<b*b: ell+=1
        else: hyp+=1
        step=-2*dot(v,q)/(v[0]**2/(a*a)+v[1]**2/(b*b))
        z=tuple(x+step*y for x,y in zip(p,v))
        qz=(z[0]/(a*a),z[1]/(b*b))
        vv=tuple(x-2*dot(v,qz)/dot(qz,qz)*y for x,y in zip(v,qz))
        ck(z[0]**2/(a*a)+z[1]**2/(b*b),1)
        ck(a*a*b*b*dot(vv,qz)**2,eta)
print(f"第九十章有限回归：{checks}次；椭圆型{ell}例，双曲线型{hyp}例")
