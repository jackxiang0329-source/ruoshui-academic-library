"""第二阶段精选第一批有限回归，不代替一般证明。"""
from math import sin,cos,sqrt,hypot
checks=0
def ck(a,b):
    global checks
    assert abs(a-b)<=1e-8*(1+abs(a)+abs(b)),(a,b)
    checks+=1
for j in range(1,161):
    R=1+j/53
    t=(0,.6+.17*sin(j),2.3+.2*cos(j),4.7+.25*sin(j*.3))
    p=[(R*cos(q),R*sin(q)) for q in t]
    a,b,c,d=[hypot(p[i][0]-p[(i+1)%4][0],p[i][1]-p[(i+1)%4][1]) for i in range(4)]
    s=(a+b+c+d)/2
    ck(sqrt((a*b+c*d)*(a*c+b*d)*(a*d+b*c)/((s-a)*(s-b)*(s-c)*(s-d)))/4,R)
for a in range(1,31):
    for b in range(1,31):
        R=a+b
        rho=a*b*R/(a*a+a*b+b*b)
        ck(a*b*rho/(R+rho),(a*b/R)**2)
for i in range(-20,21):
    for j in range(-20,21):
        if i or j:
            assert i*i+i*j+j*j>=1
            checks+=1
for a in range(1,6):
    for b in range(1,6):
        P={(x,y) for x in range(a+1) for y in range(b+1) if b*x+a*y<=a*b}
        prev={(0,0)}
        for n in range(1,6):
            nxt={(x+u,y+v) for x,y in prev for u,v in P}
            expected={(x,y) for x in range(n*a+1) for y in range(n*b+1) if b*x+a*y<=n*a*b}
            for p in expected:
                assert p in nxt
                checks+=1
            assert len(nxt)==len(expected)
            checks+=1
            prev=nxt
print(f"精选第一批有限回归：{checks}次通过")
