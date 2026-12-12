"""第十二轮新增题关键公式抽检；非完整数学证明。"""
import sympy as S
x,t=S.symbols('x t', real=True); u=S.symbols('u',positive=True); a=S.symbols('a',positive=True)
checks=[]
def eq(label,lhs,rhs):
    assert S.simplify(lhs-rhs)==0,label
    checks.append(label)
eq('TK001',S.limit((S.sqrt(1+x+x*x)-1-x/2)/x**2,x,0),S.Rational(3,8))
eq('TK004 对数极限',S.limit((t-S.log(1+t))/t**2,t,0),S.Rational(1,2))
eq('TK023',S.diff((1+x*x)**S.log(1+x),x).subs(x,1),S.Rational(3,2)*2**S.log(2)*S.log(2))
eq('TK040',(u-2+2/u).subs(u,S.sqrt(2)),2*S.sqrt(2)-2)
eq('TK057 换元原函数',S.diff(t-S.log((1+t)/(1-t))/2,t),-t*t/(1-t*t))
eq('TK073',((a*a+(2-a)**2)/4).subs(a,S.Rational(1,2)),S.Rational(5,8))
eq('TK073 另一根',((a*a+(2-a)**2)/4).subs(a,S.Rational(3,2)),S.Rational(5,8))
y=2*S.exp(2*x)-(x+2)*S.exp(x)
eq('TK094 方程',S.diff(y,x,2)-3*S.diff(y,x)+2*y,S.exp(x));eq('TK094 初值',y.subs(x,0),0);eq('TK094 初导',S.diff(y,x).subs(x,0),1)
eq('XZ002',S.limit((S.tan(x)-x-x**3/3)/x**5,x,0),S.Rational(2,15))
eq('XZ008 连续',S.limit((S.exp(x)-1-x)/x**2,x,0),S.Rational(1,2))
eq('XZ008 导数',S.limit(((S.exp(x)-1-x)/x**2-S.Rational(1,2))/x,x,0),S.Rational(1,6))
eq('XZ068',S.integrate((1+x*x)*(2+x*x),(x,0,1)),S.Rational(16,5))
eq('XZ071',S.integrate(1+x*x,(x,0,1)),S.Rational(4,3))
eq('XZ083 根式',1+(u-1/(4*u))**2,(u+1/(4*u))**2)
eq('XZ083 弧长',S.integrate(u+1/(4*u),(u,1,2)),S.Rational(3,2)+S.log(2)/4)
eq('XZ087',2*S.integrate(S.cos(x)-S.sin(x),(x,0,S.pi/4)),2*(S.sqrt(2)-1))
y=S.exp(2*x)*(S.cos(x)-2*S.sin(x))
eq('PD047 四阶导',S.diff(x**4,x,4),24)
print(f'第十二轮新增关键式抽检：{len(checks)}/{len(checks)} 通过。')
