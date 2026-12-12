"""第56轮：等周不等式、傅里叶余项与椭圆极值构型的精确回归。"""
import sympy as s
from itertools import product
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def eq(a,b): return s.simplify(a-b)==0
def v(x,y): return s.Matrix([x,y])
def area(pts):
    return s.simplify(sum(s.det(s.Matrix.hstack(p,q)) for p,q in zip(pts,pts[1:]+pts[:1]))/2)
def edgesq(pts):
    return s.simplify(sum((q-p).dot(q-p) for p,q in zip(pts,pts[1:]+pts[:1])))
# 162：同周长圆和正方形的精确面积。
ck(eq(4*s.pi/2,2*s.pi)); ck(eq((s.pi/2)**2,s.pi**2/4))
ck(s.pi-s.pi**2/4>0); ck(eq((2*s.pi)**2-4*s.pi*s.pi,0))
# 257：两个四边形的边长平方和相同，且检验离散傅里叶余项。
for w,h,S,deficit in [(R(13,5),R(13,5),R(169,25),0),(R(17,5),R(7,5),R(119,25),8)]:
    pts=[v(-w/2,-h/2),v(w/2,-h/2),v(w/2,h/2),v(-w/2,h/2)]
    ck(eq(area(pts),S)); ck(eq(edgesq(pts),R(676,25)))
    ck(eq(edgesq(pts)-4*area(pts),deficit))
    z=[p[0]+s.I*p[1] for p in pts]
    c=[s.expand(sum(z[j]*s.I**(-j*k) for j in range(4))/4) for k in range(4)]
    ck(eq(sum(s.Abs(t)**2 for t in c)*4,sum(s.Abs(t)**2 for t in z)))
    rhs=16*sum(s.Abs(c[k])**2*s.sin(s.pi*k/4)**2*(1-s.cot(s.pi*k/4)) for k in (2,3))
    ck(eq(rhs,deficit))
    err=sum(s.Abs(z[j]-c[0]-c[1]*s.I**j)**2 for j in range(4))
    ck(eq(err,4*sum(s.Abs(c[k])**2 for k in (2,3))))
    ck(eq(deficit,4*err))
# 验证若干 n 的 Fourier 频率系数下界（一般结论另由正文证明）。
for N in (3,4,6,8,12):
    t=s.pi/N
    for k in range(2,N):
        coeff=s.simplify(s.sin(k*t)*s.sin((k-1)*t)/s.sin(t))
        ck(s.simplify(coeff-s.sin(2*t))>=0)
        if k in (2,N-1): ck(eq(coeff,s.sin(2*t)))
# 169：单位圆与椭圆的仿射极值实例。
pts=[v(0,1),v(-s.sqrt(3)/2,-R(1,2)),v(s.sqrt(3)/2,-R(1,2))]
L=s.diag(3,2); Q=s.diag(R(1,9),R(1,4)); images=[L*p for p in pts]
for p,x in zip(pts,images):
    ck(eq(p.dot(p),1)); ck(eq(x.dot(Q*x),1))
ck(eq(edgesq(pts),9)); ck(eq(area(pts),3*s.sqrt(3)/4))
ck(eq(area(images),L.det()*area(pts))); ck(eq(area(images),9*s.sqrt(3)/2))
# 171：轴向及 45 度方向，验证精确固定方向界和达到构型。
for e,f,p,q,S in [(v(1,0),v(0,1),3/s.sqrt(2),s.sqrt(2),12),
                  (v(1,1)/s.sqrt(2),v(-1,1)/s.sqrt(2),s.sqrt(2),s.sqrt(2),8)]:
    A=e.dot(Q*e); B=f.dot(Q*f); C=e.dot(Q*f)
    ck(eq(e.dot(e),1)); ck(eq(f.dot(f),1)); ck(eq(e.dot(f),0))
    ck(eq(A*B-C*C,Q.det())); ck(eq(A*p*p,B*q*q))
    ck(eq(A*p*p+B*q*q+2*s.Abs(C)*p*q,1))
    ck(eq(4*p*q,2/(s.sqrt(A*B)+s.Abs(C)))); ck(eq(4*p*q,S))
    for i,j in product((-1,1),repeat=2):
        x=i*p*e+j*q*f; ck(x.dot(Q*x)<=1)
    ck(eq(s.sqrt(A*B)+s.Abs(C),R(2,S)))
print(f'第56轮：{n}项精确断言通过；只核验指定构型及有限频率样例。')
