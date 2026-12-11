"""第十一、十二章有限回归：精确整数杯帽构造与单调子列。"""
from math import comb
def construct(m,n):
    if m==2 or n==2: return [(0,0)]
    A,B=construct(m-1,n),construct(m,n-1)
    B=[(x+A[-1][0]+1,y) for x,y in B]
    M=2*max(abs(y) for x,y in A+B)
    height=M*(B[-1][0]+1)+1
    return A+[(x,y+height) for x,y in B]
def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
checks=0
for m in range(2,7):
    for n in range(2,7):
        p=construct(m,n)
        N=len(p)
        assert N==comb(m+n-4,m-2)
        up=[[2]*N for _ in p]; dn=[[2]*N for _ in p]
        U=D=2 if N>1 else 1
        for j in range(N):
            for k in range(j+1,N):
                for i in range(j):
                    z=cross(p[i],p[j],p[k])
                    assert z!=0
                    if z>0: up[j][k]=max(up[j][k],up[i][j]+1)
                    else: dn[j][k]=max(dn[j][k],dn[i][j]+1)
                U=max(U,up[j][k]); D=max(D,dn[j][k])
        assert U<m and D<n
        checks+=3
for m in range(2,21):
    for n in range(2,21):
        a=[(i//(n-1))*(n-1)+n-1-i%(n-1) for i in range((m-1)*(n-1))]
        u=[1]*len(a); v=u.copy()
        for i in range(len(a)):
            for j in range(i):
                if a[j]<a[i]: u[i]=max(u[i],u[j]+1)
                else: v[i]=max(v[i],v[j]+1)
        assert max(u)==m-1 and max(v)==n-1
        checks+=2
print(f"第十一、十二章有限回归：{checks}次通过")
