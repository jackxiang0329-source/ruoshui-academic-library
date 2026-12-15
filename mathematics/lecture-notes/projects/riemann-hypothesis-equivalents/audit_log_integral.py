#!/usr/bin/env python3
"""判据023、025、026的有限区间证书；不假设RH。
区间端点为整数除以P。仅最后的大区间解析估计须以RH为条件。
"""
from math import isqrt, factorial
P = 10**30
def ceildiv(a,b):
    return -((-a)//b)
def log_core(n,d):
    assert d<=n<=2*d
    z=(n-d)*P//(n+d)
    z2=z*z//P
    t,total=z,0
    for j in range(40):
        total+=2*t//(2*j+1)
        t=t*z2//P
    return total
def log_bounds(n,d=1):
    assert n>0 and d>0
    if n<d:
        lo,hi=log_bounds(d,n)
        return -hi,-lo
    k=0
    while n>=2*d:
        d*=2
        k+=1
    lo=log_core(n,d)+k*log_core(2,1)
    # atanh展开z<=1/3，递推误差<2/P，40项误差<200/P，
    # 尾项<1/P；归一化后采用1000*(k+1)/P宽包络。
    return lo,lo+1000*(k+1)
def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def sub(a,b):
    return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v)//P,ceildiv(max(v),P)
def div(a,b):
    assert b[0]>0
    v=[(x*P//y,ceildiv(x*P,y)) for x in a for y in b]
    return min(x[0] for x in v),max(x[1] for x in v)
def log(a):
    return log_bounds(a[0],P)[0],log_bounds(a[1],P)[1]
def arctan(q,m):
    assert m%2==0
    lo=hi=0
    for j in range(m):
        d=(2*j+1)*q**(2*j+1)
        a,b=P//d,ceildiv(P,d)
        if j%2==0:
            lo+=a
            hi+=b
        else:
            lo-=b
            hi-=a
    return lo,hi+ceildiv(P,(2*m+1)*q**(2*m+1))
N=10000
H=sum(P//j for j in range(1,N+1))
l,u=log_bounds(N)
# Euler常数误差界的证明见audit_nicolas.py。
gamma=(H-u-ceildiv(P,2*N),H+N-l-P//(2*N)+ceildiv(P,6*N*N))
a,b=arctan(5,50),arctan(239,20)
pi=(16*a[0]-4*b[1],16*a[1]-4*b[0])
delta=sub(add((2*P,2*P),gamma),log(tuple(4*x for x in pi)))
assert 2*10**101*P<factorial(101)
def li(theta):
    t=log(theta)
    assert t[1]<0 or t[0]>0
    assert -10*P<=t[0]<=t[1]<=10*P
    ab=(-t[1],-t[0]) if t[1]<0 else t
    total=add(gamma,log(ab))
    term=(P,P)
    # Ei(t)=gamma+log|t|+sum t^k/(k*k!)，t=log(theta)。
    for k in range(1,101):
        term=mul(term,t)
        term=term[0]//k,ceildiv(term[1],k)
        total=add(total,(term[0]//k,ceildiv(term[1],k)))
    # |t|<=10，101项以后几何比<=10/102，尾绝对值<2*10^101/101!<1/P。
    return total[0]-1,total[1]+1
def phi(n):
    l=log_bounds(n)
    r=isqrt(n*P*P)
    return div(mul(l,l),(r,r+1))
prime=bytearray(b'\x01')*10001
prime[0]=prime[1]=0
for p in range(2,101):
    if prime[p]:
        prime[p*p:10001:p]=b'\x00'*((10000-p*p)//p+1)
rows=[]
theta=(0,0)
for p in range(2,10001):
    if prime[p]:
        theta=add(theta,log_bounds(p))
        k=len(rows)+1
        A=sub(li(theta),(k*P,k*P))
        rows.append((p,A,mul(A,phi(p))))
assert len(rows)==1229
M=next(B for p,A,B in rows if p==3643)
assert 2*M[0]>9*P
n23=n25=n26=0
gaps=[]
for i,(p,A,B) in enumerate(rows):
    if 11<=p<=83:
        assert A[0]>0,p
        n23+=1
    if 37<=p<89:
        right=mul(A,phi(rows[i+1][0]))
        assert A[0]>0 and min(B[0],right[0])>2*P-delta[0],p
        n25+=2
    if p<59:
        # 若A<=0则上界显然；否则phi<=16/e^2<9/4（e>8/3）。
        assert A[1]<2*P,p
        n26+=1
    elif p!=3643:
        assert A[0]>0 and B[1]<M[0],p
        gaps.append((M[0]-B[1],p))
        n26+=1
# 对x>=10000，使用III引理1.13(1)的RH条件上界；数值比较无条件。
tail=add(add((2*P,2*P),delta),div((27727*P//1000,27727*P//1000),log_bounds(10000)))
assert tail[1]<M[0]
assert (n23,n25,n26)==(19,24,1228)
print("023: 19个素数段正性；025: 24个端点；026: 1228个非最大素数段上界；1个大区间常数比较")
print("M, Delta, tail（整数端点/P）:",M,delta,tail)
print("p>=59非最大端点最小严格间隔/P:",min(gaps))
print("数值证书不假设RH；x>=10000的解析上界及023/025无限范围仍需引用条件定理。")
