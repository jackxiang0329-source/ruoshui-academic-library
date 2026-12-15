"""第九批有限整数回归，不替代一般证明。"""
from itertools import product

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(points):
    p=sorted(set(points))
    def half(seq):
        h=[]
        for x in seq:
            while len(h)>=2 and cross(h[-2],h[-1],x)<=0:
                h.pop()
            h.append(x)
        return h[:-1]
    return half(p)+half(reversed(p))

def twice_area(p):
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1])))

def minkowski(p,q,t=1):
    return hull((x+t*u,y+t*v) for x,y in p for u,v in q)

count=0
for ax,ay,bx,by in product(range(-3,4),repeat=4):
    p=[(0,0),(ax,ay),(bx,by)]
    a=twice_area(p)
    if not a:
        continue
    assert twice_area(minkowski(p,p,-1))==6*a
    count+=1
for a,b,u in product(range(1,9),range(1,9),range(1,7)):
    p=[(0,0),(a,0),(0,b)]
    q=[(0,0),(u,0),(u,2),(0,2)]
    A,C=twice_area(p),twice_area(q)
    M2=twice_area(minkowski(p,q))-A-C
    for t in range(1,5):
        assert twice_area(minkowski(p,q,t))==A+t*M2+t*t*C
        count+=1
print(f"第九批有限整数回归：{count}次比较通过")
