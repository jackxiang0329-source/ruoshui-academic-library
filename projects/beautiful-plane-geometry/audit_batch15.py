"""第十五批有限回归，不替代一般证明。"""
from cmath import exp
from math import pi,tan,sin,cos
nchecks=0
for seed in range(100):
    b=[-1,2,2,3]
    w=[0j,-1+0j,1+0j,2j]
    for j in range(8):
        B,W=sum(b),sum(w)
        assert B*B==2*sum(t*t for t in b)
        assert W*W==2*sum(t*t for t in w)
        nchecks+=2
        k=(seed+j*3+seed//4)%4
        b[k]=2*B-3*b[k]
        w[k]=2*W-3*w[k]
for n in range(3,13):
    omega=exp(2j*pi/n)
    for seed in range(1,41):
        z=[complex(sin(j*seed+.2*j*j),cos(j*.7+seed*j*j*.11)) for j in range(n)]
        g=sum(z)/n
        for k in range(2,n):
            t=1/tan(pi*k/n)
            z=[(p+z[(j+1)%n])/2+1j*t*(z[(j+1)%n]-p)/2 for j,p in enumerate(z)]
        assert abs(sum(z)/n-g)<1e-9
        for j in range(n):
            assert abs(z[(j+2)%n]-z[(j+1)%n]-omega*(z[(j+1)%n]-z[j]))<1e-9
        nchecks+=n+1
print(f"第十五批有限回归：{nchecks}次通过")
