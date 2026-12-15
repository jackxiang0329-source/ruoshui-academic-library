"""第58轮：混合面积、等宽及外接圆多边形的精确回归。"""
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
def cross(a,b): return s.det(s.Matrix.hstack(a,b))
def area(P): return s.simplify(sum(cross(a,b) for a,b in zip(P,P[1:]+P[:1]))/2)
def hull(P):
    p=sorted(set(tuple(z) for z in P))
    def half(q):
        h=[]
        for z in q:
            while len(h)>=2 and cross(v(*h[-1])-v(*h[-2]),v(*z)-v(*h[-1]))<=0: h.pop()
            h.append(z)
        return h
    return [v(*z) for z in half(p)[:-1]+half(p[::-1])[:-1]]
def support_sum(P,Q):
    result=0
    for a,b in zip(P,P[1:]+P[:1]):
        d=b-a; normal=v(d[1],-d[0])
        result+=max(normal.dot(x) for x in Q)
    return result
# 166：非平行三角形、反射三角形、矩形，验证支撑和公式及多项式。
T=[v(0,0),v(1,0),v(0,1)]
U=[v(0,0),v(3,1),v(1,2)]
V=[v(0,0),v(3,0),v(3,2),v(0,2)]
for P,Q in [(T,[-x for x in T]),(T,U),(V,U),(V,T)]:
    m=support_sum(P,Q); ck(eq(m,support_sum(Q,P)))
    ck(eq(m,support_sum(P,[x+v(4,-3) for x in Q])))
    for t in (R(0),R(1,3),R(1),R(2)):
        H=hull([x+t*y for x,y in product(P,Q)])
        ck(eq(area(H),area(P)+t*m+t*t*area(Q)))
    ck(m*m>=4*area(P)*area(Q))
ck(eq(support_sum(T,[-x for x in T]),2))
# 167：矩形混合面积亏量。
a,b,c,d=s.symbols('a b c d',positive=True)
M=(a*d+b*c)/2
ck(eq(M*M-a*b*c*d,(a*d-b*c)**2/4))
ck(eq((a+c)*(b+d),a*b+2*M+c*d))
# 248、249：勒洛三角形的圆弧支撑点与相反顶点。
A,B,C=v(0,s.sqrt(3)),v(-1,0),v(1,0)
P=[A,B,C]
for i,O in enumerate(P):
    E,F=P[(i+1)%3],P[(i+2)%3]
    ck(eq((E-O).dot(E-O),4)); ck(eq((F-O).dot(F-O),4))
    for a in (R(0),R(1,4),R(1,2),R(3,4),R(1)):
        # 归一化的正锥组合覆盖弧法向；使用精确根式。
        u=a*(E-O)+(1-a)*(F-O); u=u/s.sqrt(u.dot(u))
        X=O+2*u
        ck(eq((X-O).dot(X-O),4)); ck(eq((X-O).dot(u),2))
        for Y in (E,F): ck(s.simplify(4-(X-Y).dot(X-Y))>=0)
T0=v(0,s.sqrt(3)-2)
ck(eq((A-T0).dot(A-T0),4)); ck(eq(2*(s.pi-s.sqrt(3)),s.sqrt(3)+3*(2*s.pi/3-s.sqrt(3))))
ck(2*(s.pi-s.sqrt(3))<s.pi)
# 170：同圆正六边形及非正六边形。
def polygon(deg): return [v(s.cos(s.pi*k/180),s.sin(s.pi*k/180)) for k in deg]
P=polygon([0,60,120,180,240,300]); Q=polygon([0,30,90,150,210,270])
for X in P+Q: ck(eq(X.dot(X),1))
ck(eq(area(P),3*s.sqrt(3)/2)); ck(eq(area(Q),s.sqrt(3)+R(3,4)))
ck(s.simplify(area(P)-area(Q))>0)
print(f'第58轮：{n}项精确断言通过；仅核验指定构型及符号恒等式。')
