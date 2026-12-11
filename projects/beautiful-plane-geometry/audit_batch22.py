"""最后三章有限回归；不代替数学证明。"""
from math import sin,cos,pi,tan
from cmath import exp
checks=0
def ck(a,b):
    global checks
    assert abs(a-b)<=1e-8*(1+abs(a)+abs(b)),(a,b)
    checks+=1
for n in range(3,19):
    for seed in range(1,25):
        z=[complex(sin(j*seed+.2*j*j),cos(j*.7+seed*j*j*.11)) for j in range(n)]
        c=[sum(p*exp(-2j*pi*j*k/n) for j,p in enumerate(z))/n for k in range(n)]
        S=sum((p.conjugate()*z[(j+1)%n]).imag for j,p in enumerate(z))/2
        E=sum(abs(p-z[(j+1)%n])**2 for j,p in enumerate(z))
        cot=lambda t: 1/tan(t)
        ck(cot(pi/n)*E-4*S,4*n*sum(abs(c[k])**2*sin(pi*k/n)**2*(cot(pi/n)-cot(pi*k/n)) for k in range(2,n)))
        for k in range(2,n):
            z=[(p+z[(j+1)%n])/2+1j*cot(pi*k/n)*(z[(j+1)%n]-p)/2 for j,p in enumerate(z)]
        for j,p in enumerate(z):
            ck(abs(p-c[0]-c[1]*exp(1j*(n-2+2*j)*pi/n))**2,0)
for a in range(3,10):
    for b in range(3,10):
        for n in range(1,6):
            total=interior=0
            for x in range(a*n+1):
                for y in range(b*n+1):
                    if not (n<x<2*n and n<y<2*n): total+=1
                    if 0<x<a*n and 0<y<b*n and not (n<=x<=2*n and n<=y<=2*n): interior+=1
            A,B=a*b-1,2*(a+b)+4
            ck(total,A*n*n+B*n/2)
            ck(interior,A*n*n-B*n/2)
print(f"最后三章有限回归：{checks}次通过")
