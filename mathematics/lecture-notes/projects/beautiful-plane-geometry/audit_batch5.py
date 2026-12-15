"""有限数值回归，不替代数学证明。"""
from itertools import permutations
from math import sqrt
n=0
for u,v,w in permutations([i for i in range(-5,6) if i],3):
    hx,hy=-1/(u*v*w),-u*v*w
    assert abs((hy-1/u)-v*w*(hx-u))<1e-10
    assert abs(hx*hy-1)<1e-10
    n+=2
for k in range(-100,101):
    t=k/11
    dx,dy=(t*t-1)/(1+t*t),2*t/(1+t*t)
    nx,ny=1/sqrt(1+t*t),-t/sqrt(1+t*t)
    dp=dx*nx+dy*ny
    assert abs(dx-2*dp*nx-1)<1e-10
    assert abs(dy-2*dp*ny)<1e-10
    n+=2
print(f"第五批有限数值回归：{n}次比较通过。")
