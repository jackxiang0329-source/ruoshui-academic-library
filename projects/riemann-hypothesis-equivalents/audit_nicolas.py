#!/usr/bin/env python3
"""Nicolas 连乘数判据044/045的部分有限区间严格证书（不假设RH）。"""
from math import isqrt

P = 10**30
LIMIT = 100000

def ceildiv(a, b):
    return -((-a)//b)

def log_core(n, d):
    assert d <= n <= 2*d
    z = (n-d)*P//(n+d)
    z2 = z*z//P
    t, total = z, 0
    for j in range(40):
        total += 2*t//(2*j+1)
        t = t*z2//P
    return total

def log_bounds(n, d=1):
    assert n > 0 and d > 0
    if n < d:
        lo, hi = log_bounds(d,n)
        return -hi,-lo
    k = 0
    while n >= 2*d:
        d *= 2
        k += 1
    lo = log_core(n,d) + k*log_core(2,1)
    return lo,lo+1000*(k+1)

def exp_lower(x):
    assert 0 <= x <= P
    t = total = P
    for k in range(1,101):
        t = t*x//(P*k)
        total += t
    return total

def mul(X,Y):
    v = [x*y for x in X for y in Y]
    return min(v)//P,ceildiv(max(v),P)

# log_core：z<=1/3，单项递推误差<2/P，40项累计<200/P；
# 正项级数余项2*(1/3)^81/(81*(1-1/9))<1/P。
# exp_lower：0<=x<=1时单项递推误差<2/P，100项累计<200/P，
# Taylor余项<1/P。故1000/P统一为保守上界。
# H_N-log N-1/(2N)<gamma<H_N-log N-1/(2N)+1/(6N^2), N>=2。
# 证明：H_N-log N-gamma=integral_N^infty {t}/t^2 dt。
# 在[k,k+1]令t=k+u，减去1/2权重后，因权重递减，积分差为负；
# 用中点的权重作减项，绝对值<=2/k^3*int_0^1(u-1/2)^2du=1/(6k^3)。
# sum_{k>=N} k^-3 <= N^-3 + 1/(2N^2) <= 1/N^2。
N=10000
H=sum(P//n for n in range(1,N+1))
lo,hi=log_bounds(N)
gamma=(H-hi-ceildiv(P,2*N), H+N-lo-P//(2*N)+ceildiv(P,6*N*N))
assert 0<gamma[0]<gamma[1]<P
egamma=(exp_lower(gamma[0]),exp_lower(gamma[1])+1000)

prime=[True]*(LIMIT+1)
prime[0]=prime[1]=False
for p in range(2,isqrt(LIMIT)+1):
    if prime[p]:
        for j in range(p*p,LIMIT+1,p):
            prime[j]=False
theta=(0,0)
ratio=(P,P)
values=[]
for p in range(2,LIMIT+1):
    if not prime[p]:
        continue
    a,b=log_bounds(p)
    theta=theta[0]+a,theta[1]+b
    ratio=ratio[0]*p//(p-1),ceildiv(ratio[1]*p,p-1)
    logtheta=log_bounds(theta[0],P)[0],log_bounds(theta[1],P)[1]
    product=mul(egamma,logtheta)
    root=isqrt(theta[0]*P),isqrt(theta[1]*P)+1
    c=mul((ratio[0]-product[1],ratio[1]-product[0]),root)
    values.append((p,c))
assert len(values)==9592 and values[65][0]==317
maximum=values[65][1]
minimum=values[0][1]
max_gaps=[]
min_gaps=[]
for k,(p,c) in enumerate(values,1):
    if k!=66:
        gap=maximum[0]-c[1]
        assert gap>0,(k,p,"上界")
        max_gaps.append((gap,k,p))
    if k!=1:
        gap=c[0]-minimum[1]
        assert gap>0,(k,p,"下界")
        min_gaps.append((gap,k,p))
print("验证范围：9592个素数连乘数，p<=100000；最大p=99991")
print("严格上界比较9591项，严格下界比较9591项")
print("c(P_66)与c(2)包络/P：",maximum,minimum)
print("最小严格间隔/P：",min(max_gaps),min(min_gaps))
print("不覆盖p<=10^9的全区间，不认证判据043阈值。")
