"""第十二批有限回归，不代替数学证明。"""
from itertools import product
from math import hypot,sqrt
count=0
for m,n in product(range(1,13),repeat=2):
    den=m*m+n*n
    u,v=m*m-n*n,2*m*n
    for b in range(1,v,v//5+1):
        k=(u+b)//3
        r2=den*den-b*b-k*k
        if r2<=0:
            continue
        for d in (-den,0,den):
            delta=d-k
            l=((u-k)*delta*2*b-r2*(v-b))*((u+k)*delta*2*b-r2*(v+b))
            q=(k*k-u*u)*delta*delta*(2*b)**2+2*r2*(u*v-b*k)*delta*2*b-r2*r2*(v*v-b*b)
            assert l==-q
            count+=1
for j in range(120):
    ax,ay=.2+.027*j,2.1+.11*(j%7)
    ox=2.25
    oy=(ax*ax+ay*ay-4.5*ax)/(2*ay)
    R=hypot(ox,oy)
    a,b,c=4.5,hypot(4.5-ax,ay),hypot(ax,ay)
    ix,iy=(a*ax+c*4.5)/(a+b+c),a*ay/(a+b+c)
    dx=.4+.28*(j%13)
    k=ay/(hypot(ax-dx,ay)-(ax-dx))
    q=dx*(4.5-dx)
    def radius(K):
        B0=2*(R-oy-(ox-dx)*K)
        return 2*q/(B0+sqrt(B0*B0+4*K*K*q))
    r1,r2=radius(k),radius(-1/k)
    px,py=dx+k*r1,r1
    qx,qy=dx-r2/k,r2
    assert abs((ix-px)*(qy-py)-(iy-py)*(qx-px))<1e-8
    assert abs(hypot(px-ox,py-oy)-(R-r1))<1e-8
    assert abs(hypot(qx-ox,qy-oy)-(R-r2))<1e-8
    count+=3
print(f"第十二批有限代数及数值回归：{count}次通过")
