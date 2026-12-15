"""有限整数回归，不代替一般证明。"""
from itertools import product
from math import gcd
count=0
for ax,ay,bx,by in product(range(-3,4),repeat=4):
    det=ax*by-ay*bx
    if not det:
        continue
    d=abs(det)
    sg=1 if det>0 else -1
    other=False
    for x,y in product(range(min(0,ax,bx),max(0,ax,bx)+1),range(min(0,ay,by),max(0,ay,by)+1)):
        if (x,y) in ((0,0),(ax,ay),(bx,by)):
            continue
        u=sg*(x*by-y*bx)
        v=sg*(ax*y-ay*x)
        if u>=0 and v>=0 and u+v<=d:
            other=True
    assert other==(d>1)
    count+=1
for a,b,k in product(range(1,11),range(1,11),range(1,6)):
    x,y=a*k,b*k
    I=B=0
    for i,j in product(range(x+1),range(y+1)):
        if i*y+j*x<=x*y:
            if i==0 or j==0 or i*y+j*x==x*y:
                B+=1
            else:
                I+=1
    assert x*y==2*I+B-2
    assert 2*(I+B)==a*b*k*k+(a+b+gcd(a,b))*k+2
    count+=2
print(f"第八批有限整数回归：{count}次比较通过")
