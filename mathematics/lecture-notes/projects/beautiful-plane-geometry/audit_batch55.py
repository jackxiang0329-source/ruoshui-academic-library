"""第55轮：共焦坐标、焦弦、准圆构型精确回归（SymPy）。"""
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
def cross(x,y): return s.det(s.Matrix.hstack(x,y))

# 272、273：同一共焦族的九个格点及两条正交坐标方向。
for l in (-3,0,2):
    for m in (5,6,8):
        x=s.sqrt(R((9-l)*(9-m),5)); y=s.sqrt(R((4-l)*(m-4),5))
        P=v(x,y); E=s.diag(R(1,9-l),R(1,4-l)); H=s.diag(R(1,9-m),R(1,4-m))
        ck(eq(P.dot(E*P),1)); ck(eq(P.dot(H*P),1)); ck(eq((E*P).dot(H*P),0))
        ck(eq((9-l)*(4-l)-(4-l)*x*x-(9-l)*y*y,0))
        u=v(-x/(2*(9-l)),-y/(2*(4-l))); w=v(-x/(2*(9-m)),y/(2*(m-4)))
        ck(eq(u.dot(w),0))
        ck(eq(norm(u),R(m-l,4*(9-l)*(4-l))))
        ck(eq(norm(w),R(m-l,4*(9-m)*(m-4))))
        ck(eq(cross(u,w)**2,R((m-l)**2,16*(9-l)*(4-l)*(9-m)*(m-4))))
        ck(cross(u,w)<0)
P=v(s.sqrt(R(27,5)),s.sqrt(R(8,5)))
u=v(9*P[1],-4*P[0]); w=v(3*P[1],2*P[0])
ck(eq(u.dot(w),0)); ck(eq(u.dot(s.diag(R(1,9),R(1,4))*P),0)); ck(eq(w.dot(s.diag(R(1,3),-R(1,2))*P),0))
F1,F2=v(-s.sqrt(5),0),v(s.sqrt(5),0)
ck(eq(s.sqrt(norm(P-F1))+s.sqrt(norm(P-F2)),6))
ck(eq(s.sqrt(norm(P-F1))-s.sqrt(norm(P-F2)),2*s.sqrt(3)))

# 278：椭圆、抛物线的焦弦与准线垂足。
for P,Q,F,d,e,pp,lengths in [
    (v(R(8,5),3*s.sqrt(3)/5),v(0,-s.sqrt(3)),v(1,0),4,R(1,2),R(3,2),(R(6,5),R(2))),
    (v(4,4),v(R(1,4),-1),v(1,0),-1,R(1),R(2),(R(5),R(5,4)))]:
    ck(eq(cross(P-F,Q-F),0)); ck((P-F).dot(Q-F)<0)
    ck(eq(e*abs(F[0]-d),pp))
    for X,L in zip((P,Q),lengths):
        ck(eq(norm(X-F),L**2)); ck(eq(L,e*abs(X[0]-d)))
        if e==1: ck(eq(X[1]**2,4*X[0]))
        else: ck(eq(X[0]**2/4+X[1]**2/3,1))
    l1,l2=lengths; c=(P[0]-F[0])/l1*s.sign(d-F[0])
    ck(eq(l1,pp/(1+e*c))); ck(eq(l2,pp/(1-e*c)))
    ck(eq(1/l1+1/l2,2/pp)); ck(eq(l1+l2,2*pp/(1-e*e*c*c)))
    ck(eq(norm(P-Q),(l1+l2)**2))

# 280：同一准圆上的轴端点和非轴端点，正交切线。
a,b=R(12,5),R(9,5); D=s.diag(a*a,b*b); Q=D.inv()
for P,A,B in [(v(3,0),v(R(48,25),R(27,25)),v(R(48,25),-R(27,25))),
              (v(a,b),v(0,b),v(a,0))]:
    ck(eq(norm(P),a*a+b*b)); ck(P.dot(Q*P)>1)
    for T in (A,B):
        ck(eq(T.dot(Q*T),1)); ck(eq((P-T).dot(Q*T),0)); ck(norm(P-T)>0)
    ck(eq((A-P).dot(B-P),0))
print(f'第55轮：{n}项精确断言通过；只核验指定构型。')
