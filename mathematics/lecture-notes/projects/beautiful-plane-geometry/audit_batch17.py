"""第三、四章审校：有限坐标回归，不代替一般证明。"""
from math import hypot
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,t): return tuple(x*t for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sq(a): return dot(a,a)
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return hypot(*a)
def foot(p,a,b): return add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/sq(sub(b,a))))
checks=0
def ck(a,b):
    global checks
    assert abs(a-b)<=1e-8*(1+abs(a)+abs(b)),(a,b)
    checks+=1
for i in range(1,181):
    A,B,C=(.021*i-.7,1.2+.11*(i%13)),(0,0),(4,0)
    a,b,c=4,norm(sub(C,A)),norm(A)
    Delta=cross(sub(B,A),sub(C,A))/2
    s=(a+b+c)/2
    r,R=Delta/s,a*b*c/(4*Delta)
    O=(2,(sq(A)-4*A[0])/(2*A[1]))
    for P in ((i*.033-1,.3),(-1.1,2.5),(2,0),O):
        D,E,F=foot(P,B,C),foot(P,C,A),foot(P,A,B)
        ck(cross(sub(E,D),sub(F,D))/2,(1-sq(sub(P,O))/(R*R))*Delta/4)
        ds=(cross(sub(C,B),sub(P,B))/a,cross(sub(A,C),sub(P,C))/b,cross(sub(B,A),sub(P,A))/c)
        t=2*Delta/(a*a+b*b+c*c)
        ck(sum(v*v for v in ds)-4*Delta*Delta/(a*a+b*b+c*c),sum((v-t*w)**2 for v,w in zip(ds,(a,b,c))))
    med=sum(norm(sub(p,mul(add(q,z),.5))) for p,q,z in ((A,B,C),(B,C,A),(C,A,B)))
    assert .75*(a+b+c)<med<a+b+c
    checks+=1
    x,y,z=s-a,s-b,s-c
    ck((x-y)**2*(y-z)**2*(z-x)**2,4*r*r*(4*R*(R-2*r)**3-(s*s-2*R*R-10*R*r+r*r)**2))
print(f"第三、四章有限回归：{checks}次通过")
