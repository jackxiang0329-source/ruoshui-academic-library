"""第70轮：重曲率、零曲率及等腰等动力点的精确回归。"""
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
def row(u,r):
    b=1/r
    return s.Matrix([b,b*u[0],b*u[1],b*(norm(u)-r*r)])
def B(a,b): return a[1]*b[1]+a[2]*b[2]-(a[0]*b[3]+a[3]*b[0])/2
def check_config(C,r):
    rows=[row(u,q) for u,q in zip(C,r)]
    for i,j in combinations(range(4),2):
        ck(eq(norm(C[i]-C[j]),(r[i]+r[j])**2));ck(eq(B(rows[i],rows[j]),-1))
    for a in rows: ck(eq(B(a,a),1))
    b=[1/q for q in r];ck(eq(sum(b)**2,2*sum(x*x for x in b)))
    return rows
# 042/294: equal curvature but different centers.
C=[v(-1,0),v(1,0),v(0,0),v(0,R(4,3))];r=[R(1),R(1),R(-2),R(2,3)]
a=check_config(C,r)
q=2*sum(a[:3],s.zeros(4,1))-a[3]
ck(q==row(v(0,-R(4,3)),R(2,3)));ck(q[0]==a[3][0]);ck(q!=a[3])
check_config(C[:3]+[v(0,-R(4,3))],r)
ck(2*sum(a[:3],s.zeros(4,1))-q==a[3])
# 294: a straight line is the replacement of the small circle.
C=[v(-1,1),v(1,1),v(0,R(1,4)),v(0,R(7,12))];r=[R(1),R(1),R(1,4),R(1,12)]
a=check_config(C,r);q=2*sum(a[:3],s.zeros(4,1))-a[3]
ck(q==s.Matrix([0,0,-1,0]));ck(eq(B(q,q),1))
for i in range(3): ck(eq(B(q,a[i]),-1));ck(eq(-C[i][1],-r[i]))
ck(2*sum(a[:3],s.zeros(4,1))-q==a[3])
# 196: discriminant identity, finite roots and inversion in isosceles cases.
u,h,y=s.symbols('u h y',positive=True)
f=4*u*u*(y-h)**2-(h*h+u*u)*(y*y+u*u)
ck(eq(s.discriminant(f,y),12*u*u*(h*h+u*u)**2))
for u,h in [(R(1),R(2)),(R(1),R(1)),(R(2),R(1)),(R(3),R(4)),(R(1),s.sqrt(3))]:
    A=v(0,h);B0=v(-u,0);C0=v(u,0);o=(h*h-u*u)/(2*h);rad=(h*h+u*u)/(2*h)
    f=4*u*u*(y-h)**2-(h*h+u*u)*(y*y+u*u)
    # use a real unrestricted coordinate, not the positive symbol y
    z=s.Symbol('z',real=True);roots=s.solve(f.subs(y,z),z)
    if eq(h*h,3*u*u): ck(len(roots)==1);ck(eq(roots[0],o))
    else:
        ck(len(roots)==2);ck(eq((roots[0]-o)*(roots[1]-o),rad*rad));ck(s.simplify((roots[0]-o)**2-rad*rad)*s.simplify((roots[1]-o)**2-rad*rad)<0)
    for t in roots:
        P=v(0,t);ck(eq(norm(P-B0),norm(P-C0)));ck(eq(4*u*u*norm(P-A),(h*h+u*u)*norm(P-B0)))
print(f'第70轮：{n}项精确断言通过；仅核验指定构型。')
