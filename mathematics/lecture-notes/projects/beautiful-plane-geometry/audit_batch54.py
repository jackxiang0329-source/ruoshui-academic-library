"""第54轮：双椭圆四周期、焦散分类及艾沃里构型的精确回归。"""
import sympy as s

R = s.Rational
n = 0
def ck(t):
    global n
    assert bool(t)
    n += 1

def v(x,y): return s.Matrix([x,y])
def eq(a,b): return s.simplify(a-b)==0
def norm(x): return s.simplify(x.dot(x))
def same(x,y): return all(eq(a,b) for a,b in zip(x,y))
def cross(x,y): return s.det(s.Matrix.hstack(x,y))
def unit(x): return x/s.sqrt(norm(x))

def cycle(pts,D,S,reflect):
    Q=D.inv()
    for i,X in enumerate(pts):
        Y=pts[(i+1)%4]; Z=pts[(i+2)%4]
        ck(eq(X.dot(Q*X),1)); ck(norm(Y-X)>0)
        u=unit(Y-X); normal=v(-u[1],u[0]); h=normal.dot(X)
        ck(h!=0); ck(eq(h*h,normal.dot(S*normal)))
        T=S*normal/h
        ck(eq(T.dot(S.inv()*T),1)); ck(eq(normal.dot(T),h))
        ck(eq(cross(Y-X,T-X),0)); ck((T-X).dot(T-Y)<0)
        ck(cross(Y-X,-X)>0)
        if reflect:
            normal=Q*Y; w=unit(Z-Y)
            ck(same(w,u-2*u.dot(normal)*normal/norm(normal)))
            ck(eq(u.dot(Q*X)**2,R(1,25)))
            ck(eq(u.dot(Q*Y)**2,R(1,25)))
    ck(len({tuple(X) for X in pts})==4)

# 241：同一双椭圆的两个四周期，轴端点与非轴端点。
D=s.eye(2); S=s.diag(R(16,25),R(9,25))
a=[v(1,0),v(0,1),v(-1,0),v(0,-1)]
b=[v(R(4,5),R(3,5)),v(-R(4,5),R(3,5)),v(-R(4,5),-R(3,5)),v(R(4,5),-R(3,5))]
ck(all(t<1 for t in S.diagonal()))
cycle(a,D,S,False); cycle(b,D,S,False)
# 275、277：仿射放大得到同一共焦焦散的两条真实镜面反射轨道。
L=s.diag(4,3); D=L*L; S=L*S*L
ck(D-S==R(144,25)*s.eye(2))
cycle([L*X for X in a],D,S,True); cycle([L*X for X in b],D,S,True)
# 276：横弦与竖弦分别给出椭圆型、双曲线型焦散。
F1,F2=v(-s.sqrt(7),0),v(s.sqrt(7),0)
for X,Y,T,eta in [(v(-R(16,5),R(9,5)),v(R(16,5),R(9,5)),v(0,R(9,5)),R(144,25)),(v(R(12,5),-R(12,5)),v(R(12,5),R(12,5)),v(R(12,5),0),R(256,25))]:
    Q=D.inv(); S=D-eta*s.eye(2); u=unit(Y-X); m=v(-u[1],u[0]); h=m.dot(X)
    for P in (X,Y): ck(eq(P.dot(Q*P),1)); ck(eq(144*(u.dot(Q*P))**2,eta))
    ck(eq(h*h,m.dot(S*m))); ck(same(T,S*m/h))
    ck(eq(T.dot(S.inv()*T),1)); ck(eq(cross(Y-X,T-X),0)); ck((T-X).dot(T-Y)<0)
    ck(eq((m.dot(F1)-h)*(m.dot(F2)-h),9-eta))
    ck((S.det()>0)==(eta<9))
# 274：两条椭圆、两条双曲线的四个精确交点。
a2,b2=9,4
lam=[-7,2]; mu=[5,8]; pts={}
for i,l in enumerate(lam):
    for j,m in enumerate(mu):
        X=v(s.sqrt(R((a2-l)*(a2-m),5)),s.sqrt(R((b2-l)*(m-b2),5)))
        pts[i,j]=X
        Q=s.diag(R(1,a2-l),R(1,b2-l)); H=s.diag(R(1,a2-m),R(1,b2-m))
        ck(eq(X.dot(Q*X),1)); ck(eq(X.dot(H*X),1)); ck(eq((Q*X).dot(H*X),0))
        ck(eq(norm(X),a2+b2-l-m))
P,Q,U,V=pts[0,0],pts[0,1],pts[1,0],pts[1,1]
ck(eq(norm(P-V),norm(Q-U))); ck(norm(P-V)>0)
print(f'第54轮：{n}项精确断言通过；只核验指定构型。')
