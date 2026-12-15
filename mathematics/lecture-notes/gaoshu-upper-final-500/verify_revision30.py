"""第三十轮关键恒等式、边界与有限实例；不替代一般数学证明。"""
import sympy as S

def check_cases():
    x,u,c=S.symbols('x u c', real=True)
    t,r,p=S.symbols('t r p', positive=True)
    checks={}
    def eq(key,lhs,rhs):
        checks[key]=bool(S.simplify(lhs-rhs)==0)
    for n in range(1,5):
        eq('XZ001-product-'+str(n),(1-x)*S.prod(1+x**(2**k) for k in range(n)),1-x**(2**n))
    eq('XZ008-fixed',x+x*x-x,x*x)
    eq('XZ047-numerator',S.diff(1-c/x-S.log(x),x),(c-x)/x**2)
    eq('XZ047-boundary',S.limit(S.log(t)/(t-1),t,1,dir='+'),1)
    F=1-S.cos(x)-2*x/S.pi
    eq('XZ065-derivative',S.diff(F,x),S.sin(x)-2/S.pi)
    eq('XZ065-left',F.subs(x,0),0)
    eq('XZ065-right',F.subs(x,S.pi),0)
    eq('XZ065-glue',S.diff(F,x).subs(x,0),S.diff(F,x).subs(x,S.pi))
    eq('XZ067-primitive',S.diff(S.atan(u)/3-S.atan(u/2)/6,u),1/((1+u*u)*(4+u*u)))
    eq('JS015-factor',c*(1+x*x)**2-x*((1+x*x)**2+c*c),(c-x-x**3)*(x*x-c*x+1))
    eq('JS015-cycle',((t+1/t)/(1+t*t)),1/t)
    eq('JS015-cycle-reverse',((t+1/t)/(1+1/t**2)),t)
    eq('JS017-shift',1/x-1/(x+x*x),1/(1+x))
    eq('JS017-amplitude',S.trigsimp(S.sin(u-1)-S.sin(u)), -2*S.sin(S.Rational(1,2))*S.cos(u-S.Rational(1,2)))
    X=t/(1+t**3);Y=t*t/(1+t**3)
    eq('JS028-dx',S.diff(X,t),(1-2*t**3)/(1+t**3)**2)
    eq('JS028-dy',S.diff(Y,t),t*(2-t**3)/(1+t**3)**2)
    eq('JS028-horizontal',Y.subs(t,2**S.Rational(1,3)),2**S.Rational(2,3)/3)
    eq('JS028-vertical',X.subs(t,2**(-S.Rational(1,3))),2**S.Rational(2,3)/3)
    eq('JS032-ratio',S.diff(S.exp(t)/(2*t),t),S.exp(t)*(t-1)/(2*t*t))
    T=((p-1)*t+r**p*t**(1-p))/p
    eq('JS039-fixed',T.subs(t,r),r)
    eq('JS039-first',S.diff(T,t).subs(t,r),0)
    eq('JS039-second',S.diff(T,t,2).subs(t,r)/2,(p-1)/(2*r))
    for n in range(1,6):
        F=t*sum((-1)**j*S.factorial(n)/S.factorial(n-j)*S.log(t)**(n-j) for j in range(n+1))
        eq('JS045-primitive-'+str(n),S.diff(F,t),S.log(t)**n)
        eq('JS045-endpoint-'+str(n),F.subs(t,1),(-1)**n*S.factorial(n))
    eq('JS061-fractions',-1/(4*u)+1/(2*u*u)+1/(4*(u+2)),1/(u*u*(u+2)))
    eq('JS061-substitution',1+S.sin(2*x),(S.sin(x)+S.cos(x))**2)
    return checks

if __name__=='__main__':
    results=check_cases()
    bad=[k for k,v in results.items() if not v]
    print(f'第三十轮关键式：{sum(results.values())}/{len(results)} 通过')
    if bad: raise SystemExit(str(bad))
