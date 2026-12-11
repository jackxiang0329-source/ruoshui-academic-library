"""有限整数回归；不替代一般数学证明。"""
from itertools import product
count=0
for x,y,z in product(range(1,13),repeat=3):
    s=x+y+z
    a,b,c=y+z,z+x,x+y
    assert y*z*a*a+z*x*b*b+x*y*c*c==s*a*b*c-4*s*x*y*z
    assert y*z*a*a-s*y*b*b-s*z*c*c==-x*a*b*c-4*s*x*y*z
    assert 2*((x*y+y*z+z*x)**2-3*s*x*y*z)==(x*y-y*z)**2+(y*z-z*x)**2+(z*x-x*y)**2
    u,v,w=x*y,y*z,z*x
    assert u*(v*w-z)-(y*w-1)+x*(y*z-v)==(x*y*z-1)**2
    count+=4
print(f"四组有限整数恒等式：{count}次比较通过")
