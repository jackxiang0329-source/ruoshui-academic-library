#!/usr/bin/env python3
"""Nicolas 判据041、043--045的部分有限区间严格证书，不假设RH。"""
from math import isqrt

P = 10**30
LIMIT = 2_000_000
K0 = 120569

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

def arctan_bounds(q, m):
    # m为偶数：截断交错级数是下界，再加下一项给上界。
    assert q >= 2 and m % 2 == 0
    lo = hi = 0
    for j in range(m):
        den = (2*j+1)*q**(2*j+1)
        a,b = P//den,ceildiv(P,den)
        if j % 2 == 0:
            lo += a
            hi += b
        else:
            lo -= b
            hi -= a
    return lo,hi+ceildiv(P,(2*m+1)*q**(2*m+1))

# log_core：z<=1/3，单项递推误差<2/P，40项累计<200/P；
# 正项级数余项2*(1/3)^81/(81*(1-1/9))<1/P。
# exp_lower：0<=x<=1时单项递推误差<2/P，100项累计<200/P，
# Taylor余项<1/P。故1000/P统一为保守上界。
# H_N-log N-1/(2N)<gamma<H_N-log N-1/(2N)+1/(6N^2), N>=2。
# 证明：H_N-log N-gamma=integral_N^infty {t}/t^2 dt。
# 在[k,k+1]令t=k+u，减去1/2权重后，因权重递减，积分差为负；
# 用中点的权重作减项，绝对值<=2/k^3*int_0^1(u-1/2)^2du=1/(6k^3)。
# sum_{k>=N} k^-3 <= N^-3 + 1/(2N^2) <= 1/N^2。
N=1_000_000
H=sum(P//n for n in range(1,N+1))
lo,hi=log_bounds(N)
gamma=(H-hi-ceildiv(P,2*N), H+N-lo-P//(2*N)+ceildiv(P,6*N*N))
assert 0<gamma[0]<gamma[1]<P
egamma=(exp_lower(gamma[0]),exp_lower(gamma[1])+1000)

# Machin公式 pi=16 arctan(1/5)-4 arctan(1/239)。
a,b=arctan_bounds(5,50),arctan_bounds(239,20)
pi=(16*a[0]-4*b[1],16*a[1]-4*b[0])
log4pi=(log_bounds(4*pi[0],P)[0],log_bounds(4*pi[1],P)[1])
C=mul(egamma,(4*P+gamma[0]-log4pi[1],4*P+gamma[1]-log4pi[0]))
# 判据042的四个粗常数界，采用同一严格包络。
for n,a,b in [(2,-2,5),(6,1,2),(30,1,1)]:
    lower=log_bounds(log_bounds(n)[0],P)[0]
    assert lower*b>a*P,(n,a,b)
assert 10*egamma[0]>17*P
prime=bytearray(b'\x01')*(LIMIT+1)
prime[0]=prime[1]=0
for p in range(2,isqrt(LIMIT)+1):
    if prime[p]:
        prime[p*p:LIMIT+1:p]=b'\x00'*((LIMIT-p*p)//p+1)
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
assert len(values)==148933 and values[65][0]==317
assert values[K0-1][0]==1591883
maximum=values[65][1]
minimum=values[0][1]
max_gap=min_gap=threshold_gap=None
nmax=nmin=nt=0
for k,(p,c) in enumerate(values,1):
    assert c[0]>0,(k,p,"041")
    if k!=66:
        gap=maximum[0]-c[1]
        assert gap>0,(k,p,"044")
        item=(gap,k,p)
        max_gap=item if max_gap is None else min(max_gap,item)
        nmax+=1
    if k!=1:
        gap=c[0]-minimum[1]
        assert gap>0,(k,p,"045")
        item=(gap,k,p)
        min_gap=item if min_gap is None else min(min_gap,item)
        nmin+=1
    if k>=K0:
        gap=C[0]-c[1]
        assert gap>0,(k,p,"043")
        item=(gap,k,p)
        threshold_gap=item if threshold_gap is None else min(threshold_gap,item)
        nt+=1
# 严格检查前一连乘数确实违反043的常数界；并不证明全整数最优阈值。
assert values[K0-2][1][0]>C[1]
print('区间',len(values),values[-1][0], '阈值',values[K0-1][0])
print('041正性、044上界、045下界、043阈值比较',len(values),nmax,nmin,nt)
print('C,c(P66),c(2) 包络/P',C,maximum,minimum)
print('最小间隔/P',max_gap,min_gap,threshold_gap)
print('阈值前一项超过C的严格间隔/P',values[K0-2][1][0]-C[1])
print('不覆盖p<=10^9的完整区间。')
