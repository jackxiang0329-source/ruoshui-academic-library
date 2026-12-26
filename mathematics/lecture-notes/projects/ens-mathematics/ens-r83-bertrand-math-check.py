
"""第 83 轮勘误、例题与公式的精确符号回算（SymPy）."""
import sympy as S
t,h,a,b,R,r,u,s,q=S.symbols('t h a b R r u s q', real=True)
n=0
def eq(lhs,rhs):
    global n
    assert S.trigsimp(S.simplify(S.expand(lhs-rhs)))==0,(lhs,rhs)
    n+=1
def V(*v): return S.Matrix(v)
# 正则曲线的密切圆：抛物线在原点，圆心必须在 1/(2a)。
g=V(t,a*t*t)
v=g.diff(t).subs(t,0); w=g.diff(t,2).subs(t,0)
eq(v.dot(w),0)
C=V(0,1/(2*a)); eq(S.diff((g-C).dot(g-C),t,2).subs(t,0),0)
# 椭圆、密切圆及焦半径的因子 2。
ell=V(a*S.cos(t),b*S.sin(t))
v,w=ell.diff(t),ell.diff(t,2)
d=S.det(S.Matrix.hstack(v,w))
eq(d,a*b)
E=V((a*a-b*b)*S.cos(t)**3/a,(b*b-a*a)*S.sin(t)**3/b)
eq((ell-E).dot(v),0)
eq((ell-E).dot(ell-E),v.dot(v)**3/(a*a*b*b))
# 摆线：速度、曲率行列式、渐屈线。
cy=V(a*(t-S.sin(t)),a*(1-S.cos(t)))
v,w=cy.diff(t),cy.diff(t,2)
eq(v.dot(v),2*a*a*(1-S.cos(t)))
eq(S.det(S.Matrix.hstack(v,w)),a*a*(S.cos(t)-1))
E=V(a*(t+S.sin(t)),a*(S.cos(t)-1))
eq((cy-E).dot(v),0)
eq((cy-E).dot(cy-E),4*v.dot(v))
eq(S.integrate(a*a*(1-S.cos(t))**2,(t,0,2*S.pi)),3*S.pi*a*a)
# 渐屈线弧长取全变差，不可任用端点之差。
eq(v.dot(v.diff(t)),a*a*S.sin(t))
# 平行光照圆镜时，焦散参数为二次/三次三角式。
m=V(R*S.cos(t),R*S.sin(t))
dir=V(-S.cos(2*t),-S.sin(2*t))
cat=m+(R*S.cos(t)/2)*dir
eq(S.det(S.Matrix.hstack(cat.diff(t),dir)),0)
eq(cat[0],R*(3*S.cos(t)-S.cos(3*t))/4)
eq(cat[1],R*(3*S.sin(t)-S.sin(3*t))/4)
# 固定半径球族圆形中心线：包络同时满足 F 和 F_t。
normal=V(S.cos(t),S.sin(t),0); e3=V(0,0,1)
center=R*normal
X=(R+a*S.cos(u))*normal+a*S.sin(u)*e3
W=X-center
eq(W.dot(W),a*a); eq(W.dot(center.diff(t)),0)
eq(X.diff(t).dot(X.diff(u)),0)
eq(X.diff(t).dot(X.diff(t)),(R+a*S.cos(u))**2)
eq(X.diff(u).dot(X.diff(u)),a*a)
# 空间曲线：三重点的密切平面与两切线距离的三阶项。
g=V(t,t*t,t**3)
d1=g.subs(t,t+h)-g
d2=g.subs(t,t+2*h)-2*g.subs(t,t+h)+g
v,w,u3=g.diff(t),g.diff(t,2),g.diff(t,3)
cross=d1.cross(d2)
for aa,bb in zip(cross,v.cross(w)):
    eq(S.expand(aa).coeff(h,3),bb)
n1=v.cross(v.subs(t,t+h))
exact=S.expand(d1.dot(n1))
eq(exact.coeff(h,3),0)
eq(exact.coeff(h,4),-S.det(S.Matrix.hstack(v,w,u3))/12)
eq(g.diff(t,3).dot(v.cross(w)),12)

# 圆柱螺线：速度、曲率与挠率；符号按定向 Frenet 标架。
T=V(a*S.cos(t),a*S.sin(t),b*t)
v,w,z=T.diff(t),T.diff(t,2),T.diff(t,3); cr=v.cross(w)
eq(v.dot(v),a*a+b*b)
eq(cr.dot(cr),a*a*(a*a+b*b))
eq(cr.dot(z),a*a*b)
eq(cr.dot(z)/cr.dot(cr),b/(a*a+b*b))
# 二阶曲面图在水平切平面处的法截与正交方向。
H=S.Matrix([[a,b],[b,R]])
n1=V(S.cos(t),S.sin(t)); n2=V(-S.sin(t),S.cos(t))
eq((n1.T*H*n1)[0]+(n2.T*H*n2)[0],a+R)
# 主曲率解析式用特征多项式验算。
for e in (1,-1):
    lam=(a+R+e*S.sqrt((a-R)**2+4*b*b))/2
    eq((H-S.eye(2)*lam).det(),0)
# 斜截曲率：沿切向的参数曲线，投影到曲面法线恢复法曲率。
theta=S.symbols('theta',real=True)
kappa,kn=S.symbols('kappa kn',real=True)
arc=V(t,a*t*t*S.tan(theta)/2,a*t*t/2)
vv=arc.diff(t).subs(t,0)
ww=arc.diff(t,2).subs(t,0)
eq(vv.dot(ww),0)
eq(ww.dot(V(0,0,1)),a)
eq(ww.dot(ww)*S.cos(theta)**2,a*a)


# 主曲率方程与有向焦距：两条独立的矩阵／坐标推导。
p,q,r,s,t,D,lam = S.symbols('p q r s t D lam',real=True)
G=S.eye(2)+V(p,q)*V(p,q).T
H=S.Matrix([[r,s],[s,t]])
mid=(1+p*p)*t+(1+q*q)*r-2*p*q*s
W2=1+p*p+q*q
eq(S.det(H-D*G),D**2*W2-D*mid+r*t-s*s)
eq(S.det(G-lam*H),W2-lam*mid+lam*lam*(r*t-s*s))
eq((lam*V(-p,-q,1)).dot(lam*V(-p,-q,1)),lam*lam*W2)
eq(S.factor((D**2*W2-D*mid+r*t-s*s).subs(D,S.sqrt(W2)/R)*R**2),
   W2**2-R*S.sqrt(W2)*mid+R**2*(r*t-s*s))
print(f'{n} 项精确符号回算通过。')

