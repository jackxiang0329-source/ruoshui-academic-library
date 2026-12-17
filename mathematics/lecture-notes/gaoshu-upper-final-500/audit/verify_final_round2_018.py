"""第十八批：显式切线交点、双锐有理界与有限数值极限回归。"""
import sympy as S
import mpmath as M
x,c,s=S.symbols('x c s',positive=True)
N=S.log(1+x)-x+x*x/2
n=0
def eq(a,b):
    global n
    assert S.simplify(a-b)==0,(a,b)
    n+=1
F=(3+c*x)*N-x**3
eq(S.diff(F.subs(c,S.Rational(9,4)),x,2),3*x**3/4/(1+x)**2)
eq(S.diff(F.subs(c,2),x,2),-x*x/(1+x)**2)
eq(S.limit((x**3/N-3)/x,x,0),S.Rational(9,4))
eq(S.limit((x**3/N-3)/x,x,S.oo),2)
for sign in (-1,1):
    v=sign*s-s*s/3+sign*S.Rational(11,72)*s**3
    eq(S.series(1-(1-v)*S.exp(v),s,0,5).removeO(),s*s/2)
M.mp.dps=65
last=M.mpf(1)
for i in range(1,301):
    q=1+M.mpf(i)/10
    d=M.log(q)
    A=q*d/(q-1)
    tm,tp=1-A,1-A+d
    b=A*M.exp(1-A)
    assert tm<0<tp<1 and 0<b<last
    assert abs(M.exp(tp)/M.exp(tm)-q)<M.mpf("1e-60")
    assert abs((1-tm)*M.exp(tm)-(1-tp)*M.exp(tp))<M.mpf("1e-60")
    last=b
    n+=3
for k in [4,6,8,10,12,16]:
    q=M.mpf(10)**k;d=M.log(q)
    A=q*d/(q-1); b=A*M.exp(1-A)
    value=q/d*(b*q/(M.e*d)-1)
    assert abs(value+1)<M.mpf('1.1')/d
    n+=1
print(f"第十八批：{n} 项符号恒等式或高精度有限检查通过。")

