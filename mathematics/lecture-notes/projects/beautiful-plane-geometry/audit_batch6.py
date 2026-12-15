"""有限数值回归；不代替数学证明。"""
from math import cos,sin
n=0
for R in range(2,13):
    for r1 in range(1,R):
        for r2 in range(1,R):
            for t in (.2,.8,1.4,2.1,3.1):
                x,y=R-r1,R-r2
                a=(x-y*cos(t))**2+(y*sin(t))**2-(r1-r2)**2
                b=x*y*(2-2*cos(t))
                assert abs(a-b)<1e-9
                n+=1
for k in range(2,31):
    h=(1+k*k)/(k*k-1)
    rho=2*k/(k*k-1)
    assert abs(h*h-rho*rho-1)<1e-10
    n+=1
print(f"第六批有限数值回归：{n}次比较通过")
