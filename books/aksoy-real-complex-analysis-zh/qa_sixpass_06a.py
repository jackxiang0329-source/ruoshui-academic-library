#!/usr/bin/env python3
"""第6/6轮p332--338选择性习题的可重复回归；不是全书证明或编译验收。"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
checks = 0

def check(cond, name):
    global checks
    assert bool(cond), name
    checks += 1

def close(a, b, tol=mp.mpf('1e-45')):
    return abs(a-b) < tol

I=mp.j
# 习题3：取 f=1、gamma(t)=it，实部不与复线积分交换。
check(mp.re(I)==0, '3-left')
check(I != 0, '3-right')
# 习题4：单位圆四种复微元与弧长微元
for val, expected, name in [
    (mp.quad(lambda t: I, [0,2*mp.pi]), 2*mp.pi*I, '4a'),
    (mp.quad(lambda t: I*mp.exp(I*t), [0,2*mp.pi]), 0, '4b'),
    (mp.quad(lambda t: mp.exp(-I*t), [0,2*mp.pi]), 0, '4c'),
    (mp.quad(lambda t: 1, [0,2*mp.pi]), 2*mp.pi, '4d')]:
    check(close(val,expected),name)
# 习题5a：边长1的正方形，两种方向的线段参数积分
vertices=[0,1,1+I,I,0]
def boundary_integral(v):
    return sum((mp.re(p)+mp.re(q))/2*(q-p) for p,q in zip(v[:-1],v[1:]))
check(close(boundary_integral(vertices),I),'5a-ccw')
check(close(boundary_integral(vertices[::-1]),-I),'5a-cw')
# 习题5b：复指数原函数
check(close(mp.quad(lambda t: mp.exp(mp.exp(I*t))*I*mp.exp(I*t),[0,mp.pi/2]),mp.exp(I)-mp.e),'5b')
# 习题6：符号精确式和独立数值积分
t=sp.symbols('t',real=True)
expr=(4*sp.exp(2*sp.I*t)-6+2*sp.sin(t))*2*sp.I*sp.exp(sp.I*t)
exact=sp.simplify(sp.integrate(expr,(t,0,sp.pi/2)))
expected=sp.Rational(28,3)-sp.pi-sp.Rational(38,3)*sp.I
check(sp.simplify(exact-expected)==0,'6-symbolic')
numerical=mp.quad(lambda x:(4*mp.exp(2*I*x)-6+2*mp.sin(x))*2*I*mp.exp(I*x),[0,mp.pi/2])
check(close(numerical,mp.mpf(28)/3-mp.pi-mp.mpf(38)/3*I),'6-numeric')
# 习题8--10：逐点检查估计引理前提
for k in range(81):
    theta=mp.pi*k/80
    z=mp.exp(I*theta)
    check(abs(mp.exp(z)/z)<=mp.e+mp.mpf('1e-48'),f'8-{k}')
    check(abs(2+z*z)>=1-mp.mpf('1e-48'),f'9-{k}')
for k in range(81):
    z=mp.exp(2*mp.pi*I*k/80)
    check(abs(mp.sin(z)/(z*z))<=mp.e+mp.mpf('1e-48'),f'10-{k}')
# 数值积分仅辅助核验，不替代证明
q8=mp.quad(lambda x:mp.exp(mp.exp(I*x))*I,[0,mp.pi])
q9=mp.quad(lambda x:I*mp.exp(I*x)/(2+mp.exp(2*I*x)),[0,mp.pi])
q10=mp.quad(lambda x:mp.sin(mp.exp(I*x))*I/mp.exp(I*x),[0,2*mp.pi])
check(abs(q8)<=mp.pi*mp.e,'8-integral')
check(abs(q9)<=mp.pi,'9-integral')
check(abs(q10)<=2*mp.pi*mp.e,'10-integral')
print(f'PASS {checks} assertions; p332--338 selected exercises 3--6, 8--10')
print('exercise6 symbolic:',exact)
print('exercise8 |integral|:',mp.nstr(abs(q8),20))
print('exercise9 |integral|:',mp.nstr(abs(q9),20))
print('exercise10 integral:',mp.nstr(q10,20))
