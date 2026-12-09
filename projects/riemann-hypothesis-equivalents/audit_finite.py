#!/usr/bin/env python3
"""严格整数下界：复核判据040、047、048的有限条件，不用浮点数判定。"""
P = 10**30

def log_core(n, d):
    # 1 <= n/d <= 2，z=(n-d)/(n+d) <= 1/3。
    assert d <= n <= 2*d
    z = (n-d)*P//(n+d)
    z2 = z*z//P
    t, total = z, 0
    for j in range(40):
        total += 2*t//(2*j+1)
        t = t*z2//P
    return total

def log_bounds(n, d=1):
    # 以2的幂归一化。全部项向下取整；上界另加保守误差。
    assert n >= d > 0
    k = 0
    while n >= 2*d:
        d *= 2
        k += 1
    lo = log_core(n,d) + k*log_core(2,1)
    return lo, lo+1000*(k+1)

def exp_lower(x):
    assert x >= 0
    t = total = P
    for k in range(1,101):
        t = t*x//(P*k)
        total += t
    return total

# log_core 误差证明：
# z 的误差 <1/P，z^2 的误差 <2/P；
# 递推 t_{j+1}=floor(t_j*z2/P) 的实值误差 <= e_j/9+2/(3P)+1/P，
# 所以 e_j<2/P。每个求和项误差 <5/P，40项总误差 <200/P。
# 余项 <=2*(1/3)^81/(81*(1-1/9)) <1/P。
# 因而1000/P 是严格保守上界。exp_lower 的每项为正且向下取整。

sigma = [0]*35281
for i in range(1,35281):
    for j in range(i,35281,i):
        sigma[j] += i

# gamma > H_N - log N - 1/N（调和数的标准积分界）。
H = sum(P//i for i in range(1,10001))
gamma_lo = H-log_bounds(10000)[1]-P//10000
egamma_lo = exp_lower(gamma_lo)

H = 0
lag_min = None
for n in range(1,5041):
    H += P//n
    # H为真实调和数的定点下界，log H与exp H均单调且非负。
    bound = H + exp_lower(H)*log_bounds(H,P)[0]//P
    margin = bound - sigma[n]*P
    if n == 1:
        assert margin == 0  # 直接代入 H_1=sigma(1)=1。
    else:
        assert margin > 0, (n,margin)
        if lag_min is None or margin < lag_min[0]:
            lag_min = (margin,n)

rob_min = None
for n in range(5041,10081):
    llog = log_bounds(log_bounds(n)[0],P)[0]
    margin = (egamma_lo*llog//P)*n-sigma[n]*P
    assert margin > 0, (n,margin)
    if rob_min is None or margin < rob_min[0]:
        rob_min = (margin,n)

for n in range(1,10080):
    assert sigma[n]*10080 < sigma[10080]*n, n

print("Lagarias: 5040项通过（1项等号）；最小严格下界余量/P =",lag_min)
print("Robin: 5040项严格通过；最小下界余量/P =",rob_min)
print("10080超丰数: 10079项严格比较通过。")

# 第048条：双侧定点包络、候选集和小除因子证书。
H10k = sum(P//i for i in range(1,10001))
gamma_hi = H10k + 10000 - log_bounds(10000)[0]
assert 0 < gamma_lo < gamma_hi < P
# 0<=x<=1 时，Taylor 递推每项向下舍入误差 <2/P，
# 100项累计 <200/P，Taylor尾 <1/P，取1000/P作为保守上界。
egamma_hi = exp_lower(gamma_hi) + 1000

def loglog_bounds(n):
    lo, hi = log_bounds(n)
    assert lo > P  # n>=3
    return log_bounds(lo,P)[0], log_bounds(hi,P)[1]

def robin_bounds(n):
    lo, hi = loglog_bounds(n)
    return egamma_lo*lo//P, (egamma_hi*hi+P-1)//P

A = []
for n in range(3,5041):
    lo, hi = robin_bounds(n)
    v = sigma[n]*P
    if v > n*hi:
        A.append(n)
    else:
        assert v < n*lo, ("无法严格分类",n)
assert A == [3,4,5,6,8,9,10,12,16,18,20,24,30,36,48,60,72,84,
             120,180,240,360,720,840,2520,5040]
new_min = None
for n in range(10081,35281):
    lo, _ = robin_bounds(n)
    margin = n*lo - sigma[n]*P
    assert margin > 0, n
    if new_min is None or margin < new_min[0]:
        new_min = margin,n

# 对候选合数（4除外），严格证书 G(n/p)>G(n)。
witnesses = [(6,2),(8,2),(9,3),(10,2),(12,2),(16,2),(18,3),
             (20,2),(24,2),(30,3),(36,2),(48,2),(60,5),(72,2),
             (84,7),(120,2),(180,3),(240,2),(360,2),(720,2),
             (840,7),(2520,7),(5040,2)]
assert [n for n,p in witnesses] == [n for n in A if n>5]
for n,p in witnesses:
    assert n%p == 0 and p>=2 and all(p%d for d in range(2,p))
    r = n//p
    nlo,_ = loglog_bounds(n)
    _,rhi = loglog_bounds(r)
    assert sigma[r]*n*nlo > sigma[n]*r*rhi, (n,p)

# p>=11时由p不整除r及单调性约化到p=11。
for r in A:
    # 不用浮点试除：检查候选集每个素因子均在2,3,5,7中。
    t = r
    for p in (2,3,5,7):
        while t%p == 0:
            t //= p
    assert t == 1
    lo,_ = robin_bounds(11*r)
    assert 12*sigma[r]*P < 11*r*lo, r

assert 20*loglog_bounds(4)[1] < 7*P  # loglog 4 < 0.35
assert 10*loglog_bounds(8)[0] > 7*P  # loglog 8 > 0.7
assert egamma_hi < 2*P
print("048: 新增Robin 25200项；小整数分类5038项；23个左丰性排除证书；26个11r比较；3项常数界均通过。")
print("新增Robin区间最小下界余量/P =",new_min)
