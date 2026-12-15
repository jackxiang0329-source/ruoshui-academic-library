"""有限整数回归，不代替一般证明。"""
from itertools import product
n=0
for a,b,c,d in product(range(-3,4),repeat=4):
    if a*d-b*c==0 or c==0:
        continue
    assert 2*b*c*c-2*a*c*d==-2*c*(a*d-b*c)
    n+=1
for a,b,c,d,e,f in product(range(-2,3),repeat=6):
    x,y=2,-3
    A=lambda t:a*t*t+b*t+c
    B=lambda t:d*t*t+e*t+f
    assert A(x)*B(y)-A(y)*B(x)==(x-y)*((a*e-b*d)*x*y+(a*f-c*d)*(x+y)+b*f-c*e)
    n+=1
print(f"第七批有限整数回归：{n}次比较通过")
