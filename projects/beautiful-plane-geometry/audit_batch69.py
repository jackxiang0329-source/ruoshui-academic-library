"""第69轮：凯西公切线、阿波罗尼斯正交圆与相切方程的精确回归。"""
import sympy as s
from itertools import combinations
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def eq(a,b): return s.simplify(a-b)==0
def v(x,y): return s.Matrix([x,y])
def norm(a): return s.expand(a.dot(a))
# 101: exact tangent feet and Casey identity for unequal radii.
P=[v(1,0),v(0,1),v(-1,0),v(0,-1)]
r=[1,2,1,2]; C=[(5-a)*p for a,p in zip(r,P)]
t={}
for i,j in combinations(range(4),2):
    d=C[j]-C[i]; q=r[i]-r[j]; L=norm(d)
    t[i,j]=s.sqrt(L-q*q)
    ck(L>(r[i]+r[j])**2)
    ck(eq(t[i,j]**2,(5-r[i])*(5-r[j])*norm(P[i]-P[j])))
    for sign in (-1,1):
        N=(q*d+sign*t[i,j]*v(-d[1],d[0]))/L
        A=C[i]+r[i]*N; B=C[j]+r[j]*N
        ck(eq(norm(N),1));ck(eq(norm(A-C[i]),r[i]**2));ck(eq(norm(B-C[j]),r[j]**2))
        ck(eq(N.dot(B-A),0));ck(eq(norm(B-A),t[i,j]**2))
ck(eq(t[0,2]*t[1,3],t[0,1]*t[2,3]+t[0,3]*t[1,2]))
# 107: orthogonality for different ratios, including reciprocal and k=1.
for k in (R(1,3),R(1,2),R(2),R(3)):
    h=(1+k*k)/(k*k-1); a=2*k/abs(1-k*k)
    for b in (R(-3,4),R(0),R(3,4),R(2)):
        c=s.sqrt(1+b*b); D=h*h+b*b
        ck(eq(D,a*a+c*c));ck(s.simplify(D-(a-c)**2)>0);ck(s.simplify((a+c)**2-D)>0)
for y in (R(-3,4),R(0),R(3,4)):
    for sign in (-1,1):
        T=v(0,y+sign*s.sqrt(1+y*y)); V=v(0,y)
        ck(eq(norm(T-V),1+y*y));ck(eq((T-V).dot(v(1,0)),0))
for T in (v(R(3,5),R(4,5)),v(R(3,5),-R(4,5))):
    ck(eq(norm(T),1));ck(eq(norm(T-v(R(5,3),0)),R(16,9)));ck(eq(T.dot(T-v(R(5,3),0)),0))
# 226: linear case, positive root; verify original tangencies.
C=[v(0,0),v(3,4),v(0,6)]; r=[4,1,4]
U=v(R(8,3),3); V=v(1,0); rho=R(1,24); X=U+rho*V
ck(eq(norm(V)-1,0));ck(eq(2*(U.dot(V)-r[0]),-R(8,3)));ck(eq(norm(U)-r[0]**2,R(1,9)))
ck(X==v(R(65,24),3));ck(rho>0)
for A,a in zip(C,r): ck(eq(norm(X-A),(rho+a)**2))
print(f'第69轮：{n}项精确断言通过；仅核验指定构型。')
