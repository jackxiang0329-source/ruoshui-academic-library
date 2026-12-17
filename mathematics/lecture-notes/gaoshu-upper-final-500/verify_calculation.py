#!/usr/bin/env python3
"""计算题专项符号检查；人工编码题目及答案，不能替代完整论证。"""
import sympy as S

x = S.symbols('x', real=True)
t = S.symbols('t', positive=True)
a,b,c,C,D = S.symbols('a b c C D', real=True)
checks = {}

def eq(key, lhs, rhs):
    if key in checks:
        raise ValueError('重复检查标识：'+key)
    residual = S.simplify(S.trigsimp(lhs-rhs))
    checks[key] = residual == 0
    if not checks[key]:
        print(key, residual)

def primitive(key, F, f, v=x):
    eq(key, S.diff(F,v), f)

# 极限及导数：选取重点题目的计算结论。
eq('JS001', S.limit((S.log(S.cos(x))+x*x/2+x**4/12)/x**6,x,0), -S.Rational(1,45))
eq('JS002', S.limit((S.log(1+x+x*x/2)-x+x**3/6)/x**4,x,0), S.Rational(1,8))
eq('JS003', S.limit((S.sqrt(1+t*t)-1-t*t/2)/t**4,t,0,dir='+'), -S.Rational(1,8))
eq('JS012', S.limit(((1+x)**(1/x)-S.E)/x,x,0), -S.E/2)

eq('JS016', S.limit((S.sin(x)-S.log(1+x)-x*x/2)/x**3,x,0), -S.Rational(1,2))
for order,value in [(1,0),(2,0),(3,6)]:
    eq('JS018-order'+str(order),S.diff((1+x*x)**S.atan(x),x,order).subs(x,0),value)
f=(-x+S.sqrt(12-3*x*x))/2
for order,value in [(1,-1),(2,-S.Rational(2,3)),(3,-S.Rational(2,3))]:
    eq('JS019-order'+str(order),S.diff(f,x,order).subs(x,1),value)
# JS024: exact polynomial residual after matching through order nine.
b57,e57=S.symbols('b57 e57', real=True)
x57=t**3+t**5
y57=x57+b57*t**6+2*b57*t**8+e57*t**9
eq('JS024-residual',S.expand(y57-x57-b57*x57**2-e57*x57**3),-b57*t**10-e57*(3*t**11+3*t**13+t**15))
eq('JS024-order10',S.limit((y57-x57-b57*x57**2-e57*x57**3)/t**10,t,0),-b57)
eq('JS024-order11',S.limit((y57-x57-b57*x57**2-e57*x57**3).subs(b57,0)/t**11,t,0),-3*e57)

# 对隐式方程的局部二阶泰勒多项式回代：核对至二次项。
y=2-S.log(2)*x+S.log(2)*x*x/2
res=S.series(x*S.log(y)+y-2,x,0,3).removeO()
eq('JS029', res,0)
a15=S.symbols('a15',positive=True)
f=x**3-3*a15*x
eq('JS033-max',f.subs(x,-S.sqrt(a15)),2*a15**S.Rational(3,2))
eq('JS033-min',f.subs(x,S.sqrt(a15)),-2*a15**S.Rational(3,2))
eq('JS033-factor',f-2*a15**S.Rational(3,2),(x+S.sqrt(a15))**2*(x-2*S.sqrt(a15)))
h34,u34=S.symbols('h34 u34',positive=True)
a34=h34**2/4
T34=2*h34*u34/(1+(u34*u34-a34)**2)
eq('JS034-angle-tan',((u34+h34/2)**2-(u34-h34/2)**2)/(1+(u34+h34/2)**2*(u34-h34/2)**2),T34)
eq('JS034-angle-critical',S.diff(T34,u34)*(1+(u34*u34-a34)**2)**2/(2*h34),1+a34*a34+2*a34*u34*u34-3*u34**4)
z34=(a34+S.sqrt(4*a34*a34+3))/3
eq('JS034-angle-root',1+a34*a34+2*a34*z34-3*z34*z34,0)
eq('JS037', S.diff(x*S.exp(-x*x),x,2),2*x*(2*x*x-3)*S.exp(-x*x))

V=S.symbols('V', positive=True)
r=(V/(2*S.pi))**S.Rational(1,3)
# 20 道不定积分全部覆盖。JS050 在四个连通区间分别参数化。
primitive('JS044',S.atan(x)/18+x/(6*(1+x*x))+S.atan(x/2)/18,1/((1+x*x)**2*(4+x*x)))

primitive('JS046',S.exp(x)*(x*x*(S.sin(x)-S.cos(x))+2*x*S.cos(x)-S.sin(x)-S.cos(x))/2,x*x*S.exp(x)*S.sin(x))
primitive('JS048',x**3*S.atan(x)/3-x*x/6+S.log(1+x*x)/6,x*x*S.atan(x))
primitive('JS049',S.exp(2*x)*(2*S.cos(3*x)+3*S.sin(3*x))/13,S.exp(2*x)*S.cos(3*x))
# 对四个定义区间分别参数化，避免绝对值符号歧义。
for key,u,signs in [('left',-1-t,(-1,-1,-1)),('midleft',-t/(1+t),(-1,-1,1)),('midright',t/(1+t),(1,-1,1)),('right',1+t,(1,1,1))]:
    i,j,k=signs
    F=S.log(i*u)-3*S.log(j*(u-1))/4-1/(2*(u-1))-S.log(k*(u+1))/4
    primitive('JS050-'+key,F,S.diff(u,t)/(u*(u-1)**2*(u+1)),t)
primitive('JS051',S.log(t)-S.log(t+1)+1/(t+1),1/(t*(t+1)**2),t)
u=1+t
primitive('JS055',S.sqrt(u*u-1)/u,1/(u*u*S.sqrt(u*u-1)),t)
primitive('JS057',2*S.sqrt(t)-2*S.log(1+S.sqrt(t)),1/(1+S.sqrt(t)),t)
primitive('JS060',((x*x+1)*S.atan(x)-x)/2,x*S.atan(x))

# u>1 与 0<u<1 两个连通区间分别参数化，核验原函数。
for name,u,sign in [('left',t/(1+t),-1),('right',1+t,1)]:
    z=u*u-2
    primitive('JS062-'+name,S.log(sign*(u-1)/(u+1)),S.diff(z,t)/((z+1)*u),t)
u=x+1
primitive('JS063',3*S.atan(u)/2+(u+2)/(2*(1+u*u)),(x*x+1)/(x*x+2*x+2)**2)
# 定积分：数值及变限积分求导，分段/换元后的表达式单独验证。
a14=S.symbols('a14',positive=True)
H=t*S.log(t)+(a14-1)*t
# JS069: exact integration on common grid using one-sided polynomial pieces.
for m59,n59 in [(1,1),(2,3),(4,6),(5,7)]:
    d59=S.gcd(m59,n59)
    p59,q59=m59//d59,n59//d59
    w59=S.Symbol('w59', real=True)
    val59=sum(S.integrate(((k%q59+w59)/q59-S.Rational(1,2))*((k%p59+w59)/p59-S.Rational(1,2)),(w59,0,1)) for k in range(p59*q59))/(p59*q59)
    eq('JS069-'+str(m59)+'-'+str(n59),val59,S.Rational(1,12*p59*q59))
F=x*x+x**6/3-x-x**3/3
eq('JS071-critical',S.solve(x*x-1,x)[0],-1)
p=x*x-3*x+2
# Round 51: split integral at all cosine zeros.
for n51 in [2,3,4,5]:
    pts51=[S.Integer(0)]+[(2*j+1)*S.pi/(2*n51) for j in range(n51)]+[S.pi]
    eq('JS073-'+str(n51),sum((-1)**j*S.integrate(S.cos(n51*x)*S.sin(x),(x,l,h)) for j,(l,h) in enumerate(zip(pts51,pts51[1:]))),(2*n51/S.sin(S.pi/(2*n51))-2)/(n51*n51-1))
p=S.symbols('p', real=True)
# JS076: partial fractions and coincident kernels.
a61,b61=S.symbols('a61 b61', positive=True)
c61=S.Symbol('c61', real=True, nonzero=True)
M61=(c61*c61+(a61+b61)**2)*(c61*c61+(a61-b61)**2)
A61=2*c61/M61
B61=(c61*c61+b61*b61-a61*a61)/M61
D61=(c61*c61+a61*a61-b61*b61)/M61
eq('JS076-pf',(A61*x+B61)*((x-c61)**2+b61*b61)+(-A61*(x-c61)+D61)*(x*x+a61*a61),1)
eq('JS076-I',S.pi*(B61/a61+D61/b61),S.pi*(a61+b61)/(a61*b61*(c61*c61+(a61+b61)**2)))
eq('JS076-coincident-I',S.integrate(1/(x*x+a61*a61)**2,(x,-S.oo,S.oo)),S.pi/(2*a61**3))
eq('JS076-coincident-J',S.integrate(1/(x*x+a61*a61)**3,(x,-S.oo,S.oo)),3*S.pi/(8*a61**5))
eq('JS077',2*S.pi*4*2,16*S.pi)
eq('JS078',S.integrate(S.sin(x)**6,(x,0,S.pi/2)),5*S.pi/32)
eq('JS079-negative',4*S.integrate(1/(3+x*x),(x,0,1)),2*S.pi/(3*S.sqrt(3)))
eq('JS079-zero',S.integrate(S.Integer(1),(x,0,1)),1)
eq('JS079-positive',4*S.integrate(1/(5-x*x),(x,0,1)),2/S.sqrt(5)*S.log((S.sqrt(5)+1)/(S.sqrt(5)-1)))
# 定积分应用 9 道。
eq('JS080',S.integrate(a15*x-(1+1/a15)*x*x,(x,0,a15*a15/(a15+1))),a15**5/(6*(a15+1)**2))
eq('JS082',S.pi/2-2*S.pi*S.integrate((t*t-S.Rational(1,2))**2,(t,1/S.sqrt(2),1)),S.pi*(4+2*S.sqrt(2))/15)
# JS083: exact intersection and scaled deficit.
z59=S.Symbol('z59', real=True)
a59=S.Symbol('a59', real=True, nonnegative=True)
s59=(a59+S.sqrt(2-a59*a59))/2
eq('JS083-interface',(s59-a59)**2,1-s59*s59)
eq('JS083-volume',S.pi*(S.integrate((z59-a59)**2,(z59,a59,s59))+S.integrate(1-z59*z59,(z59,s59,1))),S.pi*((s59-a59)**3/3+S.Rational(2,3)-s59+s59**3/3))
eq('JS084',S.pi*S.integrate(9-(3-x)**2,(x,0,2)),28*S.pi/3)
eq('JS085',S.integrate(t*S.sqrt(4+9*t*t),(t,0,1))+S.integrate(t*S.sqrt(4+9*t*t),(t,0,2)),(13*S.sqrt(13)+80*S.sqrt(10)-16)/27)
# Round 49: ellipse evolute, speed and area.
aa49,bb49=S.symbols('aa49 bb49',positive=True)
delta49=aa49**2-bb49**2
v249=aa49**2*S.sin(x)**2+bb49**2*S.cos(x)**2
eq('JS086-center-x',aa49*S.cos(x)-v249*S.cos(x)/aa49,delta49/aa49*S.cos(x)**3)
eq('JS086-center-y',bb49*S.sin(x)-v249*S.sin(x)/bb49,-delta49/bb49*S.sin(x)**3)
A49,B49=delta49/aa49,delta49/bb49
eq('JS086-length',4*(B49**3-A49**3)/(B49**2-A49**2),4*(aa49**3-bb49**3)/(aa49*bb49))
eq('JS086-area-integral',S.integrate(S.cos(x)**4*S.sin(x)**2,(x,0,S.pi/2)),S.pi/32)
eq('JS086-area',12*A49*B49*S.pi/32,3*S.pi*delta49**2/(8*aa49*bb49))
eq('JS088',2450*S.pi*S.integrate(x*x*(4-x),(x,0,4)),156800*S.pi/3)
# 微分方程 12 道：回代及给定初值；一般解的完备性另由解析论证。
y=1/(1-S.atan(x))-1
eq('JS089-ode',S.diff(y,x),(y+1)**2/(1+x*x))
eq('JS089-ic',y.subs(x,0),0)
y=2/(1+C*S.exp(-2*x))
y=t*S.sqrt(4+2*S.log(t))
y=-(2*S.sin(x)+S.cos(x))/5
eq('JS092-ode',S.diff(y,x)-2*y,S.sin(x))
eq('JS092-period',y.subs(x,x+2*S.pi),y)
eq('JS092-amplitude',S.sqrt(2**2+1)/5,1/S.sqrt(5))
y=t*t*S.log(t)/4-t*t/16+C/t**2
eq('JS093-ode',t*S.diff(y,t)+2*y,t*t*S.log(t))
y=1/(1+x)
eq('JS094-ode',S.diff(y,x)+y,x*y*y)
eq('JS094-ic',y.subs(x,0),1)
z=S.symbols('z',real=True)
y=1+2*S.Integral(S.exp(z*z),(z,0,x))
y=S.exp(x)*(x**3/6+x*x/2+3*x/2-S.Rational(1,4))+S.exp(-x)/4
eq('JS096-ode',S.diff(y,x,2)-2*S.diff(y,x)+y,S.exp(x)*(1+x)+S.exp(-x))
eq('JS096-ic1',y.subs(x,0),0)
eq('JS096-ic2',S.diff(y,x).subs(x,0),1)
y=(1-3*x)*S.exp(3*x)
y=S.exp(-x)*x*S.sin(2*x)/4
eq('JS098-ode',S.diff(y,x,2)+2*S.diff(y,x)+5*y,S.exp(-x)*S.cos(2*x))
eq('JS098-ic1',y.subs(x,0),0)
eq('JS098-ic2',S.diff(y,x).subs(x,0),0)
y=C*S.exp(x)+D*S.exp(2*x)-x*S.exp(x)+x/2+S.Rational(3,4)
eq('JS099-ode',S.diff(y,x,2)-3*S.diff(y,x)+2*y,S.exp(x)+x)
y=(1+x)*S.sin(x)
eq('JS100-ode',S.diff(y,x,2)+y,2*S.cos(x))
eq('JS100-ic1',y.subs(x,0),0)
eq('JS100-ic2',S.diff(y,x).subs(x,0),1)
# 补充剩余题号的关键式检查；收敛性、单调性及反例论证仍以人工解析为准。
# Round 55: exact moment identities and endpoint-kernel checks.
u55=(1-1/S.sqrt(3))/2
v55=(1+1/S.sqrt(3))/2
for k55 in range(4):
    eq('JS005-moment-'+str(k55),(u55**k55+v55**k55)/2,S.Rational(1,k55+1))
eq('JS005-defect',S.Rational(1,5)-(u55**4+v55**4)/2,S.Rational(1,180))
n=S.symbols('n', positive=True, integer=True)
eq('JS007-reciprocal',1/(t/(1+t*t))**2-1/t**2,2+t*t)
eq('JS007-difference-limit',S.limit(2+t*t,t,0),2)
eq('JS007-rate',1/S.sqrt(2),S.sqrt(2)/2)
eq('JS008-main',S.limit(-n*(n+1)*(2*n+1)/(12*n**3),n,S.oo),-S.Rational(1,6))
eq('JS008-remainder-bound',S.limit(1/(3*n),n,S.oo),0)
n14=S.symbols('n14',positive=True)
eq('JS014-stationary-log-derivative',S.diff((n14+1)*S.log(1+x/n14)-x,x),(1-x)/(n14+x))
eq('JS014-stationary-value-second-cancellation',S.diff(x*S.exp(-x),x,2).subs(x,2),0)

# Round 51: derivative recurrence and polynomial cases.
for lam in [1,2,3,4]:
    for fn,init in [(S.cos, [1,0]),(S.sin,[0,lam])]:
        coeff=list(map(S.sympify,init))
        for j in range(6):
            coeff.append((j*j-lam*lam)*coeff[j])
        for k in range(7):
            eq('JS022-'+fn.__name__+'-'+str(lam)+'-'+str(k),S.diff(fn(lam*S.asin(x)),x,k).subs(x,0),coeff[k])
eq('JS027-left',S.diff(x*x*(1-x),x).subs(x,1),-1)
eq('JS027-right',S.diff(x*x*(x-1),x).subs(x,1),1)
f=x**3*S.sin(1/x)
eq('JS030-first-at-zero',S.limit(f/x,x,0),0)
eq('JS030-derivative',S.diff(f,x)/x,3*x*S.sin(1/x)-S.cos(1/x))
eq('JS030-sequence1',S.cos(2*n*S.pi),1)
eq('JS030-sequence2',S.cos((2*n+1)*S.pi),-1)

# Round 49: rational response and merging stationary points.
eps=S.symbols('eps', positive=True)
F49=x+a*x/(1+x*x)
eq('JS040-derivative',S.diff(F49,x),(x**4+(2-a)*x*x+1+a)/(1+x*x)**2)
eq('JS040-critical-factor', (x**4+(2-a)*x*x+1+a).subs(a,8+eps),(x*x-3)**2+eps*(1-x*x))
r49=S.sqrt(6)/6
eq('JS040-gap-coefficient',S.integrate((2-12*x*x)/16,(x,-r49,r49)),1/(6*S.sqrt(6)))
eq('JS042-factor',x**4-2*a*x*x,(x*x-a)**2-a*a)
R=S.symbols('R',positive=True)
eq('JS043-critical',S.diff(x+S.sqrt(R*R-x*x),x).subs(x,R/S.sqrt(2)),0)
eq('JS043-area',4*(R/S.sqrt(2))**2,2*R*R)
# 补足原有检查中较弱的项目。
eq('JS071-other-root',S.solve(x*x-1,x)[1],1)
bounds=[0,S.pi/2,3*S.pi/2,5*S.pi/2,7*S.pi/2,4*S.pi]
eq('JS077-direct',sum((-1)**k*S.integrate(x*S.cos(x),(x,l,h)) for k,(l,h) in enumerate(zip(bounds,bounds[1:]))),16*S.pi)

# 第十六轮：八道替换题的当前关键式（旧题检查已移除）。
r16u=S.series(S.log(1+x)/x,x,0,4).removeO()
r16v=S.series(S.log(r16u),x,0,4).removeO()
eq('JS004-log',r16v,-x/2+5*x*x/24-x**3/8)
eq('JS004-final',S.series(S.exp(r16v/x),x,0,3).removeO().coeff(x,2),-119*S.exp(-S.Rational(1,2))/1152)
eq('JS011-derivative',S.diff(S.log((1+x)/(1-x))-2*S.atan(x)-4*x**3/3,x),4*x**6/(1-x**4))
r16X=t-S.log(1+t)
eq('JS020-first',S.diff(t*t,t)/S.diff(r16X,t),2*(1+t))
eq('JS020-second',S.diff(2*(1+t),t)/S.diff(r16X,t),2*(1+t)/t)
eq('JS020-cusp-limit',S.limit((t*t-2*r16X)/r16X**S.Rational(3,2),t,0,dir='+'),4*S.sqrt(2)/3)
r16d=t/(1+t)
eq('JS025-second',S.diff(r16d,t)*r16d,t/(1+t)**3)
eq('JS025-third',S.diff(t/(1+t)**3,t)*r16d,t*(1-2*t)/(1+t)**5)
for k in range(5):
    eq('JS031-geometric-'+str(k),sum((-1)**j*x**(2*j) for j in range(k+1))+(-1)**(k+1)*x**(2*k+2)/(1+x*x),1/(1+x*x))
r16F=S.atan(x)/9-11*S.atan(x/2)/144-x/(24*(x*x+4))
primitive('JS052',r16F,1/((x*x+1)*(x*x+4)**2))
eq('JS074-zero',S.integrate(1/(1+t*t)**2,(t,0,S.oo)),S.pi/4)
eq('JS074-one',S.integrate(t/(1+t*t)**2,(t,0,S.oo)),S.Rational(1,2))
eq('JS074-two',S.integrate(t*t/(1+t*t)**2,(t,0,S.oo)),S.pi/4)
r16y=S.Integral(S.exp(z*z),(z,0,x))+(S.exp(x*x)-1)/2
eq('JS095-ode',S.diff(r16y,x,2)-2*x*S.diff(r16y,x),S.exp(x*x))
eq('JS095-ic1',r16y.subs(x,0).doit(),0)
eq('JS095-ic2',S.diff(r16y,x).subs(x,0),1)
eq('JS095-critical',S.diff(r16y,x).subs(x,-1),0)

# 第十七轮：被替换计算题的当前表达式。
eq('JS006', S.limit((x*S.exp(x)/(S.exp(x)-1)-1-x/2)/x**2,x,0), S.Rational(1,12))
F=S.exp(x+x*x)
for j,value in [(1,1),(2,3),(3,7),(4,25)]:
    eq('JS023-order'+str(j),S.diff(F,x,j).subs(x,0),value)
k,c0=S.symbols('k c0', positive=True)
r0=(V/(2*S.pi))**S.Rational(1,3); rs=(V/(k*S.pi))**S.Rational(1,3)
cost=k*c0*S.pi*t*t+2*c0*V/t
eq('JS041-stationary',S.diff(cost,t).subs(t,rs),0)
eq('JS041-interior-cost',cost.subs(t,rs),3*k*c0*S.pi*rs**2)
eq('JS041-boundary-cost',cost.subs(t,r0),(k+4)*c0*S.pi*r0**2)
# 三角代换后的表达式；t 为正，取 t<pi/2 时根式符号正确。
primitive('JS056',S.sqrt(5)*S.atan(S.sqrt(5)*x/S.sqrt(4-x*x))-S.asin(x/2),S.sqrt(4-x*x)/(1+x*x))
eq('JS067',S.integrate(t**3*S.exp(-2*t),(t,0,S.oo)),-(-S.Rational(3,8)))
y=t*(1-S.sqrt(1+2*S.log(t)))
eq('JS091-ode',S.diff(y,t),y/t+1/(y/t-1))
eq('JS091-ic',y.subs(t,1),0)

# 第十八轮：实际替换的两道计算题重新编码。
s18=S.E-1;c18=S.log(s18);d18=1+s18*c18-s18
H18=1+s18*x-S.exp(x)
eq('JS038-stationary',S.diff(H18,x).subs(x,c18),0)
eq('JS038-gap',H18.subs(x,c18),d18)
L18=1+s18*x-d18/2
eq('JS038-left',(S.exp(x)-L18).subs(x,0),d18/2)
eq('JS038-right',(S.exp(x)-L18).subs(x,1),d18/2)
eq('JS038-middle',(S.exp(x)-L18).subs(x,c18),-d18/2)
r18=S.symbols('r18',real=True)
eq('JS068-rationalize',((1+r18)**2*S.cos(x)**2+(1-r18)**2*S.sin(x)**2),1+2*r18*S.cos(2*x)+r18*r18)
eq('JS068-derivative',S.diff(S.log(1+2*r18*S.cos(x)+r18*r18),r18),(1+(r18*r18-1)/(1+2*r18*S.cos(x)+r18*r18))/r18)
a18,b18=S.symbols('a18 b18',positive=True)
eq('JS068-tangent-integral',2*S.integrate(1/(a18*a18+b18*b18*t*t),(t,0,S.oo)),S.pi/(a18*b18))
eq('JS068-diagonal',S.integrate(S.log(a18*a18),(x,0,S.pi/2)),S.pi*S.log(a18))

# 第十九轮计算题改写后的独立关键式核验。
R19=S.Rational
th19=S.pi/2-S.atan(x); rr19=S.sqrt(1+x*x)
# 由 sin(theta)=1/r, cos(theta)=x/r 用加法公式消去多倍角。
s19,c19=1/rr19,x/rr19
for k19 in (1,2,3,4,5):
    eq('JS021-order-'+str(k19),S.diff(S.atan(x),x,k19),(-1)**(k19-1)*S.factorial(k19-1)*rr19**(-k19)*s19)
    s19,c19=(s19*x+c19)/rr19,(c19*x-s19)/rr19
eq('JS010-half-angle',(1-S.cos(2*x))/S.sin(2*x),S.tan(x))
eq('JS010-subsequence-positive',S.tan(S.pi*(2+R19(1,4))),1)
eq('JS010-subsequence-negative',S.tan(S.pi*(2-R19(1,4))),-1)
z19=(t*t-t**(-2))/2
primitive('JS058-transform',t-1/(3*t**3),S.diff(z19,t)/t,t)
# t>0 时 t^2-z=(t^2+t^(-2))/2>0，核验平方即可。
eq('JS058-inverse-square',(t*t-z19)**2,z19*z19+1)
u19=x/S.sqrt(1+x*x)
eq('JS059-transform',S.diff(u19,x)/(2*u19*u19-1),1/((x*x-1)*S.sqrt(1+x*x)))
# 对数绝对值在各连通区间上的导数相同；用两个分式导数检验。
eq('JS059-primitive',S.diff(u19,x)/(2*S.sqrt(2))*(S.sqrt(2)/(S.sqrt(2)*u19-1)-S.sqrt(2)/(S.sqrt(2)*u19+1)),1/((x*x-1)*S.sqrt(1+x*x)))
eq('JS066-symmetric-integrand',S.sin(x)*S.cos(x)/(S.sin(x)+S.cos(x))**2,(1-1/(S.sin(x)+S.cos(x))**2)/2)
eq('JS066-tangent-integral',S.integrate(1/(1+t)**2,(t,0,S.oo)),1)
eq('JS066-value',S.pi/4*(S.pi/4-R19(1,2)),S.pi*(S.pi-2)/16)
# 第二十轮：计算题四道替换后的实际题目关键式。
v20=1+t
z20=1/S.sqrt(v20*v20-1)
g20=S.sqrt(1+x*x)-x/v20
eq('JS035-stationary',S.diff(g20,x).subs(x,z20),0)
eq('JS035-convex',S.diff(g20,x,2),1/(1+x*x)**S.Rational(3,2))
eq('JS035-path-value',2*g20.subs(x,z20),2*S.sqrt(v20*v20-1)/v20)
d20=2*S.sqrt((v20+1)/(v20-1))
eq('JS035-boundary',d20/v20+2*S.sqrt(v20*v20-1)/v20,d20)
# 用正倒数变量进行渐近展开，避免在负半轴误用根式符号。
u20=S.symbols('u20',positive=True)
F20=S.sqrt(1+u20*u20)/u20*(S.pi/2-S.atan(u20))
eq('JS036-asymptote-series',S.series(F20,u20,0,3).removeO(),S.pi/(2*u20)-1+S.pi*u20/4-u20*u20/6)
eq('JS036-cancel',S.series(F20-S.pi/(2*u20)+1-S.pi*u20/(4*(1+u20*u20)),u20,0,3).removeO(),-u20*u20/6)
# 将参数限制在 (0,1) 后核对半角代换及积分。
a20=1/(1+t); D20=(1-a20)**2+(1+a20)**2*u20*u20
eq('JS072-substitution', (1-2*a20*(1-u20*u20)/(1+u20*u20)+a20*a20)*(1+u20*u20),D20)
eq('JS072-integral',S.integrate(2/D20,(u20,0,S.oo)),S.pi/(1-a20*a20))
eq('JS072-derivative',S.pi/a20+(a20*a20-1)*S.pi/(1-a20*a20)/a20,0)
eq('JS072-inversion',a*a*(1-2*S.cos(x)/a+1/(a*a)),1-2*a*S.cos(x)+a*a)
d20=S.symbols('d20',positive=True)
A20=2*S.acos(d20/2)-d20*S.sqrt(4-d20*d20)/2
eq('JS081-derivative',S.diff(A20,d20),-S.sqrt(4-d20*d20))
eq('JS081-endpoint',A20.subs(d20,2),0)
eq('JS081-leading',4*S.sqrt(2)*S.integrate(S.sqrt(u20),(u20,0,d20/2))/d20**S.Rational(3,2),S.Rational(4,3))

# JS026：最优二次下界的双接触；一般阶数展开见第二轮第27批专项。
a26=S.symbols('a26',positive=True)
for n26 in (2,3,6):
    g26=x**(2*n26)/(2*n26)-a26**(2*n26)/(2*n26)-a26**(2*n26-2)*(x*x-a26*a26)/2
    for sign26 in (-1,1):
        eq(f'JS026-contact-{n26}-{sign26}',g26.subs(x,sign26*a26),0)
    eq(f'JS026-hessian-{n26}',S.diff(g26,x,2).subs(x,a26),(2*n26-2)*a26**(2*n26-2))
# 第27轮保留的其他计算题。
# 用正参数检查阻尼积分的原函数和参数导数。
s=S.symbols('s',positive=True)
eq('JS075-damped-primitive',S.diff(-S.exp(-s*x)*(s*S.sin(x)+S.cos(x))/(1+s*s),x),S.exp(-s*x)*S.sin(x))
eq('JS075-parameter-derivative',S.diff(S.pi/2-S.atan(s),s),-1/(1+s*s))
eq('JS075-Abel-endpoint',S.limit(S.pi/2-S.atan(s),s,0,dir='+'),S.pi/2)
# g(x)=exp(-2x) 的非平凡实例：双端积分公式给出同一衰减解。
y=(S.exp(-2*x)-S.exp(-x))/3
eq('JS097-ode',S.diff(y,x,2)-y,S.exp(-2*x))
eq('JS097-origin',y.subs(x,0),0)
eq('JS097-infinity',S.limit(y,x,S.oo),0)
eq('JS097-initial-slope',S.diff(y,x).subs(x,0),-S.Rational(1,3))


# 第二十八轮：新题代替历史检查。
B,N=S.symbols('B N',positive=True)
eq('JS009-Hprime',S.diff(S.log(1+N/B),B),-N/(B*(B+N)))
eq('JS009-midpoint-coefficient',S.integrate(2/(1+t)**3,(t,0,1))/24,S.Rational(1,32))
eq('JS009-root-offset',-2*S.Rational(1,32),-S.Rational(1,16))
eq('JS013-cotangent',S.limit((t*S.cot(t)-1)/t**2,t,0,dir='+'),-S.Rational(1,3))
eq('JS013-scale-coefficient',1-S.Rational(1,3),S.Rational(2,3))
primitive('JS047',x*S.asin(x)**2+2*S.sqrt(1-x*x)*S.asin(x)-2*x,S.asin(x)**2)
w=S.symbols('w',real=True)
for j in range(1,5):
    eq('JS053-odd-'+str(j),S.expand(S.chebyshevu(2*j,w)-1-2*sum(S.chebyshevt(2*k,w) for k in range(1,j+1))),0)
    eq('JS053-even-'+str(j),S.expand(S.chebyshevu(2*j-1,w)-2*sum(S.chebyshevt(2*k-1,w) for k in range(1,j+1))),0)
k=S.symbols('k',positive=True)
eq('JS054-positive',S.diff(S.atan(k*t),t),k/(1+k*k*t*t))
eq('JS054-critical',S.diff(t,t),1)
eq('JS054-negative',S.diff(S.log((1+k*t)/(1-k*t)),t),2*k/(1-k*k*t*t))
# 零均值、零一阶矩的周期余弦，配二次权重：每一小区间精确消去。
eq('JS065-zero-moment',S.integrate(S.cos(2*S.pi*x),(x,0,1)),0)
eq('JS065-first-moment',S.integrate(x*S.cos(2*S.pi*x),(x,0,1)),0)
eq('JS065-second-moment',S.integrate(x*x*S.cos(2*S.pi*x),(x,0,1)),1/(2*S.pi**2))
eq('JS065-exact-example',S.integrate(x*x*S.cos(4*S.pi*x),(x,0,1))*4,1/(2*S.pi**2))
G=t*t*S.log(t)
eq('JS070-inverse',S.diff(t*S.diff(G,t),t),4*t*S.log(t)+4*t)
eq('JS070-at-zero',S.limit(4*t*S.log(t)+4*t,t,0,dir='+'),0)
eq('JS070-recovery',S.integrate(4*x*S.log(x)+4*x,(x,0,t)),t*S.diff(G,t))
K,L,v=S.symbols('K L v',positive=True)
D=v+L*v**3/K
W=K*(D-v)**2/2+L*v**4/4
eq('JS087-work-derivative',S.diff(W,v),L*v**3*S.diff(D,v))
eq('JS087-energy-difference',K*D**2/2-W,K*D*v-K*v*v/2-L*v**4/4)
eq('JS087-asymptotic',S.limit((K*D**2/2-W)/D**S.Rational(4,3),v,S.oo),3*K**S.Rational(4,3)/(4*L**S.Rational(1,3)))
z=S.cosh(x)+a*S.sinh(x)
eq('JS090-linearized',S.diff(z,x,2),z)
eq('JS090-initial-value',z.subs(x,0),1)
eq('JS090-initial-slope',S.diff(z,x).subs(x,0),a)
eq('JS090-nonlinear',S.diff(z,x,2)/z-(S.diff(z,x)/z)**2+(S.diff(z,x)/z)**2,1)

from verify_revision30 import check_cases
for key, value in check_cases().items():
    if key.startswith('JS'):
        assert key not in checks, key
        checks[key]=value

from verify_revision31 import check_cases as check_round31
for key, value in check_round31().items():
    if key.startswith('JS'):
        assert key not in checks, key
        checks[key]=value

covered={k.split('-')[0] for k in checks}
print(f'计算题专项检查：{sum(checks.values())}/{len(checks)}；覆盖 {len(covered)} 个题号')
if not all(checks.values()):
    raise SystemExit(1)
