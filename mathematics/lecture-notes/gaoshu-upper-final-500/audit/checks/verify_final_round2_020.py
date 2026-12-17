#!/usr/bin/env python3
"""JS034: exact critical-point algebra and finite numerical cross-check."""
import sympy as S
import mpmath as M
M.mp.dps=60
a,z,u,h=S.symbols('a z u h', positive=True)
n=0
def check(v):
    global n
    assert v
    n+=1
root=(a+S.sqrt(4*a*a+3))/3
num=1+a*a+2*a*z-3*z*z
check(S.simplify(num.subs(z,root))==0)
check(S.simplify((root-a)*(S.sqrt(4*a*a+3)+2*a)-1)==0)
T=2*h*u/(1+(u*u-a)**2)
check(S.cancel(S.diff(T,u)*(1+(u*u-a)**2)**2/(2*h)-num.subs(z,u*u))==0)
check(S.simplify((2*S.sqrt(root)/(1+(root-a)**2)).subs(a,0)-3**S.Rational(3,4)/2)==0)
check(S.limit(a/(S.sqrt(4*a*a+3)+2*a),a,S.oo)==S.Rational(1,4))
for j in range(-20,21):
    H=M.power(2,M.mpf(j)/4)
    A=H*H/4
    Z=(A+M.sqrt(4*A*A+3))/3
    U=M.sqrt(Z)
    def angle(x):
        return abs(M.atan((x+H)**2)-M.atan(x*x))
    peak=M.atan(2*H*U/(1+(Z-A)**2))
    for sign in (-1,1):
        check(abs(peak-angle(-H/2+sign*U))<M.mpf('1e-55'))
    for k in range(1,17):
        check(angle(-H/2+M.mpf(k)*U/17)<peak)
        check(angle(-H/2+U*(1+M.mpf(k)/17))<peak)
eps=M.mpf('1e-10')
As=eps**2/4
Zs=(As+M.sqrt(4*As*As+3))/3
check(abs(M.atan(2*eps*M.sqrt(Zs)/(1+(Zs-As)**2))/eps-M.power(3,M.mpf(3)/4)/2)<M.mpf('1e-18'))
H=1/eps
A=H**2/4
delta=1/(M.sqrt(4*A*A+3)+2*A)
U=M.sqrt(A+delta)
check(abs(H**3*delta/(U+H/2)-1)<M.mpf('1e-36'))
check(abs(H**2*M.atan((1+delta**2)/(2*H*U))-1)<M.mpf('1e-36'))
print(f'第二十批：{n} 项符号与高精度有限检查通过。')

