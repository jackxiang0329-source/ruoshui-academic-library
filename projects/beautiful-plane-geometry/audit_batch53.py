"""第53轮：椭圆、牛顿线及极线构型的精确回归（依赖 SymPy）。"""
import sympy as s

n = 0
def ck(value):
    global n
    assert bool(value)
    n += 1

def v(x,y): return s.Matrix([x,y])
def eq(a,b): return s.simplify(a-b)==0
def same(a,b): return all(eq(x,y) for x,y in zip(a,b))
def mid(a,b): return (a+b)/2
def col(a,b,c): return eq(s.det(s.Matrix.hstack(b-a,c-a)),0)

# 061、063、064：同一个三角形及其内外椭圆。
A,B,C=v(0,2),v(-2*s.sqrt(3),-1),v(2*s.sqrt(3),-1)
G=(A+B+C)/3
S=sum(((X-G)*(X-G).T for X in (A,B,C)),s.zeros(2))/6
ck(same(G,v(0,0)))
ck(S==s.diag(4,1)); ck(S.det()>0)
Q=S.inv()
for X,Y in ((A,B),(B,C),(C,A)):
    D=mid(X,Y)
    ck(eq((D-G).dot(Q*(D-G)),1))
    ck(eq((Y-X).dot(Q*(D-G)),0))
    ck(eq((X-G).dot(Q*(X-G)),4))
    Z=3*G-X-Y
    ck(col(Z,D,G))
ck(eq(s.sqrt((4*S).det()),4*s.sqrt(S.det())))
z=s.symbols('z'); roots=[X[0]+s.I*X[1] for X in (A,B,C)]
p=s.expand(s.prod(z-r for r in roots))
ck(eq(s.diff(p,z),3*(z*z-3)))
for f in (-s.sqrt(3),s.sqrt(3)):
    ck(eq(s.diff(p,z).subs(z,f),0))
    ck(eq(f*f,S[0,0]-S[1,1]))

# 290：同一个非平行四边形，两条不同中心的内切椭圆。
A,B,C,D=v(-1,-1),v(2,-1),v(s.Rational(1,2),1),v(-1,1)
M,N=mid(A,C),mid(B,D)
ck(M!=N);ck(same(M,v(-s.Rational(1,4),0)));ck(same(N,v(s.Rational(1,2),0)))
for U,L in [(v(0,0),s.eye(2)),(v(s.Rational(1,4),0),s.Matrix([[1,-s.Rational(3,4)],[0,1]]))]:
    S=L*L.T;Q=S.inv()
    ck(S.det()>0); ck(S[0,0]>0);ck(col(M,N,U))
    for normal,h,X,Y in [(v(0,-1),1,A,B),(v(4,3),5,B,C),(v(0,1),1,C,D),(v(-1,0),1,D,A)]:
        delta=h-normal.dot(U)
        ck(delta>0);ck(eq(delta**2,normal.dot(S*normal)))
        T=U+S*normal/delta
        ck(eq(normal.dot(T),h));ck(eq((T-U).dot(Q*(T-U)),1))
        ck(col(X,Y,T));ck((T-X).dot(T-Y)<=0)

# 123、124：同一非圆椭圆，极点极线与切点弦。
Q=s.diag(s.Rational(1,4),1); P=v(4,0); R=v(1,s.Rational(5,4))
ck(eq(P.dot(Q*R),1));ck(eq(R.dot(Q*P),1))
for T in (v(1,s.sqrt(3)/2),v(1,-s.sqrt(3)/2)):
    ck(eq(T.dot(Q*T),1));ck(eq(P.dot(Q*T),1));ck(eq(T.dot(Q*P),1))
    ck(eq((P-T).dot(Q*T),0))
ck(P.dot(Q*P)>1);ck(R.dot(Q*R)>1)
print(f'第53轮：{n}项精确断言通过；仅核验指定构型。')
