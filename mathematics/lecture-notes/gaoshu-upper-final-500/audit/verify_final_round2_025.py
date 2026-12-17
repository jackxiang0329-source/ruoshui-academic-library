#!/usr/bin/env python3
"""XZ073: reciprocal kernel, exact leading value and bounded tail."""
import sympy as S
import mpmath as M
M.mp.dps=60
n=0
def check(ok):
    global n
    assert ok
    n+=1
t,x=S.symbols('t x',real=True)
sigma=lambda u: 1/(1+S.exp(-u))
D=(S.exp(t)-1)/(S.exp(t)+1)
check(S.simplify(sigma(t)+sigma(-t)-1)==0)
check(S.simplify(sigma(t)-sigma(-t)-D)==0)
check(S.diff(D,t).subs(t,0)==S.Rational(1,2))
check(S.factor(S.Rational(1,2)-S.diff(D,t))==(S.exp(t)-1)**2/(2*(S.exp(t)+1)**2))
check(S.integrate((1+x)**-2,(x,0,S.oo))==1)
check(S.integrate(t*S.exp(-t),(t,0,S.oo))==1)
def direct(a):
    fun=lambda u: 1/((1+M.exp(-u))*(1+M.exp(a*u)))
    A=1/a
    return M.quad(fun,[-M.inf,0,1,A+1,M.inf])
def correction(a):
    return M.quad(lambda u:M.tanh(u/(2*a))/(1+M.exp(u)),[0,1,M.inf])/a
ln2=M.log(2)
C=M.quad(lambda u:u/(1+M.exp(u)),[0,1,M.inf])/2
check(C>0)
for a in (M.mpf(1)/20,M.mpf(1)/7,M.mpf(1)/3,M.mpf(2)/3,M.mpf(1),M.mpf(2),M.mpf(5),M.mpf(11),M.mpf(30)):
    x=direct(a)
    check(abs(x-(ln2+correction(a)))<M.mpf("1e-55"))
    check(abs(x-direct(1/a)/a)<M.mpf("1e-55"))
for a in map(M.mpf,(5,20,100,500,3000)):
    v=a*a*correction(a)
    check(0<v<C)
    check((C-v)*a*a<1)
print(f'第二十五批：{n} 项符号恒等式和高精度有限检查通过。')

