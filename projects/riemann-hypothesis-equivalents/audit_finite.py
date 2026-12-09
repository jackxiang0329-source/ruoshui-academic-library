#!/usr/bin/env python3
"""严格整数下界：复核判据040、047的有限条件，不用浮点数判定。"""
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

sigma = [0]*10081
for i in range(1,10081):
    for j in range(i,10081,i):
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
