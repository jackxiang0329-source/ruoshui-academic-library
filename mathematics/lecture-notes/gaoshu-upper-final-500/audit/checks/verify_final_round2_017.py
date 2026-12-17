"""第十七批：极值分支、最佳稳定系数及不借积分的对数余项回归。"""
import sympy as S
import mpmath as M

r,t,d,x=S.symbols("r t d x", real=True)
B=t*t-3*t+3-3*r*r
P=t*B
n=0
def eq(a,b):
    global n
    assert S.simplify(a-b)==0,(a,b)
    n+=1

eq(S.diff(P,t),3*((t-1)**2-r*r))
eq(P.subs(t,1-r), (1-r)**2*(1+2*r))
eq(P.subs(t,1+r), (1+r)**2*(1-2*r))
eq(P.subs(t,1-r)-P.subs(t,1-r+d),d*d*(3*r-d))
eq(t*t-(3-t)*t+B,3*((t-1)**2-r*r))
eq(B.subs(t,1-r),(1-r)*(1+2*r))
eq(B.subs(t,1+r),(1+r)*(1-2*r))
eq(S.diff(-S.log(1-x)-x,x),x/(1-x))
eq(S.diff(x*x+S.log(1-x)+x,x),x*(1-2*x)/(1-x))

M.mp.dps=70
for j in range(1,100):
    v=M.mpf(j)/100
    L=1-v
    U=1+v if 2*j<=100 else (3-M.sqrt(12*v*v-3))/2
    p=lambda y:y*(y*y-3*y+3-3*v*v)
    K=1+2*v-U
    for i in range(1,17):
        y=L+(U-L)*i/16
        pr=(p(L)-p(y))/(y-L)**2
        assert pr>=K-M.mpf('1e-55') and abs(pr-(1+2*v-y))<M.mpf('1e-55')
        assert (abs(pr-K)<M.mpf('1e-50'))==(i==16)
        # Reconstruct both noncentral roots from the quadratic.
        D=(3-y)**2-4*(y*y-3*y+3-3*v*v)
        assert D>=-M.mpf('1e-65')
        a=(3-y-M.sqrt(max(D,0)))/2
        b=3-y-a
        assert a>=-M.mpf('1e-65') and a<=y+M.mpf('1e-65') and b>=y-M.mpf('1e-65')
        assert abs(a*y*b-p(y))<M.mpf('1e-65')
        n+=4
for j in range(501):
    y=M.mpf(j)/1000
    assert 0<=-M.log1p(-y)-y<=y*y
    n+=1
print(f"第十七批：{n} 项符号恒等式及高精度有限断言通过。")

