
"""R82：对本轮订正的具体恒等式与反例做独立代数回算。依赖 SymPy。"""
import sympy as S

x,y,t,h,k,l,a,b,A,B,C,D,E,F,M,N,P = S.symbols(
    'x y t h k l a b A B C D E F M N P', real=True)
checks = 0
def eq(u,v):
    global checks
    assert S.simplify(S.expand(u-v)) == 0, (u,v)
    checks += 1

p=x**3+2*x**2*y-x*y**3+4*y**5
for n in range(1,7):
    via_curve=S.diff(p.subs({x:x+t*h,y:y+t*k},simultaneous=True),t,n).subs(t,0)
    via_binomial=sum(S.binomial(n,r)*S.diff(p,x,n-r,y,r)*h**(n-r)*k**r
                     for r in range(n+1))
    eq(via_curve,via_binomial)

# 非线性坐标变换：按矩阵链式法则 vs 直接求 Hessian。
u,v=S.symbols('u v',real=True)
coords=S.Matrix([x+y*y,y+x*y])
J=coords.jacobian([x,y])
Z=u**3+u*v**2+2*v**4
at={u:coords[0],v:coords[1]}
Hz=J.T*S.hessian(Z,(u,v)).subs(at,simultaneous=True)*J
for L,w in zip((u,v),coords):
    Hz+=S.diff(Z,L).subs(at,simultaneous=True)*S.hessian(w,(x,y))
direct=S.hessian(Z.subs(at,simultaneous=True),(x,y))
for c,d in zip(Hz,direct):
    eq(c,d)
eq(S.diff(x*y,x,y),1)
eq(S.diff((x+t*h)*(y+t*k),t,2),2*h*k)

rp,rm=(3+S.sqrt(5))/2,(3-S.sqrt(5))/2
for r in (rp,rm):
    eq(r*r-3*r+1,0)
eq(2-3*(rp+rm)+2*rp*rm,-5)
eq(rm-rp,-S.sqrt(5))
for z in (x+rp*y,x+rm*y):
    eq(S.diff(z**5,x,2)-3*S.diff(z**5,x,y)+S.diff(z**5,y,2),0)

# 参数三阶微分的分母；故意用非匀速参数与非线性 y。
X=t**2+t; Y=1+3*t+t**4
operator=lambda n: S.diff(n,t)/S.diff(X,t)
y3=operator(operator(operator(Y)))
dx,dy,d2x,d2y,d3x,d3y=[S.diff(f,t,n) for n in (1,2,3) for f in (X,Y)]
eq(y3*dx**3,d3y-3*d2y*d2x/dx-dy*d3x/dx+3*dy*d2x**2/dx**2)

# 二次接近的直线族，不把一点处退化当成邻域恒等。
dir0=S.Matrix([0,0,1]); dir1=S.Matrix([h,0,1])
cross=dir0.cross(dir1)
eq(S.Matrix([0,h*h,0]).dot(cross)**2,cross.dot(cross)*h**4)
# 驻点的距离平方，半定 Hessian 的弯曲路径，三次配方。
curve=x**2/2
dist=(x-a)**2+(curve-b)**2
eq(S.diff(dist,x,2)/2,1+S.diff(curve,x)**2+(curve-b)*S.diff(curve,x,2))
eq(dist.subs({a:0,b:1}),1+x**4/4)
eq((x**2-3*x*y**2+y**4).subs(x,3*y**2/2),-5*y**4/4)
Q=A*h*h+B*k*k+C*l*l+2*D*h*k+2*E*k*l+2*F*l*h
eq(Q,A*(h+D/A*k+F/A*l)**2+(B-D**2/A)*k*k
   +2*(E-D*F/A)*k*l+(C-F**2/A)*l*l)
eq(M*k*k+2*P*k*l+N*l*l,M*(k+P/M*l)**2+(N-P**2/M)*l*l)
# Snell variational condition: horizontal derivatives of two Euclidean lengths.
a,b,c,d=S.symbols('a b c d', positive=True)
T=S.sqrt(x*x+a*a)/c+S.sqrt((d-x)**2+b*b)/b
eq(S.diff(T,x),x/(c*S.sqrt(x*x+a*a))-(d-x)/(b*S.sqrt((d-x)**2+b*b)))
print(f'{checks} 项符号恒等式与反例回算通过')

