"""Independent symbolic and numerical regressions for the lower-volume question bank."""
from pathlib import Path
from math import log, sqrt, fsum
import sympy as s

bank = [line.split('|') for line in Path(__file__).with_name('problems.txt').read_text().splitlines()
        if line.strip() and not line.startswith('#')]
keys={(int(c),t):k for c,t,d,topic,q,k,a in bank[:25]}
Q=s.Rational
x,y,z,t,u,a,p=s.symbols('x y z t u a p',real=True)
checks=0
def check(ok):
    global checks
    if not ok:
        raise AssertionError(f'Failed regression {checks+1}')
    checks+=1
def eq(a,b): check(s.simplify(a-b)==0)

# Chapter 8: find the closest points from two linear orthogonality equations.
d=s.Matrix([2-t,u-2*t,2*u-1])
w=s.solve([d.dot(s.Matrix([1,2,0])),d.dot(s.Matrix([0,1,2]))],[t,u])
eq(d.subs(w).dot(d.subs(w)),Q(7,3))
eq((x+Q(1,2))**2+(y+Q(1,2))**2-Q(3,2),x*x+y*y+x+y-1)
for P in [(Q(2,3),-Q(4,3),Q(11,3)),(2,0,1)]:
    eq(sum(P),3)
    eq(sum((P[i]-c)**2 for i,c in enumerate((1,-1,2))),3)
eq(s.diff((x+t*a)*(y+t*p),t,2),2*a*p)

# Chapter 9: derive axis difference quotients from the printed expressions.
v=s.symbols('v',real=True,nonzero=True)
h=s.symbols('h',real=True)
eq(s.limit((v**3*h/(v**2+h**2))/h,h,0),v)
eq(s.limit((h**3*v/(h*h+v*v))/h,h,0),0)
check(((x+y)**2+x**3).subs({x:-Q(1,10),y:Q(1,10)})<0)
eq((t*t/s.sqrt(2*t*t)/s.sqrt(2*t*t)).subs(t,Q(1,3)),Q(1,2))
g=y*(1-y*y)
check(set(s.solve(s.diff(g,y),y))=={-1/s.sqrt(3),1/s.sqrt(3)})
eq(g.subs(y,1/s.sqrt(3)),2/(3*s.sqrt(3)))
eq(x**4+y**4-4*a*x*y,(x*x-y*y)**2+2*(x*y-a)**2-2*a*a)

# Chapter 10: use independent integration orders/coordinate systems.
eq(s.integrate(2*x*s.sqrt(1-(x-1)**2),(x,0,2)),s.pi)
amax=(s.sqrt(17)-1)/2
eq(4-amax**2,amax)
area1=s.integrate(x,(x,0,amax))+s.integrate(4-x*x,(x,amax,2))
area2=s.integrate(s.sqrt(4-y)-y,(y,0,amax))
eq(area1,area2)
# Unit ball: spherical-coordinate product, independent of the printed slice solution.
phi,theta,r=s.symbols('phi theta r',real=True)
eq(s.integrate(r**6,(r,0,1))*s.integrate(s.sin(phi)**5,(phi,0,s.pi))*
   s.integrate(s.cos(theta)**2*s.sin(theta)**2,(theta,0,2*s.pi)),4*s.pi/105)
eq(s.integrate(2*s.pi*r**3,(r,0,s.sqrt(a/s.pi))),a*a/(2*s.pi))

# Chapter 11: parameterize curves/surfaces independently of the cited shortcuts.
for radius in (1,2):
    X,Y=radius*s.cos(t),radius*s.sin(t)
    expr=(-Y*s.diff(X,t)+X*s.diff(Y,t))/(X*X+Y*Y)
    eq(s.integrate(s.trigsimp(expr),(t,0,2*s.pi)),2*s.pi)
F=s.Matrix([r*s.cos(t),r*s.sin(t),r*r])
eq(s.integrate(s.simplify(F.dot(F.diff(r).cross(F.diff(t)))),(r,0,1),(t,0,2*s.pi)),-s.pi/2)
ball=s.Matrix([s.sin(phi)*s.cos(theta),s.sin(phi)*s.sin(theta),s.cos(phi)])
normal=s.simplify(ball.diff(phi).cross(ball.diff(theta)))
field=s.Matrix([ball[0],ball[1],ball[2]**2])
eq(s.integrate(s.trigsimp(field.dot(normal)),(phi,0,s.pi/2),(theta,0,2*s.pi)),11*s.pi/6)
b=s.symbols('b')
P=a*y+x*x+2*x*y
K=b*x+y*y+x*x
eq(s.integrate(P.subs(y,0),(x,0,1))+s.integrate(K.subs(x,1),(y,0,1))-
   s.integrate(P.subs(y,1),(x,0,1))-s.integrate(K.subs(x,0),(y,0,1)),b-a)

# Chapter 12: concrete convergent sums and tail comparisons.
n=s.symbols('n',positive=True,integer=True)
eq(s.limit((n+2)/(n+1),n,s.oo),1)
for N in range(1,65):
    SN=fsum((-1)**(i-1)/i for i in range(1,N+1))
    check(0<(-1)**N*(log(2)-SN)<1/(N+1))
for x0 in [-1,-.7,.2,.7,1]:
    terms=fsum(x0**i/(i*(i+1)) for i in range(1,12001))
    closed=1 if x0==1 else 1+(1/x0-1)*log(1-x0)
    check(abs(terms-closed)<1/12000)
for power in (3,4,6):
    # Finite tail plus bounded omitted tail; compare to the asymptotic constant.
    N,K=500,10**5
    numerical=fsum((1/(sqrt(i+1)+sqrt(i)))**power for i in range(N+1,K+1))
    q=power/2
    asym=2**(-power)*N**(1-q)/(q-1)
    top=2**(-power)*K**(1-q)/(q-1)
    check(numerical<=asym<=1.01*(numerical+top))
expected={8:('B','错误。'),9:('C','错误。'),10:('D','正确。'),11:('A','正确。'),12:('B','错误。')}
for c,(one,two) in expected.items():
    check(keys[c,'XZ']==one)
    check(keys[c,'PD']==two)
print(f'{checks} 项独立符号、数值及客观题键检查通过。')

# Batch 2: independent algebra, geometry, integration and endpoint checks.
previous=checks
updated = {c[0]:c[1:] for c in bank[25:]}

U=s.Matrix([1,2,-1]); AP=s.Matrix([-1,1,1])
check(U.cross(AP)==s.Matrix([3,0,3]))
for tv in [-3,-1,0,2]:
    v=s.Matrix([1,0,1])+tv*U
    eq(v[0]+v[2],2)
volume=s.det(s.Matrix([[1,1,0],[0,1,1],[t,2,1]]))
eq(volume,t-1)
check(set(s.solve(volume**2-4,t))=={-1,3})
check(not s.solve([x, y, z, z-y-1],[x,y,z]))
P=s.Matrix([3,-1,4]); A=s.Matrix([1,0,2]); U=s.Matrix([2,1,-2])
P1=s.Matrix([-Q(13,9),Q(7,9),Q(4,9)])
check((P-P1).dot(U)==0 and (P+P1-2*A).cross(U)==s.zeros(3,1))
eq((P-P1).dot(P-P1),Q(320,9))
for gs in [(-2,1,3),(2,-5,1,7)]:
    avg=Q(sum(gs),len(gs))
    eq(sum((s.Integer(g)-t)**2 for g in gs),sum((g-avg)**2 for g in gs)+len(gs)*(t-avg)**2)

# Implicit derivative: solve the second-order Taylor jet in two independent increments.
h,k=s.symbols('h k')
A1,B1,C1,D1,E1=s.symbols('A1 B1 C1 D1 E1')
jet=A1*h+B1*k+C1*h*h+D1*h*k+E1*k*k
res=s.Poly(s.expand((2+h)*(1+jet+jet*jet/2)+k*jet-2),h,k)
coeff=s.solve([res.coeff_monomial(h**i*k**j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))],[A1,B1,C1,D1,E1],dict=True)[0]
eq(coeff[D1],Q(1,4))
M=s.symbols('M',real=True,nonzero=True)
eq(s.limit((x*x*y/(x**4+y*y)).subs(y,M*x),x,0),0)
eq((x*x*y/(x**4+y*y)).subs(y,x*x),Q(1,2))
vec=s.Matrix([3,-4]); grad=s.Matrix([4,3])
eq(vec.dot(grad),0)
fn=x**3+y**3-3*x*y
check(set(s.solve([s.diff(fn,x),s.diff(fn,y)],[x,y],dict=False)).issuperset({(0,0),(1,1)}))
eq(s.hessian(fn,(x,y)).det().subs({x:1,y:1}),27)
eq(s.limit(s.atan(s.sqrt(2)*x)/x,x,0),s.sqrt(2))

# Integration: alternative parameterizations, symmetry and exact formulas.
J=s.Matrix([(x+y)/2,(x-y)/2]).jacobian((x,y))
eq(abs(J.det()),Q(1,2))
eq(s.integrate(s.exp(x),(x,-s.log(2),s.log(2))),Q(3,2))
# Horizontal slicing: at height z the radius squared is min(z,2-z).
eq(s.pi*(s.integrate(z,(z,0,1))+s.integrate(2-z,(z,1,2))),s.pi)
eps=s.symbols('eps',positive=True)
eq(s.integrate(s.integrate(1,(x,0,eps)),(y,0,eps)),eps**2)
ang=s.symbols('ang',real=True)
eq(s.integrate(1-s.sin(ang),(ang,0,s.pi/2)),s.pi/2-1)
eq(s.integrate((4-(1+s.sin(ang))**2)/2,(ang,0,s.pi/2)),5*s.pi/8-1)
for m in (0,1,3):
    eq(s.integrate(s.integrate(s.integrate((x+y+z)**m,(z,0,1-x-y)),(y,0,1-x)),(x,0,1)),Q(1,2*(m+3)))
    L=2**(-Q(1,m+3))
    eq(L**(m+3),Q(1,2))

X=s.Matrix([s.cos(t),s.sin(t),2*t])
eq(s.integrate(X[2]*s.sqrt(s.trigsimp(X.diff(t).dot(X.diff(t)))),(t,0,2*s.pi)),4*s.sqrt(5)*s.pi**2)
# Independent circulation on the tilted circle: (v,w) orthonormal with v×w=n.
v=s.Matrix([2,-1,0])/s.sqrt(5); nn=s.Matrix([1,2,2])/3; w=nn.cross(v)
C=s.sqrt(3)*(v*s.cos(t)+w*s.sin(t))
eq(s.integrate(s.simplify(s.Matrix([-C[1],C[0],C[2]]).dot(C.diff(t))),(t,0,2*s.pi)),4*s.pi)
eq(s.integrate(-s.sin(t),(t,0,s.pi)),-2)
eq(s.integrate(x-x**Q(3,2),(x,0,1)),Q(1,10))
testw=x*(1-x)*y*(1-y)
testP,testQ=x*x*y,x*y*y
expr=s.diff(testP*testw,x)+s.diff(testQ*testw,y)
eq(s.integrate(expr,(x,0,1),(y,0,1)),0)

geom=x/(1-x)
eq((1-x)**3*x*s.diff(x*s.diff(geom,x),x),x+x*x)
eq((-1+s.pi)/2,(s.pi-1)/2)
for j in range(2,18):
    q1=j//2
    seq=[1/k**2 for k in range(q1+1,j+1)]
    check(j/(j*j)<=2*sum(seq)+1e-12)
for j in (1,2,5):
    eq(2/s.pi*s.integrate(x*x*s.cos(j*x),(x,0,s.pi)),4*Q((-1)**j,j*j))
rs=[Q(1,6),Q(3,4),Q(99,100)]
from itertools import accumulate
finite=[Q((-1)**j,j+1) for j in range(16)]
skip=list(accumulate(finite))
for rr in rs:
    eq(sum(v*rr**i for i,v in enumerate(finite)),
       (1-rr)*sum(v*rr**i for i,v in enumerate(skip[:-1]))+skip[-1]*rr**(len(finite)-1))

for c,(opt,verdict) in {8:('A','错误。'),9:('C','正确。'),10:('D','正确。'),
                         11:('B','错误。'),12:('A','正确。')}.items():
    check(updated[f'{c}-XZ002'][5]==opt)
    check(updated[f'{c}-PD002'][5]==verdict)
print(f'第二批另通过 {checks-previous} 项独立回归；两批累计 {checks} 项。')


# Batch 3: independent regressions and printed answer-key order.
previous=checks
batch3={c[0]:c[1:] for c in bank if len(c)==8 and c[0].endswith('003')}
assert len(batch3)==25

A=s.Matrix([1,2,2]); B=s.Matrix([2,1,2])
eq(A.dot(B)**2/(A.dot(A)*B.dot(B)),Q(64,81))
la,be,mu=s.symbols('la be mu',real=True)
eq((2*x+la*y+(2+be)*z-mu).subs({x:Q(1,2)-z,y:Q(1,2)}),be*z+1+la/2-mu)
for zz in (s.Integer(-1),s.Integer(1)):
    eq(zz**2,1)
rho=s.symbols('rho',nonnegative=True)
eq((rho*rho+z*z+3)**2-16*rho*rho,
   ((rho-2)**2+z*z-1)*((rho+2)**2+z*z-1))
check(s.expand((rho+2)**2+z*z-1).is_positive)
check(set(s.solve(((rho-2)**2+z*z-1).subs(z,Q(1,2)),rho))=={2-s.sqrt(3)/2,2+s.sqrt(3)/2})
U=s.Matrix([2,1,0]);V=s.Matrix([0,1,3]);M=s.Matrix([1,2,2])/3
Up=U-M*(U.dot(M));Vp=V-M*(V.dot(M))
eq(Up.cross(Vp).dot(M),U.cross(V).dot(M))
eq(Up.cross(Vp).dot(Up.cross(Vp)),U.cross(V).dot(M)**2)

fn=x**3-3*x*y*y
eq(x*x*s.diff(fn,x,2)+2*x*y*s.diff(fn,x,y)+y*y*s.diff(fn,y,2),6*fn)
g=s.Matrix([s.diff(x*s.exp(y)+y*z+z*z,w) for w in (x,y,z)]).subs({x:1,y:0,z:s.sqrt(2)})
check(g==s.Matrix([1,1+s.sqrt(2),2*s.sqrt(2)]))
eq(s.limit(y*y/y,y,0,dir='-'),0)
eq(s.limit(s.diff(y*y,y),y,0,dir='-'),0)
F=(x-1)**2+(y-2)**2
eq(F.subs({x:Q(1,2),y:Q(3,2)}),Q(1,2))
eq(F.subs({x:2,y:0}),5)
eq(F.subs({x:0,y:0}),5)
eq(s.diff(F.subs(y,2-x),x).subs(x,Q(1,2)),0)
eq(s.limit((s.exp(-t)-1+t)/t**2,t,0),Q(1,2))
for tt in [Q(1,10),Q(1,2),1,5]:
    r0=s.exp(-tt)-1+tt
    check(0<r0<tt**2/2)

J=s.diag(2,3,1)
eq(J.det()*s.integrate(s.pi*(1-z*z),(z,-1,1)),8*s.pi)
# Cylinder derivation independent of the printed spherical solution.
root=1/s.sqrt(2)
eq(2*s.pi*s.integrate(rho*(s.sqrt(1-rho*rho)-rho),(rho,0,root)),s.pi*(2-s.sqrt(2))/3)
eq(s.integrate(1+x,(x,0,1)),s.integrate(2-x,(x,0,1)))
check((1+x).subs(x,0)!=(2-x).subs(x,0))
# Split the unit square at y=1-x without subtracting from the full box.
for i,target in [(1,Q(5,6)),(2,Q(3,8))]:
    val=s.integrate(s.integrate((x+y)**i/i,(y,0,1-x))+s.integrate(Q(1,i),(y,1-x,1)),(x,0,1))
    eq(val,target)
mass=s.integrate(s.integrate(y,(x,0,1-y)),(y,0,1))
eq(mass,Q(1,6))
eq(s.integrate(s.integrate(x*y,(x,0,1-y)),(y,0,1))/mass,Q(1,4))
eq(s.integrate(s.integrate(y*y,(x,0,1-y)),(y,0,1))/mass,Q(1,2))

# Parametric cross products, rather than scalar projection formulas.
X=s.Matrix([2*x,y,4*x*x+y*y]); N=X.diff(y).cross(X.diff(x))
field=s.Matrix([X[0],X[1],1])
moment=field.dot(N)
eq(s.integrate(s.integrate(moment.subs({x:rho*s.cos(t),y:rho*s.sin(t)})*rho,(rho,0,1)),(t,0,2*s.pi)),3*s.pi)
Y=s.Matrix([x,y,x+y]); normal=Y.diff(x).cross(Y.diff(y))
eq(normal.dot(normal),3)
eq(normal.dot(s.Matrix([1,0,1])),0)
h=s.symbols('h',real=True)
C=s.Matrix([s.sqrt(1-z*z)*s.cos(t),s.sqrt(1-z*z)*s.sin(t),z])
N=C.diff(t).cross(C.diff(z)).applyfunc(s.simplify)
check(N==C)
flux=s.integrate(s.simplify(N.dot(s.Matrix([C[0],C[1],-z]))),(t,0,2*s.pi),(z,h,1))
eq(flux,2*s.pi*(Q(1,3)-h+Q(2,3)*h**3))
check([v for v in s.solve(flux,h) if -1<v and v<1]==[(-1+s.sqrt(3))/2])
f1=s.Function('g')
graph=s.Matrix([rho*s.cos(t),rho*s.sin(t),f1(rho)])
normal=graph.diff(rho).cross(graph.diff(t))
eq(normal.dot(normal),rho*rho*(1+s.diff(f1(rho),rho)**2))

a0=s.symbols('j',nonnegative=True,integer=True)
eq(2*s.integrate(t**a0*(1-2*t),(t,0,Q(1,2))),2**(-a0)/((a0+1)*(a0+2)))
for j in (2,3,5):
    f=s.sin(t)**3
    eq(s.integrate(f*s.sin(j*t),(t,-s.pi,s.pi)).subs({},simultaneous=True),
       {2:0,3:-s.pi/4,5:0}[j])
low=sum(Q((-1)**j,2**(2*j+1)*s.factorial(j)*(2*j+1)) for j in range(4))
high=low+Q(1,2**9*s.factorial(4)*9)
check(high-low==Q(1,110592)<Q(1,100000))
check(float(low)<float(s.sqrt(s.pi)/2*s.erf(Q(1,2)))<float(high))
for mm in (2,3,4,5):
    for k in range(mm-1):
        eq(s.limit(s.prod((n-j) for j in range(k))/n**k,n,s.oo),1)
    for nn0 in (2*mm,2*mm+1,100):
        check(s.prod(nn0-j for j in range(mm-1))/s.Integer(nn0)**mm >= Q(1,2**(mm-1)*nn0))
expected3={8:('C','错误。'),9:('A','错误。'),10:('B','错误。'),11:('D','正确。'),12:('D','正确。')}
for c,(opt,verdict) in expected3.items():
    check(batch3[f'{c}-XZ003'][5]==opt)
    check(batch3[f'{c}-PD003'][5]==verdict)
print(f'第三批另通过 {checks-previous} 项；累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 4: exact checks on alternate representations plus parameter tests.
before=checks
batch4={c[0]:c[1:] for c in bank[75:90]}
check(len(batch4)==15)
tn=s.symbols('tn',real=True)
r=s.Matrix([tn,tn**2,tn**3]); normal=s.Matrix([3,-3,1])
eq(r.diff(tn).dot(normal),3*(tn-1)**2)
eq(r.dot(normal)-1,(tn-1)**3)
for zz in (1,-1):
    PP=s.Matrix([1,1,zz])
    for A0 in [(0,0,0),(2,0,0),(0,2,0)]:
        q=PP-s.Matrix(A0)
        eq(q.dot(q),3)
u=s.Matrix([1,2,3]); v=s.Matrix([-4,-8,-12])
check(u.cross(v)==s.zeros(3,1))

G=x*x*y*y/(x*x+y*y)
eq(G.subs(y,x),x*x/2)
eq(G.subs(y,-x),x*x/2)
v=s.symbols('v',real=True,nonzero=True)
eq(s.limit((G/x).subs(y,v),x,0),0)
eq(s.limit((G/y).subs(x,v),y,0),0)
R=s.Matrix([s.cos(tn),s.sin(tn)])
eq(R.dot(R.diff(tn)),0)
for uu in [-1,1]:
    for vv in [-1,1]:
        pt=(uu/s.sqrt(2),-uu/s.sqrt(2),vv)
        eq(sum(ti*ti for ti in pt),2)
        eq(pt[0]*pt[2],uu*vv/s.sqrt(2))

# Compare two different solids whose slice areas agree.
area_a=s.pi*z; area_b=s.integrate(2*s.sqrt(s.pi*z)/2,(x,0,s.sqrt(s.pi*z)))
eq(s.integrate(z**3*(area_a-area_b),(z,0,1)),0)
eq(s.integrate(s.exp(y)*(y-y**4),(y,0,1)),25-9*s.E)
# Direct original order after putting x=u^2; verify the same number.
q=s.symbols('q',nonnegative=True)
eq(s.integrate(4*q**3*(s.exp(q)-s.exp(q**4)),(q,0,1)),25-9*s.E)
# Central inversion preserves the quadratic defining the ellipsoid.
ell=x*x/4+y*y/9+z*z
eq(ell.subs({x:-x,y:-y,z:-z},simultaneous=True),ell)
eq(s.det(-s.eye(3)),-1)

X=s.Matrix([s.cos(tn),s.sin(tn),z])
N=X.diff(tn).cross(X.diff(z))
eq(s.trigsimp(N.dot(N)),1)
eq(s.integrate(s.integrate(z+s.cos(tn)**2,(tn,0,2*s.pi)),(z,0,2)),6*s.pi)
C=s.Matrix([tn,tn**2,tn**3])
field=s.Matrix([y*z,x*z,2*x*y]).subs(dict(zip((x,y,z),C)),simultaneous=True)
eq(s.integrate(field.dot(C.diff(tn)),(tn,0,1)),Q(3,2))
eq(s.integrate(2,(z,0,1)),2)
eq(s.diff(x+x**3/3,x),1+x*x)
for a0,b0 in [(-2,0),(0,3),(-1,2)]:
    eq(s.integrate(1+x*x,(x,a0,b0)),b0-a0+Q(b0**3-a0**3,3))

eq(s.series(s.log(1+x)/(1+x),x,0,5).removeO().coeff(x,4),-Q(25,12))
eq(s.limit((-1)**(2*n)/n,n,s.oo),0)
eq(s.limit(s.log(n)/n**Q(1,4),n,s.oo),0)
for pp in (-3,-1,Q(-1,3),0,Q(1,3),1,2):
    d=tn**pp+s.log(tn)
    eq(tn*s.diff(d,tn),pp*tn**pp+1)
    check(s.limit(d,tn,s.oo)==s.oo)
    check(s.diff(d,tn).subs(tn,64)>0)
for k,key in {'8-XZ004':'D','8-PD004':'正确。','9-XZ004':'B','9-PD004':'正确。','10-PD004':'正确。','12-XZ004':'A'}.items():
    check(batch4[k][5]==key)
print(f'第四批另通过 {checks-before} 项独立回归，四批累计 {checks} 项。')


# Batch 5: independent calculations and answer keys for the 15 new problems.
previous = checks
b5 = {row[0]:row[-2] for row in bank[90:105]}
check(len(b5)==15 and all(key.endswith(('004','005')) for key in b5))
q=t if isinstance(t,s.Symbol) else s.symbols('rt',real=True)
roots=s.solve((1+q)**2+4*q*q-5,q)
eq((roots[1]-roots[0])**2*6,Q(504,25))
for eps5 in (-1,1):
    normal=s.Matrix([1,eps5*s.sqrt(3),0])
    C=s.Matrix([Q(1,2),eps5*s.sqrt(3)/2,0])
    eq(C.dot(C),1)
    eq(C.dot(normal),2)
    check(C.cross(normal)==s.zeros(3,1))
wx,wy,wz=s.symbols('wx wy wz',real=True)
A=s.Matrix([wx/(1-wz),0,0]); B=s.Matrix([0,wy/wz,1])
check(((1-wz)*A+wz*B).applyfunc(s.simplify)==s.Matrix([wx,wy,wz]))
for zz in (0,1):
    A1,B1=s.Matrix([3,0,0]),s.Matrix([0,2,1])
    check((1-zz)*A1+zz*B1 == (A1 if zz==0 else B1))

tt=s.symbols('tt',real=True)
poly=2*(s.exp(tt)-1)-s.sin(2*tt)+Q(3,2)*(s.exp(tt)-1)**2+4*(s.exp(tt)-1)*s.sin(2*tt)-s.sin(2*tt)**2
eq(s.diff(poly,tt,2).subs(tt,0),13)
eq((x*x+y*y).subs(y,0),x*x)
check((x*x).subs(x,0)==0 and (x*x+y*y).subs({x:0,y:Q(1,10)})>0)
alpha=s.symbols('alpha',positive=True)
G=s.exp(x+y)+alpha*s.exp(x-y)-2*x
p0={x:-s.log(alpha)/2,y:s.log(alpha)/2}
eq(G.subs(p0),2+s.log(alpha))
eq(s.diff(G,x).subs(p0),0)
eq(s.diff(G,y).subs(p0),0)
eq(s.hessian(G,(x,y)).det().subs(p0),4)
for v0 in (0,-2):
    check(s.limit(1+v0*s.exp(tt)-tt,tt,s.oo)==-s.oo)

eq(s.integrate(s.integrate(y,(y,0,x*(1-x))),(x,0,1)),Q(1,60))
# Independent cutting plane for the three pairwise inequalities: at each x,y the height is 1-max(x,y).
eq(2*s.integrate((1-x)*x,(x,0,Q(1,2)))+
   2*s.integrate((1-x)**2,(x,Q(1,2),1)),Q(1,4))
for ts in (Q(0),Q(1,2),Q(3,4)):
    yzlim=s.sqrt(1-ts**2)
    eq(s.integrate(s.integrate(y*y,(z,-yzlim,yzlim)),(y,-yzlim,yzlim)),Q(4,3)*(1-ts**2)**2)
eq(s.integrate(4*(1-x*x),(x,-1,1)),Q(16,3))
eq(s.integrate(Q(4,3)*(1-x*x)**2,(x,-1,1)),Q(64,45))

# Direct boundary integration: coordinate-axis edges give zero; integrate along the slanted edge.
edge=s.Matrix([1-tt,tt])
eq(s.integrate(edge[0]**2*edge[1]+edge[0]*edge[1]**2,(tt,0,1)),Q(1,6))
eq(s.integrate(2*x*s.sqrt(1-x*x),(x,-1,1)),0)
eq(2*s.integrate(2*x*s.sqrt(1-x*x),(x,0,1)),Q(4,3))
h=s.symbols('h',positive=True)
# Example box with exact average divergence of the nonlinear field (x^3,y^3,z^3) at the origin.
example_faces=3*((h**3-(-h)**3)*(2*h)**2)
eq(example_faces/(2*h)**3,3*h*h)
eq(s.limit(example_faces/(2*h)**3,h,0),0)

vals=[Q(1,2),Q(-1,3),Q(1,4),Q(-1,5)]
p5=sum(v for v in vals if v>0); q5=-sum(v for v in vals if v<0)
eq(2*p5,sum(vals)+sum(abs(v) for v in vals))
eq(2*q5,sum(abs(v) for v in vals)-sum(vals))
for m in (1,2,5,9):
    eq(1/(1+Q(1,2)+Q(1,4))-sum(Q(1,2)**(3*j)-Q(1,2)**(3*j+1) for j in range(m)),Q(4,7)*Q(1,8)**m)
    block=[Q(1,m)]*m+[Q(-1,m)]*m
    eq(sum(block[:m]),1)
    eq(sum(block),0)
for k,key in {'9-PD005':'错误。','10-XZ004':'B','11-XZ004':'D','11-PD004':'错误。',
              '12-PD004':'正确。','12-XZ005':'C'}.items():
    check(b5[k]==key)
print(f'第五批另通过 {checks-previous} 项；五批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 6: exact checks for geometric branches, calculus, and readable answer keys.
before=checks
b6 = {row[0]:row[-2] for row in bank[105:120]}
check(len(b6)==15)
d1=s.Matrix([1,1,s.sqrt(2)]);d2=s.Matrix([1,-1,s.sqrt(2)])
eq(d1.dot(d2)/s.sqrt(d1.dot(d1)*d2.dot(d2)),Q(1,2))
hh=s.Matrix([2,6,2]); vmax=hh/s.sqrt(hh.dot(hh))
eq(vmax.dot(vmax),1)
eq(hh.dot(vmax),2*s.sqrt(11))
aa,bb,cc=s.symbols('aa bb cc',real=True)
eq(x*y-aa*x-bb*y-cc,(x-bb)*(y-aa)-(cc+aa*bb))
eq((aa*x+bb*y+cc).subs({x:bb,y:aa,cc:-aa*bb}),aa*bb)
for d in (s.Integer(-2),s.Integer(3)):
    uu=s.sqrt(abs(d)); vv=d/uu
    eq(uu*vv,d)

u,v=s.symbols('u v',real=True)
inv=s.Matrix([(u+v+u*v)/2,(u+v-u*v)/2]).jacobian([u,v]).subs({u:2,v:0})
eq(inv.det(),-1)
check(inv.inv()==s.Matrix([[Q(1,2),Q(3,2)],[Q(1,2),-Q(1,2)]]))
f0=x*x+y;g0=y*y
check(s.Matrix([s.diff(g0,v0) for v0 in (x,y)]).subs({x:0,y:0})==s.zeros(2,1))
check(s.Matrix([s.diff(f0,v0) for v0 in (x,y)]).subs({x:0,y:0})!=s.zeros(2,1))
eq((x*x+y*y+2*aa*(x+y))-((x+y+aa)**2-aa*aa-2),2*(1-x*y))
for av in (-4,-2,-1,0,1,2,4):
    cands = [-2,2]+([-av] if abs(av)>=2 else [])
    fn=lambda value:value**2+2*av*value-2
    eq(min(map(fn,cands)), -av*av-2 if abs(av)>=2 else 2-4*abs(av))

# Slice in z: for x+y≤1/4 use full height; then clip to zero at x+y=5/4.
l=s.symbols('l',real=True)
vol=s.integrate(l,(l,0,Q(1,4)))+s.integrate(l*(Q(5,4)-l),(l,Q(1,4),1))+s.integrate((2-l)*(Q(5,4)-l),(l,1,Q(5,4)))
eq(vol,Q(61,192))
r0,R0=s.symbols('r0 R0',positive=True)
eq(s.integrate(2*s.pi*r0,(r0,0,R0)),s.pi*R0**2)
for k in (0,1,2,4):
    mean=2/R0**2*s.integrate(r0**(k+1),(r0,0,R0))
    eq(s.diff(mean,R0),2*(R0**k-mean)/R0)
    check(s.diff(mean,R0).is_nonnegative)

eq(s.integrate(s.integrate(x+z,(z,0,x)),(x,0,1)),Q(1,2))
# Direct boundary parametrization, independent of Stokes.
t6=s.symbols('t6',real=True)
curve=s.Matrix([s.sqrt(2)*s.cos(t6),s.sin(t6),1])
F6=s.Matrix([curve[1],curve[0]**2,curve[0]*curve[1]])
eq(s.integrate(F6.dot(curve.diff(t6)),(t6,0,2*s.pi)),-s.sqrt(2)*s.pi)
U=s.Matrix([3,-1,2]); W=s.Matrix([-1,4,5]); shift=s.Matrix([1,2,3])
pt=s.Matrix([x,y,z])
FX=U.dot(pt-shift)*W
eq(sum(s.diff(a6,coord6) for a6,coord6 in zip(FX,pt)),U.dot(W))
for j in (1,2,5,50,100):
    term=Q(1,j)-s.log(1+Q(1,j))
    check(0<term<Q(1,j*(j+1)))
for N in (6,10,30):
    seq=[Q((-1)**j,j+1) for j in range(N)]
    alt=seq.copy()
    alt[0],alt[4],alt[5]=seq[4],seq[5],seq[0]
    eq(sum(seq),sum(alt))
    eq(sum(abs(a6) for a6 in seq),sum(abs(a6) for a6 in alt))
eq(s.integrate(x*s.sin(x),(x,-s.pi,s.pi)),2*s.pi)
eq(s.integrate((x-2*s.sin(x))**2,(x,-s.pi,s.pi)),2*s.pi**3/3-4*s.pi)
for k,key in {'8-XZ005':'A','9-PD006':'错误。','10-XZ005':'C','10-PD005':'错误。',
              '12-XZ006':'B','12-PD005':'正确。'}.items():
    check(b6[k]==key)
print(f'第六批另通过 {checks-before} 项；六批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 7: independent algebraic, quadrature and key regressions.
before=checks
b7={row[0]:row[6] for row in bank[120:135]}
U=s.Matrix([1,0,1]); V=s.Matrix([0,1,2])
r=lambda X: X*U+X**2*V
vertex=Q(-1,5)
for e in r(vertex)-s.Matrix([-Q(1,5),Q(1,25),-Q(3,25)]): eq(e,0)
eq((U+2*vertex*V).dot(V),0)
for e in r(vertex+t)+r(vertex-t)-2*r(vertex)-2*t**2*V: eq(e,0)
n1=s.Matrix([1,1,0]);n2=s.Matrix([1,0,1]);D=s.Matrix([x,y,z])
w1,w2=s.symbols('w1 w2')
eq(n1.cross(n2).dot(n1.cross(n2)),3)
check(s.solve(w1*n1-w2*n2,(w1,w2))=={w1:0,w2:0})
P0=s.Matrix([1,Q(2,3),0]);A=s.Matrix([0,0,1]);B=s.Matrix([3,2,2])
eq((P0-A).norm()+(P0-B).norm(),s.sqrt(22))
for v0 in [-2,0,Q(1,2)]:
    d1=s.sqrt(v0**2+1); d2=s.sqrt((v0-3)**2+4)
    g=s.sqrt(d1**2+y**2)+s.sqrt(d2**2+(2-y)**2)
    yi=2*d1/(d1+d2)
    eq(s.diff(g,y).subs(y,yi),0)
    check(s.diff(g,y,2).subs(y,yi).evalf()>0)
    eq(g.subs(y,yi)**2,4+(d1+d2)**2)
# Second-order implicit partials obtained directly from the analytic local branch.
br=(-(1+x)+s.sqrt((1+x)**2+4*(x+y)))/2
eq(br.subs({x:0,y:0}),0)
for ns,value in [((x,),1),((y,),1),((x,x),-4),((x,y),-3),((y,y),-2)]:
    eq(s.diff(br,*ns).subs({x:0,y:0}),value)
ah=2/(3*s.sqrt(3));g=(x**2-1)**2-4*ah*x
eq(s.diff(g,x)/4,(x+1/s.sqrt(3))**2*(x-2/s.sqrt(3)))
eq(s.diff(g,x,2).subs(x,-1/s.sqrt(3)),0)
check(s.diff(g,x,3).subs(x,-1/s.sqrt(3))!=0)
check(s.diff(g,x,2).subs(x,2/s.sqrt(3))>0)
rect=(x*x*y+x*y*y)/2
eq(s.diff(rect,x,y),x+y)
for u0,v0 in [(Q(1,3),Q(2,3)),(Q(1,2),1),(1,1)]:
    eq(s.integrate(x+y,(y,0,v0),(x,0,u0)),rect.subs({x:u0,y:v0}))
    eq(rect.subs({x:u0,y:v0}),u0*v0*(u0+v0)/2)
eq(s.integrate((x-y)**2,(y,0,2-x),(x,0,2)),Q(4,3))
eq(s.integrate(s.cos(t)**2-s.sin(t)**2,(t,0,2*s.pi)),0)
eq((x*x-y*y).subs({x:Q(1,2),y:0}),Q(1,4))
# Integrate in horizontal slices as an independent check.
# At z<=1/2 the full xy>=1 base is available; from 1/2 to 1
# two edge regions must be removed; past 1 the section is a square.
base=3-s.log(4)
edge=s.integrate(2-1/x,(x,Q(1,2),z))
for pow7,target in [(0,Q(11,6)),(1,Q(9,8))]:
    val=(s.integrate(z**pow7*base,(z,0,Q(1,2)))+
         s.integrate(z**pow7*(base-2*edge),(z,Q(1,2),1))+
         s.integrate(z**pow7*(2-z)**2,(z,1,2)))
    eq(val,target)
# Direct circle integration at the stated, larger contour.
for c0 in [0,2]:
    X=1+2*s.cos(t);Y=2*s.sin(t)
    numer=s.expand_trig((X-c0)*s.diff(Y,t)-Y*s.diff(X,t))
    denom=(X-c0)**2+Y**2
    eq(numer/denom, Q(1,2)+Q(3,2)/denom)
    xx=s.symbols('xx',real=True)
    eq(2*s.integrate(1/((5+4*(1-c0))+(5-4*(1-c0))*xx**2),(xx,-s.oo,s.oo)),2*s.pi/3)
R=s.Matrix([s.cos(t),s.sin(t),s.cos(t)+u])
N=R.diff(t).cross(R.diff(u))
eq(N.dot(s.Matrix([-R[0],-R[1],2*R[2]])),-1)
for h0 in [0,2]:
    rr=R.subs(u,h0)
    Fx=s.Matrix([-rr[1]*rr[2],rr[0]*rr[2],0])
    eq(s.integrate(Fx.dot(rr.diff(t)),(t,0,2*s.pi)),2*s.pi*h0)
c7=s.symbols('c7',real=True);p7=x*(1-x)*(x-Q(1,2))
eq(s.integrate((x-c7)**3*s.diff(p7,x)/3,(x,0,1)),(2*c7-1)/120)
for nn in range(1,9):
    af=(2/s.pi)*(s.integrate((s.pi/2-x)*s.cos(nn*x),(x,0,s.pi/2))+
        s.integrate((x-s.pi/2)*s.cos(nn*x),(x,s.pi/2,s.pi)))
    eq(af,8/(s.pi*nn**2) if nn%4==2 else 0)
eq(s.diff(s.log(s.log(x)),x),1/(x*s.log(x)))
check(s.diff(1/s.log(x),x).subs(x,2)<0)
for aa,bb in [(Q(-1,3),2),(Q(2,3),Q(-4,3)),(1,1),(0,-2)]:
    aa,bb=map(s.sympify,(aa,bb))
    eq(max(aa,bb),(aa+bb+abs(aa-bb))/2)
    eq(min(aa,bb),(aa+bb-abs(aa-bb))/2)
for ident,key in {'8-XZ006':'C','8-PD005':'正确。','9-XZ005':'B',
                  '10-PD006':'错误。','11-XZ005':'A','12-PD006':'错误。'}.items():
    check(b7[ident]==key)
print(f'第七批另通过 {checks-before} 项；七批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 8: independent checks in alternate coordinates and special cases.
before=checks
b8={row[0]:row[6] for row in bank[135:150]}
P=s.Matrix([2,0,0]);M=s.Matrix([Q(3,2),s.sqrt(3)*s.cos(t)/2,s.sqrt(3)*s.sin(t)/2])
eq(M.dot(M),3);eq(M.dot(M-P),0)
for fac in [-s.sqrt(6),s.sqrt(6)]:
    endpoint=M+fac*(M-P)/(M-P).norm()
    eq(endpoint.dot(endpoint),9)
for k8 in [-3-s.sqrt(10),-3+s.sqrt(10)]:
    hit=s.Matrix([(3-k8)/2,0,(k8+3)/2])
    eq(hit[0]+hit[2],3)
    eq((hit-s.Matrix([0,0,k8])).dot(hit-s.Matrix([0,0,k8])),4+k8**2)
    eq(hit[0],hit[2]-k8)
quad=x*x+2*y*y+3*z*z
for sign8 in [-1,1]:
    eq(quad.subs(z,sign8*x),2*(x*x+y*y+z*z).subs(z,sign8*x))
spheref=x*x+2*y*y+4*z*z-4*a*z
eq(spheref.subs(x*x,1-y*y-z*z),1+y*y+3*z*z-4*a*z)
for av,nv,mv in [(0,0,1),(Q(3,4),Q(1,2),Q(1,4)),(Q(3,2),1,-2),(2,1,-4)]:
    eq((1+3*z*z-4*a*z).subs({z:nv,a:av}),mv)
eq((x*s.diff(x+2*y,x)+y*s.diff(x+2*y,y)),x+2*y)
outside=s.sqrt(x*x+y*y)
eq(x*s.diff(outside,x)+y*s.diff(outside,y),outside)
m8=s.symbols('m8',nonnegative=True)
f8=m8*(x*x+y*y)/2+x**4
u8=s.symbols('u8',real=True)
g8=f8.subs({x:x+t*u8,y:y+t*v},simultaneous=True)
rem=s.expand(g8.subs(t,1)-g8.subs(t,0)-s.diff(g8,t).subs(t,0))
eq(rem-m8*(u8**2+v**2)/2,u8**2*(6*x*x+4*x*u8+u8*u8))
eq(6*x*x+4*x*u8+u8*u8,2*x*x+(2*x+u8)**2)
rr=s.symbols('rr',positive=True)
d8=1/s.sqrt(2)
cap=rr**2*s.acos(d8/rr)-d8*s.sqrt(rr**2-d8**2)
eq(cap.subs(rr,1),s.pi/4-Q(1,2))
eq(s.limit(cap,rr,d8,dir='+'),0)
eq(s.diff(cap,rr),2*rr*s.acos(d8/rr))
polar=s.Matrix([s.sqrt(2*u)*s.cos(t),s.sqrt(2*u)*s.sin(t)])
eq(polar.jacobian([u,t]).det(),1)
for e8 in polar.subs(t,t+2*s.pi)-polar: eq(e8,0)
eq(s.integrate(rr,(rr,1,2),(t,0,2*s.pi)),3*s.pi)
# Lower-disk arcs, over one symmetric angular sector.
R8=2*s.sin(t);h8=rr*(s.cos(t)+s.sin(t))
eq(2*s.integrate(rr*h8,(rr,0,R8),(t,0,s.pi/4)),s.pi/2-1)
eq(s.trigsimp(2*s.integrate(rr*h8**2/2,(rr,0,R8),(t,0,s.pi/4))),3*s.pi/8-Q(5,6))
eq(s.integrate(t,(t,Q(1,2),1))*2*s.pi,3*s.pi/4)
# Direct sphere flux by z as area coordinate: integral of field dotted with radial normal.
fup=1+z;flo=1+z*z-z
eq(s.integrate(fup,(z,0,1))*2*s.pi,3*s.pi)
eq(s.integrate(flo,(z,-1,0))*2*s.pi,11*s.pi/3)
r8=s.Matrix([x,y,z]);h8v=s.Matrix([a,u,v]);g8v=h8v.cross(r8)/2
curl8=s.Matrix([s.diff(g8v[2],y)-s.diff(g8v[1],z),
                s.diff(g8v[0],z)-s.diff(g8v[2],x),
                s.diff(g8v[1],x)-s.diff(g8v[0],y)])
for e8 in curl8-h8v: eq(e8,0)
O8,B8,C8,D8=map(s.Matrix,[(0,0,0),(2,0,0),(1,1,1),(0,1,0)])
vec8=((B8-O8).cross(C8-O8)+(C8-O8).cross(D8-O8))/2
for e8,ans8 in zip(vec8,[-Q(1,2),-1,Q(3,2)]): eq(e8,ans8)
for n8 in [4,9,16,25]:
    a8=(-1)**n8/s.sqrt(n8);b8v=a8+Q(1,n8)
    eq(b8v/a8,1+(-1)**n8/s.sqrt(n8))
    eq((1+Q(1,2)**n8)-1,Q(1,2)**n8)
for n8 in range(1,8):
    coeff8=(s.log(1-x)**2/2).series(x,0,n8+1).removeO().coeff(x,n8)
    eq(coeff8+Q(1,n8*n8),s.harmonic(n8)/n8)
    check(s.harmonic(n8)/n8>s.harmonic(n8+1)/(n8+1))
for ident,key in {'9-XZ006':'D','9-PD007':'正确。','10-PD007':'正确。',
                  '11-XZ006':'C','12-XZ007':'A','12-PD007':'错误。'}.items():
    check(b8[ident]==key)
print(f'第八批另通过 {checks-before} 项；八批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 9: independently verify orientations, slice formulas, endpoints and keys.
before=checks
b9={row[0]:row[6] for row in bank[150:165]}
U9,V9,W9=map(s.Matrix,[(1,0,0),(1,2,0),(0,1,3)])
D9=s.sqrt(U9.dot(V9.cross(W9)))
edges9=[V9.cross(W9)/D9,W9.cross(U9)/D9,U9.cross(V9)/D9]
eq(D9**2,6)
for j9,T9 in enumerate([U9,V9,W9]):
    for c9 in edges9[(j9+1)%3].cross(edges9[(j9+2)%3])-T9: eq(c9,0)
P9=(2-t)**2+2*(x*t)**2+(y*t)**2-1
eq(s.discriminant(P9,t),4-24*x*x-12*y*y)
eq(s.discriminant(P9.subs({x:0,y:1/s.sqrt(3)}),t),0)
check(all(k>0 for k in s.solve(P9.subs({x:Q(1,4),y:Q(1,4)}),t)))
r9=s.Matrix([x,y,z]);I9=s.eye(3);N9=s.Matrix([1,0,0])
for M9,ok9 in [(s.Matrix([0,1,0]),True),(s.Matrix([Q(3,5),Q(4,5),0]),False)]:
    L9=I9-N9*N9.T;R9=I9-M9*M9.T
    check((L9*R9==R9*L9)==ok9)
# Compare the moving-limit derivative to a closed form antiderivative.
F9=s.sqrt(s.pi)*(s.erfi(x+y*y)-s.erfi(x))/2
eq(s.diff(F9,y,x),4*y*(x+y*y)*s.exp((x+y*y)**2))
U9=(1+t*t/4)/(2+t);L9=(1+t*t)/(2*(2+t))
eq(s.diff(U9,t)*(2+t)**2,(t*t+4*t-4)/4)
eq(s.diff(L9,t)*(2+t)**2,(t*t+4*t-1)/2)
eq(U9.subs(t,-s.sqrt(2)),3*(2+s.sqrt(2))/4)
q9=s.sqrt(5)-2
eq(L9.subs(t,q9),q9)
for sg9 in [-1,1]:
    d9=sg9*s.sqrt(2-q9*q9);X9=(q9+d9)/2;Y9=(q9-d9)/2
    eq(X9*X9+Y9*Y9,1);eq((1+X9*Y9)/(2+X9+Y9),q9)
# A branch with the same value but different gradient violates additivity.
for d9 in [(1,0),(-1,0)]:
    eq(s.limit((max(d9[0],d9[1])*t+t*t)/t,t,0,dir='+'),max(d9))
eq(s.pi/6*s.integrate(1-t*t,(t,Q(1,2),1)),5*s.pi/144)
# Check independently by integrating the first intersection coordinates.
eq(s.Matrix([[1,0,0],[0,2,0],[0,0,3]]).det(),6)
for F9 in [1,x+y,x*y,x*x+2*y]:
    G9=s.integrate(s.integrate(F9,(y,0,a-x)),(x,0,a))
    eq(s.diff(G9,a),s.integrate(s.sympify(F9).subs(y,a-x),(x,0,a)))
for n9,m9 in [(1,1),(1,2),(2,3)]:
    avg9=lambda e:2*s.integrate(s.integrate(e,(y,0,1-x)),(x,0,1))
    check(avg9(x**n9*y**m9)<avg9(x**n9)*avg9(y**m9))
    eq(avg9(x**n9),Q(2,(n9+1)*(n9+2)))
eq(s.integrate(s.cos(t)+s.sin(t),(t,0,s.pi/2)),2)
V9=list(map(s.Matrix,[(0,0,0),(2,0,0),(2,2,2),(0,2,0)]))
line9=[]
for j9,H9 in enumerate(V9):
    G9=V9[(j9+1)%4]-H9
    x9,y9,z9=H9+t*G9
    line9.append(s.integrate(s.Matrix([z9*z9,2*y9*z9,x9*y9]).dot(G9),(t,0,1)))
eq(sum(line9),Q(8,3))
eq(s.integrate((5*t*t-3*a)*t*t,(t,1,2)),31-7*a)
check(31>7*4);eq((31-7*a).subs(a,Q(31,7)),0)
# Distinct radii in the parity split.
for n9 in [0,1,3,5]:
    eq((1/(1-x*x)+x/(1-x*x/4)).series(x,0,2*n9+2).removeO().coeff(x,2*n9+1),Q(1,4)**n9)
for n9 in range(1,9):
    ca9=s.integrate(s.cos(n9*x),(x,0,s.pi/2))/s.pi
    cb9=s.integrate(s.sin(n9*x),(x,0,s.pi/2))/s.pi
    eq(ca9*s.cos(n9*s.pi/2)+cb9*s.sin(n9*s.pi/2),s.sin(n9*s.pi/2)/(n9*s.pi))
for n9 in [0,1,2,7,13]:
    eq(sum((-x)**j for j in range(n9+1)),(1-(-x)**(n9+1))/(1+x))
for ident,key in {'8-XZ007':'B','8-PD006':'正确。','10-XZ006':'A',
                  '10-PD008':'正确。','11-XZ007':'C','12-PD008':'正确。'}.items():
    check(b9[ident]==key)
print(f'第九批另通过 {checks-before} 项；九批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 10: separately verify tangent incidence, limiting cases and weighted integrals.
before=checks
b10={row[0]:row[6] for row in bank[165:180]}
for proj10 in [(0,1),(0,2),(1,2)]:
    eq(sum([1,1,1][i]**2 for i in proj10),sum([1,-1,1][i]**2 for i in proj10))
check(s.Matrix([1,1,1]).cross(s.Matrix([1,-1,1]))!=s.zeros(3,1))
for v10 in [0,1,-1,s.sqrt(3)]:
    u10=-2*v10;A10=6*v10**2
    P10=s.Matrix([u10,v10,A10]);N10=s.Matrix([2*u10,4*v10,-1])
    eq(N10.dot(P10),A10)
    eq(N10.dot(s.Matrix([t,t,-A10])),A10)
    eq(P10[2],P10[0]**2+2*P10[1]**2)
quad10=x*x+2*y*y+3*z*z
for sym10 in [x,y,z]:eq(quad10.subs(sym10,-sym10),quad10)
Q10=s.diag(1,2,3);vec10=s.Matrix([x,y,z])
n10=s.Matrix([1,1,0])/s.sqrt(2)
R10=s.eye(3)-2*n10*n10.T
check(R10.T*Q10*R10!=Q10)
A10=s.Matrix([3,1]);B10=s.Matrix([1,4]);v10=s.Matrix([3,2])/s.sqrt(13)
eq(v10.dot(v10),1)
eq(A10.dot(v10),11/s.sqrt(13));eq(B10.dot(v10),11/s.sqrt(13))
eq(s.solve((B10+t*(A10-B10)).dot(A10-B10),t)[0],Q(10,13))
for pp10 in [2,3,4,5,6]:
    expr10=t*t*t**Q(pp10,2)/(t**pp10+(t**Q(pp10,2))**2)
    eq(expr10,t**(2-Q(pp10,2))/2)
for ij in [(x,x),(x,y),(y,y)]:
    eq(s.diff((x*x+y*y)**3,*ij).subs({x:0,y:0}),0)
U10,V10,W10=s.symbols('U10 V10 W10',real=True)
mapping10=s.Matrix([U10,U10**2+V10,U10**2+V10+W10])
eq(mapping10.jacobian([U10,V10,W10]).det(),1)
eq(s.integrate(1,(W10,0,1-U10),(V10,0,U10),(U10,0,1)),Q(1,6))
eq(s.integrate(mapping10[1],(W10,0,1-U10),(V10,0,U10),(U10,0,1)),Q(11,120))
# Use a complementary cylinder slice for the remaining radial factor.
theta10=s.symbols('theta10',real=True)
for pow10,value10 in [(1,2*s.pi/3-Q(8,9)),(3,2*s.pi/15-Q(32,225))]:
    # z integral over [-sqrt(1-r^2),sqrt(1-r^2)] for z^(pow10-1).
    tail10=2/(s.Integer(pow10)*(pow10+2))*(1-s.sin(theta10)**(pow10+2))
    eq(s.integrate(2*tail10,(theta10,0,s.pi/2)),value10)
for j10 in [0,1,2,3,4]:
    direct10=s.integrate(s.integrate((x-y)**j10,(x,0,a)),(y,0,a))
    alt10=s.integrate((a-x)*(x**j10+(-x)**j10),(x,0,a))
    eq(direct10,alt10)
eq(s.diff(s.log(1+x*x),x,2)/2,(1-x*x)/(1+x*x)**2)
speed10=s.Matrix([t*t,t**3,0]).diff(t)
eq(speed10.dot(speed10),t*t*(4+9*t*t))
eq(s.limit((s.sqrt(4+9*t*t)-2)/t**2,t,0),Q(9,4))
eq(s.integrate(s.integrate(x*x+y*y,(y,0,1-x)),(x,0,1)),Q(1,6))
rr10=s.symbols('rr10',nonnegative=True)
disk10=s.integrate(s.integrate(((Q(1,4)+rr10*s.cos(t))**2+(Q(1,4)+rr10*s.sin(t))**2)*rr10,(t,0,2*s.pi)),(rr10,0,Q(1,8)))
eq(disk10,17*s.pi/8192)
H10=1-rr10**2
for k10,ans10 in [(0,0),(1,s.pi/6),(2,0),(Q(1,2),s.pi/8)]:
    eq(s.integrate(2*s.pi*rr10*(H10*(k10*H10)-(k10*H10)**2/2),(rr10,0,1)),ans10)
for n10 in [2,3,5,10]:
    check(2**n10*s.factorial(n10)<= (2*n10)**n10)
for N10 in [2,3,7,11]:
    a10=[Q((-1)**k,k) for k in range(1,N10+1)]
    S10=[sum(a10[:k]) for k in range(1,N10+1)]
    eq(sum(a10[k-1]/(k+1) for k in range(1,N10+1)),S10[-1]/(N10+1)+sum(S10[k-1]/((k+1)*(k+2)) for k in range(1,N10)))
for n10 in range(1,9):
    eq(2/s.pi*s.integrate(x*(s.pi-x)*s.sin(n10*x),(x,0,s.pi)),4*(1-(-1)**n10)/(s.pi*n10**3))
for ident,key in {'8-PD007':'错误。','9-XZ007':'D','9-PD008':'错误。',
                  '11-XZ008':'D','12-XZ008':'B','12-PD009':'正确。'}.items():
    check(b10[ident]==key)
print(f'第十批另通过 {checks-before} 项；十批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 11: independent checks by alternate integration or direct substitution.
before=checks
b11={row[0]:row[6] for row in bank[180:195]}
la11=(3-s.sqrt(5))/2
eq(2*x*x+2*x*y+y*y-la11*(x*x+y*y),(1-la11)*(y+x/(1-la11))**2)
eq(1/(1-la11),(1+s.sqrt(5))/2)
eq((x-(x+s.sqrt(3)*y)/2).subs(x,s.sqrt(3)*y),0)
for side11 in [-1,1]:
    r11=1/(3+side11*s.sqrt(3))
    eq((3*r11-1)**2,3*r11*r11)
    eq(3*(r11-(3*r11-1)/3),1)
    eq((3+side11*s.sqrt(3))*r11,1)
expr11=-x*x-y*y+3*x*y
eq(s.diff(expr11,x,2),-2);eq(s.diff(expr11,y,2),-2)
eq(expr11.subs(y,x),x*x);eq(expr11.subs(y,-x),-5*x*x)
for aa11 in [-3,-1,0,1,3,Q(1,2)]:
    s11=(1 if aa11>=0 else -1)*max(0,abs(aa11)-1)
    px11=s.sqrt(abs(s11));py11=s.sign(s11)*px11
    eq(px11*py11,s11)
    eq(px11**2+py11**2+(px11*py11-aa11)**2,aa11**2 if abs(aa11)<=1 else 2*abs(aa11)-1)
u11,v11=s.symbols('u11 v11')
map11=s.Matrix([u11+u11*u11+v11*v11,v11])
eq(map11.jacobian([u11,v11]).det().subs(u11,0),1)
eq(s.diff(map11[0],u11,2),2);eq(s.diff(map11[0],v11,2),2)
eq(s.integrate(s.atan(t),(t,0,1)),s.pi/4-s.log(2)/2)
eq(s.integrate(s.integrate(x*y-Q(1,2),(y,1/(2*x),1)),(x,Q(1,2),1)),s.log(2)/8-Q(1,16))
# Test the double-centering identity on several different polynomial families.
mi11=lambda e:s.integrate(s.integrate(e,(x,-1,1)),(y,-1,1))
for h11 in [x+y,x*y,x*x*y*y+2*x-y+1,x*y**3+x*x]:
    A11=s.integrate(h11,(y,-1,1))/2;B11=s.integrate(h11,(x,-1,1))/2;G11=h11-A11-B11+mi11(h11)/4
    eq(s.integrate(G11,(x,-1,1)),0);eq(s.integrate(G11,(y,-1,1)),0)
    eq(mi11(h11*G11),mi11(G11**2))
r11=s.symbols('r11',nonnegative=True)
for a11 in [Q(1,2),Q(1),Q(3,2)]:
    eq(s.integrate(2*s.pi*(2*r11*r11-a11)*r11,(r11,s.sqrt(a11/2),1)),s.pi*(2-a11)**2/4)
for lo11,hi11,expect11 in [(0,s.pi,-Q(4,3)),(s.pi,2*s.pi,Q(4,3))]:
    eq(s.integrate(2*s.sin(t)*s.cos(2*t),(t,lo11,hi11)),expect11)
K11=s.symbols('K11',positive=True)
K21=s.symbols('K21',positive=True)
K31=s.symbols('K31',positive=True)
D11=s.diag(K11,K21,K31)
U11=s.Matrix([1,2,3]);V11=s.Matrix([4,2,1])
for z11 in (D11*U11).cross(D11*V11)-s.diag(K21*K31,K11*K31,K11*K21)*U11.cross(V11): eq(z11,0)
eq(s.integrate(s.cos(t)**2*s.sin(t),(t,0,s.pi))*2*s.pi,4*s.pi/3)
for N11 in [1,2,5,11]:
    eq(sum(x**n-x**(n+1) for n in range(1,N11+1)),x-x**(N11+1))
for k11 in [0,1,2,4]:
    eq(s.summation(Q(1,2)**(2*t+k11),(t,1,s.oo)),Q(1,2)**k11/3)
for theta11 in [s.pi/3,s.pi/4,2*s.pi/5]:
    for N11 in [5,7]:
        J11=sum(s.sin(n*theta11) for n in range(1,N11+1))
        eq(2*s.sin(theta11/2)*J11,s.cos(theta11/2)-s.cos((N11+Q(1,2))*theta11))
        J11b=sum(s.sin(n*theta11)**2 for n in range(N11+1,2*N11+1))
        eq(J11b,N11*Q(1,2)-sum(s.cos(2*n*theta11) for n in range(N11+1,2*N11+1))/2)
for ident,key in {'8-XZ008':'C','9-PD009':'错误。','10-XZ007':'A','10-PD009':'正确。',
                  '12-XZ009':'D','12-PD010':'正确。'}.items():
    check(b11[ident]==key)
print(f'第十一批另通过 {checks-before} 项；十一批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 12: independently check the geometry, branches, integrals and endpoint sums.
before=checks
b12={row[0]:row[6] for row in bank[195:210]}
P12=s.Matrix([2*x,y+x,2*x])
eq((P12[0]-P12[2]/2)**2+4*(P12[1]-P12[2])**2,x*x+4*(y-x)**2)
map12=s.Matrix([2*x,x+y/2,2*x])
eq(map12.diff(x).cross(map12.diff(y)).dot(map12.diff(x).cross(map12.diff(y))),2)
eq((x*x+2*y*y+3*z*z).subs(z,1-x),4*(x-Q(3,4))**2+2*y*y+Q(3,4))
eq(sum([Q(3,4),Q(1,4)]),1)
for tt12 in [Q(1,4),Q(1,2),Q(3,4)]:
  for sg12 in [-1,1]:
    nn12=s.Matrix([1,tt12,sg12*s.sqrt(tt12*(1-tt12))])
    aa12=s.Matrix([1,0,0]);bb12=s.Matrix([1,1,0])
    proj12=lambda u:u-nn12.dot(u)/nn12.dot(nn12)*nn12
    eq(proj12(aa12).dot(proj12(bb12)),0)
    check(proj12(aa12).dot(proj12(aa12))>0 and proj12(bb12).dot(proj12(bb12))>0)
E12=s.exp(x*z)+y*z-s.E-1
base12={x:1,y:1,z:1}
eq(s.diff(E12,z).subs(base12),s.E+1)
eq(-(2*s.diff(E12,x)-s.diff(E12,y)).subs(base12)/(s.sqrt(5)*s.diff(E12,z).subs(base12)),(1-2*s.E)/(s.sqrt(5)*(s.E+1)))
t12=(s.sqrt(10)-2)/4
eq(1-t12-t12*t12,(Q(1,2)+t12)**2)
eq(Q(1,2)+2*t12,(s.sqrt(10)-1)/2)
check(0<t12 and t12*t12+t12<1)
eq(s.diff(t*t*(1-t)/4,t).subs(t,Q(2,3)),0)
eq((t*t*(1-t)/4).subs(t,Q(2,3)),Q(1,27))
eq((t*t*(1-t)/4).subs(t,2),-1)
eq(s.integrate(t*t,(t,0,s.pi/2))+s.integrate(t*(s.pi-t),(t,s.pi/2,s.pi)),s.pi**3/8)
g12=lambda z:z-Q(1,2)
h12=lambda z:(z-Q(1,2))**2-Q(1,12)
ft12=1+g12(x)*h12(y)-h12(x)*g12(y)
eq(s.integrate(ft12,(x,0,1)),1)
eq(s.integrate(ft12,(y,0,1)),1)
eq(s.integrate(s.integrate(ft12,(x,0,t)),(y,0,t)),t*t)
check(ft12.subs({x:0,y:Q(1,2)})!=1)
u12=s.symbols('u12',real=True)
for moment12,want12 in [(0,s.pi),(1,7*s.pi/6)]:
 eq(2*s.pi*s.integrate(u12**moment12*(2*u12)**(3+moment12)/(3+moment12),(u12,1/s.sqrt(2),1)),want12)
# Direct spherical coordinates using z as latitude height.
eq(s.integrate(s.integrate(z,(z,0,1)),(u12,0,s.pi))*2,s.pi)
eq(s.integrate((1+s.cos(t))**2/2,(t,0,2*s.pi)),3*s.pi/2)
eq(s.integrate(s.cos(t)*(1+s.cos(t))**3/3,(t,0,2*s.pi)),5*s.pi/4)
# A harmonic quadratic has zero sphere average for its nonconstant part.
eq(s.diff(x*x-y*y+x*y,x,2)+s.diff(x*x-y*y+x*y,y,2),0)
eq(s.integrate(s.cos(t)**2-s.sin(t)**2,(t,0,2*s.pi)),0)
dd12=1+t**4
A12=s.atan(s.sqrt(2)*t/(1-t*t))/(2*s.sqrt(2))
L12=s.log((t*t+s.sqrt(2)*t+1)/(t*t-s.sqrt(2)*t+1))/(4*s.sqrt(2))
eq(s.diff(A12,t),(1+t*t)/(2*dd12));eq(s.diff(L12,t),(1-t*t)/(2*dd12))
eq(s.limit(A12,t,1,dir='-'),s.pi/(4*s.sqrt(2)))
eq((2+s.sqrt(2))/(2-s.sqrt(2)),(1+s.sqrt(2))**2)
for N12 in [2,4,9]:
 aa12=[Q(j,2) for j in range(1,N12+1)]
 SS12=[0]+[sum(aa12[:n]) for n in range(1,N12+1)]
 eq(s.prod((1+SS12[n-1])/(1+SS12[n]) for n in range(1,N12+1)),1/(1+SS12[-1]))
 eq(sum(SS12[n]/(n*(n+1)) for n in range(1,N12+1)),sum(aa12[n-1]*(Q(1,n)-Q(1,N12+1)) for n in range(1,N12+1)))
for ident,key in {'8-PD008':'错误。','9-XZ008':'B','10-XZ008':'C','10-PD010':'错误。','11-XZ009':'B','12-PD011':'正确。'}.items():
 check(b12[ident]==key)
print(f'第十二批另通过 {checks-before} 项；十二批累计 {checks} 项独立数学回归和客观题键检查。')


# Batch 13: independently derived identities, limit checks, and objective keys.
before_batch13=checks

# 第八章：用原坐标、接触点和空间定向量独立复核。
def check_ch8_round13():
    from itertools import product, combinations
    from sympy import Matrix as V
    v1,v2,v3,h,k,l=s.symbols('g8u g8v g8w g8h g8k g8l',real=True)
    half=(v1,v2,v3)
    eq(sum(sum((q+f*d)**2/a0**2 for q,f,d,a0 in zip((h,k,l),sg,half,(3,2,1))) for sg in product((-1,1),repeat=3))/8,
       h*h/9+k*k/4+l*l+v1*v1/9+v2*v2/4+v3*v3)
    rr=[s.sqrt(3),2/s.sqrt(3),1/s.sqrt(3)]
    eq(8*s.prod(rr),16/s.sqrt(3))
    eq(sum((d/a0)**2 for d,a0 in zip(rr,(3,2,1))),1)
    def allowed(ss,j):
        xx,yy,zz=j,ss+j,ss-j
        return min(xx,yy,zz)>=0 and xx/2+yy/3+zz/4<=1
    for ss in [Q(0),Q(1,2),Q(6,7),Q(8,7),Q(12,7)]:
        top=min(ss,Q(12,7)-ss)
        check(allowed(ss,0*ss) and allowed(ss,top))
        check(not allowed(ss,top+Q(1,100)) and not allowed(ss,-Q(1,100)))
    eq(s.sqrt(3)*min(Q(6,7),Q(12,7)-Q(6,7)),6*s.sqrt(3)/7)
    ww=(25+4*s.sqrt(34))/9; nn=V([1,-ww,0]); pp=5*(1-ww)*nn/(4*nn.dot(nn)); aa=V([2,0,0]); bb=V([0,2,0])
    eq(pp.dot(pp),1); eq((pp-aa).dot(pp-aa)/(pp-bb).dot(pp-bb),ww)
    eq(s.expand(25*(1-v1)**2-16*(1+v1**2)),9*v1**2-50*v1+9)
    for ph,cz,tt,target in [(s.pi/3,4*s.pi/3,s.pi/6,True),(s.pi/4,3*s.pi/4,0,False)]:
        axis=V([s.cos(ph),s.sin(ph),0]); origin=V([0,0,cz]); he=lambda j: V([s.cos(j),s.sin(j),j])
        original=he(tt)-origin; turned=origin+2*original.dot(axis)*axis-original
        check(((turned-he(2*cz-tt)).applyfunc(s.simplify)==V([0,0,0]))==target)
    A,B,C,D=[V(v) for v in [(0,0,0),(1,0,0),(2,1,0),(2,0,1)]]
    H=V([2,-2,-2])
    check((B-A).cross(C-A).dot(D-A)!=0)
    for base,face in [(A,(B,C,D)),(B,(A,C,D))]:
        eq((H-base).dot(face[1]-face[0]),0);eq((H-base).dot(face[2]-face[0]),0)
    eq((H-C).dot(D-A),-2)
    # Under a zero-centroid parametrization the three dot products below are
    # exactly all independent differences between the squared vertex radii.
    pts=[V([s.Symbol(f'g8_{i}_{j}') for j in range(3)]) for i in range(3)];pts.append(-sum(pts,V.zeros(3,1)))
    S=[w.dot(w) for w in pts]
    for i,j in combinations((1,2,3),2):
        n=6-i-j
        eq(2*(pts[0]+pts[i]).dot(pts[0]+pts[j]),S[0]+S[n]-S[i]-S[j])
    check(V([[1,-1,-1,1],[1,-1,1,-1],[1,1,-1,-1]]).nullspace()==[V([1,1,1,1])])
    for tt in [Q(1,4),1/s.sqrt(2),Q(1),Q(3)]:
        circ=(2*tt**2-1)/(4*tt); hz=max(0,circ); ctr=V([0,hz,hz]); cpt=V([0,tt,tt]); neg=V([-1,0,0]); pos=V([1,0,0])
        sqv=[(q-ctr).dot(q-ctr) for q in [neg,pos,cpt]]
        eq(max(sqv),1 if tt<=1/s.sqrt(2) else ((1+2*tt**2)/(2*s.sqrt(2)*tt))**2)
        eq(sqv[0],sqv[1]);check(sqv[2]<=sqv[0])
    for sign in (-1,1):
        curve=V([2*s.cos(v1),2*s.sin(v1),sign*2*s.cos(v1)])
        eq(curve[0]**2+curve[1]**2,4);eq(curve[1]**2+curve[2]**2,4)
        for halfturn in [s.pi/2,3*s.pi/2]:
            opposite=V([2*s.cos(v1),2*s.sin(v1),-sign*2*s.cos(v1)])
            eq(curve.diff(v1).dot(opposite.diff(v1)).subs(v1,halfturn),0)
        eq(curve.subs(v1,0).norm(),2*s.sqrt(2));eq(curve.subs(v1,s.pi/2).norm(),2)
    # Non-axis-aligned orthogonal plane normals: solve their support equations,
    # and check tangency against parametric contact points, not a plotted sphere.
    normals=[V([Q(3,5),Q(4,5),0]),V([-Q(4,5),Q(3,5),0]),V([0,0,1])]
    sem=s.diag(9,4,1); nmat=V.hstack(*normals).T
    for signs in [(1,1,1),(-1,1,-1)]:
        heights=V([sn*s.sqrt(one.dot(sem*one)) for sn,one in zip(signs,normals)])
        p0=nmat.inv()*heights
        eq(p0.dot(p0),14)
        for n0,h0 in zip(normals,heights):
            touch=sem*n0/h0
            eq(touch.dot(sem.inv()*touch),1);eq(n0.dot(p0-touch),0)
    # Four points on the cubic: their affine volume determinant is Vandermonde.
    tv=s.symbols('g8t0:4'); vol=V([[1,q,q*q,q**3] for q in tv]).det(method='domain-ge')
    eq(vol,s.prod(tv[j]-tv[i] for i,j in combinations(range(4),2)))
    for aa,bb in [('8-XZ009','A'),('8-XZ010','D'),('8-PD009','错误。'),('8-PD010','正确。')]:
        check(next(row[6] for row in bank if row[0]==aa)==bb)
check_ch8_round13()

# Chapter 9: derive answers from the defining maps and test the borderline examples.
def chapter9_batch13():
    import sympy as sp
    a,h,k,p,q,t,x,y,z=sp.symbols('a h k p q t x y z', real=True)
    u=sp.Function('u')(x,y)
    P=lambda v:x*v.diff(x)+y*v.diff(y)
    R=lambda v:y*v.diff(x)+v.diff(y)
    # TK010: exact completion of squares, including the optimal quadratic coefficient.
    val=(1-a*y)**2+2*y*y
    arg=a/(a*a+2)
    eq(val-(a*a+2)*(y-arg)**2,2/(a*a+2))
    eq((sp.diff(val.subs(y,arg),a)/arg).subs(a,1),-sp.Rational(4,3))
    # TK011: compute with a generic function rather than fitting a polynomial.
    eq(2*R(P(R(u)))-R(R(P(u)))-P(R(R(u))),u.diff(x))
    eq(sp.Matrix([[1,2],[2,1]]).inv().multiply(sp.Matrix([1,4]))[0],sp.Rational(7,3))
    # XZ009: compute independently using two orthogonal unit directions in the plane.
    w=sp.Matrix([sp.cos(t),sp.sin(t),2*sp.cos(t)])
    kvec=sp.Matrix([-sp.sin(t),sp.cos(t),-2*sp.sin(t)])
    dot=w.dot(kvec)
    eq(sp.trigsimp(w.dot(w)*kvec.dot(kvec)-dot**2),5)
    eq(dot.subs(t,-sp.pi/4),2)
    eq((dot/(w.norm()*kvec.norm())).subs(t,-sp.pi/4),sp.Rational(2,3))
    eq(sp.diff(p/sp.sqrt(5+p*p),p),5/(5+p*p)**sp.Rational(3,2))
    # XZ010: a local plane realizing both supplied measurements.
    f=2*x+6*y-z
    for v,w,want in [(x,z,2),(y,x,-3),(z,y,sp.Rational(1,6)),(y,z,6)]:
        eq(-f.diff(v)/f.diff(w),want)
    # PD010: the gradient-of-squared-speed identity component by component.
    grad=sp.Matrix([u.diff(x),u.diff(y)])
    J=sp.hessian(u,(x,y))
    ident=J*grad
    for j,v in enumerate((x,y)):
        eq(ident[j],(grad.dot(grad)/2).diff(v))
    # PD011: two exact stationary points and a nowhere-singular Hessian.
    ex=sp.exp(x)*sp.cos(y)-x
    for y0 in (0,2*sp.pi):
        for v in (x,y): eq(ex.diff(v).subs({x:0,y:y0}),0)
    eq(sp.hessian(ex,(x,y)).det(),-sp.exp(2*x))
    # JS009: check x>0 differentiation, the critical alpha=2 off-origin sequence
    # and an exact intermediate exponent sequence x=(2*pi*n)^-2,y=sqrt(x).
    X,al=sp.symbols('X al',positive=True)
    n=sp.symbols('n',positive=True,integer=True)
    osc=X**al*sp.sin(y/X)
    dx=al*X**(al-1)*sp.sin(y/X)-y*X**(al-2)*sp.cos(y/X)
    eq(osc.diff(X),dx); eq(osc.diff(y),X**(al-1)*sp.cos(y/X))
    xx=(2*sp.pi*n)**(-2)
    eq(dx.subs({al:sp.Rational(3,2),X:xx,y:1/(2*sp.pi*n)}),-1)
    eq(dx.subs({al:2,y:1,X:1/(2*sp.pi*n)}),-1)
    eq(sp.simplify(osc.subs(y,sp.pi*X/2)/sp.sqrt(X**2+(sp.pi*X/2)**2)),X**(al-1)/sp.sqrt(1+sp.pi**2/4))
    # JS010: verify in the original coordinates and on the diagonal.
    v=(p**3+p*q+2*p*q*q).subs({p:(x+y)/2,q:(x-y)/2})
    eq(v.diff(x,2)-2*v.diff(x,y)+v.diff(y,2),2*(x+y))
    eq(v.subs(y,x),x**3); eq((v.diff(x)-v.diff(y)).subs(y,x),x)
    # ZM009: quotient formed by direct polynomial division, not by averaging g'.
    for power in (3,5):
        quot=sp.cancel((x**power-y**power)/(x-y))
        d3=sp.diff(t**power,t,3)
        eq(quot.subs({x:t,y:t}),sp.diff(t**power,t))
        eq(quot.diff(x,2).subs({x:t,y:t}),d3/3)
        eq(quot.diff(x,y).subs({x:t,y:t}),d3/6)
    # ZM010: nonlocal perpendicularity and all three partial constraints.
    first=p-a*y; second=q+a*x
    eq(first.diff(x),0);eq(second.diff(y),0);eq(first.diff(y)+second.diff(x),0)
    move={x:x+h,y:y+k}
    eq(h*(first.subs(move)-first)+k*(second.subs(move)-second),0)
chapter9_batch13()

def round13_ch10():
    import sympy as sp
    from math import log as mlog, pi as mpi
    from fractions import Fraction as F
    X,Y,Z,H,T=sp.symbols('X Y Z H T',real=True)
    R=sp.Rational
    # TK009: independently integrate in gap variables p=b-a and q=c-b;
    # translating the whole triple through the cube contributes 1-p-q.
    eq(6*sp.integrate(sp.integrate(X*Y*(1-X-Y),(Y,0,1-X)),(X,0,1)),R(1,20))
    # TK010: verify both ellipse branches at fixed y and the independent vertical x-slices.
    h=sp.symbols('h',positive=True)
    k=sp.symbols('k',positive=True)
    eq(sp.expand((1-k**2)*(X+h*k/(1-k**2))**2+Y**2-h**2/(1-k**2)),X**2+Y**2-(h-k*X)**2)
    eq(-h*k/(1-k*k)+h/(1-k*k),h/(1+k))
    eq(-h*k/(1-k*k)-h/(1-k*k),-h/(1-k))
    K=sp.real_root(4,3)
    eq((1-(K-1)/(K+1))/(1+(K-1)/(K+1)),1/K)
    eq((1/K)**3,sp.Rational(1,4))
    # Independent integral over vertical strips at z: full disk until z=(1-t)/(1+t),
    # then circular segments; evaluate without the sheared-ellipse section.
    from math import acos, sqrt, pi
    for tv in (0.25, 0.6):
        cut=(1-tv)/(1+tv)
        def cross(z):
            if z<=cut: return pi*z*z
            v=(1-tv-z)/(tv*z)
            v=min(1.,max(-1.,v))
            return z*z*(pi-acos(v)+v*sqrt(max(0.,1-v*v)))
        N=3200
        measured=sum(cross((j+.5)/N) for j in range(N))/N
        check(abs(measured-pi/3*cut**1.5)<2e-7)
    # XZ009: ordered triangle in original x,y; sign changes at y=1-x.
    d=(X-Y)*(1-X-Y)
    A=sp.integrate(sp.integrate(d,(Y,0,X)),(X,0,R(1,2)))
    B=sp.integrate(sp.integrate(d,(Y,0,1-X))-sp.integrate(d,(Y,1-X,X)),(X,R(1,2),1))
    eq(2*(A+B),R(1,12))
    # XZ010: check the three independent normal equations without reducing by symmetry.
    tri=lambda v:sp.integrate(sp.integrate(v,(Y,0,1-X)),(X,0,1))
    e=X*Y-((X+Y)/5-R(1,20))
    for test in (1,X,Y): eq(tri(e*test),0)
    gram=sp.Matrix([[tri(i*j) for i in (1,X,Y)] for j in (1,X,Y)])
    for n in [1,2,3]: check(gram[:n,:n].det()>0)
    # PD011: endpoint values of both primitives, angular logarithmic divergence.
    K=(X**2-Y**2)/(X**2+Y**2)**2
    eq(sp.diff(Y/(X**2+Y**2),Y),K);eq(sp.diff(-X/(X**2+Y**2),X),K)
    eq(sp.integrate(1/(1+X**2),(X,0,1)),sp.pi/4)
    eq(sp.integrate(sp.cos(2*T),(T,0,sp.pi/4))-sp.integrate(sp.cos(2*T),(T,sp.pi/4,sp.pi/2)),1)
    # PD012: scale by the longest edge, then integrate the area of its unit-square slice.
    P=sp.integrate(sp.sqrt(1-X**2),(X,0,1))
    eq(P,sp.pi/4); eq((1-P)/(1-sp.integrate(1-X,(X,0,1))),2-sp.pi/2)
    # JS010: independently slice by height of the graph, area{xy>t}=1-t+t log t.
    P=sp.integrate(1-T+T*sp.log(T),(T,R(1,2),1))
    eq(P,sp.log(2)/8-R(1,16))
    eq(2*P-sp.integrate(sp.integrate(X*Y-R(1,2),(Y,0,1)),(X,0,1)),R(1,8)+sp.log(2)/4)
    # JS011: compare ungrouped lattice sums exactly and test scaled error separately.
    for n in [2,5,13]:
        direct=sum(F(1,n*n+(i+j)**2) for i in range(n+1) for j in range(n-i+1))
        check(direct==sum(F(k+1,n*n+k*k) for k in range(n+1)))
    for n in [200,400]:
        ss=sum((k+1)/(n*n+k*k) for k in range(n+1))
        check(abs(n*(ss-mlog(2)/2)-(1+mpi)/4)<1/n)
    # ZM008: non-axis-aligned triangle (0,0),(2,1),(1,3), with Jacobian 5.
    for i,j in [(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)]:
        W=(2*X+Y)**i*(X+3*Y)**j
        eq(2*tri(W),sum(W.subs({X:a,Y:b}) for a,b in [(R(1,2),0),(0,R(1,2)),(R(1,2),R(1,2))])/3)
    eq(tri(X*Y*(1-X-Y)),R(1,120))
    # ZM009: eigenvalues of the recovered two-by-two second-moment matrix.
    I=5*sp.cos(T)**2+3*sp.sin(T)**2+2/sp.sqrt(3)*sp.sin(T)*sp.cos(T)
    for angle,val in [(0,5),(sp.pi/3,4),(2*sp.pi/3,3),(7*sp.pi/12,4-2/sp.sqrt(3))]:
        eq(sp.expand_trig(I.subs(T,angle)),val)
    eq(sp.Matrix([[5,1/sp.sqrt(3)],[1/sp.sqrt(3),3]]).det(),(4-2/sp.sqrt(3))*(4+2/sp.sqrt(3)))
round13_ch10()

# Chapter 11: an arc percentile, local circulation, stair-step power sums, and surface symmetries.
def check_ch11_increment_87():
    x,y,z,t=s.symbols('x y z t', real=True)
    a,R,r=s.symbols('a R r',positive=True)
    q=s.Rational
    # TK010: verify the actual first-quadrant angular cutoffs and their length.
    eq(s.cos(s.pi/6)**6+s.sin(s.pi/6)**6,q(7,16))
    eq(s.cos(s.pi/3)**6+s.sin(s.pi/3)**6,q(7,16))
    eq(2*s.integrate(3*s.sin(t)*s.cos(t),(t,s.pi/6,s.pi/3)),q(3,2))
    # TK011: parametrize the boundary, rather than integrating disk moments by Green.
    for n,want in ((1,s.pi),(3,5*s.pi/8),(5,25*s.pi/192)):
        val=0
        for k in range(n+1):
            i,j=n-k+1,k
            if i%2 or j%2: continue
            moment=2*s.gamma(q(i+1,2))*s.gamma(q(j+1,2))/s.gamma(q(i+j+2,2))
            val+=s.binomial(n,k)*2**k*moment/s.factorial(n)
        eq(val,want)
    # XZ010: exact finite power sums as an independent alternative to tagged Riemann sums.
    k,n=s.symbols('k n',integer=True,positive=True)
    h=(k**3-(k-1)**3)/n**3
    for power,factor,want in [(2,1,q(9,5)),(3,q(2,3),q(18,7))]:
        tot=s.summation(s.expand(h**power),(k,1,n))
        eq(s.limit(factor*n**(power-1)*tot,n,s.oo),want)
    eq(s.integrate(x*x,(x,0,a))+s.integrate((a-x)**2,(x,0,a)),2*a**3/3)
    # XZ011: separate single-cover area from signed parameter-space flux.
    patch=s.Matrix([x*x,y,x*x+y])
    N=patch.diff(x).cross(patch.diff(y))
    eq(s.integrate(N[2],(x,-1,1)),0)
    eq(s.integrate(s.sqrt(N.dot(N)),(x,0,1)),s.sqrt(3))
    # PD005--006: test both nonzero curl in the counterexample and outward-normal pairing.
    V=s.Matrix([x,y,z]); F=s.Matrix([-y,x,0])
    eq(F.dot(V),0)
    curl=lambda g:s.Matrix([s.diff(g[2],y)-s.diff(g[1],z),s.diff(g[0],z)-s.diff(g[2],x),s.diff(g[1],x)-s.diff(g[0],y)])
    eq(curl(F).dot(V),2*z)
    odd=s.Matrix([x*y*z,x**3+z,y**3])
    eq(odd.subs({x:-x,y:-y,z:-z},simultaneous=True).dot(-V),odd.dot(V))
    # JS010: Gram determinant and exact squared Cauchy gap with arbitrary twist speed.
    U=s.Matrix([s.cos(t),s.sin(t),0])
    T=s.Matrix([-x*z*s.sin(t),x*z*s.cos(t),1])
    eq(s.trigsimp(U.cross(T).dot(U.cross(T))),1+x*x*z*z)
    eq((1+x*x*z*z)*(1+x*x)-(1+x*x*z)**2,x*x*(z-1)**2)
    eq(2*s.integrate(s.sqrt(1+x*x),(x,0,1)).rewrite(s.log),s.sqrt(2)+s.log(1+s.sqrt(2)))
    # JS011: independent full meridian averages from area-weighted axis distances.
    rho=R+a*s.cos(t)
    ave=lambda f:s.integrate(s.expand_trig(s.expand(f*rho)),(t,0,2*s.pi))/(2*s.pi*R)
    eq(ave(rho*rho),R**2+3*a**2/2)
    eq(ave(rho*rho/2+a*a*s.sin(t)**2),R**2/2+5*a**2/4)
    eq(ave(rho*a*s.sin(t)),0)
    # ZM012: symbolic vector identity for independent variable components, not just a curl-free test.
    G=s.Matrix([s.Function('A')(x,y,z),s.Function('B')(x,y,z),s.Function('C')(x,y,z)])
    dif=G.jacobian(V).T*V-G.jacobian(V)*V-V.cross(curl(G))
    for comp in dif: eq(comp,0)
    # ZM013: algebra for arbitrary positive radial profile/value and unrestricted angular slope.
    m,h,b=s.symbols('m h b',positive=True); k=s.symbols('k',real=True)
    rad=(h/b)**(1/m)
    gradlen=rad**(m-1)*s.sqrt(m*m*b*b+k*k)
    ds=rad*s.sqrt(1+(k/(m*b))**2)
    eq(ds/gradlen,s.diff(rad**2/2,h))
check_ch11_increment_87()

# Chapter 12: independent exact finite identities, coefficient checks and parameter branches.
def check_r13_ch12():
    from math import atan, pi, sqrt as msqrt
    from fractions import Fraction as F
    from math import comb
    X=s.symbols('X',real=True)
    for n in (1,2,4,6):
        qsum=sum(F(2**k,3**(2**k)+1) for k in range(n))
        check(F(1,2)-qsum==F(2**n,3**(2**n)-1))
        A=lambda j:pi/2-atan(j)
        observed=sum(atan(4/(j*j-3)) for j in range(1,n+1))
        check(abs(observed-(pi/2+atan(.5)-sum(A(j) for j in range(n-1,n+3))))<1.e-12)
    h=lambda j:sum((F(1,i) for i in range(1,j+1)),F(0))
    for p0,q0 in ((1,4),(3,1),(2,2)):
        P,Qq=5*p0,5*q0
        direct=sum((F(1,2*i-1) for i in range(1,P+1)),F(0))-sum((F(1,2*i) for i in range(1,Qq+1)),F(0))
        check(direct==h(2*P)-h(P)+(h(P)-h(Qq))/2)
    eq(s.log(2)+s.log(s.Rational(1,4))/2,0)
    # h = sqrt(m^2+d)-m expanded in t=1/m; compensation removes a harmonic term exactly on two branches.
    d0,e0=s.symbols('d0 e0',real=True)
    hh=(s.sqrt(1+d0*X**2)-1)/X
    approx=s.series(hh,X,0,5).removeO().expand()
    eq(approx,d0*X/2-d0**2*X**3/8)
    expr=s.series(-(1/X+e0)*s.sin(s.pi*approx)+s.pi*d0/2,X,0,3).removeO().expand()
    eq(expr.coeff(X,1),-s.pi*d0*e0/2);eq(expr.subs(d0,0),0)
    eq(expr.coeff(X,0),0)
    # Each single same-sign diagonal is bounded from below before taking the limit.
    for n in (1,4,13,28):
        check(all(4*(j+1)*(n-j+1)<=(n+2)**2 for j in range(n+1)))
        check(sum(1/msqrt((j+1)*(n-j+1)) for j in range(n+1))>=2*(n+1)/(n+2)-1.e-12)
    for U,V in [(1,2),(-1,-3),(-2,5)]:
        diff=(s.exp(U*X)-1)/U-(s.exp(V*X)-1)/V
        eq(diff.diff(X).subs(X,0),0);eq(diff.diff(X,2).subs(X,0),U-V)
    U=s.symbols('U',real=True)
    for N,mult in [(1,s.sqrt(2)),(2,1),(3,s.sqrt(2)/3),(4,0)]:
        for fn in (s.cos,s.sin):
            I=(s.sin(N*U)/N if fn==s.cos else -s.cos(N*U)/N)
            expr=s.expand_trig(I.subs(U,X+s.pi/4)-I.subs(U,X-s.pi/4))
            eq(s.trigsimp(expr-mult*fn(N*X)),0)
    f0=2+s.cos(X)-2*s.sin(2*X)+s.cos(3*X)
    f=f0+s.cos(4*X)+s.sin(4*X)
    eq(f.subs(X,0),5);eq(f.diff(X).subs(X,0),0)
    eq(s.integrate(s.cos(4*U)+s.sin(4*U),(U,0,s.pi/2)),0)
    G=X/(2*(1-X)**2)
    eq(G.subs(X,s.Rational(1,2)),1)
    eq((X*s.diff(G,X)).subs(X,s.Rational(1,2)),3)
    w=lambda j:F(j,2**(j+1))
    for k,wanted in ((0,-1),(1,F(-1,2)),(2,0),(3,F(3,8))):
        check(2*sum(w(j) for j in range(1,k+1))-1==wanted)
    check(3-2+2*w(1)==F(3,2))
    yy=s.asin(X)**2
    eq((1-X**2)*yy.diff(X,2)-X*yy.diff(X),2)
    c=lambda n:s.Rational(4**n,2*n*n*comb(2*n,n))
    poly=s.series(yy,X,0,14).removeO().expand()
    for n in range(1,7):
        eq(poly.coeff(X,2*n),c(n));eq(c(n+1)*(2*n+2)*(2*n+1),4*n*n*c(n))
    for L in (F(0),F(1,2),F(-3,4),F(-1),F(2)):
        av=[F((-1)**n,n) for n in range(1,9)]
        bb=[F(0)]
        for n,v in enumerate(av,1):
            bb.append(L*bb[-1]+(1-L)*v)
        check(sum(bb)==sum(av)-L*bb[-1]/(1-L))
        check(bb[-1]==(1-L)*sum(L**(8-j)*av[j-1] for j in range(1,9)))
check_r13_ch12()

def check_root_extras87():
    r,t,v,x,y,p=s.symbols('r t v x y p',real=True)
    q=s.Rational
    eq(r*r-5*r+4,(r-1)*(r-4))
    for r0 in [1,4]:
        eq(4+r0*r0,5*r0)
        eq((5*r0)*(5*r0/r0)*(5*r0/r0**2)/6,q(125,6))
    e=s.log(s.exp(x)+s.exp(y))
    eq(e.diff(x,2),e.diff(y,2))
    eq(e.diff(x,2),-e.diff(x,y))
    eq(s.diff(e.subs({x:x+t,y:y+t},simultaneous=True),t),1)
    j=lambda k:(2**(k+1)-1)/s.Integer(k+1) # f(x,y)=1+x on unit square.
    for k in [0,1,3,6]:
        check(j(k+2)*j(k)-j(k+1)**2>0)
        check(j(k+1)/j(k)<2)
    # The reflected square difference fixes the sign without integration.
    eq((x+t)**2-(x-t)**2,4*x*t)
    for aa,bb in [([1,1],[1]),([1,2,5],[-2,3]),([1,-1,0,2],[2,2,-3])]:
        cc=[sum(aa[i]*bb[k-i] for i in range(len(aa)) if 0<=k-i<len(bb)) for k in range(len(aa)+len(bb)-1)]
        eq(sum(cc[::2])-sum(cc[1::2]),sum((-1)**i*n for i,n in enumerate(aa))*sum((-1)**i*n for i,n in enumerate(bb)))
    for k,d in [('8-XZ009','A'),('8-XZ010','D'),('8-PD009','错误。'),('8-PD010','正确。'),
                ('9-XZ009','D'),('9-XZ010','C'),('9-PD010','正确。'),('9-PD011','错误。'),
                ('10-XZ009','A'),('10-XZ010','D'),('10-PD011','错误。'),('10-PD012','正确。'),
                ('11-XZ010','C'),('11-XZ011','A'),('11-PD005','错误。'),('11-PD006','正确。'),
                ('12-XZ010','D'),('12-XZ011','C'),('12-PD012','错误。'),('12-PD013','正确。'),
                ('11-XZ012','B'),('12-PD014','错误。')]:
        check(next(row[6] for row in bank if row[0]==k)==d)
check_root_extras87()

print(f'第十三批另通过 {checks-before_batch13} 项；十三批累计 {checks} 项独立数学回归和客观题键检查。')

# Batch 14: separately derived identities, limiting values and objective keys.
before_batch14=checks

# Round 14, ch. 8: independent substitutions, metric invariants and branch checks.
def check_ch8_round14():
    from sympy import Matrix as V
    X,Y,Z,T=s.symbols('g88x g88y g88z g88t',real=True)
    avec=V([s.sqrt(3)/2,Q(1,2),0]); bvec=V([s.sqrt(3)/2,-Q(1,2),0])
    for cvec in [V([1/(2*s.sqrt(3)),0,sign*s.sqrt(Q(11,12))]) for sign in (-1,1)]:
        eq(cvec.norm(),1); eq((avec+bvec+cvec).norm()**2,5)
        eq((avec+bvec-cvec).norm()**2,3)
        eq(s.Abs(avec.cross(bvec).dot(cvec)),s.sqrt(11)/4)
        eq(cvec.dot(avec-bvec),0)
    cvec=V([1/(2*s.sqrt(3)),Q(1,2),s.sqrt(Q(2,3))])
    eq(cvec.norm(),1); check(s.Abs(avec.cross(bvec).dot(cvec))<s.sqrt(11)/4)
    for dx,dy in [(Q(0),Q(0)),(Q(3),Q(4)),(Q(-1,2),Q(4,3))]:
        for coef,sign in [(Q(1,10),1),(Q(1,2),-1)]:
            h=coef*(dx**2+dy**2+5)
            eq(V([dx,dy,h-3]).norm(),h+sign*2)
            eq((h-h),0)
            if sign==-1:
                check(h>2)
    ncount=[]
    for sa in [Q(1,3),1/s.sqrt(5),Q(1,2),2/s.sqrt(5),Q(19,20)]:
        sols=[]
        for sign in (-1,1):
            nx=sa;ny=(sign*5*sa-3*sa)/4
            cand=[zz for zz in s.solve(nx**2+ny**2+Z**2-1,Z) if zz.is_real]
            for nz in cand:
                eq(s.Abs((3*nx+4*ny)/5),sa); eq(V([nx,ny,nz]).norm(),1)
                sols.append((nx,ny,nz))
        ncount.append(len(sols))
    check(ncount==[4,3,2,1,0])
    for tv,zv in [(2,-1),(0,1),(-3,1),(Q(4,3),2)]:
        p0=V([tv,0,0]);p1=V([0,tv**2,1]);p=p0+zv*(p1-p0)
        eq((1-p[2])**2*p[1]-p[2]*p[0]**2,0)
        check(p[2]!=1 or p[1]>=0)
    check(not s.solve(T**2+1,T)); eq((1-1)**2*(-1)-1*0**2,0)
    # Exact numerical tests of the difference polynomial for equidistant centers.
    direction=V([1,2,2])/3; base=V([2,-1,3]); step=V([2,0,1])
    d2=(base+T*step).cross(direction).norm()**2
    eq(s.Poly(s.expand(d2),T).coeff_monomial(T**2),step.cross(direction).norm()**2)
    tx=s.solve(s.expand(d2-d2.subs(T,0)),T)
    check(len(tx)==2)
    eq((base+T*direction).cross(direction).norm()**2,base.cross(direction).norm()**2)
    ell=lambda v: v[0]**2/4+v[1]**2/9+v[2]**2
    p=V([1,0,Q(1,2)])
    lensq=[]
    for D in (V([1,0,0]),V([0,1,0]),V([0,0,1]),V([-1,0,4])):
        aa,bb,cc=s.Poly(ell(p+T*D)-1,T).all_coeffs()
        lensq.append(s.factor(D.dot(D)*(bb*bb-4*aa*cc)/aa**2))
    check(lensq==[12,18,3,Q(12172,4225)] and lensq[-1]<lensq[2])
    # Use regression points found by independent plane equations.
    origin=V([0,0,0]); ax=V([1,0,0]); off=V([0,0,1]); diag=V([1,1,0])
    # Planes y+z=0 and x-y+z=1 have perpendicular normals.
    n1=V([0,1,1]); n2=V([1,-1,1]); eq(n1.dot(n2),0)
    eq(n1.dot(ax),0); eq(n2.dot(diag),0)
    for val in (-1,0,Q(2,3)):
        pos=V([1-2*val,-val,val])
        eq(n1.dot(pos-origin),0);eq(n2.dot(pos-off),0)
        eq(pos[2]*(pos[2]-1)+pos[1]*(pos[1]-pos[0]),0)
    symbolic=V([X,Y,Z])
    eq(ax.cross(symbolic).dot(diag.cross(symbolic-off)),Z*(Z-1)+Y*(Y-X))
    for point,is_first in [(V([2,0,0]),True),(V([3,3,1]),False)]:
        if is_first:
            other=diag.cross(point-off); nswap=ax.cross(other); check(nswap.norm()>0)
            eq(nswap.dot(ax),0)
        else:
            other=ax.cross(point-origin); nswap=diag.cross(other); check(nswap.norm()>0)
            eq(nswap.dot(diag),0)
        eq(nswap.dot(other),0)
    for kk in (Q(0),Q(1,2),Q(-2,3)):
        center=V([1,kk,2]); radius=(center-V([1,0,1])).norm()
        eq(radius**2,1+kk**2)
        K=V([0,0,2]) # Common contact with both fixed spheres in this example.
        eq((K-center).norm(),radius)
        for o,r in [(V([0,0,0]),2),(V([0,0,3]),1)]:
            eq((K-o).norm(),r)
            eq((K-center).dot(K-o),0)
    C=V([1,2,-1]); inv=lambda v,k:k*v/v.dot(v)
    for P in [2*C,V([2,0,0]),V([0,4,0]),V([0,0,-2])]:
        eq((P-C).norm(),C.norm())
        I=inv(P,3)
        eq(C.dot(I),Q(3,2));eq(P.norm()*I.norm(),3)
        check(inv(I,3)==P)
    vertices=[V([0,0,0]),V([2,0,0]),V([0,3,0]),V([0,0,4])]
    for (qx,qy,qz),val in [((0,0,0),1),((1,0,0),1),((Q(1,4),Q(1,4),Q(1,4)),1),((2,3,4),5),((-2,3,4),3)]:
        PP=V([qx,qy,qz]); affine=[]
        for i,vertex in enumerate(vertices):
            face=[v for j,v in enumerate(vertices) if j!=i]
            normal=(face[1]-face[0]).cross(face[2]-face[0])
            affine.append(normal.dot(PP-face[0])/normal.dot(vertex-face[0]))
        eq(sum(affine),1); eq(sum(s.Abs(k) for k in affine),val)
        check(sum((w*v for w,v in zip(affine,vertices)),V.zeros(3,1))==PP)
    for ident,key in [('8-XZ011','D'),('8-XZ012','A'),('8-PD011','正确。'),('8-PD012','错误。')]:
        check(next(row[6] for row in bank if row[0]==ident)==key)
check_ch8_round14()

# Chapter 9, next tranche: coordinate identities, sharp limits and counterexamples.
def chapter9_batch14():
    import sympy as sp
    R=sp.Rational
    x,y,z,u,v,h,k,a,b,t=sp.symbols('x y z u v h k a b t', real=True)
    # TK012: compare coefficients directly, then differentiate the corresponding quadratic model.
    series=sp.series(sp.exp(h*h)+sp.cos(h)-sp.log(1+h*h),h,0,6).removeO()
    eq(series,2-h*h/2+R(25,24)*h**4)
    model=2+(t-1)/2+R(25,24)*(t-1)**2
    eq(model.subs(t,1-h*h),series);eq(model.diff(t,2).subs(t,1),R(25,12))
    # TK013: differentiate the explicit constraint in the original variables.
    jac=sp.Matrix([x*sp.exp(y),x+y]).jacobian((x,y)).subs({x:2,y:0})
    eq(jac.det(),-1)
    orig=jac.inv()*sp.Matrix([1,-1])
    eq(sp.Matrix([[5,1]]).multiply(orig)[0],-13)
    eq((u*(4/u)).diff(u),0)
    # XZ011: implicit slope of the line's intersecting parameter, and a derivative in x,y.
    xs=(sp.sqrt(1+8*k)-1)/(2*k)
    eq(k*xs**2+xs,2)
    g=xs**2
    eq(g.diff(k).subs(k,1),-R(2,3))
    expression=g.subs(k,y/x**2)
    for coordinate,value in [(x,R(2,3)),(y,-R(1,6))]:
        eq(expression.diff(coordinate).subs({x:2,y:4}),value)
    eq(sp.simplify(x*expression.diff(x)+2*y*expression.diff(y)),0)
    # XZ012: all diamond vertices, which suffice for an affine objective.
    G=sp.exp(x*y)/(x+y)
    base=G.subs({x:1,y:2})
    linear=G.diff(x).subs({x:1,y:2})*h/base+G.diff(y).subs({x:1,y:2})*k/base
    for hh,kk,want in [(1,0,R(5,3)),(-1,0,-R(5,3)),(0,2,R(4,3)),(0,-2,-R(4,3))]:
        eq(linear.subs({h:hh,k:kk}),want)
    # PD012: arbitrary four corner values generate the full separately affine function.
    c00,c01,c10,c11=sp.symbols('c00 c01 c10 c11')
    l=(1-x)*((1-y)*c00+y*c01)+x*((1-y)*c10+y*c11)
    eq(l.subs({x:t,y:t}).diff(t,2)/2,c00-c01-c10+c11)
    eq(l.subs(c11,-c00+c01+c10).diff(x,y),0)
    # PD013: kernels of the radial Hessian at two points have trivial intersection.
    rad=sp.hessian(sp.sqrt(x*x+y*y),(x,y))
    eq(rad.det(),0)
    for x0,y0,expected in [(1,0,b*b),(1,1,(a-b)**2/sp.sqrt(8))]:
        eq((sp.Matrix([[a,b]])*rad.subs({x:x0,y:y0})*sp.Matrix([a,b]))[0],expected)
    # JS012: check both preimages and continuously track the lifted circle.
    square=sp.Matrix([x*x-y*y,2*x*y])
    for xx,yy in [(2,1),(-2,-1)]:
        out=square.subs({x:xx,y:yy})
        eq(out[0],3);eq(out[1],4)
        eq(1/square.jacobian((x,y)).subs({x:xx,y:yy}).det(),R(1,20))
    cir=square.subs({x:sp.cos(t/2),y:sp.sin(t/2)})
    eq(sp.trigsimp(cir[0]),sp.cos(t));eq(sp.trigsimp(cir[1]),sp.sin(t))
    eq(sp.cos(t/2).subs(t,2*sp.pi)+sp.cos(t/2).subs(t,0),0)
    # JS013: with z=-1+hd, the defining equation separates first and second powers.
    expr=(z*z+x*z-y).subs({z:-1+h*u,x:2+a*h,y:-1+b*h}).expand()
    eq(expr,-(a+b)*h+(u*u+a*u)*h*h)
    for shift in [0,-a]: eq(expr.subs({b:-a,u:shift}),0)
    eq((x*x+4*y).subs({x:2+a*h,y:-1+b*h}),4*(a+b)*h+a*a*h*h)
    # ZM011: explicit nonlinear constraint with opposite signs in the two tests.
    f=y-x*x; c=y-2*x*x
    eq(f.diff(x,2),-2)
    eq((f-c).diff(x,2),2)
    eq(f.subs(y,2*x*x).diff(x,2),2)
    # ZM012: test sharpness and the strict endpoint barriers for the example.
    g=(1+3/sp.pi*sp.sin(sp.pi*(x-R(1,2))))/2
    f=2*y-1-3/sp.pi*sp.sin(sp.pi*(x-R(1,2)))
    eq(f.subs(y,g),0)
    eq(g.diff(x).subs(x,R(1,2)),R(3,2))
    check(1-3/sp.pi>0)
chapter9_batch14()

def round14_ch10():
    from fractions import Fraction as Fr
    import math
    import sympy as S
    r=S.Rational
    x,y,z,u,v,a,k,t=S.symbols('x y z u v a k t',real=True)
    # TK011: independent horizontal slices over y <= 1/4 and y >= 1/4.
    rho=1+r(4,3)*x
    A=S.integrate(S.integrate(rho,(x,S.sqrt(y),2*y)),(y,r(1,4),r(1,2)))+S.integrate(S.integrate(rho,(x,S.sqrt(y),1)),(y,r(1,2),1))
    B=S.integrate(S.integrate(rho,(x,S.sqrt(y),1)),(y,0,1))
    eq(A/B,r(1,3))
    eq(B,r(2,3))
    # TK012: derive the two nonzero small terms and verify shifted process numerically.
    g=x*x-S.sin(x)**2
    p=S.series(g,x,0,8).removeO()
    eq(p.coeff(x,4),r(1,3));eq(p.coeff(x,6),-r(2,45))
    eq(S.integrate(2*(r(1,3)-u**4/3),(u,0,1)),r(8,15))
    for edge in (.04,.08):
        tt=edge**2-math.sin(edge)**2
        n=1400
        value=sum(2*(tt-((edge*(j+.5)/n)**2-math.sin(edge*(j+.5)/n)**2)) for j in range(n))*edge/n
        check(abs(value/tt**1.25-1.6*3**.25)<.002)
    # XZ011: integrate both sides separately without doubling either half.
    lo=S.integrate(S.integrate(y/x,(y,x**2,x)),(x,0,1))
    hi=S.integrate(S.integrate(x/y,(y,x,S.sqrt(x))),(x,0,1))
    eq(lo,r(1,8));eq(hi,r(1,8));eq(lo+hi,r(1,4))
    # XZ012: numerical angular midpoint quadrature on the original polar form with a<0 and a>1.
    for av in [-.75, 0., .5, 1., 2., 5.]:
        n=1000
        ts=[(j+0.5)*math.tau/n for j in range(n)]
        calc=sum(1/(math.cos(w)**4+2*av*(math.sin(w)*math.cos(w))**2+math.sin(w)**4) for w in ts)*math.tau/n/4
        check(abs(calc-math.pi/math.sqrt(2*(av+1)))<1e-10)
    # PD013: non-axis-reflection-symmetric positive density 1+xy on the unit disk.
    # Lines through the center bisect the mass, but a generic perpendicular pair
    # does not quarter it; check adjacent sectors and the rotated equal solution.
    density_integrated_radially=r(1,2)+S.cos(u)*S.sin(u)/4
    angular=S.integrate(density_integrated_radially,(u,a,a+S.pi/2))
    eq(angular.subs(a,0),S.pi/4+r(1,8))
    eq(angular.subs(a,S.pi/2),S.pi/4-r(1,8))
    eq(S.trigsimp(angular+angular.subs(a,a+S.pi/2)),S.pi/2)
    eq(angular.subs(a,S.pi/4),S.pi/4)
    # PD014: direct horizontal and vertical washer slices, not the two planar first moments.
    eq(S.integrate(S.pi*((3-y/2)**2-(y/4)**2),(y,0,4)),16*S.pi)
    eq(S.integrate(S.pi*(4*x)**2,(x,0,1))+S.integrate(S.pi*(6-2*x)**2,(x,1,3)),16*S.pi)
    # JS012: independently expand exp(xz) in a uniformly convergent power
    # series and integrate each monomial using the wedge bounds.
    for exp,vv in [(0,math.e-2),(1,.5),(2,.25)]:
        power_x = int(exp != 0)
        mult = Fr(1, 2) if exp == 2 else Fr(1)
        weighted=mult*sum(Fr(1,math.factorial(j)*(j+1)*(j+2+power_x)) for j in range(16))
        check(abs(float(weighted)-vv)<1e-12)
    eq(S.integrate(x*(S.exp(x)-1),(x,0,1)),r(1,2))
    # JS013: integrate on the square directly using v as a displacement:
    # the common translation variable sweeps from 0 to R-v on each half.
    n=6
    L=n*S.pi
    exact=sum(S.integrate(S.exp(-v)*(-1)**j*S.sin(v),(v,j*S.pi,(j+1)*S.pi))
              -S.exp(-2*L)*S.integrate(S.exp(v)*(-1)**j*S.sin(v),(v,j*S.pi,(j+1)*S.pi)) for j in range(n))
    answer=(1+S.exp(-S.pi))/(2*(1-S.exp(-S.pi)))
    check(abs(float(exact-answer)) < 1e-7)
    eq(S.integrate(S.exp(-v)*S.sin(v),(v,0,S.pi)),(1+S.exp(-S.pi))/2)
    # ZM011: direct pairwise integration for two different rectangles along each axis.
    # First D is [0,2] x [0,1], second E is [1,4] x [-1,3].
    dx=S.integrate(S.integrate((x+t-y)**2,(x,0,2)),(y,1,4))/6
    dy=S.integrate(S.integrate((x+k-y)**2,(x,0,1)),(y,-1,3))/4
    eq(dx+dy,(t-r(3,2))**2+(k-r(1,2))**2+r(5,2))
    eq((4+1+9+16)/r(12),r(5,2))
    # ZM012: test a generic bilinear function and a strictly separately convex polynomial.
    gen=3-2*x+5*y-7*x*y
    convex=10*x*x+3*y*y+5*x*x*y*y
    for f,exact in [(gen,True),(convex,False)]:
        middle=f.subs({x:r(1,2),y:r(1,2)})
        av=S.integrate(S.integrate(f,(x,0,1)),(y,0,1))
        corners=sum(f.subs({x:i,y:j}) for i in [0,1] for j in [0,1])/4
        if exact: eq(av,middle);eq(av,corners)
        else: check(middle<av<corners)
round14_ch10()

# Chapter 11: independent checks for the ten new line and surface integral examples.
def check_ch11_increment_88():
    x,y,z,t=s.symbols('x y z t',real=True)
    q=s.Rational
    pi=s.pi
    # TK012: fixed-radius antiderivative under the tilted cutoff; evaluate angular integral
    # directly in half-angle coordinates instead of differentiating J(a) twice.
    r=s.symbols('r',nonnegative=True)
    rmax=1/(1-q(3,5)*s.cos(t))
    R=s.Matrix([r*s.cos(t),r*s.sin(t),r])
    N=R.diff(t).cross(R.diff(r))
    eq(N.dot(s.Matrix([r*s.cos(t),r*s.sin(t),0])),r*r)
    eq(s.integrate(r*r,(r,0,rmax)),rmax**3/3)
    v=s.symbols('v',real=True)
    ang=q(125,12)*(1+v*v)**2/(1+4*v*v)**3
    eq(s.integrate(ang,(v,-s.oo,s.oo)),q(7375,3072)*pi)
    # TK013: evaluate an explicit derivative and the two independent pieces.
    X=s.cos(t)+t*s.sin(t); Y=s.sin(t)-t*s.cos(t)
    eq(s.trigsimp(X**2+Y**2),1+t*t)
    eq(s.trigsimp(X*s.diff(Y,t)-Y*s.diff(X,t)),t*t)
    eq(s.integrate(t*t*(1+t*t),(t,0,2*pi))+s.integrate(1+y*y,(y,-2*pi,0)),
       2*pi+16*pi**3/3+32*pi**5/5)
    # XZ013: obtain the mixed horizontal moments from an antiderivative in height.
    height=s.integrate(1-z*z,(z,-1,1))
    eq(height*s.integrate(s.cos(t)*s.sin(t),(t,-pi/4,pi/2)),q(1,3))
    eq(height*s.integrate(s.cos(2*t),(t,-pi/4,pi/2)),q(2,3))
    # XZ014: directly verify the unit-height-speed orbit and its admissible endpoint family.
    curve=s.Matrix([s.cos(t),s.sin(t),t])
    for term in curve.diff(t)-s.Matrix([-curve[1],curve[0],1]):
        eq(term,0)
    k=s.symbols('k',integer=True,nonnegative=True)
    h=pi/2+2*k*pi
    eq(s.cos(h),0)
    eq(s.sin(h),1)
    # PD007--008: explicit winding test and exact equality criterion in the positive octant.
    n=s.symbols('n',integer=True,positive=True)
    X=s.cos(n*n*t)/n; Y=s.sin(n*n*t)/n
    eq(s.trigsimp(X*X+Y*Y),1/n**2)
    eq(s.trigsimp(X*Y.diff(t)-Y*X.diff(t)),1)
    eq(s.expand((x+y+z)**2-x*x-y*y-z*z),2*(x*y+x*z+y*z))
    # JS012: evaluate the two polynomial gradient pieces using the parametric derivatives.
    c=s.symbols('c',real=True)
    a,b=s.symbols('a b',positive=True)
    X=c+a*s.cos(t)+b*s.sin(t); Y=b*s.sin(t)
    U=2*x+x*y*y+y**3; V=x*x+x*y+y*y
    f=lambda W:(W.diff(x)*X.diff(t)+W.diff(y)*Y.diff(t)).subs({x:X,y:Y},simultaneous=True)
    eq(s.integrate(s.expand(f(U)),(t,0,pi))+s.integrate(s.expand(f(V)),(t,pi,2*pi)),4*a*(c-1))
    # JS013: length/closure plus an exact regularized objective limit.
    w=1+s.cos(2*t)
    e,L=s.symbols('e L',positive=True)
    speed=L*(w+e)/(2*pi*(1+e))
    eq(s.integrate(speed,(t,0,2*pi)),L)
    eq(speed.subs(t,t+pi),speed)
    eq(s.integrate(speed*s.cos(t),(t,0,2*pi)),0)
    eq(s.integrate(speed*s.sin(t),(t,0,2*pi)),0)
    # w^2/(w+e) = w-e+e^2/(w+e); integral of latter reciprocal by half-angle formula.
    eq(w*w/(w+e)-(w-e+e*e/(w+e)),0)
    cost=2*pi*(1+e)/L*(2*pi*(1-e)+2*pi*e**2/s.sqrt(e*(e+2)))
    eq(s.limit(cost,e,0,dir='+'),4*pi**2/L)
    # ZM014: test the complete triple product symbolically with arbitrary radial derivatives.
    phi=s.symbols('phi',real=True)
    P=s.Function('P')(phi,t)
    om=s.Matrix([s.sin(phi)*s.cos(t),s.sin(phi)*s.sin(t),s.cos(phi)])
    A=P*om
    eq(s.trigsimp(s.expand(om.dot(A.diff(phi).cross(A.diff(t))))),P**2*s.sin(phi))
    # ZM015: first and second coordinates of the torque integrand under divergence.
    g1,g2,g3,c1,c2,c3,p0=s.symbols('g1 g2 g3 c1 c2 c3 p0',real=True)
    p=p0+g1*x+g2*y+g3*z
    G=s.Matrix([g1,g2,g3])
    offset=s.Matrix([x-c1,y-c2,z-c3])
    torque=offset.cross(G)
    for i,d in enumerate((x,y,z)):
        eq(p.diff(d),G[i])
    eq((p*offset[1]).diff(z)-(p*offset[2]).diff(y),torque[0])
    eq((p*offset[2]).diff(x)-(p*offset[0]).diff(z),torque[1])
    eq((p*offset[0]).diff(y)-(p*offset[1]).diff(x),torque[2])
check_ch11_increment_88()

# Chapter 12, round 14: exact checks of cutoffs, alternate branches and Fourier constants.
def check_ch12_r14():
    from fractions import Fraction as F
    from math import atan as at, cos as co, exp as ex, fsum as fs, log as lg, pi as pp
    from math import isqrt
    x0=s.symbols('t_ga88', real=True)
    # TK009: finite rectangle squeeze, with both differences strict.
    for h in (.125,.4,1,2):
        for N in (1,7,20):
            right=h*fs(1/(1+(n*h)**2) for n in range(1,N+1))
            left=right+h*(1-1/(1+(N*h)**2))
            check(right < at(N*h) < left)
    # TK010: direct integer weights and an independent square-exponent sum.
    for N in (1,2,4,8):
        for x1 in (F(1,2),F(2,3)):
            direct=sum((1+isqrt(n-1))*x1**(n-1) for n in range(1,N*N+1))
            check((1-x1)*direct+N*x1**(N*N)==sum(x1**(k*k) for k in range(N)))
    # XZ012: both block bounds and exact exponent conversion in the bad branch.
    for K in (1,3,8,20):
        V=sum(F(1,n*n) for n in range(K*K,(K+1)**2))
        check(F(2*K+1,(K+1)**4) < V < F(2*K+1,K**4))
    beta=s.symbols('beta_ga88', real=True)
    eq(beta-2*(beta+1)/2,-1)
    # XZ013: quotient iteration retains factors 1,2,6, not 1 alone.
    for p in (-2,0,.5,1,3):
        val=1.0
        for n in range(1,13):
            hc=fs(1/j for j in range(1,n+1))
            c=[1,2,6][(n-1)%3]
            check(abs(val/c-ex(-p*(hc-1))) < 1e-11)
            val*=([2,3,1/6][(n-1)%3])*ex(-p/(n+1))
    # PD015: finite strict-greedy model, using a thinning of the harmonic sequence
    # whose retained indices have increasing gaps (n_k = floor(k log(k+1))+k).
    ix=[int(k*lg(k+1))+k for k in range(1,6001)]
    check(all(a<b for a,b in zip(ix,ix[1:])))
    for target in (.1, .75, 1.25):
        running=0.0
        retained=[]
        for j in ix:
            c=1/j
            if running+c<target:
                running+=c
                retained.append(j)
        check(0<target-running<2e-4)
        check(all(i<j for i,j in zip(retained,retained[1:])))
    # PD016: the dyadic log gaps survive the prescribed weighting exactly.
    for k in (2,3,5,8,10):
        N0,N=2**(2**(k-1)),2**(2**k)
        check(N0+1 <= 2*N0 and N == N0*N0)
        lb=F(2**k-2**(k-1)-1,2**k)
        check(lb >= F(1,4))
    # JS011: Fourier series closed form independently reconstructed by summation.
    for rr in (.15,.4,.8):
        for xx in (0,.5,2,pp):
            direct=1+2*fs(rr**n*co(n*xx) for n in range(1,301))
            closed=(1-rr*rr)/(1-2*rr*co(xx)+rr*rr)
            check(abs(direct-closed)<1e-12)
        check(abs((1-rr*rr)/(1-2*rr+rr*rr)-(1+rr)/(1-rr))<1e-12)
        check(abs((1-rr*rr)/(1+2*rr+rr*rr)-(1-rr)/(1+rr))<1e-12)
    eq(s.integrate(2/(1+x0*x0), (x0,-1,1))/(2*s.pi),s.Rational(1,2))
    # JS012: independent differentiation gives coefficients at three centers.
    fun=1/((x0-1)*(x0-5))
    for c in (0,2,3):
        for j in range(6):
            eq(fun.diff(x0,j).subs(x0,c)/s.factorial(j),
               s.Rational((-1)**j,4)*(s.Integer(c-5)**(-j-1)-s.Integer(c-1)**(-j-1)))
    # ZM012: equality of the counterexample's generating function and check
    # the two quantitative estimates used in the proof.
    r=s.symbols('r_ga88', positive=True)
    eq(s.limit(r/(1+r),r,1,dir="-"),s.Rational(1,2))
    for J in (1,2,3,9):
        eq(sum((-1)**(j-1)*r**j for j in range(1,J+1)),r*(1-(-r)**J)/(1+r))
    for N in (1,7,39,117):
        R=ex(-1/N)
        check(all(1-R**j <= j/N+1e-15 for j in range(1,N+1)))
        check(R**(N+1)/(N*(1-R)) < 1)
    # ZM013: calculate several exact Fourier coefficients directly for both cases.
    for nn in (1,2,3,4):
        for poly in (x0,x0*x0,x0+x0*x0):
            aa=s.integrate(poly*s.cos(nn*x0),(x0,-s.pi,s.pi))/s.pi
            bb=s.integrate(poly*s.sin(nn*x0),(x0,-s.pi,s.pi))/s.pi
            eq(aa,0 if poly==x0 else 4*s.Rational((-1)**nn,nn**2))
            eq(bb,(-1)**(nn+1)*(poly.subs(x0,s.pi)-poly.subs(x0,-s.pi))/(s.pi*nn))
    for ident,key in [('12-XZ012','C'),('12-XZ013','A'),('12-PD015','正确。'),('12-PD016','错误。')]:
        check(next(row[6] for row in bank if row[0]==ident)==key)
check_ch12_r14()

def check_root_extras88():
    sp=s
    a,b,x,y,z,t,r=sp.symbols('r14a r14b r14x r14y r14z r14t r14r',real=True)
    for aa,bb in [(0,1),(Q(1,2),2),(-Q(3,4),-2)]:
        aa,bb=map(sp.sympify,(aa,bb))
        eq(x*x+y*y-(aa*x+bb)**2,(1-aa**2)*(x-aa*bb/(1-aa**2))**2+y*y-bb**2/(1-aa**2))
        eq(1-(1-aa**2)/(1+aa**2),2*aa**2/(1+aa**2))
    for aa in [-2,2]:
        d=aa*aa-1
        eq(x*x+y*y-(aa*x+1)**2,y*y-d*(x+Q(aa,d))**2+Q(1,d))
    # Verify the polar trace independently on three separated angular modes.
    R=sp.sqrt(x*x+y*y)
    for radial,expected in [(R**3,9*R),(y*R**2,8*y),(R*(x*x-y*y),5*(x*x-y*y)/R)]:
        eq(sp.diff(radial,x,2)+sp.diff(radial,y,2),expected)
    # Alternate wedge coordinates, x as scale and u=y/x as the slope.
    # Jacobian x cancels x+y=x(1+u), and the x cutoff is 1/sqrt(u).
    u=sp.symbols('r14slope',positive=True)
    eq(sp.integrate((1-u*x*x)/(1+u),(x,0,1/sp.sqrt(u))),2/(3*sp.sqrt(u)*(1+u)))
    eq(sp.integrate(2/(3*sp.sqrt(u)*(1+u)),(u,0,sp.oo)),2*sp.pi/3)
    B=sp.Matrix([2*x+y*z,x*z+3*y,x*y+z])
    U=sp.integrate(B[2],z)-sp.integrate(B[2],z).subs(z,0)
    for k,v in zip((x,y,z),B-B.subs(z,0).multiply_elementwise(sp.Matrix([1,1,0]))):
        eq(sp.diff(U,k),v)
    formula=sp.atan((2*x-1)/sp.sqrt(3))+sp.pi/6
    eq(sp.diff(formula,x),(sp.sqrt(3)/2)/(1-x+x*x))
    for xx,key in [(0,0),(1,sp.pi/3),(-1,-sp.pi/6)]:
        eq(formula.subs(x,xx),key)
    for ident,key in [('8-PD013','错误。'),('12-XZ014','D')]:
        check(next(row[6] for row in bank if row[0]==ident)==key)
check_root_extras88()

print(f'第十四批另通过 {checks-before_batch14} 项；十四批累计 {checks} 项独立数学回归和客观题键检查。')

# Batch 15: independently derived identities, limiting branches and objective keys.
before_batch15=checks

# Round 15, ch. 8: verify exact geometry with explicit points and vector invariants.
def check_ch8_round15():
    from sympy import Matrix as V
    X,Y,Z,T=s.symbols('g89x g89y g89z g89t',real=True)
    for sign in (-1,1):
        C=V([0,s.sqrt(15)/2,sign*s.sqrt(5)/2]); norm=V([0,s.sqrt(3),sign])
        e=V([1,0,0]); f=V([0,Q(1,2),-sign*s.sqrt(3)/2])
        eq(C.norm(),s.sqrt(5)); eq(C.dot(norm),2*s.sqrt(5))
        eq(norm.dot(f),0);eq(f.norm(),1)
        for angle in [0,s.pi/6,s.pi/3,s.pi/2,2*s.pi/3]:
            P=C+2*s.cos(angle)*e+2*s.sin(angle)*f
            eq(P.norm(),3);eq(P.dot(norm),2*s.sqrt(5))
            eq(P[0]**2/4+(P[1]-s.sqrt(15)/2)**2,1)
    def turn(P,O,dir0):
        vv=P-O
        return O+2*vv.dot(dir0)*dir0-vv
    P=V([X,Y,Z]); merge=turn(turn(P,V([0,0,0]),V([1,0,0])),V([0,0,1]),V([0,1,0]))
    check(merge==V([-X,-Y,Z+2])); check(s.solve(list(merge-P),[X,Y,Z])==[])
    for a0,wanted in [(0,1),(1,1),(-1,1),(2,2),(Q(1,2),2)]:
        poly=(1+a0*T)**2-T*T-1
        check(len(s.solve(poly,T))==wanted)
        eq(V([1,0,a0]).dot(V([0,1,-1])),-a0)
    alpha,beta,co=s.symbols('g89alpha g89beta g89co',real=True)
    dd=V([alpha,co*beta,0]); hh=V([-beta,co*alpha,0])
    eq(dd.dot(hh),(co**2-1)*alpha*beta)
    for m0 in (Q(1,2),Q(2,3)):
        check(V([2,m0,0]).dot(V([-1,2*m0,0]))!=0)
        eq(V([2,0,0]).dot(V([0,m0,0])),0)
    A,B,C,D=[V(v) for v in [(0,0,0),(2,2,0),(1,0,1),(0,1,1)]]
    from itertools import combinations
    for bb,cc in combinations([B,C,D],2):
        eq(bb.dot(cc)/(bb.norm()*cc.norm()),Q(1,2))
    nn=(C-B).cross(D-B); FF=A+nn.dot(B-A)*nn/nn.dot(nn)
    check(FF==V([Q(4,11),Q(4,11),Q(12,11)]))
    eq((FF-B).dot(nn),0); check(FF[2]>max(PP[2] for PP in [B,C,D]))
    for xx in [0,Q(1,2),Q(3,4)]:
        R=s.sqrt(Q(4,3)-xx**2)-1/s.sqrt(3)
        for ang in [s.pi/6,s.pi/4]:
            PP=V([xx,R*s.cos(ang),R*s.sin(ang)])
            Pa=V([-1,0,0])-PP; Pb=V([1,0,0])-PP
            eq(Pa.dot(Pb)/(Pa.norm()*Pb.norm()),-Q(1,2))
    for yy in (-2,2):
        AA,BB,CC,DD=[V(w) for w in [(1,0,0),(1,yy,0),(0,yy,2),(0,0,2)]]
        check(AA+CC==BB+DD)
        eq((BB-AA).dot(DD-AA),0)
        eq((BB-AA).cross(DD-AA).norm(),2*s.sqrt(5))
        eq((CC-AA).norm(),(DD-BB).norm())
    def squares(B,C,D):
        return (C-B).cross(D-B).norm()**2,sum(w.cross(v).norm()**2 for w,v in [(B,C),(C,D),(D,B)])
    for trip in [(V([2,0,0]),V([0,3,0]),V([0,0,4])),(V([1,0,0]),V([0,1,0]),V([2,2,1]))]:
        eq(*squares(*trip))
    eq(V([1,0,0]).dot(V([2,2,1])),2)
    u0,v0=V([2,1,0]),V([0,1,3]); offset=V([1,1,1]); A0=V([0,0,0])
    det=u0.cross(v0).dot(offset)
    check(det!=0)
    for ts,tt in [(0,0),(1,1),(Q(-2,3),Q(5,7))]:
        P0=A0+ts*u0; Q0=offset+tt*v0; n0=Q0-P0
        eq(u0.cross(v0).dot(n0),det)
        proj=lambda r:r-r.dot(n0)*n0/n0.dot(n0)
        check(proj(P0)==proj(Q0));check(proj(u0).cross(proj(v0)).norm()>0)
        check((P0+Q0)/2==(A0+offset)/2+ts*u0/2+tt*v0/2)
    for ident,key in [('8-XZ013','A'),('8-XZ014','D'),('8-PD014','正确。'),('8-PD015','错误。')]:
        check(next(row[6] for row in bank if row[0]==ident)==key)
check_ch8_round15()

# Chapter 9: independently differentiate all printed expressions and check boundary cases.
def chapter9_batch15():
    import sympy as sp
    R=sp.Rational
    x,y,z,h,k,t,r,w,a,b,c,d,e,A,B,C,D,E,K=sp.symbols('x y z h k t r w a b c d e A B C D E K',real=True)
    # TK015: compute the angular coefficient directly from the original exponential cosine.
    expr=sp.exp(r*sp.cos(t))*sp.cos(r*sp.sin(t))-1-r*sp.cos(t)-r**2*(sp.cos(t)**2-sp.sin(t)**2)/2
    for n in (0,1,2):
        eq(expr.diff(r,n).subs(r,0),0)
    v=expr.diff(r,3).subs(r,0)/6
    eq(sp.expand_trig(sp.cos(3*t))/6,sp.trigsimp(v,method='fu'))
    eq(v.subs(t,0),R(1,6))
    for j in range(6):
        eq(v.subs(t,sp.pi/6+j*sp.pi/3),0)
    # TK016: a generic quadratic outer model has all the required derivatives at 1.
    f=sp.exp(x)+y*y+x*y
    comp=2*(f-1)+c*(f-1)**2/2
    M=sp.hessian(comp,(x,y)).subs({x:0,y:0})
    F=(sp.Matrix([[h,k]])*M*sp.Matrix([h,k]))[0]
    eq(F,4*(k+h/2)**2+(1+c)*h*h);eq(M.det(),4*(c+1))
    eq(F.subs(k,-h/2),(1+c)*h*h)
    eq((M.subs(c,-1)*sp.Matrix([2,-1])).dot(sp.Matrix([h,k])),0)
    # TK017: get a unit normal by differentiating the parametrized graph and taking a cross product.
    pos=sp.Matrix([x,y,x*x+3*x*y+2*y*y])
    n=pos.diff(x).cross(pos.diff(y)).subs({x:t,y:-t})
    n=n/n.norm()
    dn=n.diff(t).subs(t,0)
    for value,want in zip(dn,[1,1,0]): eq(value,want)
    eq(dn.norm(),sp.sqrt(2))
    # XZ013: parameterize the minimizer inversely using y, no implicit derivative implementation.
    xx=-(6*y+4*y**3)/4
    FF=2*x*x+4*x*y+3*y*y+y**4+2*x
    eq(FF.diff(y).subs(x,xx),0)
    slope=1/xx.diff(y)
    eq(slope,-2/(3+6*y*y));eq(slope.subs(y,0),-R(2,3))
    eq(((FF.subs(x,xx)).diff(y)/xx.diff(y)).diff(y).subs(y,0)/xx.diff(y).subs(y,0),R(4,3))
    # XZ014: check the proposed plane reproduces both slopes on their original traces.
    plane=1+R(5,3)*(x-1)+R(2,3)*(y-1)
    eq(plane.subs({x:1,y:1}),1)
    eq(plane.subs({x:t,y:t*t}).diff(t).subs(t,1),3)
    eq(plane.subs({x:t*t,y:t}).diff(t).subs(t,1),4)
    # PD014,15,16: check the strict perturbation and the two distinct directional mechanisms.
    eq((x*x+y*y).diff(x,2)+4*(x*x+y*y).diff(y,2),10)
    q=t*t*a/2+t**3*b
    eq((q+q.subs(t,-t))/2,t*t*a/2)
    ratio=x/y
    eq(ratio.subs(x,c*y),c)
    RM=sp.hessian(ratio,(x,y)).subs({x:0,y:1})
    form=lambda H,h,k:(sp.Matrix([[h,k]])*H*sp.Matrix([h,k]))[0]
    eq(form(RM,1,1),-2);eq(form(RM,1,-1),2)
    # JS014: substitute the complete polynomial family; differentiate the compatibility relation separately.
    solution=-A*(x**4+y**4-6*x*x*y*y)/24+B*x*y+C*(x*x-y*y)/2+D*x+E*y+K
    eq(solution.diff(x,2)+solution.diff(y,2),0)
    eq(solution.diff(x,y),A*x*y+B)
    ht=sp.Function('h')(t)
    xy=ht.subs(t,x*y)
    eq(xy.diff(x,2)+xy.diff(y,2),(x*x+y*y)*ht.diff(t,2).subs(t,x*y))
    # JS015: regularity, direction, and unit-speed change checked in the original coordinates.
    P={x:1,y:1,z:1}
    grad=lambda ff:sp.Matrix([ff.diff(j) for j in (x,y,z)])
    F1=x*x+y*y+z*z;F2=x+2*y+3*z*z;Q1=x*x*y+z*z
    eq(F1.subs(P),3);eq(F2.subs(P),6)
    v=grad(F1).subs(P).cross(grad(F2).subs(P))
    check(v[0]>0)
    eq(v.dot(grad(F1).subs(P)),0);eq(v.dot(grad(F2).subs(P)),0)
    eq(v.dot(grad(Q1).subs(P))/v.norm(),5/sp.sqrt(42))
    # ZM013: curved-test coefficient, equality counterexamples and sharp change of sign.
    q=y*y+a*x*x*y+b*x**4
    eq(q.subs(y,-a*x*x/2),(b-a*a/4)*x**4)
    eq(q.subs(x,0),y*y)
    for sign in [-1,1]:
        demo=(y+a*x*x/2)**2+sign*x**6
        eq(demo.subs(y,-a*x*x/2),sign*x**6)
        eq(sp.limit((demo-q.subs(b,a*a/4)).subs(y,-a*x*x/2)/x**4,x,0),0)
    # ZM014: non-strict edge conditions permit only the origin as stationary point.
    square=x*x+y*y
    check(sp.solve([square.diff(x),square.diff(y)],[x,y])=={x:0,y:0})
    for q1,x0,want in [(x,0,0),(x,1,2),(y,0,0),(y,1,2)]:
        eq(square.diff(q1).subs(q1,x0),want)
    # ZM015: the exact Gram matrix gives the norm scaling and verifies all angles.
    J=sp.Matrix([sp.exp(x)*sp.cos(y),sp.exp(x)*sp.sin(y)]).jacobian((x,y))
    JTJ=J.T*J
    eq(JTJ[0,0],sp.exp(2*x));eq(JTJ[1,1],sp.exp(2*x))
    eq(JTJ[0,1],0);eq(J.det(),sp.exp(2*x))
chapter9_batch15()

def round15_ch10():
    import sympy as S
    X,Y,Z,T,U,V,A,B,H,R=S.symbols('X Y Z T U V A B H R',real=True)
    Q=S.Rational
    # TK013: integrate the angular tail area instead of integrating theta weighted by slices.
    angular_tail=S.pi/2-T-S.sin(2*T)/2
    eq(S.integrate(angular_tail,(T,0,S.pi/2))/(S.pi/2),S.pi/4-1/S.pi)
    eq(angular_tail.subs(T,0),S.pi/2)
    # TK014: cylinders of fixed radius with height 2 sqrt(R^2-r^2).
    r=S.symbols('r',positive=True)
    mass=S.integrate(4*S.pi*r*S.sqrt(2-r*r),(r,1,S.sqrt(2)))
    inertia=S.integrate(4*S.pi*r**3*S.sqrt(2-r*r),(r,1,S.sqrt(2)))
    eq(mass,4*S.pi/3);eq(inertia,28*S.pi/15)
    eq(inertia/mass,Q(7,5))
    # TK015: gravitational kernel independently written in r^2 variable.
    h=S.symbols('h',positive=True)
    J=S.integrate(h/2/(h*h+X)**Q(3,2),(X,1,64))
    eq(J.subs(h,4/S.sqrt(5)),3/S.sqrt(21))
    eq(S.diff(J,h).subs(h,4/S.sqrt(5)),0)
    for ht,sign in [(1,1),(3,-1)]:
        check(float(S.diff(J,h).subs(h,ht))*sign>0)
    # XZ013: polynomial weights checked directly in the original square.
    for pp in range(5):
        v1=S.integrate(S.integrate((X+Y)**pp*(X-Y)**2,(Y,0,1)),(X,0,1))
        v2=(S.integrate(T**(pp+3),(T,0,1))+S.integrate(T**pp*(2-T)**3,(T,1,2)))/3
        eq(v1,v2)
    # XZ014: direct axis-aligned slices, with no use of sum-product change of variables.
    R1=2*S.integrate(S.integrate(X-Y,(Y,1/(4*X),X)),(X,Q(1,2),1))
    eq(R1,Q(5,48))
    e1=S.Matrix([X+Y,X*Y]).jacobian([X,Y]).det()
    eq(e1,X-Y)
    # PD015: shifted strips through an affine graph, and nonconvex example if convexity is dropped.
    jump=S.expand((4-3*X)-(1-3*X))
    eq(S.integrate(S.integrate(1,(Y,1-3*X,4-3*X)),(X,T,T+H)),3*H)
    eq(S.integrate((X**2+1)-X**2,(X,T,T+H)),H)
    check((S.Integer(1)+2)/2>1+Q(1,2)**2)
    eq(jump,3)
    # PD016: integrate the two actual polygons in Cartesian slices.
    rect=S.integrate(S.integrate(X*X+Y*Y,(X,-Q(3,2),Q(3,2))),(Y,-Q(1,2),Q(1,2)))
    # rhombus generated by (2,0) and (sqrt(7)/2, 3/2), center at origin.
    shift=S.sqrt(7)*Y/3
    rhombus=S.integrate(S.integrate(X*X+Y*Y,(X,shift-1,shift+1)),(Y,-Q(3,4),Q(3,4)))
    eq(rect,Q(5,2));eq(rhombus,2)
    eq(S.sqrt((S.sqrt(7)/2)**2+Q(3,2)**2),2)
    # JS015: 3-4-5 triangle, nearest-side distances integrated on the three
    # triangles with the incenter as common apex, each with altitude 1.
    for k,target in [(0,6),(1,2),(2,1)]:
        eq(sum(S.integrate(s*T**k*(1-T),(T,0,1)) for s in [3,4,5]),target)
    eq((S.sqrt(3)/4)/(Q(3,2)),S.sqrt((S.sqrt(3)/4)/(3*S.sqrt(3))))
    # JS016: use horizontal slices; log appears only before integrating z.
    mass2=S.integrate(-2*S.pi*Z*S.log(Z),(Z,0,1))
    moment2=S.integrate(-2*S.pi*Z**2*S.log(Z),(Z,0,1))
    eq(mass2,S.pi/2);eq(moment2,2*S.pi/9);eq(moment2/mass2,Q(4,9))
    # ZM013: direct polygon area and line transformation.
    points=[(0,0),(A/(1+A),0),(A/(1+A+B),B/(1+A+B)),(0,B/(1+B))]
    area=sum(x1*y2-x2*y1 for (x1,y1),(x2,y2) in zip(points,points[1:]+points[:1]))/2
    formula=(1-1/(1+A)-1/(1+B)+1/(1+A+B))/2
    eq(area,formula)
    f=S.Matrix([X/(1+X+Y),Y/(1+X+Y)])
    eq(f.jacobian([X,Y]).det(),1/(1+X+Y)**3)
    # ZM014: affine density gives an interior centroid in a nonsymmetric example,
    # verified against all three constraints and the defining dot-product identity.
    f=1+X+2*Y
    av=lambda q: S.integrate(S.integrate(q*f,(Y,0,1-X/2)),(X,0,2))
    M=av(1);px=av(X)/M;py=av(Y)/M
    check(px>0);check(py>0);check(px/2+py<1)
    eq(av(7*(X-px)-5*(Y-py)),0)
round15_ch10()

# Chapter 11: offset moments, weighted paths, and flux/work under deformations.
def check_ch11_increment_89():
    import sympy as S
    x,y,z,t,h,u,v,a,b,c,e=S.symbols('x y z t h u v a b c e',real=True)
    q=S.Rational
    pi=S.pi
    # TK014: direct edge sweep and circular-arc sweep, independently integrate x over each piece.
    # Right-triangle CCW orientations: (0,0)->(2,0)->(0,1)->(0,0).
    edges=[((0,0),(2,0)),((2,0),(0,1)),((0,1),(0,0))]
    strip=0
    for (x0,y0),(x1,y1) in edges:
        ell=S.sqrt((x1-x0)**2+(y1-y0)**2)
        nx=(y1-y0)/ell
        strip+=S.integrate(ell*(x0+t*(x1-x0)+u*nx),(t,0,1),(u,0,h))
    eq(S.expand(strip).coeff(h,2),0)
    turn=S.atan(2)+pi/2
    eq(S.integrate(2*u,(u,0,h),(t,-pi/2,S.atan(2))),h*h*turn)
    eq(S.tan(pi/2-S.atan(2)),q(1,2))
    # TK015: directly extract the constant Laurent coefficient of the three original integrands.
    w=S.symbols('w',nonzero=True)
    cos=lambda k:(w**k+w**-k)/2
    sin=lambda k:(w**k-w**-k)/(2*S.I)
    dt=lambda f:S.I*w*f.diff(w)
    whole=lambda f:2*pi*S.expand(f).coeff(w,0)
    X=cos(2); Y=sin(3); Z=a*cos(1)+b*cos(5)+sin(4)
    eq(whole(Y*Z*dt(X)),pi*(b-a))
    eq(whole(X*Z*dt(Y)),3*pi*(a+b)/2)
    eq(whole(X*Y*dt(Z)).subs({a:1,b:2}),-11*pi/2)
    # XZ015: edge-by-edge line integration, avoiding Green or an inverse mapping.
    def square_map(X,Y):
        return X**2-Y**2,2*X*Y
    val=0
    for U,V in [(t,0*t),(1+0*t,t),(1-t,1-t)]:
        X,Y=square_map(U,V)
        val+=S.integrate(X*Y.diff(t)-Y*X.diff(t),(t,0,1))
    eq(val,q(8,3))
    # XZ016: check potential derivative along the actual saddle boundary and surface kernel.
    X=S.cos(t);Y=S.sin(t);Z=1+X*Y
    eq(S.integrate(S.diff(X*Y*Z,t),(t,0,2*pi)),0)
    U=S.Matrix([x,y,1+x*y]); N=U.diff(x).cross(U.diff(y))
    P=S.Matrix([y*z,x*z,x*y]).subs(z,1+x*y)
    r=S.symbols('r',nonnegative=True)
    eq(S.integrate(S.expand_trig((N.dot(P)).subs({x:r*S.cos(t),y:r*S.sin(t)}))*r,(t,0,2*pi),(r,0,1)),-pi/2)
    # PD009: translation-period cancellation and fixed-width counterexample.
    eq(S.sin(2*pi*(x+1))-S.sin(2*pi*x),0)
    eq(S.sin(2*pi*q(1,4))-S.sin(0),1)
    # PD010: check an explicit compact surface; signed and unsigned projections differ.
    eq(S.integrate(S.Abs(z),(z,-1,1))*2*pi,2*pi)
    eq(S.integrate(z,(z,-1,1))*2*pi,0)
    # JS014: energy divergence identity and linear harmonic nonuniqueness family.
    coords=(x,y,z); f=S.Function('f')(*coords)
    eq(sum((f*f.diff(Q)).diff(Q) for Q in coords),
       sum(f.diff(Q)**2+f*f.diff(Q,2) for Q in coords))
    g=-b+a*x
    eq(sum(g.diff(Q,2) for Q in coords),0)
    eq(sum(g.diff(Q)*Q for Q in coords)-g,b)
    # JS015: full two-direction position moments, retaining density as a material law.
    density=1+x*u/2
    eq(S.integrate(density,(u,-1,1),(x,0,1)),2)
    eq(S.integrate(u*density,(u,0,1),(x,0,1)),q(7,12))
    eq(S.integrate(u*density,(u,-1,0),(x,0,1)),-q(5,12))
    # JS016: independently check the complete Cartesian speed and the antiderivatives.
    Z=S.tanh(t); r=S.Matrix([S.cos(t)/S.cosh(t),S.sin(t)/S.cosh(t),Z])
    eq(S.trigsimp(r.diff(t).dot(r.diff(t))),2/S.cosh(t)**2)
    eq(S.simplify(S.diff(S.atan(S.sinh(t)),t)-1/S.cosh(t)),0)
    eq(S.diff(-1/S.cosh(t),t),Z/S.cosh(t))
    eq(S.limit(S.atan(S.sinh(t)),t,S.oo)-S.atan(0),pi/2)
    # ZM017: moving graph integrand identity for polynomial probe fields and crossing heights.
    P=x*y+z**2;Q=y*z+x**2;R=z*x*y+z**3
    G=x+x*y;H=y-y*y
    JA=S.integrate(P,(z,H,G));JB=S.integrate(Q,(z,H,G))
    def patch(g):
        return R.subs(z,g)-P.subs(z,g)*g.diff(x)-Q.subs(z,g)*g.diff(y)
    D=P.diff(x)+Q.diff(y)+R.diff(z)
    eq(patch(G)-patch(H),S.integrate(D,(z,H,G))-JA.diff(x)-JB.diff(y))
    # ZM018: symbolic differential identity fixing the cross-product order.
    J=S.Matrix([[S.Symbol(f'jx{i}{j}') for j in range(3)] for i in range(3)])
    U=S.Matrix(S.symbols('U0:3')); V=S.Matrix(S.symbols('V0:3'))
    K=S.Matrix([J[2,1]-J[1,2],J[0,2]-J[2,0],J[1,0]-J[0,1]])
    eq(V.dot(J*U)-U.dot(J*V),K.dot(U.cross(V)))
    eq(S.integrate((1-u)*a+u*b,(u,0,1)),(a+b)/2)
check_ch11_increment_89()

# Chapter 12, round 15: direct finite identities, asymptotic probes and sharp counterexamples.
def verify_r15_c12():
    from math import cos, exp, log, log2, fsum, isclose, pi, floor
    from fractions import Fraction as F
    from math import comb
    import mpmath as mp
    mp0=mp.mp.clone()
    mp0.dps=45
    x=s.symbols('x_ga89c12',real=True)
    R=s.Rational
    for X in (F(1,3),F(4,5)):
        for m in (2,3,5):
            left=sum(X**(2**j-1) for j in range(1,m+1))
            right=X+X*sum((X**2)**(2**j-1) for j in range(1,m))
            check(left==right)
    for d in (1.e-2,1.e-4,1.e-6,1.e-8):
        m=floor(log2(1/d))
        near=fsum((1-d)**(2**j-1) for j in range(1,m+1))
        check(0<m-near<2)
        tail=fsum(exp((2**j-1)*mp0.log1p(-d)) for j in range(m+1,m+16))
        check(0<tail<2)
    for r0 in (0.25,0.8,0.93,0.998):
        h=1-r0
        N=int(50/h)
        excess=h*fsum(r0**(n-1)*log(h*n) for n in range(1,N+1))
        check(abs(excess)<1)
        check(h*h*fsum(n*r0**(n-1) for n in range(1,N+1))<=1+1e-14)
    r=(s.sqrt(5)-1)/2
    big=(s.sqrt(5)+1)/2
    eq((1-x/r)*(1+x/big),1-x-x*x)
    eq(2*(1-r/big),2*r)
    for j in range(1,11):
        by_comp=sum(R(comb(n,j-n),n) for n in range((j+1)//2,j+1))
        eq(by_comp,(r**(-j)+(-1)**j*big**(-j))/j)
    # Bounded-displacement counterexample: entire blocks are preserved, while mid-block lift approaches 1.
    for beta in (.25,.5,.72):
        m=10**7+1
        ell=floor(m**beta)
        batch=list(range(m,m+2*ell))
        perm=batch[::2]+batch[1::2]
        check(sorted(perm)==batch)
        check(max(abs(i-j) for i,j in zip(perm,batch))<=2*ell)
        check(abs(fsum(j**(-beta) for j in perm[:ell])-1)<.05)
    v=s.symbols('v_r15',real=True)
    eq(s.expand_trig(2*s.sin(v)-s.sin(2*v)),2*s.sin(v)*(1-s.cos(v)))
    eq(s.limit((2*s.sin(v)-s.sin(2*v))/v**3,v,0),1)
    eq(s.limit((2*s.cos(v)+s.cos(2*v)-3)/v**2,v,0),-3)
    # Re-expansion and transport of the first nonzero Taylor coefficient.
    for ctr in (R(-2,3),R(1,4),R(3,4)):
        for m in (0,1,3,5):
            poly=s.expand((x-ctr)**m*(1+x-ctr))
            jet=[poly.diff(x,j).subs(x,ctr)/s.factorial(j) for j in range(m+1)]
            check(jet==[0]*m+[1])
    # Symmetric second-divided differences in the counterexample have positive terms.
    for hh in (R(1,10),R(1,19),R(1,37)):
        h=float(hh)
        N=int(1/h)
        D=2*fsum((1-cos(n*h))/(n**3*log(n)*h*h) for n in range(2,N+1))
        check(D>=.5*fsum(1/(n*log(n)) for n in range(2,N+1)))
    for nn in (2,3,5):
        for nn2 in (2,3,5):
            eq(s.integrate(s.cos(nn*x)*s.cos(nn2*x),(x,-s.pi,s.pi))/s.pi,int(nn==nn2))
    # Alternate harmonic images on the same frequencies; explicit finite projection.
    for lam in (R(0),R(1),R(-4,9)):
        f=sum((s.cos(6*j*x)+lam*s.cos(9*j*x))/j**2 for j in range(1,5))
        for kk,expect in ((6,1),(9,lam),(18,R(1,9)+lam/4),(36,lam/16)):
            eq(s.integrate(f*s.cos(kk*x),(x,-s.pi,s.pi))/s.pi,expect)
    eq(s.limit((s.log(1+v)-v)/v**2,v,0),-R(1,2))
    for N in (10,100,1000):
        p=[(-1)**j/mp0.sqrt(j) for j in range(2,N+1)]
        product=mp0.fprod(1+t for t in p)
        check(abs(mp0.log(product)-mp0.fsum(mp0.log1p(t) for t in p))<mp0.mpf('1e-40'))
        check(abs(mp0.log(product)+mp0.fsum(mp0.mpf(1)/(2*j) for j in range(2,N+1)))<1.5)
    # Finite summation by parts and tests of the zero guard index in the converse.
    for a in ([F(1,3),F(-1,2),F(3,7),F(4,9)],[F(1),F(-1),F(2),F(-2)]):
        aw=[F((-1)**j,j+1) for j in range(len(a))]
        for N in range(1,len(a)+1):
            partial=[sum(a[:j]) for j in range(1,N+1)]
            check(sum(aw[j]*a[j] for j in range(N))==aw[N-1]*partial[-1]+
                sum((aw[j]-aw[j+1])*partial[j] for j in range(N-1)))
    for N in (12,33,48):
        w=[F((-1)**j) for j in range(N+1)]
        A=[F(0)]+[F((-1)**j,j//3+1) if j%3 else F(0) for j in range(1,N+1)]
        direct=sum(w[j]*(A[j]-A[j-1]) for j in range(1,N+1))
        check(direct==sum((w[j]-w[j+1])*A[j] for j in range(1,N)))
        check(direct>0 and A[N]==0)
    for m in (1,2,4,7):
        for n in range(1,2*m+2):
            a=fsum(cos(2*pi*n*j/m) for j in range(m))/m
            b=fsum(cos((2*j+1)*pi*n/m) for j in range(m))/m
            check(abs(a-int(n % m==0))<1.e-13)
            check(abs(b-int(n%m==0)*(-1)**(n//m))<1.e-13)
    for ident,key in [('12-XZ015','A'),('12-XZ016','B'),('12-XZ017','C'),('12-PD017','正确。'),('12-PD018','错误。')]:
        check(next(row[6] for row in bank if row[0]==ident)==key)
verify_r15_c12()
print(f'第十五批另通过 {checks-before_batch15} 项；十五批累计 {checks} 项独立数学回归和客观题键检查。')

# 第十六批：新增和替换例题的数学回归。
before_batch16 = checks

# Round 16, chapter 8: exact verification by reconstructed points and metric identities.
def qa90_ch8():
    from itertools import product, combinations
    from sympy import Matrix as V
    sx=s.sqrt(2); O=V([0,0,0]); normals=[V(v) for v in ((1,1,0),(1,0,1),(0,1,1))]
    dist=[]; planes=V.hstack(*normals).T
    for flags in product((-1,1),repeat=3):
        p=planes.inv()*(sx*V(flags))
        for n in normals: eq(s.Abs(n.dot(p))/n.norm(),1)
        dist.append(p.dot(p))
    check(dist.count(Q(11,2))==6 and dist.count(Q(3,2))==2)
    f=s.symbols('g90ct',real=True)
    n=V([1,-1,0]); projection=lambda p:p-p.dot(n)*n/2
    xy=V([s.cos(f),s.sin(2*f),s.sin(f)])
    xx=projection(xy)
    eq(xx[0],(1+2*xx[2])*s.cos(f)/2); eq(xx[0],xx[1])
    p0=xy.subs(f,7*s.pi/6); p1=xy.subs(f,11*s.pi/6)
    check(p0!=p1 and projection(p0)==projection(p1)==V([0,0,-Q(1,2)]))
    hx,hy,hz,hl=s.symbols('c8x c8y c8z c8lambda',real=True)
    form=hx**2+hy**2+hz**2-hl*(hx*hy+hy*hz+hz*hx)
    eq(form, (1-hl)*(hx**2+hy**2+hz**2)+hl*((hx-hy)**2+(hy-hz)**2+(hz-hx)**2)/2)
    for comp in ((hx,hy,hz),(hz,hx,hy),(hy,hz,hx)):
        qu,qv,qw=comp
        eq(form.subs(qw,0),(1-hl/2)*(qu**2+qv**2)+hl*(qu-qv)**2/2)
    eq(form.subs({hx:1,hy:1,hz:1,hl:1}),0)
    eq(s.discriminant(form.subs({hx:1,hy:1}),hz),4*(hl-1)*(hl+2))
    for sg in (-1,1):eq(form.subs({hx:1,hy:1,hz:(3+sg*s.sqrt(7))/2,hl:Q(3,2)}),0)
    AA=V([2,0,0]); BB=V([0,2,0])
    for tt in [Q(1,4),Q(1),Q(5,4),Q(4)]:
        TT=V([1,2,tt]); H=V([1,1,(tt*tt-1)/(2*tt)])
        for pp in [AA,BB,TT]: eq((H-pp).norm(),H.norm())
        weights=V.hstack(AA,BB,TT).inv()*H
        if tt<1: check(H[2]<0)
        elif tt==1: check(weights==V([Q(1,2),Q(1,2),0]))
        else: check(min(weights)>0 and sum(weights)<1)
    hingeA=V([0,0,0]); hingeB=V([4,0,0]); fp=V([0,3,0]); axis=V([1,0,0])
    for sign in (-1,1):
        qp=V([3,2,sign*2*s.sqrt(3)])
        eq((qp-hingeA).norm(),5);eq((qp-hingeB).norm(),s.sqrt(17));eq((qp-fp).norm(),s.sqrt(22))
        height=qp-qp.dot(axis)*axis
        eq(height.dot(fp)/(height.norm()*fp.norm()),Q(1,2))
        eq((qp-fp).dot(axis)/(qp-fp).norm(),3/s.sqrt(22))
    u,v,x0,y0=s.symbols('g90u g90v g90x g90y',real=True)
    h=(u*u+v*v)/4; n1=V([u,v,-2]); beam=V([0,0,-1]); refl=beam-2*beam.dot(n1)*n1/n1.dot(n1)
    gap=(x0*x0+y0*y0)/4-(h+(u*(x0-u)+v*(y0-v))/2)
    eq(gap,((x0-u)**2+(y0-v)**2)/4)
    beam2=(V([0,0,1])-V([u,v,h]))/(h+1)
    for lhs,rhs in zip(refl,beam2):eq(lhs,rhs)
    eq(refl.dot(n1),-beam.dot(n1));eq(refl.dot(refl),1)
    a,b,c,d=[V(w) for w in ((0,0,0),(2,0,0),(0,1,3),(0,4,5))]
    want=(b-a).cross(d-c)
    check(want.dot(c-a)!=0)
    for lam in [Q(1,5),Q(1,2),Q(2,3)]:
        ps=[(1-lam)*o+lam*q for o,q in [(a,c),(b,c),(b,d),(a,d)]]
        check(ps[0]+ps[2]==ps[1]+ps[3])
        cross=(ps[1]-ps[0]).cross(ps[3]-ps[0])
        eq(cross.norm(),lam*(1-lam)*want.norm())
        eq((ps[1]-ps[0]).dot(want),0);eq((ps[3]-ps[0]).dot(want),0)
    for item,key in [('8-XZ015','A'),('8-XZ016','D'),('8-PD016','错误。')]:
        check(next(row[6] for row in bank if row[0]==item)==key)
qa90_ch8()


def verify_r16_c9_root():
    xx,yy,ss,pp,tt,hh,ell= s.symbols('xx yy ss pp tt hh ell', real=True)
    # Check the linear part induced by a transverse trace for independent k, dx, dy.
    kk,ax,by=s.symbols('k a b',real=True)
    eq(ax*(xx-kk*yy)+(ax*kk+by)*yy,ax*xx+by*yy)
    for k in range(1,5):
        eq((tt**2*s.sin(1/tt)**2).subs(tt,1/(k*s.pi)),0)
    eq(s.limit(tt**2*s.sin(1/tt)**2,tt,0),0)
    # Unit shifts of a linear trend plus a genuinely two-variable periodic remainder.
    AA,BB=s.symbols('AA BB',real=True)
    f=AA*xx+BB*yy+s.sin(2*s.pi*xx)*s.cos(2*s.pi*yy)
    eq(f.subs(xx,xx+1)-f,AA);eq(f.subs(yy,yy+1)-f,BB)
    eq((xx*yy).subs(xx,xx+1)-xx*yy,yy)
    eq((xx*yy).subs(yy,yy+1)-xx*yy,xx)
    qq=xx**2+yy**2-s.Rational(1,2)
    for sign in (-1,1):
        eq(sum(s.diff(1+qq**3,v)**2-s.diff(1+sign*qq**3,v)**2 for v in (xx,yy)),0)
    eq((1+qq**3).subs({xx:0,yy:0}),s.Rational(7,8))
    eq((1-qq**3).subs({xx:0,yy:0}),s.Rational(9,8))
    xx_t, yy_t=tt-5*tt**2,2*tt-4*tt**2
    eq(s.series(xx_t*s.exp(yy_t)+yy_t**2,tt,0,3).removeO(), tt+tt**2)
    eq(s.series(yy_t*s.exp(xx_t)+xx_t**2,tt,0,3).removeO(),2*tt-tt**2)
    eq(s.diff(s.log(1+xx_t+yy_t),tt,2).subs(tt,0),-27)
    F=s.exp(ss**2-2*pp)*(ss**2-4*pp)
    eq((F.subs({ss:xx+yy,pp:xx*yy}, simultaneous=True)-
        s.exp(xx**2+yy**2)*(xx-yy)**2).expand(),0)
    eq(F.diff(ss).subs({ss:2,pp:1}),4*s.exp(2))
    eq(F.diff(pp).subs({ss:2,pp:1}),-4*s.exp(2))
    half=s.Rational(1,2);quarter=s.Rational(1,4)
    for xx0,yy0,l0 in ((0,0,hh),(s.sqrt(hh-half),0,half),
                       (-s.sqrt(hh-half),0,half),(0,s.sqrt((hh-quarter)/2),quarter),
                       (0,-s.sqrt((hh-quarter)/2),quarter)):
        eq(xx0*(1-2*l0),0);eq(yy0*(1-4*l0),0);eq(xx0**2+2*yy0**2+l0-hh,0)
    for ident,correct in ((21,True),(22,False),(23,True),(24,False)):
        check(next(r[6] for r in bank if r[0]==f'9-PD{ident:03d}')==('正确。' if correct else '错误。'))
verify_r16_c9_root()


# Chapter 9: exact independent identities, limits, active thresholds and counterexamples.
def chapter9_batch16():
    import sympy as sp
    R=sp.Rational
    x,y,z,u,v,t,h,k,p,q,a,b,c,L=sp.symbols('x y z u v t h k p q a b c L', real=True)
    r=sp.symbols('r',positive=True)
    V=lambda *entries:sp.Matrix(entries)
    grad=lambda f:V(f.diff(x),f.diff(y))
    # TK018: obtain the Hessian determinant by differentiating the unexpanded perspective.
    f=y*y+x**4/y**2
    eq(sp.hessian(f,(x,y)).det(),24*x*x/y**2+8*x**6/y**6)
    eq(sp.hessian(f,(x,y)).det().subs(x,0),0)
    g=sp.Function('g')
    expr=y*y*g(x/y)
    eq(sp.hessian(expr,(x,y)).det(),(2*g(t)*g(t).diff(t,2)-g(t).diff(t)**2).subs(t,x/y))
    # TK019: compare the clipped inner optima with the common feasible boundary.
    F=(x-2*y)**2+(x-1)**2
    eq(F.subs(y,1),2*x*x-6*x+5)
    eq(F.subs(y,-1),2*x*x+2*x+5)
    eq(F.subs(x,y+R(1,2)),(2*y-1)**2/2)
    eq(F.subs({x:-R(1,2),y:-1}),R(9,2))
    eq(F.subs({x:0,y:1}),5)
    # TK020: measured changes at fixed observation points.
    for gx,gy,want in [(2,1,-3),(1,-1,3)]:
        eq(V(gx,gy).dot(-V(0,3)),want)
    # TK021: transform a generic Hessian rather than using the displayed test polynomial.
    H=sp.Matrix([[a,b],[b,c]])
    eq(V(2,-1).dot(H*V(2,-1))-V(-1,1).dot(H*V(-1,1)),3*a-2*b)
    f=(x*y+x*x).subs({x:2*u-v,y:v-u})
    eq(f.diff(u,2)-f.diff(v,2),4)
    # TK022: independent coefficient extraction, and agrees with the factorial normalization.
    Q=x*x+x*y+2*y*y
    eq(sp.Poly(sp.expand(Q**3),x,y).coeff_monomial(x**3*y**3),13)
    eq(sp.diff(sp.log(1+Q),x,3,y,3).subs({x:0,y:0}),156)
    # TK023: direct first-order stationarity in original variables, then mixed derivative.
    E=p*x+q*y-sp.exp(x)-(x+y)**2/2
    qq={x:sp.log(p-q),y:q-sp.log(p-q)}
    for coord in (x,y): eq(E.diff(coord).subs(qq),0)
    eq(E.subs(qq).diff(p,q),-1/(p-q))
    # TK024: verify the exact Gram identity rather than enumerating numerical measurements.
    G=sp.zeros(2)
    for angle in [0,2*sp.pi/3,4*sp.pi/3]:
        v1=V(sp.cos(angle),sp.sin(angle))
        G+=v1*v1.T
    for v1,want in zip(G,[R(3,2),0,0,R(3,2)]):eq(v1,want)
    # XZ015: normal path gives the upper extremal slope; arbitrary unit direction gives the bound.
    f=sp.exp(x)+2*sp.sin(y)
    eq(grad(f).subs({x:0,y:0}).norm(),sp.sqrt(5))
    eq(f.subs({x:t/sp.sqrt(5),y:2*t/sp.sqrt(5)}).diff(t).subs(t,0),sp.sqrt(5))
    # XZ016: match the ordinary polynomial's expansion on the proposed implicit jet.
    F=x**3+y**3-3*x*y
    X=R(3,2)+t;Y=R(3,2)-t-R(16,3)*t*t
    for n in range(3): eq(F.subs({x:X,y:Y}).diff(t,n).subs(t,0),0)
    eq(F.diff(y).subs({x:R(3,2),y:R(3,2)}),R(9,4))
    # XZ017: exact square completion for distances at the limiting slope.
    z=2*a*x-a*a
    eq(z.subs(x,(1+a*a)/(2*a)),1)
    eq((a+1/a)/2-1,(a-1)**2/(2*a))
    # XZ018: evaluate the exact oriented determinant limit from the three actual image points.
    f=lambda X,Y:V(sp.exp(X)+2*Y,X+sp.sin(Y))
    arb=sp.Matrix.hstack(f(h,0)-f(0,0),f(0,h)-f(0,0))
    eq(sp.limit(arb.det()/h**2,h,0,dir='+'),-1)
    # XZ019: test the proposed maximizing projection independently.
    n=V(-2,0,1); w=V(1,1,1)
    proj=w-dot9(w,n)*n/n.dot(n)
    eq(proj.dot(n),0);eq(proj.norm()**2,R(14,5))
    # XZ020: signs at the optimal common step.
    for pos,want in [(1,R(3,5)),(4,-R(3,5))]: eq(1-2*R(1,5)*pos,want)
    eq((1-2*R(1,5))**2,R(9,25))
    # XZ021: check the two quadratic representations and the missing direction.
    f=x*x+y*y+2*a*x*y
    g=f.subs({x:u*u,y:v*v})
    eq(g,(u*u-v*v)**2+2*(a+1)*u*u*v*v)
    eq(f.subs({x:(u+v)/2,y:(u-v)/2}),((1+a)*u*u+(1-a)*v*v)/2)
    eq(g.subs(v,u),2*(1+a)*u**4)
    eq(g.subs(v,0),u**4)
    # XZ022: exact constrained substitution and the two nonzero coefficients.
    curved=sp.log(1+x*x)-x*x
    eq(sp.limit(curved/x**4,x,0),-R(1,2))
    eq((-x*x)/x**2,-1)
    # XZ023: do the same derivatives using direct substitutions.
    theta=sp.atan(y/x)
    eq(theta.subs(y,7-x).diff(x).subs(x,3),-R(7,25))
    eq(theta.subs(y,sp.sqrt(25-x*x)).diff(x).subs(x,3),-R(1,4))
    # XZ024: exact factor of the seam mismatch and the second derivative jump.
    jump=3*x*x-4*x*y+3*y*y-(x*x+y*y)
    eq(jump,2*(y-x)**2)
    for v1 in (x,y): eq(jump.diff(v1).subs(y,x),0)
    eq(jump.diff(y,2),4)
    # PD017: circle counterexample to requiring the two component zeroes at the same place.
    for P,g1 in [({x:0,y:1},V(0,2)),({x:1,y:0},V(2,0))]:
        gg=grad(x*x+y*y).subs(P)
        for l1,l2 in zip(gg,g1): eq(l1,l2)
    # PD018: verify the three positive second derivatives and a hidden negative.
    pv=V(sp.sqrt(3)/2,R(1,2));qv=V(-R(1,2),sp.sqrt(3)/2)
    xx=V(x,y);f=qv.dot(xx)**2-pv.dot(xx)**2/4
    HF=sp.hessian(f,(x,y))
    for theta,want in [(0,R(1,8)),(sp.pi/3,R(1,8)),(2*sp.pi/3,2),(sp.pi/6,-R(1,2))]:
        vv=V(sp.cos(theta),sp.sin(theta))
        eq(vv.dot(HF*vv),want)
    # PD019: exact line derivative identity for a nontrivial generic function.
    ff=sp.exp(x+2*y)+x*x*y+y**3; shift={x:x+h*t,y:y+k*t}
    pathdot=grad(ff).subs(shift,simultaneous=True).dot(V(h,k)).diff(t).subs(t,0)
    eq(pathdot,V(h,k).dot(sp.hessian(ff,(x,y))*V(h,k)))
    # PD020: distinguish the radial derivative and angular derivative, and ensure a negative radial value.
    th=sp.symbols('th',real=True);s=th+4*sp.log(r)
    f=r*r*(2+sp.sin(s))
    eq(f.diff(r),r*(4+2*sp.sin(s)+4*sp.cos(s)))
    eq(f.diff(th)/r,r*sp.cos(s))
    check(4-sp.sqrt(20)<0)
    for a1,want in [(sp.pi/2,6),(3*sp.pi/2,2)]:
        eq((4+2*sp.sin(th)+4*sp.cos(th)).subs(th,a1),want)
    # JS016: all listed representatives stationary; second variation signs separate saddle.
    f=(x*x+y*y-1)**2+x*x*y*y
    for xx1,yy1,want in [(0,0,1),(1,0,0),(0,1,0),(sp.sqrt(R(2,5)),sp.sqrt(R(2,5)),R(1,5))]:
        X={x:xx1,y:yy1}
        eq(f.subs(X),want)
        for coord in (x,y):eq(f.diff(coord).subs(X),0)
    H=sp.hessian(f,(x,y)).subs({x:sp.sqrt(R(2,5)),y:sp.sqrt(R(2,5))})
    check(H.det()<0)
    # JS017: tangent intercept computed independently along the entire ruling.
    f=x*x/(1+y)
    U={x:2*(1+t),y:t}
    for got,want in [(f.diff(x).subs(U),4),(f.diff(y).subs(U),-4),((f-x*f.diff(x)-y*f.diff(y)).subs(U),-4)]:
        eq(got,want)
    # JS018: an arbitrary even part leaves the two data sets undisturbed.
    t2=sp.Function('J')
    result=sp.exp(x+y)+sp.cos(x-y)+x*x+x-y+t2(y*y)-t2(x*x)
    eq(result.diff(x,y),sp.exp(x+y)+sp.cos(x-y))
    eq(result.subs({x:t,y:t}),sp.exp(2*t)+1+t*t)
    eq(result.subs({x:t,y:-t}),1+sp.cos(2*t)+t*t+2*t)
    # JS019: budgets, endpoint continuity, and equal active marginal reductions.
    z2=3*(L+2)/5-1;y2=2*(L+2)/5-1
    u3=V(*[j*(L+3)/6-1 for j in (1,2,3)])
    eq(z2+y2,L);eq(sum(u3),L)
    eq(y2.subs(L,R(1,2)),0);eq(u3[0].subs(L,3),0)
    eq(4/(1+y2)**2,9/(1+z2)**2)
    for j in (2,3):eq(1/(1+u3[0])**2,j*j/(1+u3[j-1])**2)
    # JS020: rationalized shift and actual value asymptotic checked independently.
    ystar=(sp.sqrt(1+8*r*r)-1)/4
    eq(r*r-ystar-2*ystar**2,0)
    eq(sp.limit(ystar/r**2,r,0,dir='+'),1)
    eq(sp.series((1+ystar)*sp.sqrt(r*r-ystar**2),r,0,5).removeO(),r+r**3/2)
    # JS021: tangent slope and difference of intercepts.
    f1=x*x+y*y;f2=2*x*x+y*y/2+1
    for ff,X,d0 in [(f1,{x:p/2,y:q/2},-(p*p+q*q)/4),(f2,{x:p/4,y:q},1-p*p/8-q*q/2)]:
        eq(ff.diff(x).subs(X),p);eq(ff.diff(y).subs(X),q)
        eq((ff-x*ff.diff(x)-y*ff.diff(y)).subs(X),d0)
    # ZM016: asymptotic check on both traces and a transverse sequence.
    eq(sp.limit(t*t/sp.sqrt(t*t+t**4),t,0,dir='+'),0)
    eq(sp.limit(t/sp.sqrt(t*t),t,0,dir='+'),1)
    # ZM017: demonstrate local coordinate pullback invariance for a nonlinear f and g.
    f=sp.exp(x)+y;g=f*f+3*f
    eq(f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x),0)
    eq(g.subs(y,u-sp.exp(x)),u*u+3*u)
    # ZM018: verify rescaling and a non-isotropic quadratic test case.
    Q=3*x*x+2*x*y+2*y*y
    eq(Q.subs({x:r*x,y:r*y},simultaneous=True),r*r*Q)
    eq(Q-(x*x+y*y),x*x+(x+y)**2)
    # ZM019: sum of quadratic forms under a generic orthogonal rotation.
    H=sp.Matrix([[a,b],[b,c]])
    vv=V(sp.cos(t),sp.sin(t)); ww=V(-sp.sin(t),sp.cos(t))
    eq(vv.dot(H*vv)+ww.dot(H*ww),a+c)
    # ZM020: lower bound pins the intercept and one slope; small displacement tests the remaining slope.
    qf=x*x+4*y*y
    for xx1,yy1,want in [(0,0,-2*r*r),(0,r,2*r*r),(0,-r,2*r*r),(r,0,-r*r)]:
        eq((qf-2*r*r).subs({x:xx1,y:yy1}),want)
    eq((qf-2*r*r-b*x).subs({x:b/2,y:0}),-2*r*r-b*b/4)
    # ZM021: critical sharpness example against any larger threshold.
    m,n=sp.symbols('m n',positive=True)
    f=(sp.sqrt(m)*x+sp.sqrt(n)*y)**2/2
    H=sp.hessian(f,(x,y))
    for got,want in zip(H,[m,sp.sqrt(m*n),sp.sqrt(m*n),n]):eq(got,want)
    eq(f.subs(y,-sp.sqrt(m/n)*x),0)
    # ZM022: explicit positive rho(f) for a nonlinear f, and the transformed magnitude.
    f=sp.exp(x+2*y)
    eq(grad(f).norm(),sp.sqrt(5)*f)
    eq(grad(sp.log(f)/sp.sqrt(5)).norm(),1)
    # ZM023: component odd parts recovered independently by evaluating on the axes.
    f=x*x*y**4+2*x**3-3*y
    eq((f-f.subs(x,-x))/2,2*x**3)
    eq((f-f.subs(y,-y))/2,-3*y)
    # ZM024: test a generic quadratic along a finite central displacement.
    f=a*x*x+b*x*y+c*y*y+p*x+q*y+L
    eq(f.subs({x:x+h,y:y+k},simultaneous=True)-f.subs({x:x-h,y:y-k},simultaneous=True),2*grad(f).dot(V(h,k)))
def dot9(p,q): return p.dot(q)
chapter9_batch16()


def round16_ch10():
    import math
    import sympy as S
    r=S.Rational
    x,y,z,t,u,v,a,b=S.symbols('x y z t u v a b',real=True)
    # TK016. Cross moment from canonical ellipse moment matrix and actual rotation matrix.
    rot=S.Matrix([[S.cos(z),-S.sin(z)],[S.sin(z),S.cos(z)]])
    off=(rot*S.diag(2*S.pi,S.pi/2)*rot.T)[0,1]
    eq(S.integrate(off,(z,0,S.pi/2)),3*S.pi/4)
    # TK017. Independent midpoint cubature on the cube.
    exact=22*math.log(2)-13.5*math.log(3)
    n=50
    close=sum(1/(1+(i+j+k+1.5)/n) for i in range(n) for j in range(n) for k in range(n))/n**3
    check(abs(close-exact)<1e-5)
    # TK018. Integrate first in original coordinates; only substitute for the outer integral.
    area=3*S.integrate(u**2*(1-u)**3,(u,0,1))
    mixed=r(3,2)*S.integrate(u**5*(1-u)**6,(u,0,1))
    eq(mixed/area,r(5,924))
    # TK019. Direct simplex checks, including the two extreme directions.
    tri=lambda f:6*S.integrate(S.integrate(S.integrate(f,(z,0,1-x-y)),(y,0,1-x)),(x,0,1))
    for f,expect in [(x,r(1,4)),(x*x,r(1,10)),(x*y,r(1,20))]: eq(tri(f),expect)
    for L,expect in [((x-y)/S.sqrt(2),r(1,20)),((x+y+z)/S.sqrt(3),r(1,80))]:
        eq(tri(L**2)-tri(L)**2,expect)
    # TK020. Integrate in the reverse Cartesian order.
    eq(2*S.integrate((x-r(1,2))/(1+x/2),(x,r(1,2),1)),2+10*S.log(r(5,6)))
    # TK021. Independent positive quadrature using tan(theta), then b*sinh(w).
    for bv in [1e-5,1e-9]:
        stop=math.log(1/bv)+18
        n=2400
        val=(stop/n)*sum(1/math.hypot(1,bv*math.sinh(stop*(j+.5)/n)) for j in range(n))
        check(1<val/math.log(1/bv)<1.15)
    # XZ015. Differentiate the Cartesian radial compression and check the cap by vertical slices.
    rr=1+x*x+y*y
    M=S.Matrix([x/S.sqrt(rr),y/S.sqrt(rr)]).jacobian([x,y])
    eq(M.det(),rr**(-2))
    cap=S.integrate(2*S.sqrt(r(3,4)-x*x),(x,1/S.sqrt(2),S.sqrt(3)/2))
    check(abs(float(cap-(r(3,4)*S.acos(S.sqrt(r(2,3)))-1/(2*S.sqrt(2)))))<1e-12)
    # XZ016. Integrate the six bands independently using square cumulative area.
    masses=[r(1,18),r(1,6),r(5,18),r(5,18),r(1,6),r(1,18)]
    eq(sum(k*m for k,m in enumerate(masses)),r(5,2))
    # XZ017. Direct integral inside the octant y<=x in the original coordinates.
    area=8*(S.integrate(x,(x,0,1/S.sqrt(5)))+S.integrate(S.sqrt(1-4*x*x),(x,1/S.sqrt(5),r(1,2))))
    check(abs(float(area-2*S.atan(r(1,2))))<1e-12)
    # XZ018. Evaluate both angular sectors and independently check the weighted radial derivative.
    eq(S.integrate(S.cos(2*t)**3/4,(t,-S.pi/4,S.pi/4))+S.integrate(S.cos(2*t)**3/4,(t,3*S.pi/4,5*S.pi/4)),r(1,3))
    eq(S.diff(x**4*S.cos(2*t)/4,x),x**3*S.cos(2*t))
    # XZ019. Union formula and boundary match R=1.
    R=S.symbols('R',positive=True)
    V=4*S.pi*R**3/3-6*S.pi*S.integrate(R*R-z*z,(z,1,R))
    eq(V,S.pi*(-8*R**3/3+6*R**2-2))
    eq(V.subs(R,1),4*S.pi/3)
    # XZ020. Recover integral from the complementary linear fraction on each segment.
    q=S.integrate((y-x)/(y-S.sin(y)),(x,S.sin(y),y))
    eq(q,(y-S.sin(y))/2)
    eq(S.integrate(q,(y,0,S.pi/2)),S.pi**2/16-r(1,2))
    # XZ021. Reverse order in t=r^2 and angle.
    rev=S.integrate(t*(S.log(2-t)-S.log(1+t))/2,(t,0,r(1,2)))
    eq(rev,S.log(r(4,3))+S.log(r(3,2))/4-r(3,8))
    # PD017. Symbolic representatives of both branches and the logarithmic junction.
    xp=S.symbols("xp",positive=True)
    for p,q,form in [(0,0,xp-xp*xp),(0,2,xp**-2-xp**-1),(1,1,-S.log(xp)/xp)]:
        eq(xp**(-p)*S.integrate(y**(-q),(y,xp*xp,xp)),form)
    # PD018. Explicit bound for omitted strip; contrasting the exceptional line.
    e=S.symbols('e',positive=True)
    eq(S.integrate(1-2*S.log(y),(y,0,e)),e*(3-2*S.log(e)))
    eq(S.limit(e*(3-2*S.log(e)),e,0,dir='+'),0)
    eq(S.integrate(y**-2,(y,e,1)),1/e-1)
    # PD019. Shoelace of the four triangles and their centroids in oblique coordinates.
    A,B,C,D=S.symbols('A B C D',positive=True)
    eq((A*(C+D)*A/3-B*(C+D)*B/3)/((A+B)*(C+D)),(A-B)/3)
    eq((C*(A+B)*C/3-D*(A+B)*D/3)/((A+B)*(C+D)),(C-D)/3)
    # PD020. Tensor product check of counterexample measurements.
    p=x*x*y*y*z*z*(x*x-r(3,5))
    integ=lambda f:S.integrate(S.integrate(S.integrate(f,(x,-1,1)),(y,-1,1)),(z,-1,1))
    eq(integ(p),0);eq(integ((x*x+y*y)*p),r(32,1575))
    # PD021. Explicit exceptional vertical line x=0, plus finite strip estimate for xy.
    eq(S.integrate(e/x,(x,e,1))+e,e*(1-S.log(e)))
    eq(S.limit(e*(1-S.log(e)),e,0,dir='+'),0)
    # JS010 replacement. Cartesian moment in the unit cylinder: integrate y first.
    cm=S.integrate(S.integrate(x*x*y*y,(y,-S.sqrt(1-x*x),S.sqrt(1-x*x))),(x,-1,1))
    eq(cm,S.pi/24)
    eq(r(3,2)*cm/S.pi,r(1,16))
    # JS017. Partial mass and moment before sending the cutoff to infinity.
    eq(S.integrate(x**-3,(x,1,R)),(1-1/R**2)/2)
    eq(S.integrate(x**-2,(x,1,R)),1-1/R)
    eq(S.integrate(1/x,(x,1,R)),S.log(R))
    # JS018. Integrate x between y and sqrt(1-y^2), so no polar factor appears.
    va=S.integrate(S.integrate(x*y,(x,y,S.sqrt(1-y*y))),(y,0,1/S.sqrt(2)))
    mo=S.integrate(S.integrate(x*y*(x-y),(x,y,S.sqrt(1-y*y))),(y,0,1/S.sqrt(2)))
    eq(va,r(1,16))
    eq(mo/va,r(16,15)*(1-1/S.sqrt(2)))
    # JS019. Check the exact two moments using the two actual envelope candidates.
    ff=lambda n:S.integrate(x**n*(1-x)**2,(x,0,r(1,3)))+S.integrate(4*x**(n+2),(x,r(1,3),1))
    eq(ff(0),r(41,27));eq(ff(1)/ff(0),r(331,492))
    # JS020. Contrast total mass data and the signed horizontal moment.
    k=r(4,3)
    eq(S.integrate(x*(1-x),(x,-1,0))+S.integrate(x*(1+k*x*x),(x,0,1)),0)
    eq(S.integrate(1-x,(x,-1,0))+S.integrate(1+k*x*x,(x,0,1)),r(53,18))
    # JS021. Independent numerical samples with a root and analytic interval bounds.
    check(r(1,2)**3+3*r(1,2)<2<r(2,3)**3+3*r(2,3))
    eq(S.integrate((1+x*x)/2,(x,0,1)),r(2,3))
    # ZM015. Check displaced-hole moment against the stated sharp corner.
    eq(S.simplify((S.pi*a*a/(4-S.pi*a*a))**2*(2*(1-a)**2)),
       2*S.pi**2*a**4*(1-a)**2/(4-S.pi*a*a)**2)
    # ZM016. Width 2e ramp preserves volume and the slope-square computation.
    eq(v-e+S.integrate(t,(t,0,1))*2*e,v)
    eq(v-e+S.integrate(t*t,(t,0,1))*2*e,v-e/3)
    # ZM017. Polynomial for which the boundary normal derivatives really vanish.
    f=x**3*y*y+3*x*x+5*y**3
    direct=S.integrate(S.integrate(S.diff(f,x,2)-S.diff(f,y,2),(y,0,1-x)),(x,0,1))
    eq(direct,f.subs({x:1,y:0})-f.subs({x:0,y:1}))
    # ZM018. Full circle limit and half-circle cross check.
    e1=S.integrate(S.cos(t),(t,-S.pi/2,S.pi/2))
    eq(e1,2);eq(S.integrate(S.cos(t),(t,-S.pi,S.pi)),0)
    # ZM019. Reduced area expression and sharp choice q=r.
    q0,r0=S.symbols('q0 r0',positive=True)
    eq((q0+r0)**2/((2*q0+r0)*(q0+2*r0)),1/(2+q0*r0/(q0+r0)**2))
    eq(((q0+r0)**2/((2*q0+r0)*(q0+2*r0))).subs(r0,q0),r(4,9))
    # ZM020. Check arbitrary scale on homogeneous disk density r^2 directly.
    ss=S.symbols('ss',positive=True)
    eq(S.integrate(x**3*S.log(x),(x,0,ss))/S.integrate(x**3,(x,0,ss)),S.log(ss)-r(1,4))
    # ZM021. Alternate decomposition into a rectangle and an added upper wedge.
    h=S.symbols('h',positive=True)
    eq((a*h*h/2+(b-a)*h*h/3)/(h*(a+b)/2),h*(a+2*b)/(3*(a+b)))
round16_ch10()


# Chapter 11 final tranche: independent substitutions and constructions.
def check_ch11_final_90():
    import sympy as S
    from itertools import permutations
    x,y,z,t,u,v,a,b,c,h=S.symbols('x y z t u v a b c h',real=True)
    r,L,p,q=S.symbols('r L p q',positive=True)
    R=S.Rational
    V=S.Matrix([x,y,z]); coords=(x,y,z); pi=S.pi
    div=lambda F:sum(F[i].diff(k) for i,k in enumerate(coords))
    curl=lambda F:S.Matrix([F[2].diff(y)-F[1].diff(z),F[0].diff(z)-F[2].diff(x),F[1].diff(x)-F[0].diff(y)])
    # PD011--PD013: a signed divergence, a regular sublevel, and scaling of open patches.
    eq(div((3-2*V.dot(V))*V),9-10*V.dot(V))
    eq(div(S.Matrix([2*x,2*y,2*z]))*4*pi/3,2*4*pi)
    J=S.Matrix([[1,2,3],[4,5,6]])
    eu,ev=J.row(0).T,J.row(1).T
    for k in (p*eu).cross(p*ev)-p*p*eu.cross(ev): eq(k,0)
    # PD014--PD016: algebraic moments, product rule for curl, and an even harmonic trace.
    eq(2*(2-1),2)
    eq(S.integrate(3*x*x,(x,0,2))-S.integrate(3*x*x,(x,3,4)),-29)
    f=x*y+z*z; g=x*x+y*z
    for k in curl(f*S.Matrix([g.diff(k) for k in coords]))-S.Matrix([f.diff(k) for k in coords]).cross(S.Matrix([g.diff(k) for k in coords])): eq(k,0)
    f=x*x-y*y
    eq(sum(f.diff(k,2) for k in coords),0)
    g=sum(k*f.diff(k) for k in coords)
    eq(g.subs({x:-x,y:-y,z:-z},simultaneous=True),g)
    # PD017--PD021: radial derivative, mirror graph area, curl and circulation probes.
    A=S.Function('A')(*coords)
    eq(div(A*V),3*A+V.dot(S.Matrix([A.diff(k) for k in coords])))
    h=1-x*x-y*y
    eq(S.Matrix([h.diff(x),h.diff(y)]).dot(S.Matrix([h.diff(x),h.diff(y)])),
       S.Matrix([(-h).diff(x),(-h).diff(y)]).dot(S.Matrix([(-h).diff(x),(-h).diff(y)])))
    eq(S.integrate(2*x,(x,-1,1)),0)
    eq(curl(S.Matrix([-y,x,0]))[2]*pi,2*pi)
    eq((2*pi*r**2*(r**2-1)).subs(r,2),24*pi)
    eq(S.integrate(-S.exp(y),(x,0,1),(y,0,1)),1-S.E)
    # TK016: integrate both inclined-face area vectors directly, rather than closing with caps.
    F=S.Matrix([(z-y)**2,(z-x)**2,2*(y-x)**2])
    N1=S.Matrix([1,-1,0]);N2=S.Matrix([0,1,-1])
    q1=S.integrate(F.subs(x,y).dot(N1),(y,0,z),(z,0,1))
    q2=S.integrate(F.subs(z,y).dot(N2),(x,0,y),(y,0,1))
    eq(q1+q2,-R(1,12))
    # TK017: evaluate the common sloping edge, then give the two complete values.
    sl=S.integrate(b*b*(x*x-1)*x/2,(x,1,0))
    eq(sl,b*b/8)
    eq(sl-(sl-b*b/2),b*b/2)
    # TK018: explicit inverse Jacobian and an independent product integral.
    mapv=S.Matrix([S.sqrt(p/q),S.sqrt(p*q)])
    eq(mapv.jacobian([p,q]).det(),1/(2*q))
    eq(S.integrate(S.log(p)**2,(p,1,4)),4*(S.log(4)**2-2*S.log(4)+2)-2)
    # TK019: use a positive radius expression and test both change points and the exact correction.
    aa=5*S.sqrt(5)/8
    n=S.Matrix([-x,1])/S.sqrt(1+x*x)
    T=S.Matrix([1,x])/S.sqrt(1+x*x)
    for k in n.diff(x)+T/(1+x*x): eq(k,0)
    eq((1-aa/(1+x*x)**R(3,2)).subs(x,R(1,2)),0)
    primitive=lambda s: a*S.atan(s)-(s*S.sqrt(1+s*s)+S.asinh(s).rewrite(S.log))/2
    eq(4*primitive(R(1,2)),4*a*S.atan(R(1,2))-S.sqrt(5)/2-2*S.log((1+S.sqrt(5))/2))
    # TK020: enumerate all six path permutations.
    def perm_work(E):
        X,Y,Z=(t**i for i in E)
        return S.integrate(X*Y**2*Z**2*X.diff(t)+2*X**2*Y*Z**2*Y.diff(t)+3*X**2*Y**2*Z*Z.diff(t),(t,0,1))
    works=[perm_work(E) for E in permutations((1,2,3))]
    eq(max(works)-min(works),R(1,3))
    # TK021: octant vertical density, fraction of total.
    azimuth=S.integrate((1-z*z)**2*S.cos(t)**2*S.sin(t)**2+z*z*(1-z*z),(t,0,pi/2))
    eq(S.integrate(azimuth,(z,0,R(1,2)))/S.integrate(azimuth,(z,0,1)),R(113,256))
    # XZ017--XZ021, exactly one numerical check per item (or a symbolic formula).
    eq(1+(S.sqrt(S.sqrt(1+L*L)-1))**2,S.sqrt(1+L*L))
    X=2*S.cos(t);Y=S.sin(t)
    xx=X*S.cos(pi/6)-Y*S.sin(pi/6); yy=X*S.sin(pi/6)+Y*S.cos(pi/6)
    eq(S.integrate(2*S.expand((xx**2-yy**2)),(t,0,2*pi)),3*pi)
    eq(-2*S.integrate((1-u*u)**2,(u,-1,1)),-R(32,15))
    eq(S.integrate((1+S.cos(t))**2/2,(t,0,2*pi)),3*pi/2)
    eq((S.integrate(x,(x,0,1))+S.integrate(1+y,(y,0,2)))/3,R(3,2))
    # JS017--JS021: path value, averages with distinct measures, line inertia, and sheet moment.
    eq(S.integrate((1-a)*t*t+(a+(1-a)*t)*t,(t,0,1)),R(2,3)-a/6)
    eq(S.integrate(t*t,(t,-1,1))/2,R(1,3))
    eq(S.integrate(t*t*(1-t*t),(t,-1,1))/S.integrate(1-t*t,(t,-1,1)),R(1,5))
    inertia=a*a+b*b+S.sqrt(2)*S.integrate((t-a)**2+(t-b)**2,(t,0,2))
    mass=1+2*S.sqrt(2)
    eq(inertia.subs({a:2*S.sqrt(2)/mass,b:2*S.sqrt(2)/mass}),16*S.sqrt(2)/3-16/mass)
    eq(S.integrate(x*S.sqrt(1+4*x*x),(x,0,1)),(5*S.sqrt(5)-1)/12)
    eq(S.integrate(x**3*S.sqrt(1+4*x*x),(x,0,1)),(25*S.sqrt(5)+1)/120)
    eq(S.Matrix([1,1,1]).dot(S.Matrix([-r,r,h])),h)
    eq(S.expand((pi*r/2+L)**2-((pi*r/2)**2+L**2)),pi*r*L)
    # ZM019--ZM021: converse failure, arbitrary pipe wall cancellation, affine equality case.
    g=S.Matrix([x,0,0])
    eq(sum(g[0].diff(k,2) for k in coords),0)
    eq(div(g),1)
    rr=S.Function('a')(z);ctr=S.Function('c')(z);vv=S.Function('V')(z)
    w=(x-ctr)**2+y*y-rr**2
    F=S.Matrix([ctr.diff(z)*vv+rr.diff(z)/rr*(x-ctr)*vv,rr.diff(z)/rr*y*vv,vv])
    eq(F.dot(S.Matrix([w.diff(k) for k in coords])),2*rr.diff(z)*vv*w/rr)
    eq(div(F),S.diff(rr**2*vv,z)/rr**2)
    g=a*x+b*y+c
    N=S.Matrix([-g.diff(x),-g.diff(y),1])
    eq(N.dot(N),a*a+b*b+1)
check_ch11_final_90()


# Round 16 chapter 12: symbolic and direct finite checks of constants, cutoffs and edge cases.
def check_round16_c12():
    from math import atan, cos, exp, fsum, log, pi, sin, sqrt, comb
    from fractions import Fraction as F
    import mpmath as mp
    mp0=mp.mp.clone()
    mp0.dps=40
    z=s.symbols('z_r16_ch12',real=True)
    # TK013: global de-singularization agrees with an independent zeta evaluation.
    for q in ('0.1','0.001','0.00001'):
        d=mp0.mpf(q)
        value=mp0.zeta(1+d)-1/d
        check(abs(value-mp0.euler)<d/5)
    for P in (1,2,3,4):
        for N in (5,17):
            ds=sum(n**(-P)-((n**(1-P)-(n+1)**(1-P))/(P-1) if P>1 else log((n+1)/n)) for n in range(N,2*N+1))
            check(0<ds<N**(-P))
    # TK014: pointwise bounds; at tiny x the finite quotient has the claimed sharp limit.
    for x in (.07,.53,pi,4.75):
        for n in (1,2,7,19):
            check(1-cos(n*x)<=n*n*(1-cos(x))+1e-13)
        check(1-cos(2*x)<4*(1-cos(x)))
    for n in (1,2,4):
        eq(s.limit((1-s.cos(n*z))/(1-s.cos(z)),z,0),n*n)
    # TK015: derive coefficients from its closed form without termwise integration.
    expression=2*s.log(2/(1+s.sqrt(1-z)))
    poly=s.series(expression,z,0,8).removeO().expand()
    for n in range(1,8):
        eq(poly.coeff(z,n),s.Rational(comb(2*n,n),n*4**n))
    eq(s.limit(expression,z,1,dir='-'),2*s.log(2))
    # TK016: compute sine-power integrals independently for the first few exact products.
    for N in (1,2,3):
        ratio=s.integrate(s.sin(z)**(2*N),(z,0,s.pi/2))/s.integrate(s.sin(z)**(2*N+1),(z,0,s.pi/2))
        eq(ratio,s.pi/2*s.prod(1-s.Rational(1,4*n*n) for n in range(1,N+1)))
    eq(s.limit(s.log(1-z*z/4)/z**2,z,0),-s.Rational(1,4))
    # TK017: Taylor coefficient and direct refined-tail numerical checks.
    for K in (1,2,3,5,9):
        eq(s.limit(((1+K*z)**(-2)-(1+z)**(-2*K))/z**2,z,0),K*(K-1))
    eq((z**2*s.diff(1/(1-z),z,2)).subs(z,s.Rational(1,2)),4)
    for N in (50,300,1500):
        U=mp0.mpf(1)/(N+1)
        q0=mp0.mpf(1)/2/(1+U)**2
        exact=mp0.fsum((mp0.mpf(1)/2)**k/(1+k*U)**2 for k in range(1,150))
        scaled=(exact-q0/(1-q0))/U**2
        check(0<scaled<4 and 4-scaled<60*U)
    # TK018: brute finite rectangles across both sides of the boundary.
    for m,n in ((1,1),(1,4),(3,5),(4,4),(4,2),(11,3)):
        direct=sum(F(j,j+1)*(int(i==j)-int(i==j+1)) for i in range(1,m+1) for j in range(1,n+1))
        check(direct==(F(m,m+1) if n>=m else 0))
    # XZ018: approximated phase may hit either extremum and all intermediate phases.
    eq(s.diff(-s.cos(s.log(z)),z),s.sin(s.log(z))/z)
    for theta in (0,.4,pi/2,pi,2*pi):
        J=int(exp(14*pi+theta))
        check(abs(cos(log(J))-cos(theta))<1e-12)
    for N in (3,15,50):
        e0=fsum(sin(log(n))/n for n in range(N,2*N+1))-(cos(log(N))-cos(log(2*N+1)))
        check(abs(e0)<=2*fsum(1/n**2 for n in range(N,2*N+1)))
    # JS015: solve coefficient equations independently and enforce periodic stitching.
    G=z-1+s.pi*s.exp(-z)/s.sinh(s.pi)
    eq(G+G.diff(z),z)
    eq((G.subs(z,s.pi)-G.subs(z,-s.pi)).rewrite(s.exp).simplify(),0)
    for n in (1,2,4):
        a=s.Rational(2*(-1)**n,1+n*n)
        b=s.Rational(2*(-1)**(n+1),n*(1+n*n))
        eq(a+n*b,0)
        eq(b-n*a,s.integrate(z*s.sin(n*z),(z,-s.pi,s.pi))/s.pi)
    # JS016: each proposed center annihilates both phases at each sampled harmonic.
    for k in (-3,-1,0,1,6):
        c=s.pi/2+k*s.pi
        for n in (1,2,4,7):
            eq(s.sin(2*n*c),0);eq(s.cos((4*n-1)*c),0)
    # JS017: direct finite correlation and independent evaluation at t=pi/4.
    for m,n in ((1,2),(2,4),(1,1),(3,6),(2,7)):
        eq(s.integrate(s.sin(n*z)*s.cos(2*m*(z+s.pi/4)),(z,-s.pi,s.pi))/s.pi,
           -int(n==2*m)*s.sin(m*s.pi/2))
    q=s.Rational(1,8)
    eq(-q/(1+q*q),-s.Rational(8,65))
    # JS018: direct partial sums and independent numerical crossover checks.
    for rr in (F(1,4),F(1,2),F(3,4)):
        for mm in (1,3,7):
            removed=sum((j+1)*rr**j for j in range(mm))
            check(1-removed*(1-rr)**2==rr**mm*(1+mm*(1-rr)))
    U=mp0.findroot(lambda T:(1+T)*mp0.exp(-T)-mp0.mpf('.5'),(1,2))
    for hh in (.02,.004,.0008):
        mm=1
        while (1-hh)**mm*(1+mm*hh)>.5:mm+=1
        check(abs(mm*hh-U)<2*hh)
    # ZM016: triangular inclusion, and the explicit signed absolutely summable example.
    for N in (1,3,7,12):
        aa=[F((-1)**j,j+1) for j in range(N+1)]
        bb=[F(1),F(1)]+[F(0)]*(N-1)
        cc=[sum(bb[j]*aa[k-j] for j in range(k+1)) for k in range(N+1)]
        check(sum(cc)==sum(bb[j]*sum(aa[:N-j+1]) for j in range(N+1)))
        check(cc[0]==1 and all(cc[j]==F((-1)**(j-1),j*(j+1)) for j in range(1,N+1)))
    # ZM017: test the reflection across three optical values without deriving it from the identity.
    for v in ('0.12','0.37','0.5','0.83'):
        x=mp0.mpf(v)
        check(abs(mp0.polylog(2,x)+mp0.polylog(2,1-x)+mp0.log(x)*mp0.log1p(-x)-mp0.pi**2/6)<mp0.mpf('1e-37'))
    # ZM018: directly sum the squared trigonometric expression at sampled inputs.
    for t in (.1,pi/4,pi,1.75*pi,1.95*pi):
        actual=fsum((1-cos(n*t))**2/n**2 for n in range(1,4001))
        exact=pi/2*min(t,2*pi-t)
        check(0<exact-actual<.001001)
    # ZM019: finite step shapes attain the upper constant and approach the lower one.
    for row,want in (([0,1,0],2),([1,1,1,0],F(1,3)),([0,4,0,9,0],2),([9,4,0],F(5,13))):
        raw=sum(int((sqrt(row[j+1])-sqrt(row[j]))**2) for j in range(len(row)-1))
        check(F(raw,sum(row))==want)
    check(next(row[6] for row in bank if row[0]=='12-XZ018')=='D')
check_round16_c12()



def verify_r16_qa_fourier_replacement():
    """Check the interpolation constraints and optimal norm using rational coefficients."""
    from fractions import Fraction as Q
    for nn in (1, 2, 5, 12):
        S2=sum(k**2 for k in range(1,nn+1))
        S4=sum(k**4 for k in range(1,nn+1))
        A=1/(2*nn+1-Q(2*S2*S2,S4))
        coeff=[A]+[2*A*(1-Q(k*k*S2,S4)) for k in range(1,nn+1)]
        check(sum(coeff)==1)
        check(sum(k*k*coeff[k] for k in range(1,nn+1))==0)
        check(coeff[0]**2+sum(x*x for x in coeff[1:])/2==A)
        if nn>=2:
            perturb=[Q(0) for _ in coeff]
            perturb[0],perturb[1],perturb[2]=Q(3),Q(-4),Q(1)
            check(sum(perturb)==0 and sum(k*k*perturb[k] for k in range(1,nn+1))==0)
            check(coeff[0]*perturb[0]+sum(coeff[k]*perturb[k] for k in range(1,nn+1))/2==0)
            shifted=[a+b for a,b in zip(coeff,perturb)]
            check(shifted[0]**2+sum(x*x for x in shifted[1:])/2==A+Q(35,2))
    n0=1000
    l2=sum(k*k for k in range(1,n0+1))
    l4=sum(k**4 for k in range(1,n0+1))
    check(abs(n0/(2*n0+1-Q(2*l2*l2,l4))-Q(9,8))<Q(1,500))
verify_r16_qa_fourier_replacement()



def verify_r16_qa_atan_replacement():
    """Independent rational identities, remainder sensitivity and option key."""
    from fractions import Fraction as Q
    import mpmath as mm
    with mm.workdps(100):
        for hx,hy in ((Q(1,5),Q(1,6)),(Q(1,32),Q(-15,512)),
                      (Q(1,10**6),Q(1,10**11)), (Q(1,10**6),Q(-1,10**6)+Q(1,10**17))):
            xx=mm.mpf(hx.numerator)/hx.denominator
            yy=mm.mpf(hy.numerator)/hy.denominator
            prod=xx*yy*(xx+yy)
            bb=xx*xx+xx*yy+yy*yy
            angle=mm.atan(xx+yy)-mm.atan(xx)-mm.atan(yy)
            check(abs(angle+mm.atan(prod/(1+bb)))<mm.mpf('1e-95'))
            H=angle/prod
            check(abs(H+1/(1+bb))<=prod**2)
            check(abs((H+1)/bb-1/(1+bb))<=prod**2/bb)
            check(bb>=(xx*xx+yy*yy)/2)
    check(next(row[6] for row in bank if row[0]=='9-XZ002')=='C')
verify_r16_qa_atan_replacement()


print(f'第十六批另通过 {checks-before_batch16} 项；十六批累计 {checks} 项独立数学回归和客观题键检查。')

# 第十七批：难度、解法与解析复评。本批新增验算与历史数学回归分列。
before_round17=checks

# Round 17: verify the new mechanisms and the clarified boundary conditions of Chapter 8.
def qa91_c8():
    from sympy import Matrix as V
    from math import isclose
    rt=s.Rational
    t0,u0,p0,q0=s.symbols('rk8t rk8u rk8p rk8q',real=True)
    O=V([0,0,0])
    uu=V([1,2,0]); vv=V([0,1,2])
    L1=lambda t:V([t,2*t,1]); L2=lambda t:V([2,t,2*t])
    st=rt(2,3); center=(L1(st)+L2(st))/2
    check(center==V([rt(4,3),1,rt(7,6)]))
    for angle in (0,s.pi/6,s.pi/3,s.pi/2,s.pi,3*s.pi/2):
        alp=s.sqrt(rt(2,3))*s.cos(angle); beta=s.sqrt(rt(2,7))*s.sin(angle)
        A=L1(st+alp+beta); B=L2(st+alp-beta)
        eq((B-A).dot(B-A),rt(19,3))
        m=(A+B)/2-center
        eq(m.dot(uu+vv)/s.sqrt(14),s.sqrt(rt(7,3))*s.cos(angle))
        eq(m.dot(uu-vv)/s.sqrt(6),s.sqrt(rt(3,7))*s.sin(angle))
    for X,Y,want in [(0,0,2),(s.sqrt(2),0,1),(1,1,0),(0,1,1),(1,0,2),(-1,rt(1,2),2),(2,0,0)]:
        ss=s.solve((X+t0)**2+Y**2+t0**2-1,t0)
        check(len(ss)==want and all(val.is_real for val in ss))
    for n in [V([0,1,0]),V([4,-1,4])]:
        A=V([0,0,2]); P=V([0,1,2]); QQ=V([0,2,3])
        eq(n.dot(V([1,0,-1])),0)
        eq(s.Abs(n.dot(QQ-A)),2*s.Abs(n.dot(P-A)))
        check(n.dot(P-A)!=0)
    p3=s.expand((p0+2*q0)**2-4*q0**2)
    eq(p3,p0*(p0+4*q0))
    n1=V([0,1,1]);n2=V([1,0,1]); axis1=V([1,0,0]);axis2=V([0,1,0])
    eq(n1.dot(axis1),0);eq(n2.dot(axis2),0);eq(axis1.dot(axis2),0);eq(n1.dot(n2),1)
    for d0,n in [(rt(-1,100),0),(0,1),(1,1),(2,2),(3,2),(rt(301,100),1),(4,1),(rt(401,100),0)]:
        check(sum(int(bool(0<=c0<=1)) for c0 in [rt(d0,3),(d0-2)/2])==n)
    A=V([1,2,1]); B=V([4,2,5]); U=V([0,1,3]); W=V([1,0,2])
    ncurve=(B-A+U).cross(W-U);check(ncurve.norm()>0);check(U.cross(W).dot(B-A)!=0)
    s1=rt(1,3);s2=rt(2,3)
    cval=lambda z:(1-z)*(A+z*U)+z*(B+z*W)
    for z0 in (0,s1,s2,1):eq(ncurve.dot(cval(z0)-A),0)
    check((cval(s1)-A).cross(cval(s2)-A).norm()>0)
    deg=lambda z:(1-z)*(A+z*U)+z*((A-U)+z*U)
    check(deg(t0).applyfunc(s.expand)==A)
    raw={r[0]:r for r in bank if len(r)==8}
    for j,key in [('8-XZ001','B'),('8-PD001','错误。'),('8-XZ004','D'),('8-PD005','正确。')]:
        specific=raw.get(j)
        if specific is None:
            specific=next(r for r in bank if len(r)==7 and r[0]=='8' and r[1]==j[2:4])
            check(specific[5]==key)
        else:
            check(specific[6]==key)
    DD=V([1,2,2]);N=V([2,1,2]);proj=DD.dot(N)*N/N.dot(N)
    eq((DD-proj).dot(N),0);eq(proj.norm()/DD.norm(),rt(8,9))
    # For the affine hyperbola, the listed lines are actually its asymptotes.
    aa,bb,cc=s.symbols('rk8a rk8b rk8c',real=True)
    K=cc+aa*bb
    XX=bb+t0;YY=aa+K/t0; ZZ=aa*XX+bb*YY+cc
    eq(XX*YY,ZZ)
    gap=V([XX,YY,ZZ])-V([XX,aa,aa*XX+bb*aa+cc])
    check(gap.applyfunc(lambda q:s.limit(q,t0,s.oo))==O)
    # The one positive tangent parameter in the external-ellipsoid example.
    for A0,kind in [(1,-1),(rt(4,3),0),(2,1)]:
        f=A0*t0**2-4*t0+3
        val=f.subs(t0,2/A0) if A0 not in [1,2] else f.subs(t0,rt(2,A0))
        eq(s.sign(val),kind)
    # Tangent-plane residual is a positive definite sum of squares.
    eq(t0**2+2*u0**2-(2*p0*t0+4*q0*u0-(p0**2+2*q0**2)),(t0-p0)**2+2*(u0-q0)**2)
qa91_c8()


# Chapter 9, seventeen-round upgrade audit (nine rewritten solutions, seven changed prompts).
def chapter9_round17():
    import sympy as sp
    R=sp.Rational
    x,y,z,t,h,k,u,v,a,b,c,d=sp.symbols('x y z t h k u v a b c d',real=True)
    # XZ001: inverse degeneracy order and simple rational slope obstruction.
    m=sp.Matrix([x+sp.sin(y),y+sp.sin(x)])
    eq(m.jacobian((x,y)).det(),1-sp.cos(x)*sp.cos(y))
    mt=m.subs({x:t,y:-t})
    eq(mt[0]+mt[1],0)
    eq(sp.limit(mt[0]/t**3,t,0),R(1,6))
    eq(sp.limit(t**2/mt[0]**2*t**4,t,0),36)
    # PD001: correct bump joins, derivative on the centre, and ray escape in both cases.
    psi=t*(1-t*t)**2
    for se in (-1,1):
        eq(psi.subs(t,se),0);eq(psi.diff(t).subs(t,se),0)
    eq(psi.diff(t).subs(t,0),1)
    f=x**3*psi.subs(t,(y-x*x)/x**3)
    eq(f.diff(y).subs(y,x*x),1)
    eq(sp.limit((x*x)/(x**3)*x,x,0,dir='+'),1)
    for k0 in (-3,2):
        eq(sp.limit((k0*x-x*x)/x**3*x*x,x,0,dir='+'),k0)
    # JS001: exact value/angles, and perpendicular extrema.
    F=x*x-y*y+2*x*y
    for theta,w in [(sp.pi/8,sp.sqrt(2)),(5*sp.pi/8,-sp.sqrt(2)),(9*sp.pi/8,sp.sqrt(2)),(13*sp.pi/8,-sp.sqrt(2))]:
        eq(F.subs({x:sp.cos(theta),y:sp.sin(theta)}),w)
    eq(sp.cos(5*sp.pi/8-sp.pi/8),0)
    # XZ003: normal, exact fold and both branches without implicit differentiation.
    F=x*sp.exp(y)+y*z+z*z-3
    for coord,v0 in zip((x,y,z),(1,3,0)): eq(F.diff(coord).subs({x:3,y:0,z:0}),v0)
    for sgn in (-1,1):eq(F.subs({x:3-t*t,y:0,z:sgn*t}),0)
    # TK004: evaluate the derivatives independently on a representing polynomial jet.
    jet=2*(x-1)-2*y+R(15,2)*(x-1)**2
    for sgn,w in [(1,13),(-1,21)]:
        eq(jet.subs({x:sp.exp(t),y:sp.sin(2*t)+sgn*t*t}).diff(t,2).subs(t,0),w)
    eq(jet.subs({x:1+t,y:2*t}).diff(t,2).subs(t,0),15)
    # ZM001: exact stability identity and mandatory sharp equality at the origin.
    A=sp.symbols('A',positive=True)
    P=((A*(u+v)/sp.sqrt(2)),(A*(u-v)/sp.sqrt(2)))
    F=x**4+y**4-4*a*x*y
    eq(((F.subs({x:P[0],y:P[1]})+2*a*a)/(2*a*a)).subs(a,A*A/2),
       8*u*u*v*v+(u*u-v*v-1)**2)
    eq(8*u*u*v*v+(u*u-v*v-1)**2-(u-1)**2-v*v,u*(u+2)*(u-1)**2+v**4+(6*u*u+1)*v*v)
    eq((F+2*a*a).subs({x:0,y:0})/(2*a),a)
    for z0 in (sp.sqrt(a),-sp.sqrt(a)):eq((F+2*a*a).subs({x:z0,y:z0}),0)
    # ZM019: nonorthogonal basis recovers a general quadratic's Hessian and checks values.
    F=a*x*x+b*x*y+c*y*y+d*x+k*y+h
    d1=sp.Matrix([2,1]);d2=sp.Matrix([1,3]);vectors=[d1,d2]
    gp=lambda X:sp.Matrix([F.diff(x),F.diff(y)]).subs({x:X[0],y:X[1]})
    G0=gp((1,-1))
    g1=gp((3,0));g2=gp((2,2))
    eq((g1-G0).dot(d2),(g2-G0).dot(d1))
    H=sp.Matrix.hstack(g1-G0,g2-G0)*sp.Matrix.hstack(d1,d2).inv()
    for value,other in zip(H,sp.hessian(F,(x,y))):eq(value,other)
    for P0,Gj,dj in [((3,0),g1,d1),((2,2),g2,d2)]:
        eq(F.subs({x:P0[0],y:P0[1]})-F.subs({x:1,y:-1}),(Gj+G0).dot(dj)/2)
    # TK001: calculate the two traces directly.
    F=x**3*y/(x*x+y*y)
    sn=sp.symbols('sn',real=True,nonzero=True)
    eq(sp.limit(F.subs({x:sn,y:t})/t,t,0),sn)
    eq(sp.limit(F.subs({x:t,y:sn})/t,t,0),0)
    # TK002: solve first on a horizontal trace, and verify the auxiliary identity.
    zz=sp.log(2/x)
    eq(x*sp.exp(zz),2)
    zy=-zz/(x*sp.exp(zz))
    eq(zy.diff(x).subs(x,2),R(1,4))
    # PD003: two seam derivatives agree, but two components permit distinct values.
    eq(sp.limit((t*t)/t,t,0,dir='-'),0)
    for n0,w in [(-2,0),(2,1)]: eq((1 if n0>1 else 0)*(-1)**2,w)
    # JS003: an exact lower bound and the two maximizers.
    f=(x-1)**2+(y-2)**2
    eq(f-(x+y-3)**2/2,(x-y+1)**2/2)
    eq(f.subs({x:R(1,2),y:R(3,2)}),R(1,2))
    for xx in (0,2):eq(f.subs({x:xx,y:0}),5)
    # JS005: elimination on the cubic-free constraint and edge/vertex equality.
    eq((x*x+1/x**2+2*a*(x+1/x))-((x+1/x+a)**2-a*a-2),0)
    for aa,s0,w in [(0,-2,2),(0,2,2),(1,-2,-2),(2,-2,-6),(3,-3,-11),(-3,3,-11)]:
        eq((s0+aa)**2-aa*aa-2,w)
    # JS007: exact quotient at the unit threshold and at nontrivial signs of a.
    F=x*x+y*y+(x*y-a)**2
    for aa,xx,yy,w in [(0,0,0,0),(R(1,2),0,0,R(1,4)),(1,0,0,1),(-1,0,0,1),(2,1,1,3),(-2,1,-1,3)]:
        eq(F.subs({a:aa,x:xx,y:yy}),w)
    eq(F.subs({a:1,x:t,y:t})-1,t**4)
    # ZM002, ZM003: limiting sharpness and an independently evaluated integral remainder.
    eq(sp.limit(sp.atan(sp.sqrt(2)*h)/h,h,0),sp.sqrt(2))
    rr=sp.symbols('rr',positive=True)
    eq(sp.integrate((rr-t)*sp.exp(-t),(t,0,rr)),sp.exp(-rr)-1+rr)
    eq(sp.limit((sp.exp(-rr)-1+rr)/rr**2,rr,0,dir='+'),R(1,2))
    # XZ010: compare all four differentials on an explicit compatible relation.
    pl=-2*x-6*y+z
    for i,j,w in [(x,z,2),(y,x,-3),(z,y,R(1,6)),(y,z,6)]:eq(-pl.diff(i)/pl.diff(j),w)
    tagged={}
    for row in bank:
        if len(row)==7: tagged[f'{row[0]}-{row[1]}001']=row[5]
        else: tagged[row[0]]=row[6]
    for ident,key in {'9-XZ001':'C','9-PD001':'错误。','9-XZ003':'A','9-PD003':'错误。','9-XZ010':'C'}.items():
        check(tagged[ident]==key)
chapter9_round17()


def round17_ch10():
    import sympy as S
    from math import asin, cos, sin, sqrt
    R=S.Rational
    x,y,z,t,u,v=S.symbols('x y z t u v',real=True)
    # XZ003: independent horizontal slicing at the sphere/cone intersection.
    # alpha=pi/3, polar support z>=0.  Its z-slice radius^2 is min(3*z^2,1-z^2).
    cap=S.pi*(S.integrate(3*z*z*(1+z),(z,0,R(1,2)))+S.integrate((1-z*z)*(1+z),(z,R(1,2),1)))
    ball=S.pi*S.integrate((1-z*z)*(1+z),(z,-1,1))
    eq(cap/ball,R(25,64))
    eq(S.diff((1-u)/2+3*(1-u*u)/16,u),-S.Rational(1,2)-3*u/8)
    # XZ005: direct corner complement plus match of overlap inclusion-exclusion.
    formula=(t**3-3*(t-1)**3+3*(t-2)**3)/6
    eq(formula,1-(3-t)**3/6)
    eq(formula.subs(t,R(9,4)),R(119,128));eq(S.diff(formula,t,2).subs(t,R(9,4)),-R(3,4))
    # JS002: reverse polar integration: theta ranges from 0 to asin(r-1).
    for sv in [1.05,1.25,1.5,1.9,2.0]:
        n=1800
        radii=[1+(sv-1)*(j+.5)/n for j in range(n)]
        f=(sv-1)*sum(asin(p-1) for p in radii)/n
        a=(sv-1)*sum(p*asin(p-1) for p in radii)/n
        b=asin(sv-1)
        check(abs(f-((sv-1)*b+cos(b)-1))<2e-6)
        check(abs(a-((sv*sv/2-.75)*b+cos(b)-1+sin(2*b)/8))<3e-6)
    w=S.symbols('w', positive=True)
    ratio=(w*S.asin(w)+S.sqrt(1-w*w)-1)/w**2
    eq(S.limit(ratio,w,0,dir='+'),R(1,2))
    # JS005: integrate over the original shifted z interval at fixed x,y.
    p=S.symbols('p', nonnegative=True)
    h=S.symbols('h', positive=True)
    jxy=S.integrate(S.integrate(y*z,(z,-h-p*y,h-p*y)),(y,-h,h))
    jzz=S.integrate(S.integrate(z*z,(z,-h-p*y,h-p*y)),(y,-h,h))
    eq(jxy,-4*p*h**4/3);eq(jzz,4*(1+p*p)*h**4/3)
    eq(S.integrate(jxy.subs(h,S.sqrt(1-x*x)),(x,-1,1)),-64*p/45)
    eq(S.integrate(jzz.subs(h,S.sqrt(1-x*x)),(x,-1,1)),64*(1+p*p)/45)
    eq(R(1,2)-p/(1+p*p),(p-1)**2/(2*(1+p*p)))
    # ZM002: check Jacobian and compare with direct triangular corner cut at fixed s.
    M=S.Matrix([t*u,t*v,t*(1-u-v)])
    eq(M.jacobian([t,u,v]).det(),t*t)
    eq(1-(1-x)**2,2*x-x*x)
    kval=1-1/S.sqrt(2)
    eq(2*kval-kval*kval,R(1,2))
    eq(S.integrate(t**5,(t,0,R(1,2)))/S.integrate(t**5,(t,0,1)),R(1,64))
    # JS001: independent Cartesian evaluation of the actual mixed moment.
    mixed=S.pi/4*S.integrate(x*x*(1-x*x)**2,(x,-1,1))
    fourth=S.pi*S.integrate(x**4*(1-x*x),(x,-1,1))
    eq(mixed,4*S.pi/105);eq(fourth,4*S.pi/35)
    c=S.symbols('c',real=True)
    eq(c*c*fourth+(1-c*c)*mixed,4*S.pi/105*(1+2*c*c))
    # TK002/003: exact area scaling and ellipsoid slices in the original z coordinate.
    eq(S.integrate(S.integrate(S.exp(u)/2,(v,-1,1)),(u,-S.log(2),S.log(2))),R(3,2))
    eq(S.Matrix([(u+v)/2,(u-v)/2]).jacobian([u,v]).det(),-R(1,2))
    eq(S.integrate(6*S.pi*(1-z*z),(z,-1,1)),8*S.pi)
    # PD002, PD003 and PD005: corner-area lower estimate, crossed equal masses,
    # and the polar error bound for angular integral.
    eta=S.symbols('eta',positive=True)
    eq(S.integrate(S.integrate(R(1,2),(x,0,eta)),(y,0,eta)),eta**2/2)
    eq(S.integrate(1+x,(x,0,1)),S.integrate(2-x,(x,0,1)))
    check((1+R(1,4))!=(2-R(1,4)))
    eq(2*S.pi*S.integrate(t,(t,0,eta)),S.pi*eta**2)
    # Remaining preserved-answer derivations.
    eq(S.pi/6*S.integrate(1-t*t,(t,R(1,2),1)),5*S.pi/144)
    eq(S.integrate(1-z*z/2,(z,0,1)),R(5,6))
    eq(S.integrate(z*(1-z*z/2),(z,0,1)),R(3,8))
    ant=S.exp(y)*(y**4-4*y**3+12*y*y-24*y+24)
    eq(S.diff(ant,y),S.exp(y)*y**4)
    eq(S.integrate(S.exp(y)*(y-y**4),(y,0,1)),25-9*S.E)
    mass=S.integrate(v*(1-v),(v,0,1))
    eq(S.integrate(v*(1-v)**2/2,(v,0,1))/mass,R(1,4))
    eq(S.integrate(v*v*(1-v),(v,0,1))/mass,R(1,2))
round17_ch10()


# Round 17, chapter 11: independent numerical and symbolic checks.
def check_round17_ch11():
    import sympy as S
    t,x,y,z,h,c,a,d,v=S.symbols('t x y z h c a d v',real=True)
    p=S.symbols('p',real=True)
    q=S.Rational; pi=S.pi
    # XZ002: integrate over the boundary directly, not Stokes on the tilted disk.
    n=S.Matrix([1,2,2])/3
    e1=S.Matrix([-2,-4,5])/(3*S.sqrt(5))
    e2=S.Matrix([2,-1,0])/S.sqrt(5)
    for j in e1.cross(e2)-n: eq(j,0)
    Q=S.Matrix([0,0,1])+S.sqrt(3)*(e1*S.cos(t)+e2*S.sin(t))
    X,Y,Z=Q
    eq(S.trigsimp(X*Y.diff(t)-Y*X.diff(t)),2)
    eq(S.integrate(2*Z*Z,(t,0,2*pi)),22*pi/3)
    # JS002: integrate x dy along the actual parametric branch and diameter.
    X=t**2; Y=t**3+a*t**2*(1-t**2)
    eq(S.integrate(X*Y.diff(t),(t,0,1))-q(1,2),q(1,10)-a/6)
    Y0=Y.subs(a,q(3,5))
    eq(Y0.subs(t,q(2,3)),X.subs(t,q(2,3)))
    v0=q(4,9)
    eq(S.integrate(X*Y0.diff(t),(t,0,q(2,3)))-v0**2/2,q(16,3645))
    # ZM003: multiply the half-plane solutions and verify potential derivatives with p generic.
    MU=x**p
    eq((x*MU).diff(x),(p+1)*MU)
    G=MU*x*y*y/2
    eq(G.diff(y),MU*x*y)
    eq(G.diff(x)+MU,MU*(1+(p+1)*y*y/2))
    Mminus=(-x)**p
    eq((x*Mminus).diff(x),(p+1)*Mminus)
    # XZ009: direct radial derivative recovers the mass kernel.
    eq(S.diff(((1+x*x)**q(5,2))/5-((1+x*x)**q(3,2))/3,x),x**3*S.sqrt(1+x*x))
    eq(2*pi*S.integrate(x**3*S.sqrt(1+x*x),(x,0,1)),4*pi*(S.sqrt(2)+1)/15)
    # XZ017: direct work around the positive slabs and the low bridge demonstrates approximation.
    F=lambda k:q(1,3)*k**3-q(1,4)*k
    eq(2*(F(1)-F(q(1,2)))+2*(F(-q(1,2))-F(-1)),q(2,3))
    eq(d*(F(q(1,2))-F(-q(1,2))),-d/6)
    # XZ019: direct parametric arc plus chord at h=1/2 (rather than Green's horizontal strips).
    eq(-2*S.integrate(S.sin(t)**5,(t,pi/6,5*pi/6))+q(1,16)*2*S.sqrt(3),-11*S.sqrt(3)/10)
    eq(-8*S.integrate((1-v)*S.sqrt(v),(v,0,q(3,4))),-11*S.sqrt(3)/10)
    # PD016: check local divergence against the exact horizontal-section mean.
    eq(S.diff(x*(1-x*x-y*y),x)+S.diff(y*(1-x*x-y*y),y),2-4*x*x-4*y*y)
    eq(S.integrate(2*pi*x*(2-4*x*x),(x,0,1)),0)
    # TK002, TK003 and XZ004: alternative speed, closed divergence balance, and three sides.
    r=S.Matrix([S.cos(t),S.sin(t),2*t]);eq(S.trigsimp(r.diff(t).dot(r.diff(t))),5)
    eq(S.integrate(2*t*S.sqrt(5),(t,0,2*pi)),4*S.sqrt(5)*pi**2)
    eq(2*q(5,2)*pi+2*pi-4*q(5,2)*pi,-3*pi)
    eq(S.integrate(t*(1-t),(t,0,1)),q(1,6))
    # TK006: closure of constant field, using the exact radius and tilted axis.
    eq(pi*(1-q(1,4))*S.Matrix([1,0,1]).dot(n),3*pi/4)
    # TK008: antiderivative proof and log argument simplification.
    eq(S.diff(v+S.log((v-2)/(v+2)),v),v*v/(v*v-4))
    eq(16*(S.sqrt(13)-2)/(9*(S.sqrt(13)+2)),16/(S.sqrt(13)+2)**2)
    # JS003 and XZ008: closed-cap and direct chord/circular corrections.
    eq(pi*S.integrate(1-z*z,(z,h,1))-h*pi*(1-h*h),2*pi*(q(1,3)-h+2*h**3/3))
    X=q(1,4)+q(1,8)*S.cos(t);Y=q(1,4)+q(1,8)*S.sin(t)
    eq(S.integrate((-Y**3*X.diff(t)+X**3*Y.diff(t))/3,(t,0,2*pi)),17*pi/8192)
    # ZM018: exact polygon work for the parallel-edge sharpness sequence.
    M,B,delta=S.symbols('M B delta',positive=True)
    eq((M*B*delta/2+M*B*delta/2)/(M*delta*(B+delta)),B/(B+delta))
    eq(S.limit(B/(B+delta),B,S.oo),1)
check_round17_ch11()


# Round 17 chapter 12: finite identities, sharp bounds and changed objective keys.
def check_r17_ch12():
    from math import comb, factorial, cos, sin, log, pi, fsum, sqrt
    from fractions import Fraction as F
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=40
    z=s.symbols('z_r17c12',real=True)
    for N in (1,2,6,11):
        S=[sum(F((-1)**(j-1),j) for j in range(1,n+1)) for n in range(1,N+1)]
        error=s.Rational(sum(S))-N*s.log(2)
        eq(error,s.integrate(z*(1-(-z)**N)/(1+z)**2,(z,0,1)))
    eq(s.integrate(z/(1+z)**2,(z,0,1)),s.log(2)-s.Rational(1,2))
    for a in ([F(4),F(2),F(1),F(0)], [F(5),F(0)],[F(0),F(0)]):
        check(sum(j*(a[j-1]-a[j]) for j in range(1,len(a)))==sum(a))
    for a,S in (([4,2,0],6),([3,0],3),([5,5,0],10)):
        val=fsum(sqrt(j*a[j-1]*(a[j-1]-a[j])) for j in range(1,len(a)))
        check(val<=S+1e-12)
        check((abs(val-S)<1e-12)==(a[1]==0))
    for t in (s.pi/8,s.pi/4,s.pi/3):
        a=2*s.integrate((1-z/t)*s.cos(z),(z,0,t))
        eq(a/t,2*(1-s.cos(t))/t**2)
        check(float(a/t)<1 and float(a/t)>float(s.cos(t)))
    H=3;left,right=s.pi/3,5*s.pi/3
    for n,aa in ((1,-3*s.sqrt(3)/s.pi),(2,-3*s.sqrt(3)/(2*s.pi))):
        eq(s.integrate(H*s.cos(n*z),(z,left,right))/s.pi,aa)
        eq(s.integrate(H*s.sin(n*z),(z,left,right))/s.pi,0)
    for c,d in ((.9,.2),(2.1,1.8),(3.2,1.1)):
        av=[2*H*sin(n*d)*cos(n*c)/(n*pi) for n in (1,2)]
        bv=[2*H*sin(n*d)*sin(n*c)/(n*pi) for n in (1,2)]
        check(abs((av[1]*cos(2*c)+bv[1]*sin(2*c))/(av[0]**2+bv[0]**2)**.5-cos(d))<1e-13)
    for P in (3,4,5):
        Q=s.Rational(P,2)
        midpoint=(s.sqrt(1+z/2)-s.sqrt(1-z/2))/(z/2)
        eq(s.limit((midpoint**P-1)/z**2,z,0),s.Rational(P,32))
        eq(s.limit(((1+z)**(1-Q)-1)/((Q-1)*z),z,0),-1)
    for a in ([1,-1]*5,[1,2,3,4,5,6,7,8,9,10],[1,-2,3,-4,5,-6,7,-8,9,10]):
        even=sum(a[2*j]+a[2*j+1] for j in range(4))
        odd=sum(a[2*j+1]+a[2*j+2] for j in range(4))
        check(even==sum(a[:8]) and odd+a[0]==sum(a[:9]))
    for N in (1,3,5):
        eq(s.integrate(sum(z**(2*j+1) for j in range(N+1)),(z,-1,1)),0)
    eq(s.diff(-s.log(1-z*z)/2,z),z/(1-z*z))
    for r in (s.Rational(1,2),-s.Rational(1,2),s.Rational(2,3)):
        v=mp0.mpf(int(r.p))/int(r.q)
        direct=mp0.fsum(v**n/(n*(n+1)) for n in range(1,241))
        check(abs(direct-(1+(1/v-1)*mp0.log1p(-v)))<mp0.mpf('1e-37'))
    for n in (1,2,3,4):
        eq(2/s.pi*s.integrate(z**2*s.cos(n*z),(z,0,s.pi)),4*s.Rational((-1)**n,n*n))
        r=s.integrate((s.pi/2-z)*s.cos(n*z),(z,0,s.pi/2))+s.integrate((z-s.pi/2)*s.cos(n*z),(z,s.pi/2,s.pi))
        eq((2/s.pi)*r, 8/(s.pi*n*n) if n%4==2 else 0)
    check(F(1,2**9*factorial(4)*9)==F(1,110592))
    check(F(1,2**7*factorial(3)*7)==F(1,5376))
    for r in (s.Rational(1),-s.Rational(1)):
        eq(s.atan((2*r-1)/s.sqrt(3))+s.pi/6,s.pi/3 if r==1 else -s.pi/6)
    # The first omitted differentiability order has coefficient 1/n plus an O(n^-2) perturbation.
    n=s.symbols('n_r17c12', positive=True)
    for k in (1,2,4,6):
        v=s.prod(n-j for j in range(k))/n**(k+1)
        eq(s.limit(n*v,n,s.oo),1)
        eq(s.limit(n**2*(v-1/n),n,s.oo),-k*(k-1)//2)
    for n in range(1,7):
        eq(s.Rational(2*4**(n-1)*factorial(n-1)**2,factorial(2*n)),s.Rational(4**n,2*n*n*comb(2*n,n)))
    for t in ('0.2','0.5','0.7'):
        w=mp0.mpf(t)
        check(abs(mp0.polylog(2,w)+mp0.polylog(2,1-w)+mp0.log(w)*mp0.log1p(-w)-mp0.pi**2/6)<mp0.mpf('1e-37'))
    reg={}
    for row in bank:
        reg[(row[0]+'-'+row[1]+'001' if len(row)==7 else row[0])]=row[-2]
    for ident,key in [('12-XZ001','B'),('12-PD002','正确。'),('12-XZ003','D'),('12-PD009','正确。'),('12-XZ002','A'),('12-XZ014','D')]:
        check(reg[ident]==key)
check_r17_ch12()


def verify_r17_root():
    from math import atan, sqrt, log
    import mpmath as mp
    a,x,y,t,u,v,z=s.symbols('rr17a rr17x rr17y rr17t rr17u rr17v rr17z',real=True)
    f=lambda x,y:x*x+4*y*y
    eq(f((1-2*a)*x,(1-8*a)*y).subs(a,Q(1,5)),Q(9,25)*f(x,y))
    for aa in (Q(1,10),Q(1,5),Q(3,10)):
        check(max((1-2*aa)**2,(1-8*aa)**2)>=Q(9,25))
    for e in (Q(1,5),Q(1,20),Q(1,100)):
        rho,mm,eta=Q(1,2),Q(1,3),Q(1,10)
        if e<=rho**2*mm*(1+eta):
            check(e/(mm*(1+eta))<=rho**2)
        eq(((s.sqrt(e)*u)**2+3*(s.sqrt(e)*v)**2)/e,u**2+3*v**2)
    eq(3*s.integrate(x*(1-x)**2,(x,0,1)),Q(1,4))
    eq(3*s.integrate(x**2*(1-x)**2,(x,0,1)),Q(1,10))
    eq(s.integrate(x*(1-x)**3,(x,0,1)),Q(1,20))
    a,b,c,d=s.symbols('a_rr17 b_rr17 c_rr17 d_rr17',positive=True)
    eq(s.integrate(x*(c+d)*(1-x/a),(x,0,a)),(c+d)*a*a/6)
    eq(s.integrate(x*(c+d)*(1+x/b),(x,-b,0)),-(c+d)*b*b/6)
    H=s.Matrix([-y,x,0])
    eq(sum(H[i].diff(q) for i,q in enumerate((x,y,z))),0)
    for i,y0 in enumerate((x,y,z)):
        eq(H[i].subs({x:2*x,y:2*y,z:2*z},simultaneous=True),2*H[i])
    T=s.Matrix([1,x])/s.sqrt(1+x*x)
    n=s.Matrix([-x,1])/s.sqrt(1+x*x)
    for j in (0,1):eq(n.diff(x)[j],(-T/(1+x*x))[j])
    aa=5*sqrt(5)/8
    implied=4*aa*atan(.5)-sqrt(5)/2-2*log((1+sqrt(5))/2)
    direct=4*float(mp.quad(lambda xx:aa/(1+xx*xx)-mp.sqrt(1+xx*xx),[0,.5]))
    check(abs(implied-direct)<1e-14 and implied>0)
    for r,m in ((Q(1,2),1),(Q(3,4),5),(Q(2,3),9)):
        eq(1-(1-r)**2*sum((j+1)*r**j for j in range(m)),r**m*(1+m*(1-r)))
    for mm in range(1,6):
        aa=Q((-1)**mm,mm+1);bb=Q((-1)**(mm-1),mm)
        eq(aa+bb,Q((-1)**(mm-1),mm*(mm+1)))
    for N in (2,6,12):eq(sum(Q(1,k*(k+1)) for k in range(1,N+1)),1-Q(1,N+1))
verify_r17_root()
def verify_r17_triangular_mass():
    xx=s.symbols('rr17_sector_x',real=True)
    # Independent integration over each partition where a prescribed barycentric coordinate is maximal.
    low=s.integrate(xx*(3*xx-1),(xx,Q(1,3),Q(1,2)))
    high=s.integrate(xx*(1-xx),(xx,Q(1,2),1))
    eq(3*(low+high),Q(11,36));eq(3*high,Q(1,4))
    eq(high/(low+high),Q(9,11))
    for d,K in ((Q(1,4),3),(Q(1,2),2),(Q(2,3),1)):
        A=(3*max(0,1-d)**2-3*max(0,1-2*d)**2+max(0,1-3*d)**2)/2
        check(0<A<=Q(1,2) and int(1//d)>=K)
verify_r17_triangular_mass()


print(f'第十七批另通过 {checks-before_round17} 项；十七批累计 {checks} 项独立数学回归和客观题键检查。')

# 第十八批：难度、解法与解析复评。本批新增验算与历史数学回归分列。
before_round18=checks

# Round 18, chapter 8: independent checks of value branches, constructions and degeneracies.
def qa92_ch8():
    from sympy import Matrix as V
    from itertools import product, combinations
    R=s.Rational
    x0,y0,z0,t0=s.symbols('r18g_x r18g_y r18g_z r18g_t',real=True)
    center=V([1,-1,2]); vert=V([0,0,1]); normal=V([1,1,1]); origin=V([0,0,0])
    for zref in [(5+s.sqrt(5))/2,(5-s.sqrt(5))/2]:
        edge=V([1,2-zref,zref])
        eq(edge.dot(normal),3); eq((edge-center).norm()**2,3)
    low=V([2,0,1]); oldhigh=V([R(2,3),-R(4,3),R(11,3)])
    eq(low.dot(normal),3);eq((low-center).norm()**2,3)
    check(oldhigh[0]<1 and low[0]>1 and 1<(5-s.sqrt(5))/2<(5+s.sqrt(5))/2<oldhigh[2])
    edge_solutions=s.solve([x0-1,x0+y0+z0-3,(x0-1)**2+(y0+1)**2+(z0-2)**2-3],[x0,y0,z0])
    check({p[-1] for p in edge_solutions}=={(5+s.sqrt(5))/2,(5-s.sqrt(5))/2})
    J=V([[0,-1],[1,0]]); I=V.eye(2)
    for sig in (-1,1):
        for u in [V([1,0]),V([R(3,5),R(4,5)])]:
            q=u+t0*sig*J*u
            eq(q.dot(q)-t0*t0,1)
            inv=I-sig*t0*J
            check(((inv*q).applyfunc(s.expand))==((1+t0*t0)*u).applyfunc(s.expand))
        first=V([1,0]); second=V([R(3,5),R(4,5)])
        eq((I+sig*t0*J).det(),1+t0*t0)
        dir1=V([*(sig*J*first),1]);dir2=V([*(sig*J*second),1])
        start=V([*(second-first),0])
        check(dir1.cross(dir2).dot(start)!=0)
    for dot in [-R(1,2),-R(1,3),R(0),R(2,3),R(1)]:
        h=s.sqrt((1+2*dot)/3);rad=s.sqrt(1-h*h)
        points=[V([rad*s.cos(a),rad*s.sin(a),h]) for a in [0,2*s.pi/3,4*s.pi/3]]
        for pp in points:eq(pp.norm(),1)
        for pp,qq in combinations(points,2):eq(pp.dot(qq),dot)
        check((V.hstack(*points).det()!=0)==(-R(1,2)<dot<1))
    perimeter=lambda a,b,c:s.sqrt(a*a+b*b)+s.sqrt(b*b+c*c)+s.sqrt(c*c+a*a)
    eq(perimeter(1,1,1),3*s.sqrt(2))
    for a,b,c in [(R(1,3),R(2,3),2),(R(3,2),1,R(1,2)),(R(14,5),R(1,10),R(1,10))]:
        check(3*s.sqrt(2)<perimeter(a,b,c)<6)
    ep=s.symbols('r18ga_eps',positive=True)
    eq(s.limit(perimeter(3-2*ep,ep,ep),ep,0,dir='+'),6)
    p0,q0=s.symbols('r18g_p r18g_q',positive=True)
    eq((1/p0+1/q0)/2-2/(p0+q0),(p0-q0)**2/(2*p0*q0*(p0+q0)))
    d0,e0,f0=s.symbols('r18g_d r18g_e r18g_f',real=True)
    center_sq=s.solve([d0+e0-9,e0+f0-4,d0+f0-5],[d0,e0,f0])
    check(center_sq=={d0:5,e0:4,f0:0})
    sphere_centers=set()
    for sig1,sig2 in product((-1,1),repeat=2):
        ctr=V([sig1*s.sqrt(5),sig2*2,0]); sphere_centers.add(tuple(ctr))
        eq(ctr.norm(),3)
        for j,rad in [(0,2),(1,s.sqrt(5)),(2,3)]:eq(ctr[j]**2+rad**2,9)
    check(len(sphere_centers)==4)
    vplus=V([1,1,s.sqrt(2)]);vminus=V([1,-1,s.sqrt(2)])
    eq(vplus.dot(vminus)/(vplus.norm()*vminus.norm()),R(1,2))
    eq(vplus[:2][0]*vminus[:2][0]+vplus[:2][1]*vminus[:2][1],0)
    for a in [0,s.pi/3,s.pi/2]:
        M=V([R(3,2),s.sqrt(3)*s.cos(a)/2,s.sqrt(3)*s.sin(a)/2]); P=V([2,0,0])
        n=(P-M)/(P-M).norm()
        eq(M.dot(n),0); eq((P-M).norm(),1)
        for sig in (-1,1):eq((M+sig*s.sqrt(6)*n).norm(),3)
    AP=V([3,-1,4]); HP=V([R(7,9),-R(1,9),R(20,9)]); axis=V([2,1,-2])
    eq((AP-HP).dot(axis),0);eq((2*HP-2*AP).norm(),8*s.sqrt(5)/3)
    rho=s.symbols('r18g_rho',positive=True)
    eq((rho*rho+z0*z0+3)**2-16*rho*rho,((rho-2)**2+z0*z0-1)*((rho+2)**2+z0*z0-1))
    for j,answer in [('8-XZ002','A'),('8-XZ016','D'),('8-PD007','错误。')]:
        check(next(row[6] for row in bank if row[0]==j)==answer)
qa92_ch8()


# Round 18, Chapter 9: analytically distinct upgrades and exact checks of rewritten solutions.
def chapter9_round18():
    import sympy as sp
    R=sp.Rational
    x,y,z,a,b,u,v,w,h,t=sp.symbols('x y z a b u v w h t',real=True)
    p=sp.symbols('p',positive=True)
    # TK003: scaling powers, input data, and all first/second derivatives at the splice.
    fL=-x**3+2*x*y
    fR=3*x**3+2*x*y
    for f in (fL,fR):
        eq(f.subs({x:p*x,y:p*p*y},simultaneous=True),p**3*f)
        eq(f.diff(y,2),0)
        eq(f.diff(x,y).subs({x:0,y:0}),2)
    eq(fL.subs({x:-1,y:1}),-1)
    eq(fR.subs({x:1,y:1}),5)
    for deriv in [(),(x,),(y,),(x,2),(x,y),(y,2)]:
        a1=fL.diff(*deriv) if deriv else fL
        a2=fR.diff(*deriv) if deriv else fR
        eq(a1.subs(x,0),a2.subs(x,0))
    # TK007: differentiate after representing the integral by its exact antiderivative.
    F=sp.sqrt(sp.pi)*(sp.erfi(x+y*y)-sp.erfi(x-y*y))/2
    phi=lambda z:z*sp.exp(z*z)
    D=F.diff(y,x)
    eq(D,4*y*(phi(x+y*y)-phi(y*y-x)))
    eq(D.subs(x,0),0);eq(D.subs(y,0),0)
    check(D.subs({x:1,y:-1})<0 and D.subs({x:-1,y:-1})>0)
    # JS002: profile identity, stationarity, transverse versus tangent curvature, and escape.
    F=x*x+(x*y-1)**2+2*y*y/(1+y*y)**2
    m=y/(1+y*y)
    H=(1+3*w)/(1+w)**2
    eq(F-(1+y*y)*(x-m)**2,H.subs(w,y*y))
    eq(H.diff(w),(1-3*w)/(1+w)**3)
    eq(F.diff(x).subs(x,m),0)
    for yy,xx,val in [(0,0,1),(1/sp.sqrt(3),sp.sqrt(3)/4,R(9,8)),(-1/sp.sqrt(3),-sp.sqrt(3)/4,R(9,8))]:
        eq(m.subs(y,yy),xx)
        eq(F.subs({x:xx,y:yy}),val)
        for q in (x,y): eq(F.diff(q).subs({x:xx,y:yy}),0)
    check(H.subs(w,y*y).diff(y,2).subs(y,0)>0)
    check(H.subs(w,y*y).diff(y,2).subs(y,1/sp.sqrt(3))<0)
    eq(sp.limit(F.subs(x,m),y,sp.oo),0)
    # PD004: periodic zero average and exact angular antiderivative.
    g=u+v*sp.sin(t)
    eq(g.diff(t),v*sp.cos(t))
    eq(sp.integrate(a+b*sp.cos(t),(t,0,2*sp.pi)),2*sp.pi*a)
    eq(g.subs(t,2*sp.pi)-g.subs(t,0),0)
    # PD005: the radius on each line can vary, while a nonlinear fibre has identical value.
    f=(y-x**3)**2
    eq(f.subs(y,x**3),0)
    eq((y-x**3).subs({x:a*t,y:b*t}).diff(t).subs(t,0),b)
    eq((y-x**3).subs({x:a*t,y:0}),-a**3*t**3)
    # XZ004: oddness, axial opposite limits, and vanishing first derivatives via generic scale.
    F=(x+y)*sp.sqrt(x*x+4*y*y)
    eq(F.subs({x:-x,y:-y},simultaneous=True),-F)
    eq(F.subs({x:p*u,y:p*v},simultaneous=True),p**2*F.subs({x:u,y:v},simultaneous=True))
    eq(sp.limit(F.subs(y,0)/x**2,x,0,dir='+'),1)
    eq(sp.limit(F.subs(y,0)/x**2,x,0,dir='-'),-1)
    # XZ005: verify both implicit branches and opposite critical signs.
    for sgn in (-1,1):
        B=sgn*x*x/sp.sqrt(1+x*x)
        eq((1+x*x)*B*B-x**4,0)
        eq(sp.limit((a*x*x+B+x**4)/x**2,x,0),a+sgn)
    eq(sp.limit((x*x-x*x/sp.sqrt(1+x*x)+x**4)/x**4,x,0),R(3,2))
    eq(sp.limit((-x*x+x*x/sp.sqrt(1+x*x)+x**4)/x**4,x,0),R(1,2))
    eq(sp.limit((-x*x-x*x/sp.sqrt(1+x*x)+x**4)/x**2,x,0),-2)
    # TK005: exact affine-plus-product inverse and branch Jacobian.
    A=(u+v+u*v)/2; B=(u+v-u*v)/2
    J=sp.Matrix([A,B]).jacobian((u,v)).det()
    eq(A+B,u+v);eq(A-B,u*v)
    eq(J,(v-u)/2);eq(1/J.subs({u:2,v:0}),-1)
    # TK006: exact root and expansion via single radial parameter.
    Z=(sp.sqrt((1+x)**2+4*(x+y))-(1+x))/2
    eq(Z+x*Z+Z**2,x+y)
    eq(sp.series(Z.subs({x:t*u,y:t*v},simultaneous=True),t,0,3).removeO(),
       t*(u+v)-t*t*(2*u*u+3*u*v+v*v))
    # TK009: implicit differential along the explicitly specified oriented line.
    m=(1-2*sp.E)/(1+sp.E)
    FH=sp.exp((1+2*t)*(1+m*t))+(1-t)*(1+m*t)-sp.E-1
    eq(FH.diff(t).subs(t,0),0)
    eq(sp.Matrix([2,-1]).norm(),sp.sqrt(5))
    # JS004: parameter substitutions and all extremal representatives.
    for o,c,d in [(1,1,1),(-1,-1,1),(1,-1,-1),(-1,1,-1)]:
        pt={x:o/sp.sqrt(2),y:-o/sp.sqrt(2),z:c}
        eq((x+y).subs(pt),0);eq((x*x+y*y+z*z).subs(pt),2)
        eq((x*z).subs(pt),d/sp.sqrt(2))
    # XZ006: scalar completion, coalescence, and matching optimum value at threshold.
    eq(1+3*z*z-4*a*z,1-4*a*a/3+3*(z-2*a/3)**2)
    eq((1-4*a*a/3).subs(a,R(3,2)),(4-4*a).subs(a,R(3,2)))
    eq((1-4*a*a/9).subs(a,R(3,2)),0)
    # XZ008: exact feasible circle point and both signs of z.
    tt=(sp.sqrt(10)-2)/4;xx=sp.sqrt(10)/4
    for d in (1,-1):
        pt={x:xx,y:tt,z:d*sp.sqrt(tt)}
        eq((x*x+y*y+z*z).subs(pt),1);eq((y-z*z).subs(pt),0)
        eq((x+z*z).subs(pt),(sp.sqrt(10)-1)/2)
    # JS008: simultaneous equality and sign partition.
    F=x*y*(1-x-y)
    eq(F.subs({x:R(1,3),y:R(1,3)}),R(1,27))
    eq(F.subs({x:1,y:1}),-1)
    eq(F.subs(y,1-x),0)
    # ZM004: invertible splitting, shift of the positive parameter, and incompatible nonpositive ray.
    F=sp.exp(x+y)+a*sp.exp(x-y)-2*x
    eq(F.subs({x:(u+v)/2,y:(u-v)/2}),sp.exp(u)-u+a*sp.exp(v)-v)
    eq((a*sp.exp(v)-v).subs({a:p,v:w-sp.log(p)}),sp.exp(w)-w+sp.log(p))
    for aa in (0,-1):check(sp.limit(F.subs({a:aa,x:v/2,y:-v/2}),v,sp.oo)==-sp.oo)
    # JS009: at alpha=2 the sequence works for both positive and negative y0.
    for y0 in (-2,3):
        n=sp.symbols('n',positive=True,integer=True)
        eq((x*x*sp.sin(y/x)).diff(x).subs({x:sp.Abs(y0)/(2*sp.pi*n),y:y0}),-y0)
    # ZM009: polynomial difference quotient gives the two extension coefficients independently.
    for m0 in (4,6):
        H=sp.cancel((x**m0-y**m0)/(x-y))
        eq(H.diff(x,2).subs({x:t,y:t}),(t**m0).diff(t,3)/3)
        eq(H.diff(x,y).subs({x:t,y:t}),(t**m0).diff(t,3)/6)
    # PD008/009: collapse of the Hessian and transition of the mixed-term quadratic.
    for got in sp.hessian((x*x+y*y)**3,(x,y)).subs({x:0,y:0}):eq(got,0)
    Q=-x*x-y*y+a*x*y
    eq(Q.subs(y,x),(a-2)*x*x)
    eq(Q.subs(y,-x),(-a-2)*x*x)
    eq(Q.subs(a,2),-(x-y)**2)
    keys18={row[0]:row[6] for row in bank if len(row)==8}
    for ident,key in {'9-PD004':'正确。','9-PD005':'错误。','9-XZ004':'B','9-XZ005':'B','9-XZ006':'D','9-XZ008':'B','9-PD008':'错误。','9-PD009':'错误。'}.items():
        check(keys18[ident]==key)
chapter9_round18()


def round18_ch10():
    import math
    import sympy as S
    R=S.Rational
    x,y,z,t,u,v=S.symbols('x y z t u v',real=True)
    # XZ001: compute the weighted region integral by projecting onto y, then differentiate.
    T=S.symbols('T',positive=True)
    a=(S.sqrt(1+4*T)-1)/2
    cross=S.integrate((T-y-y*y)/2,(y,0,a))
    eq(S.diff(cross,T),a/2)
    eq(S.diff(cross,T,2).subs(T,4),1/(2*S.sqrt(17)))
    # XZ004: project on x,y, integrate z before grouping by u=x+y.
    # For fixed u, lower z=0 and upper 1-max(x,y).
    mass=2*S.integrate(S.integrate(1-x,(x,u/2,u)),(u,0,1))
    moment=2*S.integrate(S.integrate(u*(1-x)+(1-x)**2/2,(x,u/2,u)),(u,0,1))
    eq(mass,R(1,4));eq(moment/mass,R(7,8))
    eq(S.integrate(t*t/2,(t,0,1))/mass,R(2,3))
    # PD006: cubic oddness checked as a polynomial identity under each axis reflection.
    rho=3*x*x*y-y**3
    for k in range(3):
        b=S.pi*k/3
        xx=x*S.cos(2*b)+y*S.sin(2*b)
        yy=x*S.sin(2*b)-y*S.cos(2*b)
        eq(rho.subs({x:xx,y:yy},simultaneous=True),-rho)
    eq(rho.subs({x:0,y:R(1,2)}),-R(1,8))
    # JS006: original polar integrations with upper height -2 log r; different from z sections.
    r=S.symbols('r',positive=True)
    h=-2*S.log(r)
    for av in [0,R(1,2),-1]:
        expected=S.pi/(1-av)
        volume=2*S.pi*S.integrate(r*S.integrate(S.exp(av*z),(z,0,h)),(r,0,1))
        eq(volume,expected)
    B=S.symbols('B',positive=True)
    E=lambda n:S.integrate(z**n*S.exp(-B*z),(z,0,S.oo))
    eq(E(1)/E(0),1/B)
    eq(E(2)/E(0)-(E(1)/E(0))**2,1/B**2)
    # ZM004: direct cubic/quartic balance on a uniform ball validates sensitivity.
    c,l=S.symbols('c l',real=True)
    F=S.integrate((1+l*t)*(1-t*t),(t,-1,c))-R(2,3)
    eq((-S.diff(F,l)/S.diff(F,c)).subs({c:0,l:0}),R(1,4))
    eq(S.integrate((1+l*t)*(1-t*t),(t,-1,1)),R(4,3))
    # ZM005: nonmonotone inverse example and exact reconstruction.
    g=3*r/2-r*r
    m=2*S.integrate(t*(3*t/2-t*t),(t,0,r))/r**2
    eq(m,r-r*r/2);eq(m+r*S.diff(m,r)/2,g)
    check(S.diff(g,r).subs(r,R(9,10))<0)
    check(S.diff(m,r).subs(r,R(9,10))>0)
    # ZM001: layer costs and bounds, with delta allowed to equal A.
    A,d=S.symbols('A d',positive=True)
    oo=S.pi*S.integrate(t,(t,A/S.pi,(A+d)/S.pi))
    ii=S.pi*S.integrate(t,(t,(A-d)/S.pi,A/S.pi))
    eq(oo-ii,d*d/S.pi);eq((oo-ii).subs(d,A),A*A/S.pi)
    # TK001 + PD001: disk and tilted ellipse moments via Cartesian moments in canonical disk.
    eq(S.integrate(2*x*S.sqrt(1-(x-1)**2),(x,0,2)),S.pi)
    c=S.integrate(2*x*x*S.sqrt(1-x*x),(x,-1,1))
    eq(c/16-c/64,3*S.pi/256)
    # TK004 + TK005: area split with nonuniform mass and alternate linearization.
    eq(S.integrate(S.integrate(2*x**3*(1-y),(x,0,y)),(y,0,1)),R(1,60))
    eq(2*S.integrate(x**3,(x,0,1))*S.integrate(1-y,(y,0,1)),R(1,4))
    eq(2*S.integrate(t*t*(2-t)/2,(t,0,2)),R(4,3))
    # PD004 and TK007: translation changes only the horizontal moment; explicit x-normal slices.
    eq(S.integrate((x+1)-x,(x,0,1)),1)
    den=S.integrate(u*(1-u),(u,0,1))
    num=S.integrate((u*u+u/2)*u*(1-u),(u,0,1))
    eq(den,R(1,6));eq(num/den,R(11,20))
    # JS007: angle primitives and upper bound check on centroid.
    A3=S.integrate(S.sin(t)**3*S.cos(t),(t,0,S.pi/4))
    A4=S.integrate(S.sin(t)**4,(t,0,S.pi/4))
    A42=S.integrate(S.sin(t)**4*S.sin(2*t),(t,0,S.pi/4))
    eq(R(16,3)*(A3+A4),S.pi/2-1)
    eq(4*(A4+A42),3*S.pi/8-R(5,6))
    check(0<float(4*(A4+A42)/(R(16,3)*(A3+A4)))<1)
    # JS008: directly use horizontal levels of the z symmetric radial integration.
    I3=S.integrate((1-u*u),(u,0,1)); I5=S.integrate((1-u*u)**2,(u,0,1))
    eq(R(4,3)*(S.pi/2-I3),2*S.pi/3-R(8,9))
    eq(R(4,15)*(S.pi/2-I5),2*S.pi/15-R(32,225))
    # JS009: independent horizontal slices on both sides of the toggle at z=1.
    V=S.integrate(z*z,(z,0,1))+S.integrate(2*z-z*z,(z,1,2))
    Z=S.integrate(z**3,(z,0,1))+S.integrate(z*(2*z-z*z),(z,1,2))
    eq(V,1);eq(Z/V,R(7,6))
    # XZ008: reverse order after substitution y=sin(t), finite interval.
    eq(S.integrate(S.pi*(S.pi-2*t)/2,(t,0,S.pi/2)),S.pi**3/8)
    # ZM006: strict nonconstant model confirms signed covariance quantitatively.
    norm=lambda f: 2*S.integrate(S.integrate(f,(y,0,1-x)),(x,0,1))
    eq(norm(x*y)-norm(x)*norm(y),-R(1,36))
round18_ch10()


# Chapter 11, round 18: recalculate new results and solution additions.
def check_round18_ch11():
    import sympy as S
    x,y,z,u,v,t,h,e,a,b,c,d,r,p,q,f,w=S.symbols('x y z u v t h e a b c d r p q f w',real=True)
    Q=S.Rational; pi=S.pi
    # XZ003: verify signed curvature-times-speed and the turning values.
    T=S.Matrix([1,x**2-1])
    eq(T[0]*T[1].diff(x)-T[1]*T[0].diff(x),2*x)
    th=S.atan(x*x-1)
    eq(th.diff(x),2*x/(1+(x*x-1)**2))
    eq(th.subs(x,1)-th.subs(x,-2),-S.atan(3))
    eq(th.subs(x,-2)+th.subs(x,1)-2*th.subs(x,0),S.atan(3)+pi/2)
    # JS005: direct slanted-ellipse boundary, keeping z differential and phase.
    R=2+a*a/4
    X=S.sqrt(R)*S.cos(t)-a/2;Y=S.sqrt(R/2)*S.sin(t);Z=1+a*X
    eq(S.integrate((-Y*Z*X.diff(t)+X*Z*Y.diff(t)+X*Y*Z.diff(t)).expand(),(t,0,2*pi)),
       pi*R*(2-a*a)/S.sqrt(2))
    eq((1-a*a/2)**2-a*a*R,1-3*a*a)
    # ZM006: periodicity derivative and a genuinely obstructed zero-curl example.
    P=-y/(x*x+y*y);U=x/(x*x+y*y)
    eq(U.diff(x)-P.diff(y),0)
    eq(S.trigsimp((P*(-y)+U*x).subs({x:S.cos(t),y:S.sin(t)})),1)
    g=S.Function('g')(r,t)
    # A single-valued example, derivative identities extracted from the same cylindrical pullback.
    H=r*r*S.cos(t)+r*S.sin(t)*z
    radial=S.integrate(H.diff(r).subs({t:0,z:0}),(r,1,r))
    angular=S.integrate(H.diff(t).subs(z,0),(t,0,t))
    vertical=S.integrate(H.diff(z),(z,0,z))
    eq(radial+angular+vertical,H-1)
    # JS008: paired symmetry and an exact near-optimal polynomial test.
    qq=t*(1-t)*(1-2*t)
    eq(qq.subs(t,1-t),-qq)
    # piecewise affine admissible comparison (rounded corners preserve limit) independently shows 1/2.
    vel1=t/e; vel2=1-((t-(Q(1,2)-e))/e)
    half=S.integrate((1-2*t)*vel1,(t,0,e))+S.integrate(1-2*t,(t,e,Q(1,2)-e))+S.integrate((1-2*t)*vel2,(t,Q(1,2)-e,Q(1,2)))
    eq(S.limit(2*half,e,0),Q(1,2))
    # TK010: total mass, two conditional formulas, and their exact agreement at transition.
    eq(((Q(1,2)-c)**2+(Q(1,2)+c)**2)/2,Q(1,4)+c*c)
    case_1=1/(16*c)+c/4; case_2_sq=Q(1,8)-c*c/2
    eq(2*c*case_1,Q(1,8)+c*c/2)
    eq(case_2_sq+c*c,Q(1,8)+c*c/2)
    cc=1/(2*S.sqrt(3));eq(case_1.subs(c,cc)**2,case_2_sq.subs(c,cc))
    # XZ007: common diagonal shift leaves the curl unchanged.
    pos=(x,y,z)
    F=S.Matrix([a*y+b*z,c*z+d*x,e*x+f*y])
    def curl(G):
        return S.Matrix([G[2].diff(y)-G[1].diff(z),G[0].diff(z)-G[2].diff(x),G[1].diff(x)-G[0].diff(y)])
    for k in curl(F)-S.Matrix([f-c,b-e,d-a]): eq(k,0)
    for k in curl(F+S.Matrix([y,x,0]))-curl(F): eq(k,0)
    eq(S.Matrix([1,2,-1]).dot(S.Matrix([1,2,-2])/3),Q(7,3))
    # XZ020: change the order of integration and check with the same normal.
    eq(S.integrate((1-2*t)*(1+t)**2/2,(t,0,1)),-Q(1,4))
    eq(S.integrate(S.integrate(z*(1-2*t),(t,0,1)),(z,0,1))
       +S.integrate(S.integrate(z*(1-2*t),(t,z-1,1)),(z,1,2)),-Q(1,4))
    # PD003 and PD004: canceling hemispheres and a signed planar split.
    eq(S.integrate(2*pi*z,(z,-1,1)),0)
    eq(S.integrate(2*x*S.sqrt(1-x*x),(x,0,1)),Q(2,3))
    # TK005: alternate iterated order.
    eq(S.integrate(S.integrate(x+z,(x,z,1)),(z,0,1)),Q(1,2))
    # XZ005: explicit direct half-angle integral at d=+1 and -1.
    for sign in (-1,1):
        eq(S.integrate(2/(5*(1+t*t)+4*sign*(1-t*t)),(t,-S.oo,S.oo)),2*pi/3)
    # JS006 and XZ006: direct side density and direct hemisphere integral.
    F=S.Matrix([-y*z,x*z,0])
    eq(curl(F).dot(S.Matrix([x,y,0])).subs(y**2,1-x*x),-1)
    eq(2*pi*(S.integrate(1+z,(z,0,1))+S.integrate(1+z*z-z,(z,-1,0))),20*pi/3)
    # TK007 and TK009: speed cancellation, and closure check on the annulus.
    eq(S.integrate(S.cos(t)+S.sin(t),(t,0,pi/2)),2)
    eq(2*pi*S.integrate((2*r*r-2*a)*r,(r,S.sqrt(a),1)),pi*(1-a)**2)
    eq(2*a*pi*(1-a)-2*pi*a*(1-a),0)
    # XZ010: check by finite powersums and limiting algebra.
    k,n=S.symbols('k n',integer=True,positive=True)
    hk=(k**3-(k-1)**3)/n**3
    eq(S.limit(Q(2,3)*n*n*S.summation(S.expand(hk**3),(k,1,n)),n,S.oo),Q(18,7))
    eq(S.limit(n*S.summation(S.expand(hk**2),(k,1,n)),n,S.oo),Q(9,5))
    # JS009: compute the moment directly from the parameterized boundary.
    poly=-c*c+3*c**4+2*c**6
    eq(S.integrate(poly.subs(c,S.cos(t))/2,(t,0,2*pi)),5*pi/4)
check_round18_ch11()


# Round 18 chapter 12: exact regressions with explicit counterexample and moving-limit checks.
def check_r18_ch12():
    from fractions import Fraction as F
    from math import cos, sin, pi, fsum
    import mpmath as mp
    mp0=mp.mp.clone(); mp0.dps=40
    x=s.symbols('x_r18_ch12',real=True)
    # PD001: the even-degree drift survives both endpoint signs; integration regularizes it.
    for n in range(1,9):
        y=F(1,n) if n%2==0 else F(1,n*n)
        check(y/(n+1)<=F(1,n*(n+1)))
        if not n%2: check(y*(-1)**n==F(1,n))
    # PD003: independently evaluate truncated geometric envelopes.
    for t in (F(1,4),F(1,2),F(7,8)):
        for N in (2,7,12):
            K=N+5
            check(sum(t**j for j in range(N+1,K+1))/t**(N+1)==(1-t**(K-N))/(1-t))
            check((1-t**(K-N))/(1-t)<1/(1-t))
    # TK004: Taylor coefficients from higher derivatives of the function.
    test=s.series(s.log(1+x)/(1+x)**2,x,0,11).removeO().expand()
    for n in range(1,11):
        H=sum(s.Rational(1,k) for k in range(1,n+1))
        eq(test.coeff(x,n),(-1)**(n-1)*((n+1)*H-n))
    # JS004: check all three block slopes through Taylor expansion independent of the factor identity.
    a,b=s.symbols('A_r18 B_r18')
    test=s.series((1+a*x+b*x*x)/(1+x+x*x)**2,x,0,16).removeO().expand()
    for j in range(5):
        c=[j*(1+a-2*b)+1,j*(a+b-2)+a-2,(j+1)*(b-2*a+1)]
        for k in range(3): eq(test.coeff(x,3*j+k),c[k])
        eq(sum(c),b-a)
    check(s.solve([1+a-2*b,a+b-2,b-2*a+1],(a,b))=={a:1,b:1})
    # JS007: exact coefficient and near-jump recurrences, then direct finite moving evaluation.
    for n in (1,2,3,4,5):
        eq(s.integrate(s.cos(n*x),(x,0,s.pi/2))/s.pi,s.sin(n*s.pi/2)/(n*s.pi))
        eq(s.integrate(s.sin(n*x),(x,0,s.pi/2))/s.pi,(1-s.cos(n*s.pi/2))/(n*s.pi))
    sinc0=mp0.quad(lambda t:mp0.sin(t)/t,[0,mp0.pi])/mp0.pi
    check(sinc0>mp0.mpf('0.5'))
    q=s.Rational
    check(1-q(10,18)+q(81,600)-q(1000,35280)>q(1,2))
    for u in (-pi,-.4,0,.7,pi):
        N=1200; x0=pi/2+u/N
        direct=1/4+fsum((sin(n*pi/2)*cos(n*x0)+(1-cos(n*pi/2))*sin(n*x0))/n for n in range(1,N+1))/pi
        expect=float(.5-mp0.si(u)/mp0.pi)
        check(abs(direct-expect)<.001)
    # PD005: finite versions of the worst excursion and preserved block total.
    for row in ([F(1),F(-4,5),F(1,6)],[F(-1,2),F(1,4),F(-1,3)], [F(3,7),F(-3,7)]):
        V=sum(abs(t) for t in row); D=sum(row); P=sum(t for t in row if t>0)
        check(P==(V+D)/2)
        check(sum(sorted(row,reverse=True))==D)
        check(abs(P)<=V)
    # ZM006: check each median branch and finite zero-mean rotating blocks.
    for values in ([1,1,-2],[-4,1,5],[2,2,2],[-3,1,-3]):
        h=max(values); l=min(values); mu=F(sum(values),3)
        check(F(h-l,3)<=h-mu<=F(2*(h-l),3))
        check(F(h-l,3)<=mu-l<=F(2*(h-l),3))
    for c in range(3):
        for K in (10,40):
            ks=list(range(3*K+1,3*K+4))
            signs=[-2 if n%3==c else 1 for n in ks]
            check(sorted(signs)==[-2,1,1])
            check(abs(sum(F(v,n) for v,n in zip(signs,ks)))<=F(8,ks[0]**2))
    # TK002/TK003 coefficients and beta integrals.
    n=s.symbols('n_r18',integer=True,positive=True)
    eq(n*n-3*(n-1)**2+3*(n-2)**2-(n-3)**2,0)
    eq(x*s.diff(x*s.diff(1/(1-x),x),x),x*(1+x)/(1-x)**3)
    for n in (1,3,10):
        eq(s.integrate(x**n*(1-x),(x,0,1)),q(1,(n+1)*(n+2)))
        eq(s.integrate(x**n*(1-x)**2,(x,0,1)),q(2,(n+1)*(n+2)*(n+3)))
        exact=(n+1)*mp0.quad(lambda t:t**n/(2-t),[0,1])
        err=exact-1+mp0.mpf(1)/(n+2)
        check(0<err<mp0.mpf(2)/((n+2)*(n+3)))
    # PD011 logarithmic discrete identity.
    for row in ([F(3),F(7,2),F(1)],[F(0),F(1,3),F(0),F(4,9)]):
        prev=F(1); result=F(1)
        for t in row:
            curr=prev+t
            result*=1-t/curr
            prev=curr
        check(result==1/(1+sum(row)))
    # JS012 and Fourier boundary expansion coefficients.
    test=1/((x-1)*(x-5))
    for c in (0,2,3,6):
        for n in range(4):
            eq(s.diff(test,x,n).subs(x,c)/s.factorial(n),q((-1)**n,4)*(s.Integer(c-5)**(-n-1)-s.Integer(c-1)**(-n-1)))
    for g in (x,x*x,x**3+x):
        for k in (1,2,3):
            delta=g.subs(x,s.pi)-g.subs(x,-s.pi)
            dd=s.diff(g,x).subs(x,s.pi)-s.diff(g,x).subs(x,-s.pi)
            eq(s.integrate(g*s.cos(k*x),(x,-s.pi,s.pi))/s.pi,
               ((-1)**k*dd-s.integrate(s.diff(g,x,2)*s.cos(k*x),(x,-s.pi,s.pi)))/(s.pi*k*k))
            eq(s.integrate(g*s.sin(k*x),(x,-s.pi,s.pi))/s.pi,
               (-1)**(k+1)*delta/(s.pi*k)-s.integrate(s.diff(g,x,2)*s.sin(k*x),(x,-s.pi,s.pi))/(s.pi*k*k))
    for m in (1,2,5):
        for n in range(1,2*m+1):
            avg=fsum(cos((2*j+1)*pi*n/m) for j in range(m))/m
            check(abs(avg-((-1)**(n//m) if n%m==0 else 0))<1e-12)
    reg={(row[0]+'-'+row[1]+'001' if len(row)==7 else row[0]):row[-2] for row in bank}
    for ident,key in [('12-PD001','错误。'),('12-PD003','正确。'),('12-PD005','正确。'),('12-PD007','错误。'),('12-PD008','正确。'),('12-PD010','正确。'),('12-PD011','正确。'),('12-XZ004','A')]:
        check(reg[ident]==key)
check_r18_ch12()


def verify_r18_root():
    import mpmath as mp
    from fractions import Fraction as F
    from math import sin, cos, pi
    xx,yy,zz,h,a,t=s.symbols('r18_x r18_y r18_z r18_h r18_a r18_t',real=True)
    for tt in (Q(1,3),s.sqrt(2)/2,Q(1),Q(5,2)):
        L=s.sqrt(2)*tt
        v=s.Max(0,(L*L-1)/(2*L))
        rad=s.Max(1+v*v,(L-v)**2)
        if tt<=s.sqrt(2)/2:
            eq(v,0);eq(rad,1)
        else:
            eq(1+v*v,(L-v)**2);eq(rad,(L*L+1)**2/(4*L*L))
    b=s.symbols('b_r18',positive=True)
    q=s.Matrix([1,1,2*b-1])
    for P in (s.Matrix([b,b,0]),s.Matrix([1,0,1]),s.Matrix([0,1,1])):
        eq(q.dot(P),2*b)
    foot=2*b/(q.dot(q))*q
    eq((foot[2]-1)*q.dot(q),2*b-3)
    eq(foot[2].subs(b,Q(3,2)),1)
    f=s.exp(xx)+yy*yy+xx*yy
    g=2*(f-1)+a*(f-1)**2/2
    rr=s.Matrix([xx,yy])
    H=s.hessian(g,(xx,yy)).subs({xx:0,yy:0})
    eq((rr.T*H*rr)[0],4*(yy+xx/2)**2+(1+a)*xx*xx)
    eq(s.diff(g,xx).subs({xx:0,yy:0}),2)
    d=s.symbols('d_r18',real=True)
    X=yy+a*xx**2/2
    eq((X*X+d*xx**4).subs(yy,-a*xx**2/2),d*xx**4)
    eq((X*X-xx**6).subs(yy,-a*xx**2/2),-xx**6)
    eq(s.limit((X*X-xx**6).subs(yy,d*xx)/xx**2,xx,0),d**2)
    hp=s.symbols('hp_r18',positive=True)
    V=s.integrate(s.pi*(hp*hp-zz*zz),(zz,-hp,hp))
    I=s.integrate(s.pi*(hp*hp-zz*zz)*(a*a+(hp*hp-zz*zz)/2),(zz,-hp,hp))
    eq(V,4*s.pi*hp**3/3);eq(I/V,a*a+2*hp*hp/5)
    eq(2*s.pi*s.integrate((a*a+hp*hp-xx)*s.sqrt(xx),(xx,0,hp*hp)),I)
    z0,z1=s.symbols('r18_z0 r18_z1',real=True)
    eq(s.integrate((z0*xx+z1+3)-(z0*xx+z1),(xx,a,a+h)),3*h)
    field=s.Matrix([-s.sin(t),s.cos(t),1])
    rr=s.Matrix([s.cos(t),s.sin(t),t])
    eq(rr.diff(t).dot(field),2);eq(rr.diff(t).norm()*field.norm(),2)
    for k in range(3):
        eq(rr[0].subs(t,s.pi/2+2*k*s.pi),0);eq(rr[1].subs(t,s.pi/2+2*k*s.pi),1)
    eq(2*s.pi*s.integrate(xx*(1-xx**2/hp**2)**2,(xx,0,hp)),s.pi*hp**2/3)
    # Direct signed bounds and equality for a positive-height versus a negative-height graph.
    for A,B in ((Q(1),Q(-2)),(Q(-2),Q(3)),(Q(1),Q(3))):
        eq(s.integrate(3*zz**2,(zz,A,B)),B**3-A**3)
    for beta in (.3,.5,.72):
        m=200001;L=int(m**beta);value=sum((m+2*j)**(-beta) for j in range(L))
        check(L*(m+2*L)**(-beta)<=value<=L*m**(-beta))
        check(abs(value-1)<.05)
    eq(s.integrate(-s.log(xx),(xx,0,1)),1)
    A=s.symbols('r18_fit',positive=True)
    for yv,c in ((0,-A),(s.sqrt(2),A),(1,0),(-1,0)):
        eq((s.exp(xx)*(yy**2-1)).subs({xx:s.log(A),yy:yv}),c)
    eq(s.diff(s.exp(xx)*(yy**2-1),xx).subs(yy,0),-s.exp(xx))
    # Objective keys are immutable in these refinements, including the semantic replacement.
    for key,want in (('8-PD015','错误。'),('9-PD022','错误。'),('10-PD015','正确。'),('11-XZ014','B'),('12-XZ016','B')):
        check(next(r[6] for r in bank if r[0]==key)==want)
verify_r18_root()
def verify_r18_ellipse_constraint():
    U,V=s.symbols('r18_U r18_V',real=True)
    eq(2*U*V,U**2+V**2-(U-V)**2)
    eq(2*U*V,(U+V)**2-U**2-V**2)
    for sign in (-1,1):
        eq((U*V/s.sqrt(2)).subs({U:1,V:sign}),sign/s.sqrt(2))
verify_r18_ellipse_constraint()


print(f'第十八批另通过 {checks-before_round18} 项；十八批累计 {checks} 项独立数学回归和客观题键检查。')

# 第十九批：难度、解法与解析复评。本批新增验算与历史数学回归分列。
before_round19=checks

# Round 19, chapter 8: geometry regressions using exact vectors and explicit examples.
def qa93_ch8():
    from sympy import Matrix as V
    from itertools import product
    R=s.Rational
    u,v,k,t=s.symbols('q93g_u q93g_v q93g_k q93g_t',real=True)
    O=V([0,0,0])
    for h in (R(-1),R(0),R(1),R(3,2)):
        d=h-1
        for ang in (0,s.pi/4,s.pi/2,s.pi):
            x0=d/2+s.sqrt(5)*s.Abs(d)*s.cos(ang)/2
            y0=s.Abs(d)*s.sin(ang)
            eq(s.sqrt(x0*x0+y0*y0),s.Abs(x0+2*h-2)/s.sqrt(5))
    eq(5*(u*u+v*v)-(u+2*t)**2,4*(u-t/2)**2+5*v*v-5*t*t)
    U,VV,W=[V(q) for q in [(1,0,0),(1,2,0),(0,1,3)]]
    for sig in (-1,1):
        D=sig*s.sqrt(6)
        a=V([6,-3,1])/D; b=V([0,3,-1])/D; c=V([0,0,2])/D
        check(b.cross(c)==U and c.cross(a)==VV and a.cross(b)==W)
        eq(a.dot(b.cross(c)),D)
    eq(U.dot(VV.cross(V([0,1,-3]))),-6)
    for a,b in [(1,0),(R(1,2),s.sqrt(3)/2),(R(3,5),-R(4,5)),(1/s.sqrt(5),-2/s.sqrt(5))]:
        n=V([a,b,0]); eq(n.norm(),1)
        dA=s.Abs(n.dot(V([1,0,0]))); dB=s.Abs(n.dot(V([1,1,1])))
        mm=max(dA,dB); check(mm>=1/s.sqrt(5))
    a=1/s.sqrt(5);b=-2/s.sqrt(5);eq(s.Abs(a),s.Abs(a+b));eq(s.Abs(a+b),1/s.sqrt(5))
    direct=V([1,2,2]); bb=V([0,R(1,2),0])
    for slope in [R(0),R(3,4),R(1),R(3),R(-2)]:
        aa=V([1,0,0])+slope/(2-slope)*direct
        eq(aa[2],slope*aa[0]); eq(bb[2],slope*bb[0])
        eq(aa.cross(bb).norm(),s.sqrt(1+slope*slope)/s.Abs(2-slope))
        for ang in (0,s.pi/3,s.pi/2):
            base=V([s.cos(ang),s.sin(ang)/2,0]); cam=aa*s.cos(ang)+bb*s.sin(ang)
            check((cam-base).cross(direct).applyfunc(s.simplify)==O)
    check(s.solve(1+k*k-(2-k)**2,k)==[R(3,4)])
    for sb in (-1,1):eq((V([0,R(sb,2),0])+t*direct)[2],2*(V([0,R(sb,2),0])+t*direct)[0])
    first=V([1,0,0])
    for second in [V([R(3,5),R(4,5),0]),V([0,1,0])]:
        proj=lambda p,d:d*p.dot(d)+V([0,0,p[2]])
        p=V([-2,R(3,7),7]); factor=first.dot(second)**2
        for i in range(4):
            old=p
            p=proj(proj(p,first),second)
            eq(p[2],7)
            if i:eq(p[:2][0]**2+p[:2][1]**2,factor**2*(old[:2][0]**2+old[:2][1]**2))
    for signs in product((-1,1),repeat=3):
        mm=s.diag(*signs);check(mm.T*mm==s.eye(3))
        check(mm.T*s.diag(1,2,3)*mm==s.diag(1,2,3))
    rr=lambda q:V([q,q*q,q**3])
    dr=lambda q:V([1,2*q,3*q*q])
    def vec(a,b): return dr(a) if a==b else rr(b)-rr(a)
    for a,b,c,d in [(0,1,2,3),(1,1,-1,2),(-1,-1,1,1),(-2,2,1,4)]:
        zz=vec(a,b).cross(vec(c,d)).dot(rr(c)-rr(a))
        check(zz!=0)
    for a,b,c in [(1,2,3),(-1,1,-1),(3,3,0)]:
        check(vec(a,b).cross(vec(a,c)).norm()>0)
    # Independent checks for the new explanatory steps.
    eq((V([s.sqrt(3),2/s.sqrt(3),1/s.sqrt(3)]).dot(s.diag(R(1,9),R(1,4),1)*V([s.sqrt(3),2/s.sqrt(3),1/s.sqrt(3)]))),1)
    rs=R(6,7); end=V([rs,2*rs,0]);eq(end[0]/2+end[1]/3+end[2]/4,1)
    eq(V([rs,rs,-rs]).norm(),6*s.sqrt(3)/7)
    for q0 in (R(1),R(4)):
        eq(5*q0,4+q0*q0)
        ss=5*q0;eq(ss*(ss/q0)*(ss/q0**2)/6,R(125,6))
    ww=(25+4*s.sqrt(34))/9
    PP=5*(1-ww)*V([1,-ww,0])/(4*(1+ww**2))
    eq(PP.norm()**2,1)
    eq((PP-V([2,0,0])).norm()**2,ww*(PP-V([0,2,0])).norm()**2)
    for a0,n in [(R(1,3),4),(1/s.sqrt(5),3),(R(1,2),2),(2/s.sqrt(5),1),(R(19,20),0)]:
        sols=[]
        for b0 in (a0/2,-2*a0):
            roots=s.solve(a0*a0+b0*b0+t*t-1,t)
            sols.extend([(a0,b0,z0) for z0 in roots])
        check(len(sols)==n)
    checked={row[0]:row[6] for row in bank if len(row)==8}
    for code,ans in [('8-PD006','正确。'),('8-XZ009','A'),('8-XZ011','D'),('8-XZ012','A'),('8-XZ014','D'),('8-PD008','错误。'),('8-PD009','错误。'),('8-PD010','正确。')]:
        check(checked[code]==ans)
qa93_ch8()


# Round 19, chapter 9: seven substantive upgrades and sixteen independently checked explanations.
def chapter9_round19():
    import sympy as sp
    R=sp.Rational
    x,y,z,t,h,k,a,b,c,d,u,v,p,q,r,s0=sp.symbols('x y z t h k a b c d u v p q r s_0',real=True)
    q1=sp.symbols('q1',positive=True)
    V=lambda *vv:sp.Matrix(vv)
    grad=lambda f:V(f.diff(x),f.diff(y))
    # PD002: isolate the relative sign by the extra measurement, and verify a two-axis failure.
    eq(((a+b)**2-(c+d)**2)-(a*a-c*c)-(b*b-d*d),2*(a*b-c*d))
    for E in [V(1,0),V(0,1)]:
        eq(V(1,1).dot(E)**2,V(1,-1).dot(E)**2)
    check(V(1,1).dot(V(1,1))**2!=V(1,-1).dot(V(1,1))**2)
    # PD006: each constraint is regular, but the span cannot contain the objective gradient.
    G=V(x*x+y*y-1,x-1)
    J=G.jacobian((x,y,z)).subs({x:1,y:0,z:0})
    check(J.rank()==1 and all(J.row(i).dot(J.row(i))>0 for i in (0,1)))
    f=y+z*z
    eq(f.subs({x:1,y:0}),z*z)
    check(sp.Matrix.vstack(J,V(*[f.diff(k0).subs({x:1,y:0,z:0}) for k0 in (x,y,z)]).T).rank()==2)
    # TK017: compute the differential of the normalized normal directly, evaluate both scales.
    N=V(-2*x-3*y,-3*x-4*y,1)
    W=(N/N.norm()).jacobian((x,y)).subs({x:0,y:0})*V(u,v)
    eq(W.dot(W),13*u*u+36*u*v+25*v*v)
    U=V(3,1+sp.sqrt(10))
    eq((W.subs({u:U[0],v:U[1]})).dot(W.subs({u:U[0],v:U[1]}))/U.dot(U),(3+sp.sqrt(10))**2)
    T=V(sp.cos(t),sp.sin(t))
    eq(sp.trigsimp(19-6*sp.cos(2*t)+18*sp.sin(2*t)-(W.subs({u:T[0],v:T[1]})).dot(W.subs({u:T[0],v:T[1]}))),0)
    # XZ018: first differential is rank one; determinant and two very unequal rates agree.
    FF=lambda X,Y:V(sp.exp(X+Y)-1,sp.exp(X+Y)-1+X*X-Y*Y)
    check(FF(x,y).jacobian((x,y)).subs({x:0,y:0}).rank()==1)
    J=sp.Matrix.hstack(FF(h,0),FF(0,k)).det()
    eq(J,-k*k*(sp.exp(h)-1)-h*h*(sp.exp(k)-1))
    for expn in (1,3):
        eq(sp.limit((J/(h*k*(h+k))).subs(k,h**expn),h,0,dir='+'),-1)
    # JS011: recover gradient values algebraically at a generic point and disallow boundary attainment.
    A,B=sp.symbols('A B',positive=True)
    den=1+A+B
    g1,g2=A/den,B/den
    eq(g1/(1-g1-g2),A);eq(g2/(1-g1-g2),B)
    eq(sp.exp(-s0)*(1+sp.exp(s0+t)+sp.exp(s0-t)),sp.exp(-s0)+sp.exp(t)+sp.exp(-t))
    eq(sp.exp(t)+sp.exp(-t)-2,(sp.exp(t)-1)**2/sp.exp(t))
    eq(sp.limit(sp.log(2+sp.exp(-s0)),s0,sp.oo),sp.log(2))
    # JS017: exact tangent intercept, limiting cases, and distinct plane slopes.
    f=x**3+y**3
    d0=(f-x*f.diff(x)-y*f.diff(y)).subs({x:t,y:t})
    eq(d0,-4*t**3)
    T=2*(3*t*t)+d0
    eq(T.diff(t),12*t*(1-t))
    eq(T.subs(t,0),0);eq(T.subs(t,R(3,2)),0);eq(T.subs(t,1),2)
    check(sp.limit(T,t,sp.oo)==-sp.oo)
    # ZM010: verify all segment directions for the inferred field, not only the three inputs.
    FF=V(a-c*y,b+c*x)
    delta=FF.subs({x:x+h,y:y+k},simultaneous=True)-FF
    eq(delta.dot(V(h,k)),0)
    eq(delta.subs(k,h).dot(V(1,1)),0)
    # TK008: closest point of the gradient segment and the equal attainments.
    A=V(3,1);B=V(1,4);U=B+R(10,13)*(A-B)
    eq(U.dot(A-B),0)
    eq(U.dot(U),R(121,13))
    for g in (A,B):eq(g.dot(V(3,2)/sp.sqrt(13)),11/sp.sqrt(13))
    # TK010: exact minimizer and chain-side cancellation by the stationary equation.
    ya=a/(a*a+2);xa=2/(a*a+2)
    f=(1-a*y)**2+2*y*y
    eq(f.diff(y).subs(y,ya),0)
    eq((xa*xa+2*ya*ya).diff(a),-2*xa*ya)
    eq(((xa*xa+2*ya*ya).diff(a)/ya).subs(a,1),-R(4,3))
    # TK011: verify order and third-order cancellation on a mixed independent test function.
    P=lambda F:x*F.diff(x)+y*F.diff(y)
    Q=lambda F:y*F.diff(x)+F.diff(y)
    F=sp.exp(y)+x*x*y*y+x**3*y
    eq(P(Q(F))-Q(P(F)),-F.diff(y))
    eq(2*Q(P(Q(F)))-Q(Q(P(F)))-P(Q(Q(F))),F.diff(x))
    UU=sp.Matrix([[1,2],[2,1]]).inv()*V(1,4)
    eq(UU[0],R(7,3))
    # TK013: compute three path rates from the original (not inverse) expressions.
    U=x*sp.exp(y);K=U*(x+y)
    base={x:2,y:0}
    dy=-K.diff(x).subs(base)/K.diff(y).subs(base)
    du=U.diff(x).subs(base)+U.diff(y).subs(base)*dy
    eq(dy,-R(2,3));eq(du,-R(1,3));eq((5+dy)/du,-13)
    # TK014: three distinct angular factors, checked via Cartesian polynomials or r.
    for f,want in [(sp.sqrt(x*x+y*y)**3,9*sp.sqrt(x*x+y*y)),(x*(x*x+y*y),8*x),(x**3-3*x*y*y,0)]:
        eq(f.diff(x,2)+f.diff(y,2),want)
    # TK015: independent radial extraction along a symbolic pair and a zero/nonzero direction.
    F=sp.exp(x)*sp.cos(y)-1-x-(x*x-y*y)/2
    FF=F.subs({x:t*u,y:t*v},simultaneous=True)
    eq(FF.diff(t,3).subs(t,0)/6,(u**3-3*u*v*v)/6)
    for a1,w in [(0,R(1,6)),(sp.pi/6,0),(sp.pi/3,-R(1,6))]:
        P0={x:t*sp.cos(a1),y:t*sp.sin(a1)}
        eq(sp.limit(F.subs(P0)/t**3,t,0,dir='+'),w)
    # XZ007: exact matched-scale values on both sides of the threshold, plus the uniform-square step.
    for expn,w in [(2,0),(4,R(1,2))]:
        F=q1*q1*q1**R(expn,2)/(q1**expn+q1**expn)
        eq(sp.limit(F,q1,0,dir='+'),w)
    check(sp.limit(q1*q1*q1**3/(q1**6+q1**6),q1,0,dir='+')==sp.oo)
    eq((u*u+v*v)-2*u*v,(u-v)**2)
    # XZ009: exact denominator identity and an attainable positive cosine.
    eq((1+u*u)*(1+v*v),1+u*u+v*v+u*u*v*v)
    eq((u*v/sp.sqrt((1+u*u)*(1+v*v))).subs({u:sp.sqrt(2),v:sp.sqrt(2)}),R(2,3))
    check((t/sp.sqrt(5+t*t)).diff(t).is_positive is True or sp.simplify((t/sp.sqrt(5+t*t)).diff(t)-5/(5+t*t)**R(3,2))==0)
    # XZ011: use the explicit positive intersection as an independent inverse.
    k1=sp.symbols('k1',positive=True)
    ss=(sp.sqrt(1+8*k1)-1)/(2*k1)
    eq(ss+k1*ss**2,2)
    eq((ss**2).diff(k1).subs(k1,1),-R(2,3))
    G=(ss**2).subs(k1,y/x**2)
    eq(G.diff(x).subs({x:2,y:4}),R(2,3));eq(G.diff(y).subs({x:2,y:4}),-R(1,6))
    # XZ012: check the derivatives on the four vertices of the rescaled diamond.
    F=sp.exp(x*y)/(x+y)
    for hh,kk,w in [(1,0,R(5,3)),(-1,0,-R(5,3)),(0,2,R(4,3)),(0,-2,-R(4,3))]:
        P=F.subs({x:1+t*hh,y:2+t*kk})
        eq(P.diff(t).subs(t,0)/P.subs(t,0),w)
    # XZ013: parametrize the optimal curve by y, without the stated implicit derivative trick.
    F=2*x*x+4*x*y+3*y*y+y**4+2*x
    X=-(6*y+4*y**3)/4
    eq(F.diff(y).subs(x,X),0)
    slope=1/X.diff(y)
    eq(slope.subs(y,0),-R(2,3))
    m0=F.subs(x,X)
    eq((m0.diff(y)/X.diff(y)).diff(y).subs(y,0)/X.diff(y).subs(y,0),R(4,3))
    # XZ014: the chosen plane shows exactly the two prescribed first-order traces.
    pl=1+R(5,3)*(x-1)+R(2,3)*(y-1)
    eq(pl.subs({x:1,y:1}),1)
    eq(pl.subs({x:t,y:t*t}).diff(t).subs(t,1),3)
    eq(pl.subs({x:t*t,y:t}).diff(t).subs(t,1),4)
    # ZM005: evaluate the exact integral and show that arbitrary additive traces cancel.
    eq(sp.integrate(sp.integrate(x+y,(x,0,u)),(y,0,v)),u*v*(u+v)/2)
    FF=sp.Function('G')(x)+sp.Function('H')(y)+(x*x*y+x*y*y)/2
    eq(FF.diff(x,y),x+y)
    eq(FF-FF.subs(y,0)-FF.subs(x,0)+FF.subs({x:0,y:0}),x*y*(x+y)/2)
    # ZM006: exact saturation of the asserted constant for the quadratic witness.
    F=a*(x*x+y*y)/2
    dg=grad(F).subs({x:x+h,y:y+k},simultaneous=True)-grad(F)
    eq(dg.dot(V(h,k)),a*(h*h+k*k))
    eq(F.subs({x:x+h,y:y+k},simultaneous=True)-F-grad(F).dot(V(h,k)),a*(h*h+k*k)/2)
    # ZM012: the sharp example satisfies strict boundary signs and realizes the limiting slope.
    F=2*y-1-3/sp.pi*sp.sin(sp.pi*(x-R(1,2)))
    root=(1+3/sp.pi*sp.sin(sp.pi*(x-R(1,2))))/2
    eq(F.subs(y,root),0)
    check(1-3/sp.pi>0)
    eq(root.diff(x).subs(x,R(1,2)),R(3,2))
    # JS013: use the exact factor in the critical direction; compare infinities without eq.
    F=z*z+(2+a*h)*z+1-b*h
    eq(F.subs(b,-a),(z+1)*(z+1+a*h))
    eq(F.subs({b:-a,z:-1-a*h}),0)
    eq(F.subs({b:-a,z:-1}),0)
    check(sp.limit(-R(1,2)+sp.sqrt(1+4/q1)/2,q1,0,dir='+')==sp.oo)
    check(sp.limit(-R(1,2)-sp.sqrt(1+4/q1)/2,q1,0,dir='+')==-sp.oo)
    drift={row[0]:row[6] for row in bank if len(row)==8}
    for ident,key in {'9-PD002':'正确。','9-PD006':'错误。','9-XZ018':'D','9-XZ007':'D','9-XZ009':'D','9-XZ011':'C','9-XZ012':'B','9-XZ013':'B','9-XZ014':'C'}.items():
        check(drift[ident]==key)
chapter9_round19()


def round19_ch10():
    import math
    import sympy as S
    r=S.Rational
    x,y,z,t,u,v,a,b=S.symbols('x y z t u v a b',real=True)
    # XZ007: keep original physical coordinates and compute the exact height moments first.
    T=S.symbols('T',positive=True)
    h=S.symbols('h',positive=True)
    hv=S.integrate((x-T)**2/(2*x),(x,T,1))
    hm=S.integrate((x-T)**3/(6*x),(x,T,1))
    eq(S.limit(hv.subs(T,1-h)/h**3,h,0,dir='+'),r(1,6))
    eq(S.limit(hm.subs(T,1-h)/(h*hv.subs(T,1-h)),h,0,dir='+'),r(1,4))
    # PD011: differentiate the antiderivative and check two reciprocal cutoffs.
    K=(x*x-y*y)/(x*x+y*y)**2
    eq(S.diff(y/(x*x+y*y),y),K)
    q2=S.integrate(r(1,2)/(x*x+r(1,4))-1/(1+x*x),(x,0,1))
    qh=S.integrate(2/(x*x+4)-1/(1+x*x),(x,0,1))
    check(abs(float(q2+qh))<1e-14)
    check(q2>0)
    check(abs(float(qh-S.atan(r(1,2))+S.pi/4))<1e-14)
    # PD012: direct integration on square/circle slices for one nonconstant positive weight.
    bad_triangle=S.integrate(S.integrate(1,(x,0,1-y)),(y,0,1))
    nonacute=S.integrate(S.sqrt(1-y*y),(y,0,1))
    weighted=S.integrate((1+t)*t*t,(t,0,1))
    eq((1-nonacute)*weighted/((1-bad_triangle)*weighted),2-S.pi/2)
    # ZM007: use asymmetric polynomial f and integrate over the original square.
    f=lambda s:1+s+s*s+s**3
    JJ=S.integrate(S.integrate(f(x-y),(x,0,a)),(y,0,a))
    KK=S.integrate(S.integrate((x-y)*f(x-y),(x,0,a)),(y,0,a))
    eq((S.diff(JJ,a,2)+S.diff(KK,a,2)/a)/2,f(a))
    eq((S.diff(JJ,a,2)-S.diff(KK,a,2)/a)/2,f(-a))
    eq(S.limit(S.diff(KK,a,2)/a,a,0),0)
    # JS010: check moments by integrating rectangular slices of the unit disk.
    D=lambda F:S.integrate(S.integrate(F,(y,-S.sqrt(1-x*x),S.sqrt(1-x*x))),(x,-1,1))
    eq(D(x*x*y*y),S.pi/24)
    eq(D((x*x-y*y)**2),S.pi/6)
    eq(D(x*y*(x*x-y*y)),0)
    check((24*r(1,24))**2/4+(6*r(1,12))**2<1)
    # JS011: independent actual finite sums, plus the endpoint coefficient check.
    for n in [32,128,400]:
        sn=math.fsum((k+1)/(n*n+k*k) for k in range(n+1))
        B=n*n*(sn-math.log(2)/2-(1+math.pi)/(4*n))
        check(abs(B-2/3)<1/n)
    f1=t/(1+t*t)
    eq((S.diff(f1,t).subs(t,1)-S.diff(f1,t).subs(t,0))/12+(1+r(1,2))/2,r(2,3))
    # ZM008: independently integrate all canonical monomials and compare actual midpoints.
    mid=[(r(1,2),0),(0,r(1,2)),(r(1,2),r(1,2))]
    avg=lambda F:2*S.integrate(S.integrate(F,(y,0,1-x)),(x,0,1))
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        value=sum((S.sympify(u0)**i)*(S.sympify(v0)**j) for u0,v0 in mid)/3
        eq(avg(x**i*y**j),value)
    eq(avg(x*y*(1-x-y)),r(1,60))
    # TK006: compute optimized loss first; differentiate in one variable.
    WL=t-t*t/2
    WR=r(1,2)-WL
    XL=t*t/2-t**3/3
    XR=r(1,6)-XL
    p=XL/WL+r(1,2); q=XR/WR+r(1,2)
    err=r(1,12)-XL**2/WL-XR**2/WR
    ep=S.diff(err,t)
    eq(ep,(1-t)*(q-p)*(2*t+1-p-q))
    eq(S.cancel(2*t+1-p-q),-2*(t*t-3*t+1)/(3*(2-t)))
    eq(ep.subs(t,(3-S.sqrt(5))/2),0)
    check(ep.subs(t,r(1,5))<0<ep.subs(t,r(4,5)))
    # TK008-TK011: independent integrals or algebra for unchanged keys.
    eq(S.integrate(S.atan(t),(t,0,1)),S.pi/4-S.log(2)/2)
    eq(6*S.integrate(S.integrate(S.integrate((y-x)*(z-y),(x,0,y)),(y,0,z)),(z,0,1)),r(1,20))
    U=S.symbols('U',positive=True)
    tt=S.symbols('tt',positive=True)
    eq(S.expand((1-tt*tt)*(x+U*tt/(1-tt*tt))**2+y*y-U**2/(1-tt*tt)),x*x+y*y-(U-tt*x)**2)
    c=2**r(2,3); t0=(c-1)/(c+1)
    eq(((1-t0)/(1+t0))**3,r(1,4))
    rho=1+4*x/3
    upper=S.integrate(S.integrate(rho,(x,S.sqrt(y),2*y)),(y,r(1,4),r(1,2)))+S.integrate(S.integrate(rho,(x,S.sqrt(y),1)),(y,r(1,2),1))
    total=S.integrate(S.integrate(rho,(x,S.sqrt(y),1)),(y,0,1))
    eq(upper/total,r(1,3))
    # PD007-PD010: Jacobian, moving-triangle example and two zero-marginal perturbations.
    U=S.symbols('U',positive=True)
    J=S.Matrix([S.sqrt(2*U)*S.cos(v),S.sqrt(2*U)*S.sin(v)]).jacobian([U,v])
    eq(J.det(),1)
    tri=S.integrate(S.integrate(x*y,(y,0,a-x)),(x,0,a))
    eq(S.diff(tri,a),S.integrate(x*(a-x),(x,0,a)))
    q0=x*y
    eq(S.integrate(q0,(y,-1,1)),0)
    eq(S.integrate(q0,(x,-1,1)),0)
    eq(S.integrate(S.integrate(q0**2,(x,-1,1)),(y,-1,1)),r(4,9))
    gg=lambda w:w-r(1,2)
    hh=lambda w:(w-r(1,2))**2-r(1,12)
    df=gg(x)*hh(y)-hh(x)*gg(y)
    eq(S.integrate(df,(x,0,1)),0)
    eq(S.integrate(S.integrate(df,(x,0,t)),(y,0,t)),0)
    eq(df.subs({x:0,y:r(1,2)}),r(1,24))
    # XZ002: horizontal sections. XZ009: unsigned moment in a single sign sector.
    eq(2*S.pi*S.integrate(z,(z,0,1)),S.pi)
    eq(2*S.integrate(S.integrate(v*(1-u),(v,0,u)),(u,0,1)),r(1,12))
    # XZ010: residual moments in the original triangle.
    RR=x*y+r(1,20)-(x+y)/5
    for U in [1,x,y]:
        eq(avg(RR*U),0)
    # ZM009: reconstruct the entire function from the pair of tabulated differences.
    I=lambda t:4+S.cos(2*t)+S.sin(2*t)/S.sqrt(3)
    for angle,expected in [(0,5),(S.pi/3,4),(2*S.pi/3,3),(7*S.pi/12,4-2/S.sqrt(3))]:
        eq(I(angle),expected)
round19_ch10()


# Round 19, chapter 11: independent formula and boundary checks.
def check_round19_ch11():
    import sympy as S
    Q=S.Rational; pi=S.pi
    x,y,z,t,u,v,a,b,c,d,r,p,q,f,w=S.symbols('x y z t u v a b c d r p q f w',real=True)
    coords=(x,y,z)
    def div(F): return sum(F[i].diff(s) for i,s in enumerate(coords))
    # ZM002: candidate constraint checks, exact energy, probe perturbation.
    U=z**3/3-z; G=S.Matrix([U.diff(s) for s in coords])
    eq(div(G),2*z)
    eq(G.dot(S.Matrix(coords)),z**3-z)
    eq(pi*S.integrate((1-z*z)**3,(z,-1,1)),32*pi/35)
    H=S.Matrix([-y,x,0])
    eq(div(H),0);eq(H.dot(S.Matrix(coords)),0);eq(H.dot(G),0)
    # XZ013: do the integral directly on the two nonhorizontal boundary edges.
    C=lambda k:S.integrate(((k+a*t)**3/3),(t,0,1))
    swept=S.expand(C(1)-C(0))
    eq(swept,(a+Q(3,4))**2/3+Q(7,48))
    # PD021: divergence-free and radial zero with actual circle work.
    V=S.Matrix(coords);FF=(1+x*x+y*y)*S.Matrix([-y,x,0])
    eq(div(FF),0);eq(FF.dot(V),0)
    on_circle=FF.subs({x:S.cos(t),y:S.sin(t),z:0},simultaneous=True)
    eq(S.integrate(S.trigsimp(on_circle.dot(S.Matrix([-S.sin(t),S.cos(t),0]))),(t,0,2*pi)),4*pi)
    # JS017: roots by exact polynomial arithmetic, after positive denominators are cleared.
    poly=(2*q+1)*(q+2)+20*(1-q)
    eq(S.expand(poly),(q-2)*(2*q-11))
    for k in (2,Q(11,2)):eq(S.integrate(t**(2*k)-t**(k+1),(t,0,1)),-Q(1,20))
    # TK016: direct projected areas and the two branch derivatives.
    A1=S.integrate(a,(x,0,1-2*a))+S.integrate(1-a-x,(x,1-2*a,1-a))
    A2=S.integrate(1-a-x,(x,0,1-a))
    eq(A1,a-3*a*a/2);eq(A2,(1-a)**2/2)
    eq((a*A1).diff(a).subs(a,Q(4,9)),0)
    eq((a*A1).subs(a,Q(4,9)),Q(16,243))
    eq((a*A1-a*A2).subs(a,Q(1,2)),0)
    # XZ021: exhibit directions for both endpoints of the allowed average.
    W=S.Matrix([1,2,2]);n1=W/3;n2=S.Matrix([-2,-1,2])/3
    eq(n1.dot(n1),1);eq(n2.dot(n2),1)
    eq((W.dot(W)-W.dot(n1)**2)/2,0)
    eq((W.dot(W)-W.dot(n2)**2)/2,Q(9,2))
    # TK017: independent direct sweep on the diagonal from a general start parameter.
    J0=S.integrate(b*b*(x*x-1)*x/2,(x,1,0))
    eq(J0,b*b/8)
    eq((J0-b*y/2).subs(y,b/4),0)
    A0=b*(x*x-1)/2;B0=b*(x*x+1)/2
    eq(J0-A0*b/2-B0*b/2,b*b/8-b*b*x*x/2)
    eq((J0-A0*b/2-B0*b/2).subs(x,Q(1,2)),0)
    # TK011: direct boundary trigonometric terms.
    for k,target in ((1,pi),(3,5*pi/8),(5,25*pi/192)):
        eq(5**Q(k-1,2)*S.integrate(S.cos(t)**(k+1),(t,0,2*pi))/S.factorial(k),target)
    # TK012: alternative closed volume identity and exact angular value.
    T=1/(1-b*S.cos(t))
    eq(T**2+b*S.cos(t)*T**3,T**3)
    J=2*pi/S.sqrt(a*a-b*b)
    eq((J.diff(a,2)/6).subs({a:1,b:Q(3,5)}),7375*pi/3072)
    # TK014: exact first moment terms from the strips and angle sum.
    eq(2+S.sqrt(5),S.integrate(x,(x,0,2))+S.sqrt(5)*S.integrate(2*t,(t,0,1)))
    eq(S.integrate(S.cos(t),(t,0,2*pi)),0)
    # TK015: independent third work and constraint evaluation.
    Z=S.cos(t)+2*S.cos(5*t)+S.sin(4*t)
    eq(S.integrate((S.sin(5*t)+S.sin(t))/2*Z.diff(t),(t,0,2*pi)),-11*pi/2)
    # TK018: inverse Jacobian and antiderivative.
    pp,qq=S.symbols('pp qq',positive=True)
    eq(S.Matrix([S.sqrt(pp/qq),S.sqrt(pp*qq)]).jacobian([pp,qq]).det(),1/(2*qq))
    eq(S.diff(pp*(S.log(pp)**2-2*S.log(pp)+2),pp),S.log(pp)**2)
    # TK020: complement of exponents.
    eq((p+2*q+3*r+(4-p)+2*(4-q)+3*(4-r))/12,2)
    # TK021: direct spherical moments and fraction.
    eq(2*pi*S.integrate(z**4,(z,-1,1)),4*pi/5)
    eq(3*(4*pi-3*4*pi/5)/6/8,pi/10)
    dens=1+6*z*z-7*z**4
    eq(S.integrate(dens,(z,0,Q(1,2)))/S.integrate(dens,(z,0,1)),Q(113,256))
    # JS007: independent volume method and exact cancellation at the root.
    eq(S.integrate((5*r*r-3*a)*r*r,(r,1,2)),31-7*a)
    eq((8*(4-a)).subs(a,Q(31,7)),-Q(24,7))
    eq((a-1).subs(a,Q(31,7)),Q(24,7))
    # JS010: direct antiderivative and strict convex second derivative.
    eq(S.integrate(S.sqrt(1+u*u),(u,0,1))*2,S.sqrt(2)+S.log(1+S.sqrt(2)))
    eq(S.sqrt(1+u*u*t*t).diff(t,2),u*u/(1+u*u*t*t)**Q(3,2))
    # JS011: torque coefficients by genuine surface-density averages.
    rho=r+a*S.cos(t)
    eq(S.integrate(S.expand(rho**3),(t,0,2*pi)),2*pi*r*(r*r+3*a*a/2))
    eq(S.integrate(a*a*S.sin(t)**2*rho,(t,0,2*pi)),pi*r*a*a)
    # JS012: sum of the two genuine potential boundary pieces.
    eq((2*(c-a)-2*(c+a))+((c+a)**2-(c-a)**2),4*a*(c-1))
    # JS013: positive approximants preserve perimeter and opposite half-turn speed.
    e=S.symbols("eps_ch11",positive=True);Wt=1+S.cos(2*t);speed=p*(Wt+e)/(2*pi*(1+e))
    eq(S.integrate(speed,(t,0,2*pi)),p)
    eq(speed.subs(t,t+pi),speed)
check_round19_ch11()


# Round 19 chapter 12: independently check new mechanisms, precise limits and invariant answer keys.
def check_r19_ch12():
    from fractions import Fraction as F
    from math import cos, exp, factorial, fsum, log, pi, sin, sqrt
    import mpmath as mp
    mpx=mp.mp.clone(); mpx.dps=35
    x=s.symbols('x_r19_c12',real=True)
    Q=s.Rational
    # TK001: each boundary's surviving sum has the claimed sign.
    for k in (1,2,5,9):
        for lam,y,wanted in ((-1,1,F(1,k*(k+1))),(1,-1,-F(1,k*(k+1)))):
            check(F(y**(2*k),k)+(F(lam,k)+F(1,k*(k+1)))*y**(2*k+1)==wanted)
    for N in (4,15,22):
        check(sum(F(1,k*(k+1)) for k in range(1,N+1))==1-F(1,N+1))
    # PD004: mass ratio can be one while the positive term frequency tends to zero.
    for K in (1,3,7,8):
        rr=[term for k in range(1,K+1) for term in [F(1,k)]+[F(-1,k*k)]*k]
        check(len(rr)==K*(K+3)//2 and sum(r>0 for r in rr)==K)
        check(sum(r for r in rr if r>0)==-sum(r for r in rr if r<0))
    # XZ005: direct accumulation of all block partial sums and their squares.
    for m in (1,2,3,8,11):
        row=[F(1,m)]*m+[F(-1,m)]*m
        p=[sum(row[:k]) for k in range(1,2*m+1)]
        check(sum(p)==m and sum(q*q for q in p)==F(2*m,3)+F(1,3*m))
    for N in (2,4,9,13):
        S=[v for m in range(1,N+1) for v in [F(k,m) for k in range(1,m+1)]+[F(k,m) for k in range(m-1,-1,-1)]]
        check(sum(S)==F(len(S),2))
        check(sum(v*v for v in S)==F(len(S),3)+sum(F(1,3*m) for m in range(1,N+1)))
    # XZ006: derivative of the comparison function under the first substitution.
    t=s.symbols('t_r19', positive=True)
    for P,Z in ((1,2), (2,-1), (-1,3), (1,1)):
        g=1/(t*s.log(t)**P*s.log(s.log(t))**Z)
        eq(s.diff(g,t)/g,-(1+P/s.log(t)+Z/(s.log(t)*s.log(s.log(t))))/t)
    eq(s.diff(-1/s.log(s.log(t)),t),1/(t*s.log(t)*s.log(s.log(t))**2))
    # XZ008: evaluate true endpoint absolute terms in log scale.
    for n in (1,2,10,40,120):
        k=2*int(mpx.ceil(n*mpx.log(n+1)))
        check(mpx.log(factorial(n))-k/2 <= 1+mpx.log(n)-n)
        check(k%2==0)
    # XZ009: exact integrals and normalized limit.
    for N in (1,3,6,11):
        eq(s.integrate((1-x)*x**(2*N+2),(x,0,1)),Q(1,(2*N+3)*(2*N+4)))
    N=s.symbols('N_r19',positive=True)
    eq(s.limit(N**2/((2*N+3)*(2*N+4)),N,s.oo),Q(1,4))
    # TK016: exact coefficient divisor counts and cancellation yielding the second limit.
    for m in (1,2,6,12,19,24):
        direct=sum(1 for i in range(1,m+1) for j in range(1,m+1) if i*j==m)
        check(direct==len(s.divisors(m)))
    eq(1/(x-1)-2/(x**2-1),1/(x+1))
    eq(s.integrate(1/(s.exp(x)+1),(x,0,s.oo)),s.log(2))
    for d in ('0.120','0.017','0.006'):
        h=mpx.mpf(d); K=int(100/h)
        val=h*mpx.fsum(1/(mpx.exp(h*n)+1) for n in range(1,K+1))
        check(0<mpx.log(2)-val<h/2)
    # ZM002 finite summation by parts, including the discarded boundary term.
    aa=[F(1),F(-2,3),F(3,5),F(4,7),F(-1,2)]
    for r in (F(1,3),F(3,5),F(7,8)):
        for N in (1,2,4):
            aa1=aa[:N+1]; S=[sum(aa1[:j+1]) for j in range(N+1)]
            check(sum(a*r**i for i,a in enumerate(aa1))==(1-r)*sum(S[n]*r**n for n in range(N))+S[N]*r**N)
    # XZ007 algebra and the two same-sign absolute limits are not conflated.
    for n in (2,3,7,10):
        a=(-1)**n/s.sqrt(n); b=a+Q(1,n)
        eq(b/a,1+(-1)**n/s.sqrt(n));eq(b-a,Q(1,n))
    # PD012: midpoint-singular Riemann sum and substitution.
    for m in (1,4,8):
        terms=[(-1)**m/sqrt((j+1)*(m-j+1)) for j in range(m+1)]
        check(sum(abs(t) for t in terms) >= 2*(m+1)/(m+2)-1e-12)
    eq(s.integrate(1/s.sqrt(x*(1-x)),(x,0,1)),s.pi)
    # PD013: Taylor cancellation and the new one-parameter counterexample.
    for U,V in ((1,2),(2,-3),(-3,-1)):
        d=(s.exp(U*x)-1)/U-(s.exp(V*x)-1)/V
        eq(d.diff(x).subs(x,0),0);eq(d.diff(x,2).subs(x,0),U-V)
    eq(s.exp(2*s.log(1+x))-1,2*x+x*x)
    # PD014: finite triangular and rectangular weighted products are compared only after truncation.
    a=[F(2),F(1,3),F(-1),F(1,8),F(-1,2)]
    b=[F(-1),F(1),F(1,3),F(0),F(2)]
    for M in (2,4,7,8):
        partial=sum((-1)**(j+k)*v*w for j,v in enumerate(a) for k,w in enumerate(b) if j+k<=M)
        full=sum((-1)**j*v for j,v in enumerate(a))*sum((-1)**k*w for k,w in enumerate(b))
        tail=sum(map(abs,a))*sum(map(abs,b[M//2+1:]))+sum(map(abs,b))*sum(map(abs,a[M//2+1:]))
        check(abs(full-partial)<=tail)
    # JS008 direct finite candidate constraints and its energy.
    for N in (1,2,4,6):
        M2=sum(j*j for j in range(1,N+1)); M4=sum(j**4 for j in range(1,N+1))
        A=1/(2*N+1-2*F(M2*M2,M4))
        p=[2*A*(1-F(j*j*M2,M4)) for j in range(1,N+1)]
        check(A+sum(p)==1)
        check(sum(j*j*p[j-1] for j in range(1,N+1))==0)
        check(A*A+sum(c*c/2 for c in p)==A)
    # JS009 validate the sliding spectral filter and two extra linear data.
    f=2+s.cos(x)-2*s.sin(2*x)+s.cos(3*x)+s.cos(4*x)+s.sin(4*x)
    eq(f.subs(x,0),5);eq(f.diff(x).subs(x,0),0)
    for j,w in [(1,s.sqrt(2)),(2,1),(3,s.sqrt(2)/3),(4,0)]:
        eq(s.integrate(s.cos(j*x),(x,-s.pi/4,s.pi/4)),w)
    # JS010 inspect first mass plateaus and both weight moments.
    G=x/(2*(1-x)**2)
    eq(G.subs(x,Q(1,2)),1);eq((x*G.diff(x)).subs(x,Q(1,2)),3)
    check(F(1,4)+F(2,8)==F(1,2))
    # TK006 primitive derivatives on the appropriate real branch.
    A=x*x+s.sqrt(2)*x+1; B=x*x-s.sqrt(2)*x+1
    eq(A*B,1+x**4)
    eq(A.diff(x)*B-A*B.diff(x),2*s.sqrt(2)*(1-x*x))
    eq(s.diff(s.atan(s.sqrt(2)*x/(1-x*x)),x),s.sqrt(2)*(1+x*x)/(1+x**4))
    # TK007 exact finite product discrepancy and ZM007 geometric counterexample.
    for N in (1,2,3,5):
        q=F(1,3)
        check((1-q)*__import__('math').prod(1+q**(2**j) for j in range(N))==1-q**(2**N))
        check(sum(F(2**j,3**(2**j)+1) for j in range(N))+F(2**N,3**(2**N)-1)==F(1,2))
    for N in (3,4,7,8):
        eq(sum((-x)**j for j in range(N+1)),(1-(-x)**(N+1))/(1+x))
    reg={(row[0]+'-'+row[1]+'001' if len(row)==7 else row[0]):row[-2] for row in bank}
    for ident,key in [('12-PD004','正确。'),('12-XZ005','C'),('12-XZ006','B'),('12-XZ008','B'),('12-XZ009','D'),('12-XZ007','A'),('12-PD012','错误。'),('12-PD013','正确。'),('12-PD014','错误。')]:
        check(reg[ident]==key)
check_r19_ch12()


def verify_r19_root():
    from math import log, pi
    X,Y,Z,T,H,A,B,K=s.symbols('r19_x r19_y r19_z r19_t r19_h r19_a r19_b r19_k',real=True)
    # Orthogonality implied by d²-r² equality, irrespective of k.
    C=s.Matrix([1,K,2]); P=s.Matrix([1,0,1]); r2=(C-P).dot(C-P)
    eq(r2,1+K*K)
    for c,r in ((s.zeros(3,1),2),(s.Matrix([0,0,3]),1)):
        eq((C-c).dot(C-c)-r2,r*r)
    for q0 in (0,Q(1,2),4):
        z0=(s.sympify(q0)+5)/10; z1=(s.sympify(q0)+5)/2
        eq(q0+(z0-3)**2,(z0+2)**2);check(z0>0)
        eq(q0+(z1-3)**2,(z1-2)**2);check(z1>2)
    f=X*X+Y*Y
    eq(f.diff(X).subs(X,0),0);eq(f.diff(X).subs(X,1),2)
    eq(f.diff(Y).subs(Y,0),0);eq(f.diff(Y).subs(Y,1),2)
    check(s.solve((f.diff(X),f.diff(Y)),(X,Y))=={X:0,Y:0})
    f=X/Y
    eq(f.subs(X,T*Y),T)
    q=s.Matrix([A,B]); Hq=(q.T*s.hessian(f,(X,Y))*q)[0]
    eq(Hq,-2*B*(A-X*B/Y)/Y**2)
    for e in (-1,1):eq(Hq.subs({B:1,A:X/Y+e}),-2*e/Y**2)
    a=s.symbols('hole_a_r19',positive=True)
    eq(s.integrate(s.integrate(X,(X,-1,1)),(Y,-1,1)),0)
    eq(s.integrate(s.integrate(Y,(X,-1,1)),(Y,-1,1)),0)
    for i in (-1,1):
        for j in (-1,1):
            p=s.Matrix([i*(1-a),j*(1-a)])
            cm=-s.pi*a*a*p/(4-s.pi*a*a)
            eq(cm.dot(cm),2*(s.pi*a*a*(1-a)/(4-s.pi*a*a))**2)
    R=s.symbols('sphere_R_r19',positive=True)
    v=s.pi*s.integrate(R**2-Z**2,(Z,1,R))
    eq(v,s.pi*(2*R**3/3-R**2+Q(1,3)))
    eq(v.subs(R,1),0)
    eq(4*s.pi*R**3/3-6*v,s.pi*(-8*R**3/3+6*R**2-2))
    n=s.symbols('loops_r19',positive=True,integer=True)
    r=s.Matrix([s.cos(n*n*T)/n,s.sin(n*n*T)/n])
    eq(r.dot(r),n**-2);eq(s.Matrix([-r[1],r[0]]).dot(r.diff(T)),1)
    eq(r.diff(T).dot(r.diff(T)),n*n)
    r=s.Matrix([X*X,Y,X*X+Y]); w=r.diff(X).cross(r.diff(Y))
    for v,u in zip(w,[-2*X,-2*X,2*X]):eq(v,u)
    eq(s.integrate(w[2],(X,-1,1)),0);eq(s.integrate(2*s.sqrt(3)*X,(X,0,1)),s.sqrt(3))
    q=s.symbols('series_x_r19',positive=True)
    for p in (-3,-1,0,1,2):
        eq(s.diff(q**p+s.log(q),q),(1+p*q**p)/q)
        check(1+p*10.**p>0)
    for nn in (2,3,10,1000):
        check(1+log(nn)<=nn and 1/(1+log(nn))>=1/nn)
    eq(s.diff(s.log(s.log(q)),q),1/(q*s.log(q)))
    for j in (2,3,7,13):
        eq(j*((-1)**j/(j*s.log(j))),(-1)**j/s.log(j))
    for k,v in {"9-PD016":"错误。","10-XZ019":"B","11-PD007":"错误。","11-XZ011":"A","12-PD006":"错误。"}.items():
        check(next(r[6] for r in bank if r[0]==k)==v)
verify_r19_root()
def verify_r19_trig_log():
    import mpmath as mp
    r,t=s.symbols('rho_r19 trig_r19',real=True)
    D=1-2*r*s.cos(t)+r*r
    eq(s.diff(-s.log(D)/2,r),(s.cos(t)-r)/D)
    eq(D.subs(r,s.cos(t)),s.sin(t)**2)
    eq(s.limit(-s.log(s.sin(t)/t)/t**2,t,0,dir='+'),Q(1,6))
    for v in (.55,.83,1.15):
        vv=mp.mpf(v)
        direct=mp.fsum((mp.cos(vv)**j)*mp.cos(j*vv)/j for j in range(1,700))
        check(abs(direct+mp.log(mp.sin(vv)))<1.e-12)
verify_r19_trig_log()


print(f'第十九批另通过 {checks-before_round19} 项；十九批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十批：难度、解法与解析复评。本批新增验算与历史数学回归分列。
before_round20=checks

# Round 20, chapter 8: exact checks for all new result families and selected proof refinements.
def qa94_ch8():
    from sympy import Matrix as V
    from itertools import product
    R=s.Rational
    x,y,z,t,h=s.symbols('r20g_x r20g_y r20g_z r20g_t r20g_h',real=True)
    O=V([0,0,0])
    for sig in (-1,1):
        for d in (-1,0,1):
            C=V([-3*sig*R(d,4),0,R(d,4)])
            rad=s.sqrt(R(1,2)-3*R(d*d,8))
            e=V([1,0,sig])/s.sqrt(2);f=V([0,1,0])
            for th in (0,s.pi/4,s.pi/2,s.pi):
                P=C+rad*(s.cos(th)*e+s.sin(th)*f)
                eq(P[2]-sig*P[0],d);eq(P[0]**2+2*P[1]**2+3*P[2]**2,1)
    for m,eta in [(R(1),0),(R(3),R(1,2)),(R(3),-s.sqrt(3)),(R(4),1)]:
        a=V([s.sqrt(m)/2,s.sqrt(4-m)/2,0]); b=V([s.sqrt(m)/2,-s.sqrt(4-m)/2,0])
        cc=V([eta/s.sqrt(m),0,s.sqrt(1-eta**2/m)])
        eq(a.norm(),1);eq(b.norm(),1);eq(cc.norm(),1)
        eq((a+b+cc).norm()**2,m+1+2*eta);eq((a+b-cc).norm()**2,m+1-2*eta)
        eq(s.Abs(a.cross(b).dot(cc)),s.sqrt((4-m)*(m-eta**2))/2)
    sa=V([1,0,0]);sb=-sa;sc=V([0,0,1])
    eq((sa+sb+sc).norm(),1);eq((sa+sb-sc).norm(),1);eq(sa.cross(sb).dot(sc),0)
    axis=V([0,1,0]); midpoint=V([1,0,2]); a0=R(3,2)
    for dvec in (axis,V([1,0,0]),V([R(3,5),R(4,5),0])):
        dsq=[(C-dvec*C.dot(dvec)).norm()**2 for C in [midpoint-a0*axis,midpoint,midpoint+a0*axis]]
        Ls=[4*(25-q) for q in dsq]
        check(min(Ls)>0)
        eq(Ls[1]-(Ls[0]+Ls[2])/2,4*a0*a0*(1-axis.dot(dvec)**2))
    for sig in (-1,1):
        for qq in (R(0),s.sqrt(15)/2,-s.sqrt(15)/2):
            r=R(1,2); ss=s.sqrt(3)/2; n=V([0,sig*ss,r]); offset=qq/(sig*ss)
            c0=offset*n; R0=s.sqrt(4+offset**2)
            for th in (0,s.pi/4,s.pi/2):
                P=c0+2*s.cos(th)*V([1,0,0])+2*s.sin(th)*V([0,r,-sig*ss])
                eq(n.dot(P),offset);eq(P.norm(),R0)
                eq(P[0]**2/4+(P[1]-qq)**2,1)
    for angle in (s.pi/6,s.pi/3,s.pi/2):
        first=V([1,0,0]); second=V([s.cos(angle),s.sin(angle),0]); p=V([x,y,z]); d=V([0,0,3])
        turn=lambda q,n,o:o+2*n*n.dot(q-o)-(q-o)
        rot=turn(turn(p,first,O),second,d)
        eq(rot[0],s.cos(2*angle)*x-s.sin(2*angle)*y)
        eq(rot[1],s.sin(2*angle)*x+s.cos(2*angle)*y)
        eq(rot[2],z+6)
    for theta,nat in [(s.pi/6,2),(s.pi/2,0),(2*s.pi/3,0)]:
        c=s.cot(theta); rad=s.csc(theta); absc=(1+rad)/2
        roots=[c+s.sqrt(rad**2-absc**2),c-s.sqrt(rad**2-absc**2)]
        check(sum(int(bool(v>0)) for v in set(roots))==nat)
        rm=c+rad
        a=V([-1,-rm,0]); b=V([1,-rm,0])
        eq(a.dot(b)/(a.norm()*b.norm()),s.cos(theta))
    A=V([0,0,0]); B=V([1,1,1]); u=V([2,1,0]); v=V([0,1,3]); uv=u.cross(v)
    for nv in [V([1,0,0]),V([0,0,1]),V([2,-1,3])]:
        lam=B.dot(uv)/nv.dot(uv)
        spec=s.symbols('r20g_s r20g_t',real=True)
        sol=s.solve(list(B+spec[1]*v-spec[0]*u-lam*nv),spec)
        P=sol[spec[0]]*u; QQ=B+sol[spec[1]]*v
        check(QQ-P==lam*nv)
        proj=lambda Z:Z-nv*nv.dot(Z)/nv.dot(nv)
        check(proj(P)==proj(QQ))
        check(proj(u).cross(proj(v)).norm()>0)
    e=V([1,1,1])/s.sqrt(3); q=V([x,y,z])
    ax=e.dot(q); rho2=q.dot(q)-ax**2
    eq(x*x+y*y+z*z-t*(x*y+y*z+z*x),(1-t)*ax**2+(1+t/2)*rho2)
    for lam in [R(5,4),R(3,2),R(7,4)]:
        n=V([1,-1,0])/s.sqrt(2)
        q=e+n*s.sqrt((lam-1)/(1+lam/2))
        eq(q.dot(q)-lam*(q[0]*q[1]+q[1]*q[2]+q[2]*q[0]),0)
    # Additional exact checks for contact points, distance extrema and objective keys.
    D=s.diag(4,9,16); pp=V([2,3,4]); nn=V([0,1,0])
    q=D*nn/pp.dot(nn)
    eq(q.dot(D.inv()*q),1);eq(q.dot(nn),pp.dot(nn))
    Dp=V([3,2,2*s.sqrt(3)]);o=V([0,0,0]);a=V([4,0,0]);b=V([0,3,0])
    for p0,r0 in [(o,25),(a,17),(b,22)]:eq((Dp-p0).norm()**2,r0)
    keys0={r[0]:r[6] for r in bank if len(r)==8}
    for ident,answer in [('8-PD011','正确。'),('8-XZ013','A'),('8-PD016','错误。'),('8-XZ006','C'),('8-PD012','错误。'),('8-PD013','错误。'),('8-PD014','正确。'),('8-XZ015','A')]:
        check(keys0[ident]==answer)
qa94_ch8()


# Round 20, chapter 9: independent exact verification of upgrades and expanded solutions.
def chapter9_round20():
    import sympy as sp
    R=sp.Rational
    x,y,z,t,s,h,k,a,b,c,u,v,p,q,z0=sp.symbols('x y z t s h k a b c u v p q z0',real=True)
    rh=sp.symbols('rh',positive=True)
    V=lambda *m:sp.Matrix(m)
    # PD007: a joint-sign invariant profile and a broken-branch counterexample.
    phi=sp.Function('phi')
    F=phi(x*y)
    eq(x*F.diff(x)-y*F.diff(y),0)
    f=x*x*y*y
    eq(x*f.diff(x)-y*f.diff(y),0)
    eq(f.subs({x:1,y:1}),1)
    # PD021: nonlinear transversal recovers the correct missing derivative.
    f=2*x-3*y+x*y
    gamma=f.subs({x:t*t+2*t,y:t+t*t})
    eq(gamma.diff(t).subs(t,0),1)
    eq(gamma.diff(t).subs(t,0)-2*f.diff(x).subs({x:0,y:0}),-3)
    eq(sp.limit(t*t/t,t,0),0)
    # TK020: direct differentiation of rotated/translating samples.
    X=x*sp.cos(3*t)+y*sp.sin(3*t)-t
    Y=-x*sp.sin(3*t)+y*sp.cos(3*t)+2*t
    for xx,yy,gx,gy,w in [(0,0,1,2,3),(1,0,2,1,-3),(0,1,1,-1,0)]:
        eq((gx*X+gy*Y).diff(t).subs({x:xx,y:yy,t:0}),w)
    # TK021: independently use the three quadratic monomial probes.
    for expr,w in [(u*u,6),(u*v,0),(v*v,6)]:
        f=expr.subs({u:x,v:3*(y-R(2,3)*x)/sp.sqrt(11)})
        eq(3*f.diff(x,2)+4*f.diff(x,y)+5*f.diff(y,2),w)
    # XZ017: contact height, denominator, and both actual optimal points.
    d2=(1+4*a*a+16*b*b)
    eq(d2.subs(a*a,1-2*b*b),5+8*b*b)
    for e in (1,-1):
        eq((a*a+2*b*b).subs({a:0,b:e/sp.sqrt(2)}),1)
        eq((3/sp.sqrt(d2)).subs({a:0,b:e/sp.sqrt(2)}),1)
    # JS022: the exact error equations and an independent formal-jet check.
    f=t+a; g=t+b
    eq((f+g**3)-(t+t**3),a+(g*g+g*t+t*t)*b)
    eq((g+f**3)-(t+t**3),b+(f*f+f*t+t*t)*a)
    approx={a:-3*t**6,b:t**4}
    eq(sp.series((f+g**3-t-t**3).subs(approx),t,0,7).removeO(),0)
    eq(sp.series((g+f**3-t-t**3-t**4).subs(approx),t,0,7).removeO(),0)
    # JS023: every extension agrees on the observed curve and realizes the entire affine gradient line.
    H=sp.log(u)**2+sp.log(u)+c*(v-u*u)
    eq(H.subs(v,u*u),sp.log(u)**2+sp.log(u))
    G=V(H.diff(u),H.diff(v)).subs({u:1,v:1})
    eq(G[0],1-2*c);eq(G[1],c);eq(G.dot(V(1,2)),1)
    # ZM016: exact counterexample on two axes, a tangent curved trace, and a third transverse trace.
    f=x*y
    eq(f.subs(x,0),0);eq(f.subs(y,0),0)
    eq(f.subs({x:t,y:t*t}),t**3)
    eq(f.subs({x:t,y:t})/(2*t*t),R(1,2))
    Q=a*x*x+b*x*y+c*y*y
    vals=[Q.subs({x:1,y:0}),Q.subs({x:0,y:1}),Q.subs({x:1,y:1})]
    check(sp.solve(vals,[a,b,c])=={a:0,b:0,c:0})
    # JS024: calculate both jets from fixed-interval integration of the exact differentiated integrand.
    expr=sp.log(1+x*t+y*t*t)
    for q2,w in [(x,R(1,2)),(y,R(1,3))]:
        eq(sp.integrate(expr.diff(q2).subs({x:0,y:0}),(t,0,1)),w)
    for i,j,w in [(x,x,-R(1,3)),(x,y,-R(1,4)),(y,y,-R(1,5))]:
        eq(sp.integrate(expr.diff(i,j).subs({x:0,y:0}),(t,0,1)),w)
    eq((u-sp.log(1+u)).diff(u),u/(1+u))
    # JS006: two envelopes, convexity of the upper one and exact lower curvature completion.
    U=(1+s*s/4)/(2+s); D=(1+s*s)/(2*(2+s)); m=sp.sqrt(5)-2
    eq(U.diff(s,2),4/(2+s)**3)
    eq(D-m,(s-m)**2/(2*(2+s)))
    eq(U.subs(s,-sp.sqrt(2)),3*(2+sp.sqrt(2))/4)
    # ZM007: active maximum model and a lower inactive term with an arbitrarily large slope.
    eq(sp.Max(t,-t,-1+100*t).subs(t,R(1,1000)),R(1,1000))
    eq(sp.Max(t,-t,-1+100*t).subs(t,-R(1,1000)),R(1,1000))
    check(sp.Max(1,-1)+sp.Max(-1,1)>0)
    # ZM008: exact quadratic jet under a nontrivial nonlinear map and the nonstationary witness.
    Y1,Y2=u+v+u*u,v+u*v
    f=x*x-2*y*y
    A=V(Y1,Y2).jacobian((u,v)).subs({u:0,v:0})
    H=sp.hessian(f.subs({x:Y1,y:Y2},simultaneous=True),(u,v)).subs({u:0,v:0})
    for got,w in zip(H,A.T*sp.hessian(f,(x,y))*A):eq(got,w)
    non=sp.hessian(u+u*u+v*v,(u,v))
    eq(non.det(),4)
    # PD010: Hessian-gradient identity checked on a nonseparable model.
    f=x*y*y+sp.exp(x)
    for got,w in zip(V(f.diff(x)**2+f.diff(y)**2).jacobian((x,y)).T/2,
                     sp.hessian(f,(x,y))*V(f.diff(x),f.diff(y))):eq(got,w)
    # PD011: both stationary points, negative determinant, and distinct Rolle locations.
    f=sp.exp(x)*sp.cos(y)-x
    for yy in (0,2*sp.pi):
        for k0 in (x,y):eq(f.diff(k0).subs({x:0,y:yy}),0)
    eq(sp.hessian(f,(x,y)).det(),-sp.exp(2*x))
    eq(f.diff(x,y).subs({x:0,y:sp.pi}),0)
    eq(f.diff(y,2).subs({x:0,y:sp.pi/2}),0)
    check(f.diff(y,2).subs({x:0,y:sp.pi})!=0)
    # JS010: verify the displayed reconstructed polynomial in Cartesian coordinates.
    p=(x+y)/2;q=(x-y)/2
    f=p**3+p*q+2*p*q*q
    eq(f.diff(x,2)-2*f.diff(x,y)+f.diff(y,2),2*(x+y))
    eq(f.subs({x:t,y:t}),t**3)
    eq((f.diff(x)-f.diff(y)).subs({x:t,y:t}),t)
    # TK012: extract data from the original expression and recover the outer second derivative.
    F=sp.exp(h*h)+sp.cos(h)-sp.log(1+h*h)
    eq(sp.series(F,h,0,5).removeO(),2-h*h/2+R(25,24)*h**4)
    eq(F.diff(h,4).subs(h,0)/12,R(25,12))
    # PD012: interpolating four corner values reconstructs all bilinear terms, and the diagonal detects one.
    f=a*x*y+b*x+c*y+s
    eq((1-x)*f.subs(x,0)+x*f.subs(x,1),f)
    eq(f.subs({x:t,y:t}).diff(t,2),2*a)
    # PD013: exact null directions, rotating with the base point.
    f=sp.sqrt(x*x+y*y);H=sp.hessian(f,(x,y))
    eq(H.det(),0)
    eq(V(a,b).dot(H*V(a,b)),(a*y-b*x)**2/(x*x+y*y)**R(3,2))
    eq(V(x,y).dot(H*V(x,y)),0)
    # JS012: local determinants and both half-angle lifts of the same target circle.
    f=V(x*x-y*y,2*x*y);A=f.jacobian((x,y))
    for sg in (1,-1):
        q0={x:sg*2,y:sg}
        eq(f.subs(q0)[0],3);eq(f.subs(q0)[1],4);eq(1/A.det().subs(q0),R(1,20))
    for sg in (1,-1):
        lift=f.subs({x:sg*sp.cos(t/2),y:sg*sp.sin(t/2)})
        eq(sp.trigsimp(lift[0]),sp.cos(t));eq(sp.trigsimp(lift[1]),sp.sin(t))
    # ZM011: explicitly compute the curvilinear correction in the illustrative example.
    f=y-x*x;g=y-2*x*x
    eq(f.diff(x,2),-2);eq((f-g).diff(x,2),2)
    eq(f.subs(y,2*x*x).diff(x,2),2)
    # PD014: perturbation is uniformly bounded and strictly influences weighted trace.
    q0=a*(x*x+y*y)
    eq(q0.diff(x,2)+4*q0.diff(y,2),10*a)
    eq(q0.subs({x:1,y:1}),2*a)
    # PD015: negative curvature at a nonstationary point with convex sublevels.
    f=x**3
    eq(f.diff(x).subs(x,-1),3);eq(f.diff(x,2).subs(x,-1),-6)
    # JS014: verify both PDE-style identities purely by polynomial differentiation.
    F=-a*(x**4+y**4-6*x*x*y*y)/24+b*x*y+c*(x*x-y*y)/2+h*x+k*y+s
    eq(F.diff(x,2)+F.diff(y,2),0);eq(F.diff(x,y),a*x*y+b)
    # JS015: implicit x-parametrization speeds and normalization.
    path=[1+t,1-R(5,4)*t,1+t/4]
    mp=dict(zip((x,y,z),path))
    for F in (x*x+y*y+z*z,x+2*y+3*z*z):eq(F.subs(mp).diff(t).subs(t,0),0)
    eq((x*x*y+z*z).subs(mp).diff(t).subs(t,0)/V(1,-R(5,4),R(1,4)).norm(),5/sp.sqrt(42))
    # ZM015: demonstrate the scaling of the Gram matrix without angle formulas.
    F=V(sp.exp(x)*sp.cos(y),sp.exp(x)*sp.sin(y))
    J=F.jacobian((x,y))
    for got,w in zip(J.T*J,sp.eye(2)*sp.exp(2*x)):eq(got,w)
    # PD023: one remaining growth condition alone does not force both periodic increments.
    f=y*sp.sin(2*sp.pi*x)
    eq(f.subs(x,x+1)-f,0)
    eq(f.subs(y,y+1)-f,sp.sin(2*sp.pi*x))
    eq(f.diff(x).subs(x,0),2*sp.pi*y)
    # PD024: matching gradient modulus and unequal interior values.
    a1=x*x+y*y-R(1,2)
    f=1+a1**3;g=1-a1**3
    eq(f.subs({x:0,y:0}),R(7,8));eq(g.subs({x:0,y:0}),R(9,8))
    df=V(f.diff(x),f.diff(y));dg=V(g.diff(x),g.diff(y))
    eq(df.dot(df),dg.dot(dg))
    keys0={row[0]:row[6] for row in bank if len(row)==8}
    for ident,key in {'9-PD007':'正确。','9-PD021':'正确。','9-XZ017':'C','9-PD010':'正确。','9-PD011':'错误。','9-PD012':'正确。','9-PD013':'错误。','9-PD014':'正确。','9-PD015':'正确。','9-PD023':'正确。','9-PD024':'错误。'}.items():
        check(keys0[ident]==key)
chapter9_round20()


def round20_ch10():
    import math
    import sympy as S
    q=S.Rational
    x,y,z,t,u,v=S.symbols('x y z t u v',real=True)
    T=S.symbols('T',positive=True)
    # TK017: independent triple finite-difference primitive at the singular end.
    f=lambda s:s*s*S.log(s)/2
    exact=f(T+3)-3*f(T+2)+3*f(T+1)-f(T)
    eq(S.diff(f(T),T,3),1/T)
    F0=S.limit(exact,T,0,dir='+')
    F1=S.limit(S.diff(exact,T),T,0,dir='+')
    eq(S.limit((exact-F0-T*F1)/(T*T*S.log(1/T)),T,0,dir='+'),q(1,2))
    # XZ014: Cartesian slices instead of sum-product coordinates.
    cut=q(3,4)+1/S.sqrt(32)
    I=2*(S.integrate((2*x-q(3,2))**2/2,(x,q(3,4),cut))
         +S.integrate((x-q(17,32)/x)**2/2,(x,cut,1)))
    eq(I,q(61,3072))
    eq((cut*(q(3,2)-cut)).simplify(),q(17,32))
    # JS013: separately integrate the first sine lobe, then its differentiated geometric factor.
    L=S.integrate(S.exp(-T*v)*S.sin(v),(v,0,S.pi))
    eq(L,(1+S.exp(-T*S.pi))/(1+T*T))
    J=(1+S.exp(-T*S.pi))/((1-S.exp(-T*S.pi))*(1+T*T))
    eq(J.subs(T,1),(1+S.exp(-S.pi))/(2*(1-S.exp(-S.pi))))
    ps=-S.diff(J,T).subs(T,1)/J.subs(T,1)
    eq(ps,1+2*S.pi*S.exp(-S.pi)/(1-S.exp(-2*S.pi)))
    eq(S.integrate(u*S.exp(-u),(u,v,S.oo)),(v+1)*S.exp(-v))
    # JS016: verify the original p=2 case independently with horizontal cylinders.
    eq(S.integrate(-2*S.pi*z*S.log(z),(z,0,1)),S.pi/2)
    eq(S.integrate(-2*S.pi*z*z*S.log(z),(z,0,1)),2*S.pi/9)
    eq((2*(4-2))/(3*(5-2)*S.Integer(1)),q(4,9))
    check(S.limit(S.integrate(1/u,(u,T,1)),T,0,dir='+')==S.oo)
    # XZ016: independent signed half-strip areas and exact square moments.
    for m in [1,2,3,11]:
        prob=lambda k:q(2*k+1,2*m*m)
        a0=sum(prob(k)*(k+2*m-1-k) for k in range(m))
        v0=sum(prob(k)*((k-a0)**2+(2*m-1-k-a0)**2) for k in range(m))
        eq(a0,q(2*m-1,2));eq(v0,q(2*m*m+1,12))
    # TK015: invert the derivative transition and verify original a=1,b=8 numerically/arithmetically.
    A,B=S.symbols('A B',positive=True)
    hv=A*B/S.sqrt(A+B)
    eq(hv.subs({A:1,B:4}),4/S.sqrt(5))
    dd=(A**3)/(T*T+A**3)**q(3,2)-(B**3)/(T*T+B**3)**q(3,2)
    eq((A*A*(T*T+B**3)-B*B*(T*T+A**3)).subs(T,hv),0)
    check(abs(float(dd.subs({A:1,B:4,T:4/S.sqrt(5)})))<1e-13)
    eq(hv.subs(B,A),A**q(3,2)/S.sqrt(2))
    # TK016: check missing mixed isotropy criterion at k=1 and both zero at k=2.
    for k in [1,2,3]:
        eq(S.integrate(3*S.pi*S.sin(k*z)*S.cos(k*z)/2,(z,0,S.pi/2)),3*S.pi*(1-S.cos(k*S.pi))/(8*k))
        eq(S.integrate(3*S.pi*S.cos(2*k*z)/2,(z,0,S.pi/2)),3*S.pi*S.sin(k*S.pi)/(4*k))
    # ZM010: independent exact model alpha=2 then exact first-order ratio.
    f2=S.integrate(2*S.pi*u*S.exp(-T*u*u),(u,0,1))
    eq(f2,S.pi*(1-S.exp(-T))/T)
    h=S.symbols('h',positive=True)
    eq(S.limit(T*(1-f2.subs(T,T+1)/f2),T,S.oo),1)
    # PD020: integrate the actual inertia perturbation with all marginals checked.
    d=x*y*z*z/2
    for k in [x,y]:
        eq(S.integrate(d,(k,-1,1)),0)
    p=d*((x-y)**2/2+z*z)
    eq(S.integrate(S.integrate(S.integrate(p,(x,-1,1)),(y,-1,1)),(z,-1,1)),-q(4,27))
    # TK012: exact small-width homogeneous coefficient.
    pol=S.series(x*x-S.sin(x)**2,x,0,8).removeO()
    eq(pol.coeff(x,4),q(1,3))
    eq(2*S.integrate(1-u**4,(u,0,1))*3**q(1,4),8*3**q(1,4)/5)
    # TK013, TK018: shift-domain polar angle and independent cube-root moment route.
    eq(S.integrate(t*(1+S.cos(2*t)),(t,0,S.pi/2))/(S.pi/2),S.pi/4-1/S.pi)
    area=3*S.integrate(u*u*(1-u)**3,(u,0,1))
    mot=q(3,2)*S.integrate(u**5*(1-u)**6,(u,0,1))
    eq(mot/area,q(5,924))
    # XZ011, XZ012, XZ013, XZ015, XZ017: original order checks and geometry.
    eq(S.integrate(S.integrate(y/x,(y,x*x,x)),(x,0,1))+S.integrate(S.integrate(x/y,(y,x,S.sqrt(x))),(x,0,1)),q(1,4))
    eq(S.integrate(1/(1+T*v*v),(v,0,S.oo)),S.pi/(2*S.sqrt(T)))
    eq(S.integrate(S.integrate((x-y)**2,(x,0,1)),(y,0,1)),q(1,6))
    circ=S.integrate(2*S.sqrt(q(3,4)-x*x),(x,1/S.sqrt(2),S.sqrt(3)/2))
    check(abs(float(circ-(q(3,4)*S.acos(S.sqrt(q(2,3)))-1/(2*S.sqrt(2)))))<1e-12)
    eq(S.integrate(1/(4+t*t),(t,0,1)),S.atan(q(1,2))/2)
    # PD013: one smooth nonconstant density's complementary quadrants.
    theta=S.symbols('theta',real=True)
    m0=S.integrate(q(1,2)+S.sin(2*t)/8,(t,theta,theta+S.pi/2))
    eq(S.trigsimp(m0+m0.subs(theta,theta+S.pi/2)),S.pi/2)
    # PD016: two independent original rectangular/oblique Cartesian computations.
    eq(S.integrate(S.integrate(x*x+y*y,(x,-q(3,2),q(3,2))),(y,-q(1,2),q(1,2))),q(5,2))
    l=S.sqrt(7)*y/3
    eq(S.integrate(S.integrate(x*x+y*y,(x,l-1,l+1)),(y,-q(3,4),q(3,4))),2)
    # JS012: independently use a uniformly convergent expansion for the first two moments.
    for k,expected in [(0,math.e-2),(1,.5)]:
        val=math.fsum(1/(math.factorial(j)*(j+1)*(j+k+2)) for j in range(18))
        check(abs(val-expected)<1e-12)
    # JS014: cutoff slice volume and t integral.
    eq(S.integrate(1-T*u*u,(u,0,1/S.sqrt(T))),2/(3*S.sqrt(T)))
    eq(S.integrate(q(4,3),(t,0,S.pi/2)),2*S.pi/3)
    # JS015: first and second distance moments in a 3-4-5 triangle by edge-normal slices.
    for k,expect in [(0,6),(1,2),(2,1)]:
        eq(sum(S.integrate(a*t**k*(1-t),(t,0,1)) for a in [3,4,5]),expect)
    # ZM011: direct numerical-free pair integrals for unequal rectangles.
    h=S.symbols('h',real=True)
    A0=S.integrate(S.integrate((x+h-y)**2,(x,0,2)),(y,1,4))/6
    eq(A0,(h-q(3,2))**2+q(13,12))
    # ZM012: a generic bilinear and a separately strictly convex example.
    avg=lambda f:S.integrate(S.integrate(f,(x,0,1)),(y,0,1))
    f=3+4*x-7*y+8*x*y
    eq(avg(f),f.subs({x:q(1,2),y:q(1,2)}))
    eq(avg(f),sum(f.subs({x:i,y:j}) for i in [0,1] for j in [0,1])/4)
    check(x not in avg(x*x+y*y).free_symbols and q(1,2)<avg(x*x+y*y)<1)
round20_ch10()


# Chapter 11 / round 20: independent symbolic checks, including volume and boundary recomputations.
def check_round20_ch11():
    import sympy as S
    Q=S.Rational; pi=S.pi
    x,y,z,u,v,w,t,h,a,b,c,d,r,p,q,k,l,m=S.symbols('x y z u v w t h a b c d r p q k l m',real=True)
    coords=(x,y,z)
    def grad(f): return S.Matrix([S.diff(f,s) for s in coords])
    def div(F): return sum(S.diff(F[i],s) for i,s in enumerate(coords))
    def curl(F): return S.Matrix([F[2].diff(y)-F[1].diff(z),F[0].diff(z)-F[2].diff(x),F[1].diff(x)-F[0].diff(y)])
    # ZM005: exact face calculation for a cubic sample and centered extrapolation.
    F1=x**3+2*x*y*y+3*x*z*z
    flux=S.integrate(F1.subs(x,p*h)-F1.subs(x,-p*h),(y,-q*h,q*h),(z,-r*h,r*h))
    mean=S.cancel(flux/(8*p*q*r*h**3))
    eq(mean,h*h*(p*p+2*q*q/3+r*r))
    eq(S.simplify(4*mean.subs(h,h/2)-mean),0)
    # ZM009: independently verify the constrained mass and the maximum polynomial.
    eq(pi*S.integrate(b-u,(u,0,b)),pi*b*b/2)
    eq(pi*S.integrate((1-u)*(b-u)-(b-u)**2/2,(u,0,b)),pi*(b*b/2-b**3/3))
    eq((1-u)*(b-u)-(b-u)**2/2-(1-b)*(b-u),(b-u)**2/2)
    # ZM010: independent Gauss computation using exact unit-ball slice moments.
    FF=S.Matrix([x*(z-l*x*x),0,z**3])
    D=div(FF).subs({x:u,z:w+l*u*u},simultaneous=True).expand()
    # odd terms in u,w integrate to zero; retain only even powers.
    expoly=S.Poly(D,u,w)
    value=0
    for powers,coef in expoly.terms():
        i,j=powers
        if i%2 or j%2: continue
        if j==0:
            term=pi*S.integrate(u**i*(1-u*u),(u,-1,1))
        else:
            assert (i,j)==(0,2)
            term=pi*S.integrate(w*w*(1-w*w),(w,-1,1))
        value+=coef*term
    eq(value,4*pi*(3-2*l)/15+12*pi*l*l/35)
    eq(value,12*pi*(l-Q(7,9))**2/35+16*pi/27)
    # ZM016: symbolic sufficiency on an exact polynomial example, necessity via curls.
    G=grad(x*x*z+z*z*y)+S.Matrix([0,x*x,0])
    U=S.integrate(G[2],(z,0,z))
    for s in G-grad(U)-S.Matrix([G[0].subs(z,0),G[1].subs(z,0),0]):eq(s,0)
    eq(curl(G)[0],0);eq(curl(G)[1],0)
    # JS014: Robin residuals and explicit trace-free resonance tests.
    base=1/a+z/(1+a)
    eq(div(grad(base)),0)
    eq(grad(base).dot(S.Matrix(coords))+a*base,1+z)
    V=-Q(1,2)-z+(x*x-y*y)
    eq(div(grad(V)),0)
    eq(grad(V).dot(S.Matrix(coords))-2*V,1+z)
    # PD018: all three necessary projected moments vanish exactly by angular integration.
    gg=(x*x-y*y)*(1-x*x-y*y)
    def disk(f):
        return S.integrate(f.subs({x:r*S.cos(t),y:r*S.sin(t)},simultaneous=True).expand()*r,(r,0,1),(t,0,2*pi))
    eq(disk(gg),0);eq(disk(x*gg),0);eq(disk(y*gg),0)
    eq(S.integrate(w,(w,-gg,gg)),0)
    # XZ018: direct translated parametric ellipse, including nonsymmetric x dy multiplier.
    X=1+2*S.cos(t)*S.cos(a)-S.sin(t)*S.sin(a)
    Y=2*S.cos(t)*S.sin(a)+S.sin(t)*S.cos(a)
    val=S.integrate(S.expand((X*X-Y*Y)*(X*Y.diff(t)-Y*X.diff(t))),(t,0,2*pi))
    eq(S.trigsimp(val),8*pi+6*pi*S.cos(2*a))
    eq(val.subs(a,pi/6),11*pi);eq(val.subs(a,5*pi/6),11*pi)
    # XZ012: small 1/a expansion and independent bound endpoint gives leading term.
    far=S.log(1+4*v*t/((1-v*t)**2+v*v))
    eq(far.diff(v).subs(v,0),4*t)
    eq(2*pi*S.integrate(4*t*t,(t,0,1)),8*pi/3)
    # PD020: nonaffine harmonic-gradient addition preserves both diagnostics.
    F=S.Matrix([x-y,x+y,z])+grad(x**3-3*x*y*y)
    eq(div(F),3)
    for comp in curl(F)-S.Matrix([0,0,2]):eq(comp,0)
    eq(F[0].diff(x,2),6)
    # PD002, TK004, JS004: direct integrands.
    eq(S.integrate(S.sin(t),(t,0,pi)),2)
    eq(S.integrate(-S.sin(t),(t,0,pi)),-2)
    eq(S.integrate(S.cos(t)**2+z,(z,0,2),(t,0,2*pi)),6*pi)
    eq(S.integrate(9*t**5,(t,0,1)),Q(3,2))
    eq(S.integrate(2,(z,0,1)),2)
    # ZM004 and ZM007: antiderivative + direct curve calculation.
    eq(S.integrate(1+x*x,(x,a,b)),b-a+(b**3-a**3)/3)
    ps=x*(1-x)*(x-Q(1,2))
    eq(S.integrate(((x-c)**3/3)*ps.diff(x),(x,0,1)),(2*c-1)/120)
    # ZM008: direct signed triangle areas and check the edge-sum.
    O,U,B,W=S.Matrix([0,0,0]),S.Matrix([2,0,0]),S.Matrix([1,1,1]),S.Matrix([0,1,0])
    A=(U-O).cross(B-O)/2+(B-O).cross(W-O)/2
    for cc in A-S.Matrix([-Q(1,2),-1,Q(3,2)]):eq(cc,0)
    # ZM011: normalized ball-shell reconstruction and nonconstant radial sanity check.
    eq(S.integrate(4*pi*r*r,(r,0,h))/(4*pi*h**3/3),1)
    eq(S.integrate(4*pi*r**4,(r,0,h))/(4*pi*h**3/3),3*h*h/5)
    # ZM012: independent sign check on the curl error in a nonconservative example.
    ff=S.Matrix([-2*y,x,1]);X=S.Matrix(coords)
    U=S.integrate(ff.subs({x:t*x,y:t*y,z:t*z},simultaneous=True).dot(X),(t,0,1))
    for comp in grad(U)-ff-X.cross(curl(ff))/2: eq(comp,0)
    # ZM013: level scaling/mass derivative using positive powers.
    alpha,m0,t0=S.symbols('alpha m0 t0',positive=True)
    rho=(t0/alpha)**(1/m0)
    eq((rho**2/2).diff(t0),rho**2/(m0*t0))
    eq(rho**(2-m0)/(m0*alpha),rho**2/(m0*t0))
    # TK013: polar angle/radius cross-check and direct two pieces.
    eq((t-S.atan(t)).diff(t)*(1+t*t),t*t)
    eq(S.integrate(t*t+t**4,(t,0,2*pi))+S.integrate(1+y*y,(y,-2*pi,0)),2*pi+16*pi**3/3+32*pi**5/5)
    # PD008: exact square difference establishing the only equality case.
    X,Y,Z=S.symbols('X Y Z',nonnegative=True)
    eq((X+Y+Z)**2-(X*X+Y*Y+Z*Z),2*(X*Y+Y*Z+Z*X))
    # ZM014: check the Gauss alternative away from the origin.
    R2=x*x+y*y+z*z
    eq(div(S.Matrix(coords)/R2**Q(3,2)),0)
    # ZM015: torque density first component exactly from the two divergences.
    pressure=a+b*x+c*y+d*z
    eq(S.diff(pressure*(y-p),z)-S.diff(pressure*(z-q),y),d*(y-p)-c*(z-q))
    # XZ015: integrate only the nonzero vertical parameter edge.
    eq(S.integrate(2*(1+v*v),(v,0,1)),Q(8,3))
    # XZ016: independent flux through the cylindrical side of the added body.
    X=S.cos(t);Y=S.sin(t)
    eq(S.integrate(X*Y*(1+X*Y)**2,(t,0,2*pi)),pi/2)
check_round20_ch11()


# Round20 ch12 exact and numerical independent checks. All limits represented here are finite.
def check_r20_ch12():
    from fractions import Fraction as F
    from math import cos, exp, fsum, log, pi, sin, sqrt
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=42
    x=s.symbols('x_r20_c12', real=True)
    Q=s.Rational
    # TK009 shifted-grid first-order constants (compute by independent partial fractions).
    i=mp0.j
    for a in (mp0.mpf(0),mp0.mpf(1)/4,mp0.mpf(1)/2,mp0.mpf(1)):
        h=mp0.mpf('0.005')
        sample=mp0.im(mp0.digamma(a+i/h))  # sum (1/h)/((n+a)^2+1/h^2)
        check(abs((sample-mp0.pi/2)/h-(mp0.mpf('.5')-a))<mp0.mpf('.001'))
    # XZ010 exact original permutation prefix weights.
    H=lambda n:sum((F(1,j) for j in range(1,n+1)),F(0))
    for p,q in ((1,1),(4,2),(6,4),(8,8),(12,8)):
        direct=sum((F(1,2*k-1) for k in range(1,p+1)),F(0))-H(q)/2
        check(direct==H(2*p)-H(p)+(H(p)-H(q))/2)
    # XZ013 compute the recurrence and the closed signed harmonic formula independently.
    for p in (-2,0,1,2.4):
        a=1.
        for n in range(1,10):
            weighted=exp(-p*(float(H(n))-1)+fsum((-1)**k/k for k in range(2,n+1)))
            check(abs(a/[1,2,6][(n-1)%3]-weighted)<1e-12)
            a*= [2,3,1/6][(n-1)%3]*exp((-p+(-1)**(n+1))/(n+1))
    eq(s.integrate((1-x**8)/(1+x),(x,0,1)),sum(Q((-1)**(k-1),k) for k in range(1,9)))
    # PD016 same dyadic mass threshold with harmonic weights and direct finite supremum.
    kk=(4,16,256,65536)
    for j,T in enumerate(kk,1):
        l=1 if j==1 else kk[j-2]+1
        for n in (l,T):
            check(max((F(1,2**r) for r,p in enumerate(kk,1) if p>=n),default=F(0))==F(1,2**j))
    # TK013 regularized first derivative check by high precision difference and finite formula.
    q=mp0.mpf('.00001')
    value=(mp0.zeta(1+q)-1/q-mp0.euler)/q
    N=20000
    expected=mp0.log(N+1)**2/2-mp0.fsum(mp0.log(n)/n for n in range(1,N+1))
    check(abs(value-expected)<.001)
    p=s.symbols('p_r20',real=True)
    eq(s.diff(x**(-p)*s.log(x),x),(1-p*s.log(x))*x**(-p-1))
    # TK018 brute checks for all relative rectangle sizes.
    for m,n in ((1,1),(2,8),(4,3),(8,4),(7,7),(8,12),(17,15),(16,7)):
        direct=sum((F(1,j) if i==j else (-F(1,j*j) if j<i<=2*j else F(0))) for i in range(1,m+1) for j in range(1,n+1))
        formula=sum((F(2,j)-F(m,j*j) for j in range(m//2+1,min(m,n)+1)),F(0))
        check(direct==formula)
    eq(s.integrate(2/x-1/x**2,(x,Q(1,2),1)),2*s.log(2)-1)
    # JS016 coefficients of the shrinking rectangle in the one-sided difference quotient.
    for h in (s.pi/4,s.pi/7):
        for n in (1,2,4):
            eq(-2/h*s.integrate(s.cos(n*x),(x,s.pi-h,s.pi)),-2*(-1)**n*s.sin(n*h)/(n*h))
            eq(-2/h*s.integrate(s.sin(n*x),(x,s.pi-h,s.pi)),2*(-1)**n*(1-s.cos(n*h))/(n*h))
    # ZM009 quadratic tail identity and sharp example.
    for aa in ([F(1,3),F(2,3)],[F(0),F(1),F(0)],[F(1,7)]*7,[F(1,4),F(1,2),F(1,8)]):
        direct=sum(a*sum(aa[n:]) for n,a in enumerate(aa))
        check(2*direct==sum(aa)**2+sum(a*a for a in aa))
    # Additional calculations corresponding to the solution expansions.
    for N in (2,4,7):
        H=sum(Q(1,n) for n in range(1,N+1))
        eq(H/N-(H+Q(1,N+1))/(N+1),(H-Q(N,N+1))/(N*(N+1)))
    for N in (1,2,4,7):
        b=sum(sum(k*x**(n-1) for n in range((k-1)**2+1,k*k+1)) for k in range(1,N+1))
        eq((1-x)*b+N*x**(N*N),sum(x**(k*k) for k in range(N)))
    for K in (2,5,9):
        eq(s.limit(((1+K*x)**-2-(1+x)**(-2*K))/x**2,x,0),K*(K-1))
    for n in (1,2,4,5):
        eq(s.limit((1-s.cos(n*x))/(1-s.cos(x)),x,0),n*n)
    d=s.symbols('d_r20',real=True)
    eq(s.limit((s.sqrt(1+d*x*x)-1)/x**2,x,0),d/2)
    eq(s.limit((2*s.sin(x)-s.sin(2*x))/x**3,x,0),1)
    eq(s.limit((2*s.cos(x)+s.cos(2*x)-3)/x**2,x,0),-3)
    eq(s.diff(2*s.log(2/(1+s.sqrt(1-x))),x),((1-x)**Q(-1,2)-1)/x)
    eq(s.diff(-s.cos(s.log(x)),x),s.sin(s.log(x))/x)
    eq((1-s.cos(x))**2,2*(1-s.cos(x))-(1-s.cos(2*x))/2)
    for N in (1,3,9):
        a=[F((-1)**j,j+1) for j in range(1,N+1)]
        L=F(-1,3); b=[F(0)]
        for v in a:b.append(L*b[-1]+(1-L)*v)
        check(sum(b)==sum(a)-L*b[-1]/(1-L))
    q=Q(1,8)
    eq(-q/(1+q*q),-Q(8,65))
    for n in (1,2,3):
        eq(s.integrate(x*s.sin(n*x),(x,-s.pi,s.pi))/s.pi,2*Q((-1)**(n+1),n))
    for m in (1,3,5):
        P=[F(1)]*m+[F(0)]
        E=sum((P[n+1]-P[n])**2 for n in range(m))
        check(E/sum(P)==F(1,m))
    by_id={(row[0]+'-'+row[1]+'001' if len(row)==7 else row[0]):row[-2] for row in bank}
    for ident,key in [('12-XZ010','D'),('12-XZ013','A'),('12-PD016','错误。'),('12-XZ011','C'),('12-XZ012','C'),('12-PD015','正确。'),('12-XZ015','A'),('12-XZ017','C'),('12-PD017','正确。'),('12-PD018','错误。'),('12-XZ018','D')]:
        check(by_id[ident]==key)
check_r20_ch12()


def verify_round20_root():
    import mpmath as mp
    x,y,h,k,m,n,t,v,a,b=s.symbols('r20x r20y r20h r20k r20m r20n r20t r20v r20a r20b',real=True)
    theta=s.atan(y/x)
    T={x:3,y:4}
    eq((theta.diff(x)-theta.diff(y)).subs(T),-Q(7,25))
    eq((theta.diff(x)-x*theta.diff(y)/y).subs(T),-Q(1,4))
    low=x*x+y*y; high=3*x*x-4*x*y+3*y*y
    eq(high-low,2*(y-x)**2)
    eq((high-low).diff(y).subs(y,x),0)
    eq((high-low).diff(x).subs(y,x),0)
    eq((high-low).diff(y,2),4)
    r=s.symbols('r20radius',positive=True)
    y0=(s.sqrt(1+8*r*r)-1)/4
    eq(r*r-y0-2*y0*y0,0)
    eq(s.limit(y0/r**2,r,0,dir='+'),1)
    eq(s.limit(((1+y0)*s.sqrt(r*r-y0*y0)-r)/r**3,r,0,dir='+'),Q(1,2))
    p,q=s.symbols('r20p r20q',real=True);d1=-(p*p+q*q)/4;d2=1-p*p/8-q*q/2
    eq(x*x+y*y-(p*x+q*y+d1),(x-p/2)**2+(y-q/2)**2)
    eq(2*x*x+y*y/2+1-(p*x+q*y+d2),2*(x-p/4)**2+(y-q)**2/2)
    eq(d1-d2,(2*q*q-p*p-8)/8)
    eq((x*x+4*y*y-2*r*r).subs({x:0,y:r}),2*r*r)
    eq((x*x+4*y*y-2*r*r).subs({x:0,y:0}),-2*r*r)
    mm,nn=s.symbols('r20mpos r20npos',positive=True)
    crit=(s.sqrt(mm)*x+s.sqrt(nn)*y)**2/2
    eq(crit.diff(x,2),mm);eq(crit.diff(y,2),nn);eq(crit.diff(x,y),s.sqrt(mm*nn))
    eq(crit.subs(y,-x*s.sqrt(mm/nn)),0)
    f=s.exp(x+2*y)
    eq(sum(f.diff(z)**2 for z in (x,y)),5*f*f)
    phi=s.log(f)/s.sqrt(5)
    eq(sum(phi.diff(z)**2 for z in (x,y)),1)
    f=x**4*y*y+x**3-x*y*0+3*y**3+4
    even=sum(f.subs({x:i*x,y:j*y},simultaneous=True) for i in (-1,1) for j in (-1,1))/4
    eq(even,x**4*y*y+4)
    eq(f-even,x**3+3*y**3)
    L=(p*a*a*s.cos(t)**2+2*q*a*b*s.cos(t)*s.sin(t)+v*b*b*s.sin(t)**2)/2
    for w,expect in ((1,(p*a*a+v*b*b)/4),(s.cos(2*t),(p*a*a-v*b*b)/8),(s.sin(2*t),a*b*q/4)):
        eq(s.integrate(L*w,(t,0,2*s.pi))/(2*s.pi),expect)
    area=2*s.integrate(1-(y+Q(1,2))/(1-y/2),(y,0,Q(1,3)))
    eq(area,2+10*s.log(Q(5,6)))
    eq(area,2*s.integrate((x-Q(1,2))/(1+x/2),(x,Q(1,2),1)))
    z=s.symbols('r20z',positive=True)
    ant=s.log(z/(1+s.sqrt(1+z*z)))
    eq(ant.diff(z),1/(z*s.sqrt(1+z*z)))
    mp0=mp.mp.clone();mp0.dps=35
    for bb in ('0.01','0.001'):
        bb=mp0.mpf(bb)
        J=mp0.quad(lambda w: 1/(mp0.sqrt(bb*bb+w*w)*mp0.sqrt(1+w*w)),[0,bb,1,mp0.inf])
        check(abs(J-mp0.log(1/bb)-mp0.log(4))<mp0.mpf('.002'))
    eq(s.integrate((x-s.sin(y))/(y-s.sin(y)),(x,s.sin(y),y)),(y-s.sin(y))/2)
    eq(s.integrate((y-s.sin(y))/2,(y,0,s.pi/2)),s.pi**2/16-Q(1,2))
    polar=(s.integrate(t*t/(1+t),(t,0,Q(1,2)))+s.integrate((1-t)**2/(1+t),(t,Q(1,2),1)))/4
    eq(polar,s.log(Q(4,3))+s.log(Q(3,2))/4-Q(3,8))
    eq(s.integrate(t*(s.log(2-t)-s.log(1+t))/2,(t,0,Q(1,2))),polar)
    # Product sublevel band on the unit square by positive height, supplementary check.
    e=s.symbols('eps_root20',positive=True)
    eq(e+s.integrate(e/x,(x,e,1)),e-e*s.log(e))
    eq(s.limit(e-e*s.log(e),e,0,dir='+'),0)
    # Radial density r² on a scaled disk: normalized logarithmic moment shifts by ln(s).
    ss=s.symbols('r20s',positive=True)
    eq(s.integrate(z**3*s.log(z),(z,0,ss))/s.integrate(z**3,(z,0,ss)),s.log(ss)-Q(1,4))
    hh=s.symbols('r20hpos',positive=True)
    W=a+(b-a)*y/hh
    eq(s.integrate(W,(y,0,hh)),hh*(a+b)/2)
    eq(s.integrate(y*W,(y,0,hh)),hh*hh*(a+2*b)/6)
    for key,want in [('9-XZ023','A'),('9-XZ024','B'),('10-XZ020','D'),('10-XZ021','C'),('10-PD021','正确。')]:
        check(next(qr[6] for qr in bank if qr[0]==key)==want)
verify_round20_root()


print(f'第二十批另通过 {checks-before_round20} 项；二十批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十一批：难度、解法与解析复评。本批新增验算与历史数学回归分列。
before_round21=checks

# Chapter 8: independent minimization, projection-angle root count and sphere cases.
def _round21_ch8():
    p, A, B, H, R, K, c, d = s.symbols('p A B H R K c d',real=True)
    sym=(p-A)**2+(1+p)**2+p**2
    eq(s.diff(sym,p),2*(3*p+1-A))
    eq(s.diff(sym,p,2),6)
    for aa, pp, win in [(-2,0,True),(0,0,True),(Q(1,2),0,False),(1,0,False),(4,1,False)]:
        ds=sym.subs({A:aa,p:pp})
        di=(max(aa,0)-aa)**2+1
        check((ds==di)==win)
        if pp==0: check(s.diff(sym,p).subs({A:aa,p:0})>=0)
        else: eq(s.diff(sym,p).subs({A:aa,p:pp}),0)
    left=s.Matrix([1+K/2,-s.sqrt(3)*K/2])
    eq(left.dot(left),1+K+K**2)
    limits=s.solve(left.dot(left)-9*(K-1)**2,K)
    check(set(limits)=={(19-s.sqrt(105))/16,(19+s.sqrt(105))/16})
    eq((1+c**2)-(1+(c/2+s.sqrt(3)*d/2)**2),
       (3*(c*c-d*d)-2*s.sqrt(3)*c*d)/4)
    for kk in limits:
        eq(left.dot(left).subs(K,kk),9*(kk-1)**2)
        check(kk>0)
    eq((2*B)**2*R**2-(B**2+R**2-1)**2,((1+R)**2-B**2)*(B**2-(1-R)**2))
    for aa,bb,n in [(0,1,2),(0,2,1),(0,3,0),(1,1,1),(1,2,0),(Q(4,5),Q(2,5),1),(Q(4,5),Q(8,5),1),(Q(4,5),1,2),(2,1,0)]:
        rr=1-aa**2
        hh=(bb**2+rr-1)/(2*s.sympify(bb))
        k2=s.sympify(rr)-hh**2
        check((2 if k2>0 else 1 if k2==0 else 0)==n)
        if n:
            for kk in set((s.sqrt(k2),-s.sqrt(k2))):
                eq(hh**2+kk**2+aa**2,1)
                eq((hh-bb)**2+kk**2,1)
_round21_ch8()
def _round21_parallel_layers():
    a=[s.Matrix(i) for i in [(0,0,0),(1,0,0),(0,1,0)]]
    b=[s.Matrix(i) for i in [(0,0,1),(0,1,1),(-1,0,1)]]
    for i,j in [(0,1),(0,2),(1,2)]:
        eq((a[i]-a[j]).dot(a[i]-a[j]),(b[i]-b[j]).dot(b[i]-b[j]))
    d0=b[0]-a[0];d1=b[1]-a[1]
    check(d0.cross(d1)!=s.zeros(3,1))
    check((a[1]-a[0]).dot(d0.cross(d1))!=0)
_round21_parallel_layers()


# Round 21 chapter 9: all nineteen prior-unrevised exercises.
def chapter9_round21():
    import sympy as sp
    R=sp.Rational
    x,y,z,t,h,k,a,b,c,d,u,v,w,al=sp.symbols('x y z t h k a b c d u v w alpha',real=True)
    yy,rh=sp.symbols('Y rh',positive=True)
    V=lambda *m:sp.Matrix(m)
    # XZ019: recompute the maximizing tangent projection and all ensuing second-order data.
    F=x+y+z
    G=z-x*x-y*y
    P={x:1,y:0,z:1}
    q=V(*[F.diff(c0) for c0 in (x,y,z)])
    n=V(*[G.diff(c0).subs(P) for c0 in (x,y,z)])
    W=q-q.dot(n)*n/n.dot(n)
    eq(W.dot(n),0);eq(W.dot(W),R(14,5))
    m=W/sp.sqrt(W.dot(W))
    H=sp.hessian(G,(x,y,z)).subs(P)
    aN=-m.dot(H*m)*n/n.dot(n)
    eq(q.dot(aN),-R(34,175))
    eq(m.dot(aN),0)
    # XZ016: independently solve the common two-jet and both three-jets by coefficient matching.
    A=R(3,2);ff=x**3+y**3-3*x*y
    C2,C3=sp.symbols('C2 C3',real=True)
    def coef(j):
        Y=A-h+C2*h*h+C3*h**3
        J=sp.Poly(sp.expand((ff-j*(x-y)**3).subs({x:A+h,y:Y})),h)
        solution=sp.solve([J.nth(2),J.nth(3)],[C2,C3],dict=True)
        check(len(solution)==1)
        return solution[0]
    j0,j1=coef(0),coef(1)
    eq(j0[C2],-R(16,3));eq(j1[C2],j0[C2]);eq(j1[C3]-j0[C3],R(32,9))
    # XZ015: recover the nearest-point jet by two scalar constraints rather than the unit-normal argument.
    XX=t/5+R(7,250)*t*t;YY=2*t/5-R(3,125)*t*t
    f=sp.exp(XX)+2*sp.sin(YY)
    norm_stationarity=2*XX*sp.cos(YY)-YY*sp.exp(XX)
    eq(sp.series(f-1-t,t,0,3).removeO(),0)
    eq(sp.series(norm_stationarity,t,0,3).removeO(),0)
    U=V(R(1,5)+R(7,250)*t,R(2,5)-R(3,125)*t)
    D=sp.sqrt(U.dot(U))
    eq(D.subs(t,0),1/sp.sqrt(5))
    eq(D.diff(t).subs(t,0),-1/(50*sp.sqrt(5)))
    # TK018: determinant cancellation in abstract jets and algebra on the exponential specialization.
    M=sp.Matrix([[c,(al-1)*b-t*c],[(al-1)*b-t*c,al*(al-1)*a-2*(al-1)*t*b+t*t*c]])
    eq(M.det(),(al-1)*(al*a*c-(al-1)*b*b))
    E=yy**al*sp.exp(x/yy)
    eq(E.diff(x,2),yy**(al-2)*sp.exp(x/yy))
    eq(sp.hessian(E,(x,yy)).det(),(al-1)*yy**(2*al-4)*sp.exp(2*x/yy))
    # TK024: normal equation and actual fitted directional values.
    g=V(3,-1/sp.sqrt(3))
    e=[V(1,0),V(-R(1,2),sp.sqrt(3)/2),V(-R(1,2),-sp.sqrt(3)/2)]
    A=sp.Matrix.vstack(*[r.T for r in e]);res=V(4,-1,0)-A*g
    for a0 in res: eq(a0,1)
    eq(res.dot(res),3)
    for z1 in A.T*res: eq(z1,0)
    # PD018: exact quadratic mechanism and an explicit finite-set model.
    p0=V(sp.sqrt(3)/2,R(1,2)); q0=V(-R(1,2),sp.sqrt(3)/2)
    X=V(x,y); F=q0.dot(X)**2-R(1,8)*p0.dot(X)**2
    eq(F.subs({x:t*p0[0],y:t*p0[1]}),-t*t/8)
    for ang in (0,sp.pi/3,2*sp.pi/3):
        E0=V(sp.cos(ang),sp.sin(ang))
        check(sp.simplify(E0.dot(sp.hessian(F,(x,y))*E0))>0)
    # PD019: exact perspective decomposition, gradient collapse, and a positive determinant away from y=0.
    F=y*y/(1-x)+y*y/(1+x)
    E0=V(h,k);H=sp.hessian(F,(x,y))
    eq(E0.dot(H*E0),2*((1-x)*k+y*h)**2/(1-x)**3+2*((1+x)*k-y*h)**2/(1+x)**3)
    for j in (x,y):eq(F.diff(j).subs(y,0),0)
    eq(H.det(),16*y*y/(1-x*x)**3)
    # JS016: branch positions, attainable exact values, and the signed radial-angular test.
    F=(x*x+y*y-1)**2+a*x*x*y*y
    lp=sp.symbols('lp',positive=True)
    X={x:sp.sqrt(2/lp),y:sp.sqrt(2/lp),a:lp-4}
    for j in (x,y):eq(F.diff(j).subs(X),0)
    eq(F.subs(X),(lp-4)/lp)
    wx=(1+a/4)*w*w-2*w+1
    eq(F.subs({x:sp.sqrt(w/2),y:sp.sqrt(w/2)}),wx)
    eq(wx.subs(a,-4),1-2*w)
    eq(F.subs({x:1,y:0}),0)
    eq(F.diff(y,2).subs({x:1,y:0}),2*a)
    # XZ002: exact tangent identities for both arctangent differences and corrected second scale.
    ss=x+y;pp=x*y; B=x*x+x*y+y*y
    U=ss/(1-pp)
    eq((ss-U)/(1+ss*U),-pp*ss/(1+B))
    eq(B-(x*x+y*y)/2,(x+y)**2/2)
    eq((1-1/(1+B))/B,1/(1+B))
    # TK019: both convex profiles and representative threshold/endpoint checks.
    f=(x-2*y)**2+(x-1)**2
    eq(f.subs(y,-1)-5,2*x*x+2*x)
    eq(f.subs(y,1)-5,2*x*x-6*x)
    eq(f.subs(x,y+R(1,2)),(2*y-1)**2/2)
    eq(f.subs({x:-R(1,2),y:-1}),R(9,2))
    eq(f.subs(x,1),(1-2*y)**2)
    # PD017: two transverse component-zero mechanisms on a regular test circle.
    Fc=x*x+y*y; Circle={x:sp.cos(t),y:sp.sin(t)}
    eq(Fc.subs(Circle).diff(t),0)
    eq(Fc.diff(x).subs(Circle).subs(t,sp.pi/2),0)
    eq(Fc.diff(y).subs(Circle).subs(t,sp.pi/2),2)
    eq(Fc.diff(y).subs(Circle).subs(t,0),0)
    # PD020: check radial/tangent formulas and unattainability of cancellation of both components.
    th=sp.symbols('th',real=True)
    S=th+4*sp.log(rh);Fc=rh**2*(2+sp.sin(S))
    eq(Fc.diff(rh)/rh,4+2*sp.sin(S)+4*sp.cos(S))
    eq(Fc.diff(th)/rh,rh*sp.cos(S))
    for j,vv in [(sp.pi/2,6),(3*sp.pi/2,2)]:eq((4+2*sp.sin(th)+4*sp.cos(th)).subs(th,j),vv)
    check(4-sp.sqrt(20)<0)
    # ZM017: implicit leaf derivative, compatibility determinant and recovered scalar example.
    f=x*y+y;g=f**3+2*f
    eq(f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x),0)
    Y=u/(x+1)
    eq(f.subs(y,Y),u)
    eq(g.subs(y,Y),u**3+2*u)
    eq(Y.diff(x),(-f.diff(x)/f.diff(y)).subs(y,Y))
    # TK022 multinomial constraints and independent sixth derivative.
    q=x*x+x*y+2*y*y
    eq(sp.Poly(sp.expand(q**3/3),x,y).coeff_monomial(x**3*y**3),R(13,3))
    eq(sp.diff(sp.log(1+q),x,3,y,3).subs({x:0,y:0}),156)
    # TK023: stationary point in independent variables and mixed derivative of attained value.
    P,Q=sp.symbols('P Q',real=True)
    C=P-Q;Vmax=C*sp.log(C)-C+Q*Q/2
    eq(Vmax.diff(P,Q),-1/(P-Q))
    eq((C*x-sp.exp(x)).diff(x).subs(x,sp.log(C)),0)
    eq((Q*t-t*t/2).diff(t).subs(t,Q),0)
    # XZ021: exact normal forms and boundary sign samples.
    f=x*x+y*y+2*a*x*y
    eq(f.subs({x:u*u,y:v*v}),(u*u-v*v)**2+2*(a+1)*u*u*v*v)
    eq(f.subs({x:(u+v)/2,y:(u-v)/2}),((1+a)*u*u+(1-a)*v*v)/2)
    eq(f.subs({x:u*u,y:u*u,a:-1}),0)
    # XZ022: an independent derivative along the same-tangent curved trace.
    Q=sp.log(1+x*x)-x*x
    eq(sp.limit(Q/x**4,x,0),-R(1,2))
    eq(Q.diff(x,2).subs(x,0),0)
    # JS018: a nonconstant even polynomial gauge verifies both traces and the prescribed mixed derivative.
    E=t**4+t**6
    f=sp.exp(x+y)+sp.cos(x-y)+x*x+x-y+E.subs(t,y)-E.subs(t,x)
    eq(f.diff(x,y),sp.exp(x+y)+sp.cos(x-y))
    eq(f.subs({x:t,y:t}),sp.exp(2*t)+1+t*t)
    eq(f.subs({x:t,y:-t}),1+sp.cos(2*t)+t*t+2*t)
    # JS019: equal active marginal rates, the matching thresholds, and the exact convex tangent gap.
    B=sp.symbols('B',positive=True)
    r2=(B+2)/5; r3=(B+3)/6
    eq((2*r2-1)+(3*r2-1),B)
    eq(sum(i*r3-1 for i in (1,2,3)),B)
    eq((2*r2-1).subs(B,R(1,2)),0);eq((r3-1).subs(B,3),0)
    eq(4/(1+2*r2-1)**2,9/(1+3*r2-1)**2)
    eq(1/(1+u)-1/(1+v)+(u-v)/(1+v)**2,(u-v)**2/((1+u)*(1+v)**2))
    keyed={r[0]:r[6] for r in bank if len(r)==8}
    for ident,key in {'9-XZ019':'A','9-XZ016':'B','9-XZ015':'A','9-PD018':'错误。','9-PD019':'正确。','9-XZ002':'C','9-PD017':'正确。','9-PD020':'错误。','9-XZ021':'D','9-XZ022':'C'}.items():
        check(keyed[ident]==key)
chapter9_round21()


def round21_ch10():
    import sympy as S
    q=S.Rational
    x,y,z,t,u,v,a,b,c,k,e=S.symbols('x y z t u v a b c k e',real=True)
    xp=S.symbols('xp',positive=True)
    # PD014: verify the cyclic affine map and one genuinely truncated volume.
    P=[S.Matrix([1,2]),S.Matrix([2,4]),S.Matrix([4,1])]
    G=S.Matrix.hstack(P[1]-P[0],P[2]-P[0])
    H=S.Matrix.hstack(P[2]-P[1],P[0]-P[1])
    A=H*G.inv()
    d=P[1]-A*P[0]
    eq(A.det(),1)
    eq((A*S.Matrix([x,y])+d)[0],y)
    for j in range(3):
        w=A*P[j]+d-P[(j+1)%3]
        eq(w[0],0);eq(w[1],0)
    # x<=2 cuts triangle A,B,A+(C-A)/3. y<=2 cuts C,A,C+(B-C)/3.
    for p0,p1,p2,coord in [(P[0],P[1],P[0]+(P[2]-P[0])/3,0),(P[2],P[0],P[2]+(P[1]-P[2])/3,1)]:
        area=abs(S.Matrix.hstack(p1-p0,p2-p0).det())/2
        eq(area*(p0[coord]+p1[coord]+p2[coord])/3,q(35,18))
    # ZM013: exact Cartesian Jacobian; independent image area by the polygon's diagonally ordered vertices.
    W=S.Matrix([x/(1+x+y),y/(1+x+y)])
    eq(W.jacobian([x,y]).det(),(1+x+y)**(-3))
    points=[(0,0),(a/(1+a),0),(a/(1+a+b),b/(1+a+b)),(0,b/(1+b))]
    pa=sum(x1*y2-x2*y1 for (x1,y1),(x2,y2) in zip(points,points[1:]+points[:1]))/2
    eq(pa,(1-1/(1+a)-1/(1+b)+1/(1+a+b))/2)
    # ZM014: test a nonuniform disk example plus the cancellation of centered first moments.
    DX=lambda f:S.integrate(S.integrate(f,(y,-S.sqrt(1-x*x),S.sqrt(1-x*x))),(x,-1,1))
    mass=DX(1+x/2)
    px=DX(x*(1+x/2))/mass
    eq(mass,S.pi);eq(px,q(1,8))
    check(px+S.pi/(2*mass)<1)
    # PD017: evaluate in each of three q branches and verify the threshold behavior.
    for pp,qq,expected in [(0,0,q(1,6)),(-q(1,2),q(3,2),2),(q(1,2),1,4)]:
        integ=S.integrate(xp**(-pp)*S.integrate(y**(-qq),(y,xp**2,xp)),(xp,0,1))
        eq(integ,expected)
        eq(1/((2-pp-qq)*(3-pp-2*qq)*S.Integer(1)),expected)
    check(S.integrate(1/xp,(xp,0,1))==S.oo)
    # JS017: direct y substitution and independent uniform mass normalization.
    C=S.integrate(S.exp(-t),(t,0,1))
    mass=C*S.integrate(xp**-3,(xp,1,S.oo))
    mx=C*S.integrate(xp**-2,(xp,1,S.oo))
    my=S.integrate(t*S.exp(-t),(t,0,1))*S.integrate(xp**-4,(xp,1,S.oo))
    eq(mass,(1-S.exp(-1))/2);eq(mx/mass,2)
    eq(my/mass,2*(S.E-2)/(3*(S.E-1)))
    check(S.integrate(1/xp,(xp,1,S.oo))==S.oo)
    # XZ018: the two angular moments in one lobe with both lobes counted.
    eq(S.integrate(S.cos(t)**3,(t,-S.pi/2,S.pi/2))/4,q(1,3))
    eq(S.integrate(S.cos(t)**2,(t,-S.pi/2,S.pi/2))/4,S.pi/8)
    # JS018: original Cartesian sections, not the angular formula.
    vol=S.integrate(S.integrate(x*y,(x,y,S.sqrt(1-y*y))),(y,0,1/S.sqrt(2)))
    mo=S.integrate(S.integrate(x*y*(x-y),(x,y,S.sqrt(1-y*y))),(y,0,1/S.sqrt(2)))
    eq(vol,q(1,16));eq(mo/vol,q(16,15)*(1-1/S.sqrt(2)))
    k0=1/S.sqrt(3)
    cut=2*S.integrate(y*(1-y*y-y*y/k0**2)/2,(y,0,k0/S.sqrt(1+k0*k0)))
    eq(cut/2,vol/2)
    # PD018: verify elementary antiderivative and the strip-tail bound.
    F=S.log(x+S.sqrt(x*x+xp**4))-2*S.log(xp)
    eq(S.diff(F,x),1/S.sqrt(x*x+xp**4))
    H=S.symbols('H',positive=True)
    tail=S.integrate(S.log(1+S.sqrt(2))-2*S.log(xp),(xp,0,H))
    eq(S.limit(tail,H,0,dir='+'),0)
    check(S.integrate(xp**-2,(xp,0,1))==S.oo)
    # ZM016: exact ramp moments and a prescribed intermediate-height example.
    eq(v-e+2*e*S.integrate(t,(t,0,1)),v)
    eq(v-e+2*e*S.integrate(t*t,(t,0,1)),v-e/3)
    V=q(1,2); eps=q(1,8); goal=q(3,8)
    lam2=(2*V*goal-V*V)/(V-eps/3-V*V)
    eq(lam2,q(3,5))
    eq((V*V+lam2*(V-eps/3-V*V))/(2*V),goal)
    # ZM017: polynomial with a nonzero correction, and a symmetric one without it.
    for f in [x**3+2*x*y*y+3*x*y+y*y,x*x*y+x*y*y]:
        full=S.integrate(S.integrate(S.diff(f,x,2)-S.diff(f,y,2),(y,0,1-x)),(x,0,1))
        bd=S.integrate(S.diff(f,y).subs(y,0),(x,0,1))-S.integrate(S.diff(f,x).subs(x,0),(y,0,1))
        end=f.subs({x:1,y:0})-f.subs({x:0,y:1})
        eq(full,bd+end)
    # JS020: signed physical moment, inverse and both attainable bounds.
    M=S.integrate(1-x,(x,-1,0))+S.integrate(1+k*x*x,(x,0,1))
    mx=S.integrate(x*(1-x),(x,-1,0))+S.integrate(x*(1+k*x*x),(x,0,1))
    tt=S.cancel(mx/M)
    eq(tt,(3*k-4)/(4*k+30))
    eq(tt.subs(k,(4+30*t)/(3-4*t)),t)
    eq(tt.subs(k,0),-q(2,15));eq(S.limit(tt,k,S.oo),q(3,4))
    eq(M.subs(k,q(4,3)),q(53,18))
    # JS021: compute the lower-left mass via triangular splitting, rather than a scaling argument.
    LL=2*S.integrate(S.integrate(x,(y,0,x)),(x,0,t))
    eq(LL/(q(2,3)),t**3)
    check(q(1,2)**3+3*q(1,2)<2<q(5,8)**3+3*q(5,8))
    check(q(5,8)**3<q(1,4))
    # ZM018: independent fixed-area derivative and full circle limit.
    cp=S.symbols('cp',positive=True)
    rp=S.sqrt(xp*xp+cp)
    rr=2*(rp**3-xp**3)/(3*cp)
    eq(S.diff(rr,xp),2*xp*(rp-xp)/cp)
    eq(S.integrate(S.cos(t),(t,-S.pi,S.pi)),0)
    # ZM019: prescribed two edge fractions, uniqueness of extreme ratios and monotonic parametrization.
    W=1/((1+t)*(2-t))
    eq(W,1/(2+t*(1-t)))
    eq(W.subs(t,0),q(1,2));eq(W.subs(t,q(1,2)),q(4,9))
    check(S.diff(W,t).subs(t,q(1,4))<0)
round21_ch10()


# Round 21 chapter 12: exact identities and independent finite/endpoint checks.
def check_r21_ch12():
    from fractions import Fraction as F
    from math import cos, fsum, log
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=40
    x=s.symbols('x_r21_c12',real=True)
    Q=s.Rational
    for N in (1,2,4,6):
        direct=sum((1/s.sqrt(n)-1/s.sqrt(n+1))*x**n for n in range(1,N+1))
        shifted=sum(x**n/s.sqrt(n) for n in range(1,N+1))
        eq(direct,1-(1-x)*shifted/x-x**N/s.sqrt(N+1))
        eq(direct.subs(x,1),1-1/s.sqrt(N+1))
    for rr in (Q(1,2),Q(3,2),Q(5,2)):
        eq(s.pi/2*s.integrate(x*s.exp(-x*x),(x,0,rr)),s.pi*(1-s.exp(-rr*rr))/4)
    eq(s.integrate(s.exp(-x*x),(x,0,s.oo)),s.sqrt(s.pi)/2)
    for z0 in ('0.08','0.02','0.005','0.0008'):
        d=mp0.mpf(z0)
        value=mp0.sqrt(d)*mp0.polylog(mp0.mpf('0.5'),mp0.exp(-d))
        check(0<mp0.sqrt(mp0.pi)-value<2*mp0.sqrt(d))
    for n in (1,2,3,4):
        eq(2/s.pi*s.integrate(x*x*s.cos(n*x),(x,0,s.pi)),4*Q((-1)**n,n*n))
    for N in (1,2,3):
        u=s.pi**2/3+sum(4*Q((-1)**n,n*n)*s.cos(n*x) for n in range(1,N+1))
        eq(s.integrate(s.expand(u*u),(x,-s.pi,s.pi))/(2*s.pi),s.pi**4/9+8*sum(Q(1,n**4) for n in range(1,N+1)))
    eq((s.integrate(x**4,(x,-s.pi,s.pi))/(2*s.pi)-s.pi**4/9)/8,s.pi**4/90)
    eq((s.pi**2-s.pi**2/3)/4,s.pi**2/6)
    for N in (1,2,6):
        bound=4*sum(F(1,n*n) for n in range(N+1,2*N+3))
        for xx in (-s.pi,s.pi):
            eq(sum(4*Q((-1)**n,n*n)*s.cos(n*xx) for n in range(N+1,2*N+3)),Q(bound.numerator,bound.denominator))
        for xx in (0,0.33,1.2):
            tail=fsum(4*(-1)**n*cos(n*xx)/(n*n) for n in range(N+1,2*N+3))
            check(abs(tail)<float(bound))
    for degree in (1,2):
        aa=[F((-1)**n,n+1) for n in range(1,10)]
        for k in (1,2,5):
            lhs=k**degree*sum(abs(aa[n]*aa[n+k]) for n in range(len(aa)-k))
            bound=sum(t*t for t in aa)*sum((j+1)**(2*degree)*aa[j]**2 for j in range(k,len(aa)))
            check(lhs*lhs<=bound)
    for j in (1,2,6,13):
        n=2**j+1
        for p in (Q(1,2),Q(1),Q(3,2)):
            aa=s.Integer(n)**(-p)/j
            eq(n**(2*p)*aa**2,Q(1,j*j))
            check(float((2**j)**p*aa)>=float(2**(-p)/j))
    for bb in ((F(1,2),F(1,3),F(1,4)),(F(2,7),F(2,7),F(2,7)),(F(0),F(3,5),F(1,2))):
        product=F(1)
        for b in bb:
            later=product/(1-b)
            check((later-product)/later==b)
            product=later
        eq(s.log(Q(product.numerator,product.denominator)),
           -sum(s.log(1-Q(b.numerator,b.denominator)) for b in bb))
    for b in (0.01,0.15,0.5,0.85,0.999):
        d=-log(1-b)
        check(b<=d<=b/(1-b))
    eq(s.limit(x/(-s.log(1-x)),x,0,dir='+'),1)
    eq(s.limit(x/(-s.log(1-x)),x,1,dir='-'),0)
    for N in (2,9,28):
        check(F(N,sum(range(1,N+1)))==F(2,N+1))
        check(F(1,N+1)==__import__('math').prod(F(n,n+1) for n in range(1,N+1)))
    by_id={(r[0]+'-'+r[1]+'001' if len(r)==7 else r[0]):r[-2] for r in bank}
    for ident in ('12-PD010','12-PD011'):
        check(by_id[ident]=='正确。')
check_r21_ch12()

# PD014: independently verify two sparse triangular blocks and both finite-index transformations.
def check_r21_c12_sparse():
    from fractions import Fraction as F
    blocks=[(16,3),(256,7)]
    K=blocks[-1][0]+2*blocks[-1][1]
    S=[F(0) for j in range(K+1)]
    for N,L in blocks:
        for n in range(N,N+2*L+1):
            S[n]=F(min(n-N,N+2*L-n),L)
        check(S[N]==S[N+2*L]==0 and S[N+L]==1)
        check(sum(S[N:N+2*L+1])==L)
    a=[S[n]-S[n-1] for n in range(1,K+1)]
    C=[sum(S[:n+1]) for n in range(K+1)]
    for r in (F(1,2),F(3,4),F(9,10)):
        direct=sum(v*r**n for n,v in enumerate(a,1))
        one=(1-r)*sum(S[n]*r**n for n in range(1,K+1))
        two=(1-r)**2*(sum(C[n]*r**n for n in range(1,K+1))+C[-1]*r**(K+1)/(1-r))
        factored=sum(r**(N+1)*(1-r**L)**2/(L*(1-r)) for N,L in blocks)
        check(direct==one==two==factored and direct>0)
    for j in (3,4,6,8):
        N=2**(2**j)
        L=N//j
        check(2*j*L>=N and N+2*L<2*N<N*N)
        check((2**(2**(j-1)))**2==N)
    p=[r for r in bank if r[0]=='12-PD014']
    check(len(p)==1 and p[0][3]=='H' and p[0][-2]=='错误。')
check_r21_c12_sparse()


# Round 21, chapter 11: independent symbolic checks outside the judgment questions.
def qa95_vecother():
    from sympy import Matrix as V
    R=s.Rational
    x,y,z,t,theta,h,a,b,L,w=s.symbols('r21v_x r21v_y r21v_z r21v_t r21v_th r21v_h r21v_a r21v_b r21v_L r21v_w',real=True)
    for rad,ori,answer in [(2,1,9*s.pi/2),(1,-1,-9*s.pi/2)]:
        xx,yy=rad*s.cos(t),rad*s.sin(ori*t); rr=s.trigsimp(xx**2+yy**2)
        eq(s.integrate(s.trigsimp((rr-R(5,2))**2*(xx*s.diff(yy,t)-yy*s.diff(xx,t))/rr),(t,0,2*s.pi)),answer)
    eq(2*s.pi*((4-L)**2-(1-L)**2),6*s.pi*(5-2*L))
    # Both fluxes from explicit parametrizations (normal checked by a radial test).
    rad=s.symbols('r21v_rad',positive=True)
    f=V([rad*s.cos(t),rad*s.sin(t),rad**2]); fn=f.diff(rad).cross(f.diff(t))
    eq(s.trigsimp(f.dot(fn)),-rad**3)
    cylinder=V([rad*s.cos(t),rad*s.sin(t),z]); normal=cylinder.diff(z).cross(cylinder.diff(t))
    eq(s.trigsimp(normal.dot(V([s.cos(t),s.sin(t),0]))),-rad)
    eq(s.trigsimp(normal.dot(cylinder)),-rad**2)
    aa=s.sqrt(R(1,3))
    eq(-2*s.pi*s.integrate(rad**3,(rad,aa,1)),-4*s.pi/9)
    eq(-2*s.pi*aa**2*(1-aa**2),-4*s.pi/9)
    # For the spherical caps the density using height and azimuth is the Euclidean dot product.
    coeff1,coeff2=s.symbols('r21v_c1 r21v_c2',real=True)
    rr=s.sqrt(1-z*z); P=V([rr*s.cos(t),rr*s.sin(t),z])
    N=P.diff(t).cross(P.diff(z)).applyfunc(s.trigsimp)
    for i in range(3):eq(N[i],P[i])
    F=V([coeff1*P[0],coeff1*P[1],coeff2*z*z])
    direct=2*s.pi*s.integrate(s.trigsimp(F.dot(N)),(z,h,1))
    eq(direct,s.pi*(2*coeff1*(R(2,3)-h+h**3/3)+coeff2*(1-h**4)/2))
    check(s.solve([direct.subs(h,0)-11*s.pi/6,direct.subs(h,R(1,2))-85*s.pi/96],[coeff1,coeff2])=={coeff1:1,coeff2:1})
    eq(direct.subs(h,1),0)
    # Independent square-circle interpolation rank and polynomial counterexample.
    centers=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1)]
    A=V([[u*u+R(1,12),u*v,v*v+R(1,12),u,v,1] for u,v in centers])
    check(A.det()!=0)
    check(A[:5,:]*V([0,1,0,0,0,0])==V.zeros(5,1))
    eq((A*V([0,1,0,0,0,0]))[-1],1)
    for x0,y0 in centers:
        exact=s.integrate(x*y,(x,R(x0)-R(1,2),R(x0)+R(1,2)),(y,R(y0)-R(1,2),R(y0)+R(1,2)))
        eq(exact,x0*y0)
    # Folded sheet: independent parameter moments, keeping signed \(t\).
    for low,high,mass,moment in [(-1,0,R(7,8),-R(5,12)),(0,1,R(9,8),R(7,12))]:
        eq(s.integrate(1+x*t/2,(x,0,1),(t,low,high)),mass)
        eq(s.integrate(t*(1+x*t/2),(x,0,1),(t,low,high)),moment)
    eq(7*s.cos(s.acos(R(5,7)))-5,0)
    # Spherical spiral: speed squared and limiting antiderivatives.
    spiral=V([s.cos(t)/s.cosh(t),s.sin(t)/s.cosh(t),s.tanh(t)])
    eq(s.trigsimp(spiral.diff(t).dot(spiral.diff(t))),2/s.cosh(t)**2)
    eq(s.diff(s.atan(s.sinh(t)),t),1/s.cosh(t))
    eq(s.limit(s.atan(s.sinh(t)),t,s.oo),s.pi/2)
    eq(s.limit(1/s.cosh(t),t,s.oo),0)
    eq(s.diff(-1/s.cosh(t),t),s.tanh(t)/s.cosh(t))
    # On a shifted sphere the height parametrization has constant area factor.
    ap=s.symbols('r21v_ap',positive=True)
    circum=s.sqrt(ap**2-w*w)
    Ps=V([circum*s.cos(t),circum*s.sin(t),w+ap])
    NN=Ps.diff(w).cross(Ps.diff(t))
    eq(s.trigsimp(NN.dot(NN)),ap**2)
    eq(s.integrate((w+ap)**2,(w,-ap,ap))/(2*ap),4*ap**2/3)
    eq(s.integrate((w+ap)**2*(ap**2-w*w),(w,-ap,ap))/s.integrate(ap**2-w*w,(w,-ap,ap)),6*ap**2/5)
    mass=1+2*s.sqrt(2); d1=s.integrate(s.sqrt(2)*t,(t,0,2))
    I=s.integrate(s.sqrt(2)*((t-a)**2+(t-b)**2),(t,0,2))+a*a+b*b
    eq(I-(mass*((a-d1/mass)**2+(b-d1/mass)**2)),16*s.sqrt(2)/3-16/mass)
    M=s.integrate(x*s.sqrt(1+4*x*x),(x,0,1)); Iz=s.integrate(x**3*s.sqrt(1+4*x*x),(x,0,1))
    eq(M,(5*s.sqrt(5)-1)/12);eq(Iz,(25*s.sqrt(5)+1)/120)
    rad0=s.symbols('r21v_R0',positive=True)
    hel=V([rad0*s.cos(t),rad0*s.sin(t),2*h*t/s.pi]); const=V([1,1,1])
    eq(s.integrate(const.dot(hel.diff(t)),(t,0,s.pi/2)),h)
    eq(s.trigsimp(hel.diff(t).dot(hel.diff(t))),rad0**2+4*h*h/s.pi**2)
    eq((s.pi*rad0/2+s.Abs(h))**2-((s.pi*rad0/2)**2+h*h),s.pi*rad0*s.Abs(h))
    for ff,gg,div,curl,lp,lq in [(x,0,1,0,0,0),(x*x,0,2*x,0,2,0),(0,x*x,0,2*x,0,2)]:
        eq(s.diff(ff,x)+s.diff(gg,y),div);eq(s.diff(gg,x)-s.diff(ff,y),curl)
        eq(s.diff(ff,x,2)+s.diff(ff,y,2),lp);eq(s.diff(gg,x,2)+s.diff(gg,y,2),lq)
    ra=s.Function('r21v_a')(z); c0=s.Function('r21v_c')(z); W=s.Function('r21v_W')(z)
    tube=(x-c0)**2+y*y-ra**2
    vel=V([s.diff(c0,z)*W+s.diff(ra,z)*(x-c0)*W/ra,s.diff(ra,z)*y*W/ra,W])
    eq(V([s.diff(tube,k0) for k0 in (x,y,z)]).dot(vel),2*s.diff(ra,z)*W*tube/ra)
    eq(sum(s.diff(vel[i],k0) for i,k0 in enumerate([x,y,z])),s.diff(ra**2*W,z)/ra**2)
    # Equality example for area lower bound on the rectangle [0,2] times [0,3].
    G=2*x-3*y+4; u0=s.integrate(s.diff(G,x),(x,0,2),(y,0,3));v0=s.integrate(s.diff(G,y),(x,0,2),(y,0,3))
    eq(s.sqrt(6**2+u0**2+v0**2),6*s.sqrt(14))
    # XZ001 can be raw seven-field or explicit eight-field after compilation assembly.
    zrow=next(r for r in bank if (len(r)==8 and r[0]=='11-XZ001') or (len(r)==7 and r[:2]==['11','XZ']))
    check(zrow[-2]=='A')
qa95_vecother()


# Round 21: independent checks for all eleven chapter-11 judgments.
def verify_round21_ch11_judgments():
    import sympy as s
    Q=s.Rational
    x,y,z,t,a,b,r,u,v,w=s.symbols('x y z t a b r u v w',real=True)
    pi=s.pi
    X=s.Matrix([x,y,z]); coords=(x,y,z)
    def grad(f):
        return s.Matrix([s.diff(f,k) for k in coords])
    def div(F):
        return sum(s.diff(F[i],k) for i,k in enumerate(coords))
    def curl(F):
        return s.Matrix([s.diff(F[2],y)-s.diff(F[1],z),s.diff(F[0],z)-s.diff(F[2],x),s.diff(F[1],x)-s.diff(F[0],y)])
    # PD001: a scalar line integral survives reversion, whereas x dy does not.
    for g,expected in [(t,Q(1,2)),(1-t,-Q(1,2))]:
        vel=s.diff(g,t)
        eq(s.integrate(g*s.sqrt(2*vel**2),(t,0,1)),s.sqrt(2)/2)
        eq(s.integrate(g*vel,(t,0,1)),expected)
    # PD005: both the local curl and the hemisphere Stokes check.
    F=s.Matrix([-y,x,0])
    eq(F.dot(X),0)
    eq(curl(F).dot(X),2*z)
    ct=s.Matrix([s.cos(t),s.sin(t),0])
    eq(s.integrate(F.subs(dict(zip(coords,ct)),simultaneous=True).dot(ct.diff(t)),(t,0,2*pi)),2*pi)
    eq(2*pi*s.integrate(2*z,(z,0,1)),2*pi)
    # PD006: test an odd polynomial field with mixed terms, then an explicit hemisphere flux.
    G=s.Matrix([x**3+y,x*x*z,z+y**3]); N=s.Matrix([u,v,w])
    eq(G.subs(dict(zip(coords,-X)),simultaneous=True).dot(-N),G.dot(N))
    for lower,upper in [(-1,0),(0,1)]:
        eq(2*pi*s.integrate(1,(z,lower,upper)),2*pi)
    # PD009: exact fixed-window periodic cancellation versus the smaller window.
    eq(s.sin(2*pi*(a+1))-s.sin(2*pi*a),0)
    eq(s.sin(2*pi*Q(1,4))-s.sin(0),1)
    # PD010: signed and unsigned checks on the same closed surface.
    eq(2*pi*s.integrate(z,(z,-1,1)),0)
    eq(2*pi*(s.integrate(-z,(z,-1,0))+s.integrate(z,(z,0,1))),2*pi)
    # PD011: enforce outward trace and inspect negative local divergence independently.
    V=(3-2*X.dot(X))*X
    eq(V.dot(X).subs(z*z,1-x*x-y*y),1)
    ell=div(V)
    eq(ell,9-10*X.dot(X))
    eq(ell.subs({x:0,y:0,z:s.sqrt(Q(19,20))}),-Q(1,2))
    eq(4*pi*s.integrate((9-10*r*r)*r*r,(r,0,1)),4*pi)
    eq(s.diff(4*pi*r**3*(3-2*r*r),r),4*pi*r*r*(9-10*r*r))
    # PD012: verify equality for multiple powers, including a sign-changing Laplacian.
    for p in (1,2,3):
        W=1-r*r
        lhs=s.integrate(6*W**p*r*r,(r,0,1))
        rhs=s.integrate(4*p*W**(p-1)*r**4,(r,0,1))
        eq(lhs,rhs);check(lhs>0)
    f=r*r-Q(2,5)*r**4
    ell=s.diff(f,r,2)+2*s.diff(f,r)/r
    eq(ell,6-8*r*r)
    lhs=s.integrate((Q(3,5)-f)*ell*r*r,(r,0,1))
    rhs=s.integrate(s.diff(f,r)**2*r*r,(r,0,1))
    eq(lhs,rhs);check(lhs>0);check(ell.subs(r,1)<0)
    # PD014: oriented signed area and a separate direct vertical-edge evaluation.
    eq(2*(2-1),2)
    eq((2**3-0**3)-(4**3-3**3),-29)
    eq(s.integrate(3*x*x,(x,0,2))-s.integrate(3*x*x,(x,3,4)),-29)
    # PD015: curl product identity for generic differentiable probe functions and directed rectangle data.
    U=s.Function('U')(x,y,z); Vv=s.Function('V')(x,y,z)
    for part in curl(U*grad(Vv))-grad(U).cross(grad(Vv)):
        eq(part,0)
    eq(s.integrate(2*x,(x,1,2)),4-1)
    # PD017: radial divergence formula and punctured-ball obstruction.
    B=s.Function('B')(x,y,z)
    eq(div(B*X),3*B+X.dot(grad(B)))
    eq(div(X/(X.dot(X)**Q(3,2))),0)
    eq(s.diff(r**3*(r**(-3)),r),0)
    # PD019: weighted Green identity and explicit area-moment example.
    P=s.Function('P')(x,y); R=s.Function('Q')(x,y)
    rot=s.diff(R,x)-s.diff(P,y)
    eq(s.diff((x-a)*R,x)-s.diff((x-a)*P,y),R+(x-a)*rot)
    diskQ=2*pi*s.integrate((r*r-1)*r,(r,0,1))
    moment=s.integrate(2*r**3*s.cos(t)**2,(r,0,1),(t,0,2*pi))
    eq(diskQ,-pi/2)
    eq(diskQ,-moment)
verify_round21_ch11_judgments()


print(f'第二十一批另通过 {checks-before_round21} 项；二十一批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十二批：难度、解法与解析复评。本批新增验算与历史数学回归分列。
before_round22=checks

# Round 22, chapter 8: verify new bifurcations and sharp geometric equalities.
def qa96_ch8():
    from sympy import Matrix as V
    R=s.Rational
    x,y,z,m,t=s.symbols('r22g_x r22g_y r22g_z r22g_m r22g_t',real=True)
    triples=[(0,3,{(1,0,-2)}),(2,3,{(1,0,2)}),(-1,3,{(z+2,z+1,z)}),(1,2,set()),(1,1,{(1-y,y,z)})]
    for d,e,ans in triples:
        ss=s.linsolve([x+d*y-1,d*x+y-d,x+d*d*y+(d-1)*z-e],[x,y,z])
        check(set(ss)==ans)
    roots=lambda q:s.solve((1+q)*t*t-4*t+3,t)
    for q in [R(0),R(1,8),R(1,4),R(3,10)]:
        ts=sorted(roots(q));check(len(ts)==2 and ts[0]>0)
        eq(ts[1],3/(2-s.sqrt(1-3*q)))
        eq((1+q)*ts[1]**2-4*ts[1]+3,0)
    check(roots(R(1,3))==[R(3,2)])
    for TT,expected in [(R(2),R(1,4)),(R(5,2),R(3,25)),(R(3),R(0))]:
        eq((1-(2-3/TT)**2)/3,expected);eq(max(roots(expected)),TT)
    for d in [R(1,2),R(3,2),s.sqrt(3)]:
        C=V([0,0,d]);u=V([1,0,0]); P,Q=C+u,C-u
        eq((P-Q).norm(),2);check(P.norm()<=2 and Q.norm()<=2)
    for d in [R(7,4),R(2),R(5,2)]:
        zz=(d*d+3)/(2*d); rr=s.sqrt(4-zz*zz); K=V([0,0,zz])
        P,Q=K+V([rr,0,0]),K-V([rr,0,0]); C=V([0,0,d])
        eq(P.norm(),2);eq((P-C).norm(),1);eq((P-Q).norm(),2*rr);check(0<zz<d)
        # Exact square-distance identities behind the sharp enclosing ball.
        eq((x*x+y*y+(z-zz)**2)-(x*x+y*y+z*z),zz*zz-2*zz*z)
        eq((x*x+y*y+(z-zz)**2)-(x*x+y*y+(z-d)**2),2*(d-zz)*(z-zz)-(d-zz)**2)
    for a,b,c in [(R(1),R(2),R(1)),(R(-1),R(1),R(2)),(R(0),R(2),R(-1))]:
        uu=V([1,0,a]); vv=V([0,1,b]); center=V([b,a,2*a*b+c])
        cosine=uu.dot(vv)/(uu.norm()*vv.norm()); kappa=(a*b+c)*uu.norm()*vv.norm()
        pp=V([b+1,a+a*b+c,(b+1)*(a+a*b+c)])
        cut=pp-center;eq(pp[2],a*pp[0]+b*pp[1]+c)
        U=uu/uu.norm(); V0=vv/vv.norm()
        E1=(U+V0)/s.sqrt(2*(1+cosine)); E2=(U-V0)/s.sqrt(2*(1-cosine))
        eq(E1.dot(E2),0)
        eq(cut.dot(E1)**2/(2*(1+cosine))-cut.dot(E2)**2/(2*(1-cosine)),kappa)
        aa=s.simplify(2*s.Abs(kappa)*(1+cosine*s.sign(kappa)))
        focus=2*s.sqrt(s.Abs(kappa))*(E1 if kappa>0 else E2)
        diff=s.simplify((cut-focus).norm()-(cut+focus).norm())
        eq(diff**2,4*aa)
    for a in [R(3,16),R(1,16),R(9,16)]:
        vv=s.sqrt(a/6); P=V([-2*vv,vv,a]); N=V([-4*vv,4*vv,-1]); N2=V([4*vv,-4*vv,-1])
        eq(N.dot(P),a);eq(N.dot(V([1,1,0])),0)
        eq(s.Abs(N.dot(N2))/(N.norm()*N2.norm()),0 if a==R(3,16) else R(1,2))
    for la in [R(1,2),R(4,3),R(2),R(7,2)]:
        r=min(la,(4-la)/2); ss=la-r; U=min(r,(12-3*la-r)/5)
        check(U>0);eq(U,r)
        if la>=R(4,3):eq(r,(12-3*la-r)/5)
        else:check(r<(12-3*la-r)/5)
        end=V([U,ss+U,r-U]);check(min(end)>=0)
        check(end[0]/2+end[1]/4+end[2]/3<=1)
        for sample in [0,r/2,la,(la+r)/2]:
            check(min(sample,(12-3*la-sample)/5)<=U)
    for d,r in [(R(0),R(1)),(R(1,2),R(2)),(R(1),R(1)),(R(2),R(2)),(R(3),R(3))]:
        for sy,sz in [(1,1),(-1,1),(1,-1),(-1,-1)]:
            yy=sy*s.sqrt(r*r-d*d);zz=sz*s.sqrt((r-1)*(3-r))
            eq((d*d+yy*yy+zz*zz+3)**2,16*(d*d+yy*yy))
    eq(s.limit(s.sqrt((3-s.sqrt(1+y*y))/(s.sqrt(1+y*y)+1)),y,0),1)
    # Assorted objective keys and exact boundary/ratio tests for the explanations.
    lookup={}
    for row in bank:
        if len(row)==8:lookup[row[0]]=row[6]
        elif len(row)==7 and row[0]=='8':lookup['8-'+row[1]+'001']=row[5]
    for id0,a0 in [('8-XZ003','C'),('8-XZ007','B'),('8-XZ001','B'),('8-XZ004','D'),('8-PD001','错误。'),('8-XZ008','C'),('8-PD007','错误。'),('8-XZ016','D')]:
        check(lookup[id0]==a0)
    P=V([1/s.sqrt(2),0,-1/s.sqrt(2)])
    eq(P.norm(),1)
    for xv,expected in [(R(0),1),(R(2),2),(R(5,2),2),(R(3),2),(R(4),1)]:
        zz=(xv-2)/2
        check(int(bool(0<=xv/3<=1))+int(bool(0<=zz<=1))==expected)
    for hh,kk in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        P=V([hh*s.sqrt(5),2*kk,0]); norm2=P.norm()**2
        check([s.simplify(norm2-P[i]**2) for i in [2,0,1]]==[9,4,5])
qa96_ch8()


# Round 22 chapter 9: realistic boundary cases and independent checks of expanded proofs.
def chapter9_round22():
    import sympy as sp
    R=sp.Rational
    x,y,z,t,h,k,a,b,c,p,q,u,v,s0=sp.symbols('x y z t h k a b c p q u v s_0',real=True)
    rho=sp.symbols('rho',positive=True)
    V=lambda *z1:sp.Matrix(z1)
    # TK004: quadratic radial problem, equality cases and the first/second derivative transition.
    obj=t+(t-rho)**2/2
    eq(sp.solve(obj.diff(t),t)[0],rho-1)
    eq(obj-obj.subs(t,0),t*(1-rho)+t*t/2)
    eq(obj.subs(t,rho-1),rho-R(1,2))
    A=rho*rho/2; B=rho-R(1,2)
    eq(A.subs(rho,1),B.subs(rho,1))
    eq(A.diff(rho).subs(rho,1),B.diff(rho).subs(rho,1))
    eq(A.diff(rho,2)-B.diff(rho,2),1)
    # TK022: independent coefficient comparison and all qualitative signs.
    U=x*x+a*x*y+y*y
    pol=sp.Poly(sp.expand(U**3/3),x,y)
    A=sp.factor(36*pol.coeff_monomial(x**3*y**3))
    B=sp.factor(48*pol.coeff_monomial(x**4*y**2))
    eq(A,12*(a**3+6*a));eq(B,48*(1+a*a))
    eq(A-B,12*(a-2)*((a-1)**2+1))
    eq(U.subs(a,2),(x+y)**2);eq(U.subs(y,-x),(2-a)*x*x)
    # PD012: four-point midpoint estimate and preserving a limiting rational-direction chord.
    G=a*x*x+b*x*y+c*y*y+p*x+q*y+s0
    corners=sum(G.subs({x:x+sx*h,y:y+sy*k},simultaneous=True) for sx in (-1,1) for sy in (-1,1))
    eq(corners-4*G,4*a*h*h+4*c*k*k)
    g=x*x+x*y+y*y
    PA=V(1,-2); PB=V(2,1); PC=(1-t)*PA+t*PB
    g1=lambda vv:g.subs({x:vv[0],y:vv[1]})
    eq((1-t)*g1(PA)+t*g1(PB)-g1(PC),13*t*(1-t))
    # PD017: actual periodic example and normal orthogonality without using a winding theorem.
    er=V(sp.cos(t),sp.sin(t)); et=V(-sp.sin(t),sp.cos(t)); rr=2+sp.sin(t)
    tangent=(rr*er).diff(t); normal=rr*er-rr.diff(t)*et
    eq(tangent.dot(normal),0)
    eq(normal.dot(er),rr)
    phase=t-sp.atan(rr.diff(t)/rr)
    eq(phase.subs(t,2*sp.pi)-phase.subs(t,0),2*sp.pi)
    # PD015: first and second coefficients of the directional restriction; nonunique minima witness.
    f=x*x+3*y*y
    eq(f.subs({x:x+t*u,y:y+t*v},simultaneous=True)-f,
       2*t*(x*u+3*y*v)+t*t*(u*u+3*v*v))
    eq((x**4).subs({x:0,y:0}),(x**4).subs({x:0,y:7}))
    eq((x**4).diff(x,2).subs(x,0),0)
    # JS003: evaluate all four candidate minima and explicit optimality gradients.
    f=(x-a)**2+2*(y-1)**2
    for xx,yy,W in [(0,1,a*a),(a,1,0),((a+2)/3,(4-a)/3,R(2,3)*(a-1)**2),(2,0,(a-2)**2+2)]:
        P={x:xx,y:yy}
        eq(f.subs(P),W)
        eq(f.subs({x:xx+h,y:yy+k})-f.subs(P),
           f.diff(x).subs(P)*h+f.diff(y).subs(P)*k+h*h+2*k*k)
    P={x:(a+2)/3,y:(4-a)/3}
    eq(f.diff(x).subs(P),-R(4,3)*(a-1));eq(f.diff(y).subs(P),-R(4,3)*(a-1))
    eq(f.subs({x:2,y:0})-f.subs({x:0,y:0}),4*(1-a))
    eq(f.subs({x:0,y:2}),f.subs({x:0,y:0}))
    for xv,yv in [(0,0),(0,2),(2,0)]:eq(f.subs({x:xv,y:yv,a:1}),3)
    # JS008: both exactly attainable section bounds, their endpoint values and the flat case.
    f=x+y+a*x*y
    eq(f.subs({x:2,y:p/2}),2+(a+R(1,2))*p)
    eq(f.subs({x:sp.sqrt(p),y:sp.sqrt(p)}),2*sp.sqrt(p)+a*p)
    eq(f.subs({x:2,y:p/2,a:-R(1,2)}),2)
    eq(f.subs({x:0,y:0,a:-2}),f.subs({x:1,y:1,a:-2}))
    eq((2-x)*(2-y),4-2*(x+y)+x*y)
    # XZ008: derive the support vector, confirm feasibility and verify the sharp onset constant.
    tx=sp.sqrt(5)*a/(2*sp.sqrt(1+a*a))-R(1,2)
    xx=sp.sqrt(5)/(2*sp.sqrt(1+a*a))
    eq(xx*xx+tx+tx*tx,1)
    eq(xx+a*tx,(sp.sqrt(5*(a*a+1))-a)/2)
    eq(tx.subs(a,R(1,2)),0)
    eq(tx.diff(a).subs(a,R(1,2)),R(4,5))
    eq(sp.limit(4*tx/(a-R(1,2)),a,R(1,2)),R(16,5))
    # PD019: exact rank and density counterexample of the positive-semidefinite family.
    f=y*y/(1-x)+y*y/(1+x);H=sp.hessian(f,(x,y));w=V(h,k)
    eq(w.dot(H*w),2*((1-x)*k+y*h)**2/(1-x)**3+2*((1+x)*k-y*h)**2/(1+x)**3)
    eq(H.det(),16*y*y/(1-x*x)**3)
    eq(f.diff(x).subs(y,0),0);eq(f.diff(y).subs(y,0),0)
    # XZ022: exact fourth-order sign and coincident first slopes.
    F=sp.log(1+x*x)-x*x
    eq(sp.limit(F/x**4,x,0),-R(1,2))
    eq((sp.log(1+x*x)).diff(x).subs(x,0),0)
    eq((-x*x).diff(x,2).subs(x,0),-2)
    # PD011: square of the normalized Hessian, determinant, and the separated Rolle points.
    f=sp.exp(x)*sp.cos(y)-x;H=sp.hessian(f,(x,y))
    for item,goal in zip((H*sp.exp(-x))**2,sp.eye(2)):eq(item,goal)
    eq(H.det(),-sp.exp(2*x))
    eq(f.diff(x,y).subs({x:0,y:sp.pi}),0)
    eq(f.diff(y,2).subs({x:0,y:sp.pi/2}),0)
    check(f.diff(y,2).subs({x:0,y:sp.pi})!=0)
    # TK021: probe monomials for the designed coefficient triple.
    for G,target in [(u*u,6),(u*v,0),(v*v,6)]:
        f=G.subs({u:x,v:3*(y-R(2,3)*x)/sp.sqrt(11)})
        eq(3*f.diff(x,2)+4*f.diff(x,y)+5*f.diff(y,2),target)
    # JS004: all four explicit points satisfy both constraints and the respective exact extrema.
    for sg in (-1,1):
        for e in (-1,1):
            P={x:sg/sp.sqrt(2),y:-sg/sp.sqrt(2),z:e*sg}
            eq((x+y).subs(P),0);eq((x*x+y*y+z*z).subs(P),2)
            eq((x*z).subs(P),e/sp.sqrt(2))
    # TK005: independent root labels and exact branch determinant, away from discriminant zero.
    delta=(x+y)**2-4*(x-y)
    U=(x+y+sp.sqrt(delta))/2;W=(x+y-sp.sqrt(delta))/2
    eq(U+W,x+y);eq(U*W,x-y)
    eq(sp.Matrix([U,W]).jacobian((x,y)).det(),-2/sp.sqrt(delta))
    eq(U.subs({x:1,y:1}),2);eq(W.subs({x:1,y:1}),0)
    # JS010: verify the recovered polynomial against the original combination and both initial traces.
    p=(x+y)/2;q=(x-y)/2
    F=p**3+p*q+2*p*q*q
    eq(F.diff(x,2)-2*F.diff(x,y)+F.diff(y,2),2*(x+y))
    eq(F.subs({x:t,y:t}),t**3)
    eq((F.diff(x)-F.diff(y)).subs({x:t,y:t}),t)
    # JS018: nonconstant even correction is invisible on both traces and mixed derivatives.
    E=t**6+3*t*t
    F=sp.exp(x+y)+sp.cos(x-y)+x*x+x-y+E.subs(t,y)-E.subs(t,x)
    eq(F.diff(x,y),sp.exp(x+y)+sp.cos(x-y))
    eq(F.subs({x:t,y:t}),sp.exp(2*t)+1+t*t)
    eq(F.subs({x:t,y:-t}),1+sp.cos(2*t)+t*t+2*t)
    keyed={r[0]:r[6] for r in bank if len(r)==8}
    for ident,key in {'9-PD012':'正确。','9-PD015':'正确。','9-PD017':'正确。','9-XZ008':'B','9-PD011':'错误。','9-PD019':'正确。','9-XZ022':'C'}.items():
        check(keyed[ident]==key)
chapter9_round22()


def round22_ch10():
    import math
    import sympy as S
    q=S.Rational
    x,y,z,t,u,v,a,b,c=S.symbols('x y z t u v a b c',real=True)
    r=S.symbols('r',positive=True)
    ep=S.symbols('ep',positive=True)
    # TK002: signed mass by direct Cartesian integration in the two order regimes.
    low=S.integrate(S.integrate(u,(u,-t*v,1)),(v,-1,1))
    high=S.integrate(S.integrate(u,(v,-u/t,1)),(u,-1,1))
    eq(low,1-t*t/3);eq(high,2/(3*t))
    eq(low.subs(t,1),high.subs(t,1))
    eq(S.diff(low,t).subs(t,1),S.diff(high,t).subs(t,1))
    check(S.diff(low,t,2).subs(t,1)!=S.diff(high,t,2).subs(t,1))
    # TK005: original case and second genuinely singular but finite model.
    eq(S.integrate(S.integrate(t*t/2,(t,-r,r)),(r,0,2)),q(4,3))
    eq(S.integrate(S.integrate(t**(-q(1,2)),(t,0,r))/S.sqrt(r),(r,0,2)),4)
    check(S.integrate(1/r,(r,0,1))==S.oo)
    # XZ006: finite cap variance and thin cap variance, both from exact integrals.
    moments=[S.integrate(z**n*(1-z*z),(z,q(1,2),1)) for n in [0,1,2]]
    eq(moments[2]/moments[0]-(moments[1]/moments[0])**2,q(23,1600))
    exact=[S.integrate(t**n*t*(2-ep*t),(t,0,1)) for n in [0,1,2]]
    eq(S.limit(exact[2]/exact[0]-(exact[1]/exact[0])**2,ep,0,dir='+'),q(1,18))
    # JS004: real angular tangent substitution and exact piecewise circle integral.
    K=S.integrate(2/((1-q(1,3))**2+(1+q(1,3))**2*v*v),(v,-S.oo,S.oo))
    eq(K,2*S.pi/(1-q(1,3)**2))
    aa=S.symbols('aa',positive=True)
    Ua=2*S.pi*(S.integrate(r*S.log(aa),(r,0,aa))+S.integrate(r*S.log(r),(r,aa,1)))
    eq(Ua,S.pi*(aa*aa-1)/2)
    Ub=2*S.pi*S.integrate(r*S.log(aa),(r,0,1))
    eq(S.diff(Ua,aa).subs(aa,1),S.diff(Ub,aa).subs(aa,1))
    check(S.diff(Ua,aa,2).subs(aa,1)!=S.diff(Ub,aa,2).subs(aa,1))
    eq(S.limit(S.integrate(-r*S.log(r),(r,0,ep)),ep,0,dir='+'),0)
    # JS003: exact layers independently recover a=1 and the final relative error.
    V1=S.integrate(1-z*z/2,(z,0,1))
    N1=S.integrate(z*(1-z*z/2),(z,0,1))
    eq(V1,q(5,6));eq(N1/V1,q(9,20))
    cutV=S.integrate((2-z)**2/2,(z,2-ep,2))
    cutM=S.integrate(z*(2-z)**2/2,(z,2-ep,2))
    eq(S.limit((cutM-q(7,12)*cutV)/((1-cutV)*ep**3),ep,0,dir='+'),q(17,72))
    # ZM003: actual Cartesian moments on the reference triangle and inverse on an asymmetric density.
    m=lambda f:S.integrate(S.integrate(f,(x,0,1-y)),(y,0,1))
    l0,l1,l2=1-x-y,x,y
    for l in (l0,l1,l2):
        eq(m(l),q(1,6));eq(m(l*l),q(1,12))
    for l,w in [(l0,l1),(l1,l2),(l0,l2)]:
        eq(m(l*w),q(1,24))
    rho=l0+2*l1+4*l2
    M=m(rho)
    for n,l in enumerate([l0,l1,l2]):
        pi=m(l*rho)/M
        eq(6*M*(4*pi-1),[1,2,4][n])
    # XZ010: exact three mean-square errors in original coordinates.
    L0=-q(1,20)+(x+y)/5
    e0=2*m((x*y-L0)**2)
    ep0=2*m((x*y-(x+y)/4)**2)
    em0=2*m(x*x*y*y)
    eq(e0,q(7,3600))
    eq(ep0/e0,q(65,14));eq(em0/e0,q(40,7))
    # XZ017: inverse angular value and two-term asymptotic.
    check(abs(float(S.atan(1/(1+S.sqrt(2)))-S.pi/8))<1e-14)
    eq(S.limit((4-4*S.atan(ep)/ep)/ep**2,ep,0,dir='+'),q(4,3))
    # ZM002: the real affine-by-scale determinant and special median values.
    G=S.Matrix([r*u,r*v,r*(1-u-v)])
    eq(G.jacobian([r,u,v]).det(),r*r)
    k=1-1/S.sqrt(2)
    eq(2*k-k*k,q(1,2))
    # XZ003: direct horizontal slices verify the inverse claim.
    inv=S.pi*(S.integrate(3*z*z*(1+z),(z,0,q(1,2)))+S.integrate((1-z*z)*(1+z),(z,q(1,2),1)))
    eq(inv/(4*S.pi/3),q(25,64))
    # ZM004: unit ball balance exact derivative at lambda=0, c=0.
    F=S.integrate((1+t*z)*(1-z*z),(z,-1,c))-q(2,3)
    eq((-S.diff(F,t)/S.diff(F,c)).subs({t:0,c:0}),q(1,4))
    # JS005: original skewed vertical sections, independent of y,w symmetry.
    h=S.symbols('h',positive=True)
    zz=S.integrate(S.integrate(z*z,(z,-h-t*y,h-t*y)),(y,-h,h))
    zy=S.integrate(S.integrate(z*y,(z,-h-t*y,h-t*y)),(y,-h,h))
    eq(zz,4*h**4*(1+t*t)/3);eq(zy,-4*t*h**4/3)
    eq(S.integrate(zz.subs(h,S.sqrt(1-x*x)),(x,-1,1)),64*(1+t*t)/45)
    # ZM005: recover the nonmonotone original radial function exactly.
    av=2*S.integrate(t*(3*t/2-t*t),(t,0,r))/r**2
    eq(av,r-r*r/2)
    eq(av+r*S.diff(av,r)/2,3*r/2-r*r)
    # JS006: independent original radial density check, and exact weighted height variance.
    mass=2*S.pi*S.integrate(r*S.integrate(S.exp(z/2),(z,0,-2*S.log(r))),(r,0,1))
    eq(mass,2*S.pi)
    eh=lambda n:S.integrate(z**n*S.exp(-r*z),(z,0,S.oo))
    eq(eh(2)/eh(0)-(eh(1)/eh(0))**2,1/r**2)
    # XZ014: Cartesian calculation over the two actual active lower boundaries.
    cc=q(3,4)+1/S.sqrt(32)
    actual=S.integrate((2*x-q(3,2))**2,(x,q(3,4),cc))+S.integrate((x-q(17,32)/x)**2,(x,cc,1))
    eq(actual,q(61,3072))
round22_ch10()


# Round 22 / chapter 11: symbolic and independent geometric checks.
def check_round22_ch11():
    import sympy as s
    from itertools import permutations
    Q=s.Rational
    pi=s.pi
    x,y,z,t,u,v,w,a,b,c,r,h,p,q,k,l=s.symbols('x y z t u v w a b c r h p q k l',real=True)
    coords=(x,y,z); X=s.Matrix(coords)
    def grad(f):return s.Matrix([s.diff(f,j) for j in coords])
    def div(F):return sum(s.diff(F[i],q) for i,q in enumerate(coords))
    def curl(F):return s.Matrix([F[2].diff(y)-F[1].diff(z),F[0].diff(z)-F[2].diff(x),F[1].diff(x)-F[0].diff(y)])
    # PD016: gradients, side trace, zero disk average, and nonzero local divergence.
    P=z+Q(1,2)*z*(1-z)*((1-x*x-y*y)**2-Q(1,3))
    G=grad(P)
    eq(s.expand(G.dot(s.Matrix([x,y,0]))).subs(y*y,1-x*x),0)
    eq(2*pi*s.integrate(((1-r*r)**2-Q(1,3))*r,(r,0,1)),0)
    eq(div(G).subs({x:0,y:0,z:Q(1,2)}),-Q(5,3))
    for K in curl(G):eq(K,0)
    # XZ007: construct a compatible quadratic field independently; check its direct circle integral.
    C=s.Matrix([y+z,x+z,x+y]);F=C.cross(X)/3
    for K in curl(F)-C:eq(K,0)
    eq(div(C),0)
    origin=s.Matrix([1,1,1])
    e1=s.Matrix([1,-1,0])/s.sqrt(2); e2=s.Matrix([1,1,-2])/s.sqrt(6)
    circ=origin+s.cos(t)*e1+s.sin(t)*e2
    work=F.subs(dict(zip(coords,circ)),simultaneous=True).dot(circ.diff(t))
    eq(s.integrate(s.trigsimp(work),(t,0,2*pi)),2*s.sqrt(3)*pi)
    # XZ013: pullback, mean, and exact positive sequence gap.
    eq(s.integrate((u+a)**2,(u,0,1)),Q(1,12)+(a+Q(1,2))**2)
    n=s.symbols('nn',integer=True,positive=True)
    m=1-1/(2*n+1); phi2=1-2/(2*n+1)+1/(4*n+1)
    gap=(phi2-m*m)/(4*m*m)
    eq(gap,(1/(4*n+1)-1/(2*n+1)**2)/(4*m*m))
    eq(s.limit(gap,n,s.oo),0)
    # PD021: mixed product identity for arbitrary three anchors plus planar missing direction.
    A=s.Matrix(s.symbols('a0:3'));B=s.Matrix(s.symbols('b0:3'));C=s.Matrix(s.symbols('c0:3'))
    eq(s.Matrix.hstack(X-A,X-B,X-C).det(),(X-A).dot((B-A).cross(C-A)))
    eq(s.Matrix([0,0,1]).dot(s.Matrix([u,v,0])),0)
    # TK020: enumerate all six paths exactly and verify entire intervals by endpoint and slope checks.
    perms=list(permutations((1,2,3)))
    W={}
    for p0,q0,r0 in perms:
        W[p0,q0,r0]=s.integrate(p0*(t**(p0+2*q0-1)+l*t**(p0+2*r0-1)),(t,0,1))
        eq(W[p0,q0,r0],Q(p0,p0+2*q0)+l*Q(p0,p0+2*r0))
    ties=[Q(-14,5),Q(-14,25),Q(1)]
    order=[(1,2,3),(2,1,3),(3,1,2),(3,2,1)]
    for j,tt in enumerate(ties):
        vals={K:W[K].subs(l,tt) for K in perms}
        check({K for K in perms if vals[K]==max(vals.values())}=={order[j],order[j+1]})
    check(all(W[order[0]].diff(l)<=W[K].diff(l) for K in perms))
    check(all(W[order[-1]].diff(l)>=W[K].diff(l) for K in perms))
    # JS012: both jump differences and the exact positive algebraic root.
    E=lambda z:z**3-z
    eq(E(a-1)-E(a+1),-6*a*a)
    eq((-l*z).subs(z,-s.sqrt(1-a*a))-(-l*z).subs(z,s.sqrt(1-a*a)),2*l*s.sqrt(1-a*a))
    ll=s.symbols('lam22',positive=True)
    w0=ll*(s.sqrt(ll*ll+36)-ll)/18
    eq(9*w0*w0+ll*ll*w0-ll*ll,0)
    eq(w0,2*ll/(s.sqrt(ll*ll+36)+ll))
    # XZ004: integrate the moving corner and check complements by an independent diagonal split.
    f=s.integrate(s.integrate((u*u-v*v)/2,(v,b,u)),(u,b,1))
    eq(f,(1-b)**3*(1+b)/12)
    eq(s.integrate(s.integrate((u*u-v*v)/2,(v,-u,u)),(u,0,1)),Q(1,6))
    # JS003: rotate the normal, with independent heights and boundary parameter thresholds.
    gamma=3*c*c-1
    ph=2*pi*s.integrate(c*c-gamma*t*t,(t,h,1))
    eq(ph,2*pi*(1-h)*(1-gamma*(h+h*h))/3)
    eq(ph.subs(c,1),2*pi*(Q(1,3)-h+2*h**3/3))
    eq(ph.subs({c:s.sqrt(2)/2,h:1}),0)
    # ZM005: independent direct face computation for the cited anisotropic polynomial.
    F1=x**3+x*y*y
    flux=s.integrate(F1.subs(x,p*h)-F1.subs(x,-p*h),(y,-q*h,q*h),(z,-r*h,r*h))
    mean=s.cancel(flux/(8*p*q*r*h**3))
    eq(mean,h*h*(p*p+q*q/3))
    eq((4*mean.subs(h,h/2)-mean)/3,0)
    # JS005: direct nonplanar-in-coordinate ellipse boundary line integral.
    RR=2+a*a/4
    XX=s.sqrt(RR)*s.cos(t)-a/2;YY=s.sqrt(RR/2)*s.sin(t)
    circ_work=-YY*XX.diff(t)+XX*(1+a*XX)*YY.diff(t)
    eq(s.integrate(s.expand(circ_work),(t,0,2*pi)),pi*RR*(2-a*a)/s.sqrt(2))
    eq((1-a*a/2)**2-a*a*RR,1-3*a*a)
    # XZ008: actual inner circle polynomial line integral.
    XX=Q(1,4)+Q(1,8)*s.cos(t);YY=Q(1,4)+Q(1,8)*s.sin(t)
    eq(s.integrate((-YY**3*XX.diff(t)+XX**3*YY.diff(t))/3,(t,0,2*pi)),17*pi/8192)
    # XZ010: actual finite power sums instead of tagged midpoint limits.
    N,K=s.symbols('nn kk',positive=True,integer=True)
    hh=(K**3-(K-1)**3)/N**3
    eq(s.limit(Q(2,3)*N*N*s.summation(s.expand(hh**3),(K,1,N)),N,s.oo),Q(18,7))
    eq(s.limit(N*s.summation(s.expand(hh**2),(K,1,N)),N,s.oo),Q(9,5))
    # TK021: upper truncated density and independent three-dimensional octant computation.
    dens=Q(1,16)*pi*(1+6*z*z-7*z**4)
    total=pi/2*s.integrate(r**4,(r,0,1))
    eq(total,pi/10)
    eq(s.integrate(dens,(z,0,Q(1,2)))/total,Q(113,256))
    # ZM012: independently check the radial formula for a skew linear field.
    F=s.Matrix([-2*y,x,1])
    U=s.integrate(F.subs({x:t*x,y:t*y,z:t*z},simultaneous=True).dot(X),(t,0,1))
    for K in grad(U)-F-X.cross(curl(F))/2:eq(K,0)
    # JS006: direct side flux and double-edge cancellation.
    G=s.Matrix([-y*z,x*z,0]); R=s.Matrix([s.cos(t),s.sin(t),s.cos(t)+h])
    N=R.diff(t).cross(R.diff(h))
    direct=curl(G).subs(dict(zip(coords,R)),simultaneous=True).dot(N)
    eq(s.integrate(s.trigsimp(direct),(h,0,2),(t,0,2*pi)),-4*pi)
    # ZM014: Gauss alternative is valid, since the radial inverse-square field has zero divergence away from 0.
    eq(div(X/(X.dot(X)**Q(3,2))),0)
check_round22_ch11()


# Round 22 chapter 12: higher-order expansions, sharp cases, and independent finite checks.
def check_r22_c12():
    from fractions import Fraction as F
    from math import cos, exp, fsum, pi, sqrt
    import mpmath as mp
    mp0=mp.mp.clone(); mp0.dps=40
    x=s.symbols('x_r22_c12',real=True)
    Q=s.Rational
    # XZ011: coefficient extraction from the unexpanded phase and two selected parameter branches.
    d,e=s.symbols('d_r22_c12 e_r22_c12',real=True)
    h=d*x/(s.sqrt(1+d*x*x)+1)
    B=-s.pi*d*d/8-s.pi**3*d**3/48
    phase=s.series(s.sin(s.pi*h),x,0,5).removeO().expand()
    eq(phase.coeff(x,1),s.pi*d/2);eq(phase.coeff(x,2),0);eq(phase.coeff(x,3),B);eq(phase.coeff(x,4),0)
    for m in (mp0.mpf('25.5'),mp0.mpf('75.5'),mp0.mpf('400.5')):
        dd=mp0.mpf('1.25')
        hh=dd/(mp0.sqrt(m*m+dd)+m)
        BB=-mp0.pi*dd**2/8-mp0.pi**3*dd**3/48
        good=-m*mp0.sin(mp0.pi*hh)+mp0.pi*dd/2+BB/m**2
        check(abs(m**4*good)<10)
        bad=-(m+1)*mp0.sin(mp0.pi*hh)+mp0.pi*dd/2+BB/m**2
        check(abs(m*bad+mp0.pi*dd/2)<.05)
    # XZ012: independent finite-partial-sum identity, and two explicit witness families.
    for b in ([F(5),F(4),F(2),F(1)],[F(2),F(2),F(1),F(0)]):
        for w in ([0,6,0,4],[0,0,1,7],[1,2,3,4]):
            W=[sum(w[:n]) for n in range(1,len(w)+1)]
            check(sum(a*v for a,v in zip(w,b))==W[-1]*b[-1]+sum(W[k]*(b[k]-b[k+1]) for k in range(len(b)-1)))
    for k in (1,2,4,6):
        N=2**(k+1);U=N*(N+1)//2
        W_hi=N*(N+1)*(2*N+1)//6
        check(W_hi>=2**k*U and F(N,U)<F(1,2**k))
    Ns=[2,5,8];cs=[F(1,5),F(1,10),F(1,100)]
    b=[sum(c for c,M in zip(cs,Ns) if k<=M) for k in range(1,9)]
    check(sum(k*v for k,v in enumerate(b,1))==sum(c*F(M*(M+1),2) for c,M in zip(cs,Ns)))
    # PD012: critical p allocations, strict reflection inequality, and exact endpoint integral.
    eq(s.integrate(1/s.sqrt(x*(1-x)),(x,0,1)),s.pi)
    for t in (mp0.mpf('.15'),mp0.mpf('.31'),mp0.mpf('.9')):
        for p in (mp0.mpf('0.24'),mp0.mpf('0.38'),mp0.mpf('0.74')):
            g=lambda y:y**(-p)*(1-y)**(p-1)
            check((g(t)+g(1-t))/2>1/mp0.sqrt(t*(1-t)))
    for p in (mp0.mpf('.33'),mp0.mpf('.50'),mp0.mpf('.67')):
        m=1200
        value=mp0.fsum((j/m)**(-p)*(1-j/m)**(p-1) for j in range(1,m))/m
        check(abs(value-mp0.beta(1-p,p))<.5)
    # TK014: coefficient normalization, global defect bound, and its sharp local scale.
    A=x*x*(2*s.pi-x)**2/48
    eq(A.diff(x,2),s.pi**2/6-s.pi*x/2+x*x/4)
    eq(A.subs(x,0),0);eq(A.diff(x).subs(x,0),0)
    D=s.pi**2*(1-s.cos(x))/6-A
    eq(s.limit(D/x**3,x,0,dir='+'),s.pi/12)
    for t in (.15,.5,1.,2.,pi):
        w=float(D.subs(x,t))
        check(0<w<pi*t**3/12)
    # XZ015: factor identity and four endpoint regimes, then retained coefficients.
    r=(s.sqrt(5)-1)/2; R=1/r
    eq((1-x/r)*(1+x/R),1-x-x*x)
    eq((1-x-x*x)*(1+x-x*x),(1-x*x/r**2)*(1-x*x/R**2))
    A=s.series(-s.log((1-x-x*x)*(1+x-x*x))+s.log(1-x*x/r**2),x,0,9)
    B0=s.series(-s.log(1-x*x/R**2),x,0,9)
    eq(A.removeO(),B0.removeO())
    for u,v,flags in ((1,1,(True,True)),(0,1,(True,False)),(2,2,(False,True)),(0,2,(False,False))):
        check((v-1==0,v-u==0)==flags)
    # ZM004: exact double-difference decomposition for a convergent geometric proxy.
    q=s.symbols('q_r22_c12',real=True)
    eq(1/(1+q),Q(1,2)+(1-q)/4+(1-q)**2/(4*(1+q)))
    for p in (1,2,3):
        f=1/(x**p+s.log(x))
        eq(s.limit(-f.diff(x)*x**(p+1),x,s.oo),p)
        eq(s.limit(f.diff(x,2)*x**(p+2),x,s.oo),p*(p+1))
    for p in (0,-1):
        for xx in (mp0.mpf(1000),mp0.mpf(10000)):
            f=lambda t:1/(t**p+mp0.log(t))
            check(abs((f(xx)-f(xx+1))*xx*mp0.log(xx)**2-1)<.3)
    # JS006: exact coefficient recurrence of H_n^2 and the cancelling integrals.
    HH=[Q(0)]
    for n in range(1,12):
        HH.append(HH[-1]+Q(1,n))
        eq(HH[n]**2-HH[n-1]**2,2*HH[n]/n-Q(1,n*n))
    left=mp0.quad(lambda t:mp0.log1p(-t)**2/t,[0,mp0.mpf('.5'),1])
    right=mp0.quad(lambda t:(mp0.polylog(2,t)-mp0.pi**2/6)/(1-t),[0,mp0.mpf('.5'),1])
    check(abs(left+right)<mp0.mpf('1e-33'))
    eq(s.integrate(x**4,(x,0,1))/25,Q(1,125))
    # TK003 exact weighted moments and two-sided remainder.
    for N in (1,3,9):
        for j in (0,1,2,3):
            eq((N+1)*s.integrate(x**N*(1-x)**j,(x,0,1)),s.factorial(j)/s.prod(N+k for k in range(2,j+2)))
        exact=(N+1)*mp0.quad(lambda y:y**N/(2-y),[0,1])
        main=1-mp0.mpf(1)/(N+2)+mp0.mpf(2)/((N+2)*(N+3))
        check(-mp0.mpf(6)/((N+2)*(N+3)*(N+4))<exact-main<0)
    # ZM003 critical coefficient expansion; XZ004 conditionally convergent product pattern.
    n=s.symbols('n_r22_c12', positive=True)
    for k in (1,2,3,5):
        v=s.prod(n-j for j in range(k))/n**(k+1)
        eq(s.limit(n**2*(v-1/n),n,s.oo),-k*(k-1)//2)
    for k in range(1,8):
        eq((-1)**(2*k)*s.cos(s.pi*k)/(2*k),Q((-1)**k,2*k))
        eq(s.cos((2*k-1)*s.pi/2),0)
    # JS015 periodic coefficient consistency.
    F0=x-1+s.pi*s.exp(-x)/s.sinh(s.pi)
    eq(F0.diff(x)+F0,x)
    eq((F0.subs(x,s.pi)-F0.subs(x,-s.pi)).rewrite(s.exp).simplify(),0)
    for n in (1,2,3,5):
        aa=Q(2*(-1)**n,1+n*n);bb=Q(2*(-1)**(n+1),n*(1+n*n))
        eq(aa+n*bb,0);eq(bb-n*aa,Q(2*(-1)**(n+1),n))
    byid={(r[0]+'-'+r[1]+'001' if len(r)==7 else r[0]):r[-2] for r in bank}
    for i,ans in [('12-XZ011','C'),('12-XZ012','C'),('12-PD012','错误。'),('12-XZ015','A'),('12-XZ004','A')]:
        check(byid[i]==ans)
check_r22_c12()


print(f'第二十二批另通过 {checks-before_round22} 项；二十二批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十三批：难度与解法复评，新增独立数学断言。
before_round23=checks

# Round 23, chapter 8: independently verify sharp cases, reconstruction and explanatory examples.
def qa97_c8():
    from sympy import Matrix as V
    from itertools import product
    R=s.Rational
    x,y,z,t=s.symbols('p23x p23y p23z p23t',real=True)
    O=V([0,0,0])
    coords=[-3,1,7]; weights=[2,3,5]
    obj=lambda d:sum(w*s.Abs(b-d) for b,w in zip(coords,weights))
    eq(obj(1),obj(7));eq(obj(3),obj(1));check(obj(0)>obj(1) and obj(8)>obj(1))
    weights2=[2,4,5]; obj2=lambda d:sum(w*s.Abs(b-d) for b,w in zip(coords,weights2))
    for d in (-4,-3,0,2,7,8):check(obj2(d)>obj2(1))
    check(sum(w for b,w in zip(coords,weights2) if b<1)*2<=sum(weights2))
    check(sum(w for b,w in zip(coords,weights2) if b>1)*2<=sum(weights2))
    for th,eligible in [(s.pi/6,(0,)),(s.pi/4,(0,1)),(s.pi/3,(1,))]:
        c=s.cos(th); k=s.sin(th); target=2*max(c*c,k*k)/(3*s.sqrt(3))
        normals=[V([c,k,0]),V([c,-k,0]),V([0,0,1])]
        for direction in (0,1):
            for sign in (-1,1):
                u=V([0,0,sign/s.sqrt(3)]);u[direction]=s.sqrt(R(2,3))
                ratio=s.Abs(s.prod(u.dot(n) for n in normals))
                check((s.simplify(ratio-target)==0)==(direction in eligible))
        u=V([R(1,3),R(2,3),R(2,3)])
        check(s.Abs(s.prod(u.dot(n) for n in normals))<target)
    # The sphere-axis inference uses the entire circle, not only two opposite rays.
    alpha,beta,ss,cc,dx=s.symbols('p23alp p23bet p23ss p23cc p23dx',real=True)
    poly=s.Poly((alpha*cc+beta*ss*dx)**2,dx)
    eq(poly.coeff_monomial(dx**2),beta**2*ss**2)
    for ss0 in [R(3,5),R(1,2)]:
        cc0=s.sqrt(1-ss0**2); centers=[V([0,0,2]),V([0,0,-3])]
        for angle in [0,s.pi/4,s.pi/2,s.pi]:
            dvec=V([ss0*s.cos(angle),ss0*s.sin(angle),cc0]);eq(dvec.norm(),1)
            for C in centers:eq(C.cross(dvec).norm(),C.norm()*ss0)
    ratio=R(1,2); dvec=V([ratio,0,s.sqrt(1-ratio**2)])
    check(V([3,0,0]).cross(dvec).norm()!=3*ratio)
    # Intersect both horizontal endpoint planes and recover angle from the direction vector.
    for a,b,c,p,q in [(R(2),R(3),R(2),R(-2),R(3,2)),(R(1),R(2),R(1,2),R(2),R(4))]:
        AA=V([p,0,0]); BB=V([0,q,1])
        check((1-c)*AA+c*BB==V([a,b,c]))
        eq((BB-AA).norm()**2,1+p*p+q*q)
    for a,K,count in [(0,0,1),(1,0,0),(1,1,1),(1,2,2),(3,2,0)]:
        check(len(s.solve(t*t+a*a-K*K,t))==count)
    # Boundary candidates for double-restriction path, checked by the equality vectors.
    for a,b in [(R(0),R(1)),(R(2),R(2)),(R(-2),R(0)),(R(1),R(2,3))]:
        uu=s.sqrt(a*a+1); vv=s.sqrt((a-3)**2+4); U=s.sqrt(b*b+1); VV=s.sqrt((b-2)**2+4)
        y0=2*uu/(uu+vv); x0=3*U/(U+VV)
        eq(uu*(2-y0),vv*y0); eq(U*(3-x0),VV*x0)
        px=V([a,max(b,y0),0]); py=V([min(a,x0),b,0])
        A=V([0,0,1]); B=V([3,2,2]); F=lambda P:(P-A).norm()+(P-B).norm()
        f0=min(F(px),F(py));check(f0>=s.sqrt(22))
        for m in (-2,-1,0,1,2):
            check(f0<=F(V([a,b+s.Abs(m),0])) and f0<=F(V([a-s.Abs(m),b,0])))
    # Spheres tangent to \(x+kz=d\): verify the algebra and each contact point independently.
    for slope,d in [(R(0),R(3)),(R(1),R(2)),(R(-2),R(-2)),(R(3,5),R(-3)),(R(2),R(1))]:
        hs=s.solve((d-slope*t)**2-(1+slope*slope)*(4+t*t),t)
        check(len(hs)==(2 if s.Abs(d)>2 else 1 if s.Abs(d)==2 else 0))
        for h in hs:
            center=V([0,0,h]); n=V([1,0,slope]); touch=center+(d-slope*h)*n/(1+slope*slope)
            eq(n.dot(touch),d);eq((touch-center).norm()**2,4+h*h)
            eq((V([0,2,0])-center).norm()**2,4+h*h)
            if s.Abs(d)==2:check(touch.applyfunc(s.simplify)==V([d,0,0]))
    # The equality box has volume and fits; a tilted orthogonal box has nonperpendicular image.
    T=s.diag(R(1,3),R(1,2),1)
    raw=[V([s.sqrt(3),0,0]),V([0,2/s.sqrt(3),0]),V([0,0,1/s.sqrt(3)])]
    eq(8*V.hstack(*raw).det(),16/s.sqrt(3))
    for signs in product((-1,1),repeat=3):eq((sum((T*q*j for q,j in zip(raw,signs)),O)).norm(),1)
    a=V([R(3,5),R(4,5),0]); b=V([-R(4,5),R(3,5),0]);eq(a.dot(b),0);check((T*a).dot(T*b)!=0)
    # Objective keys and selected independent checks on the short explanations.
    keys={}
    for r in bank:
        if len(r)==8:keys[r[0]]=r[6]
        elif len(r)==7 and r[0]=='8':keys['8-'+r[1]+'001']=r[5]
    for i,k in [('8-PD004','正确。'),('8-PD003','错误。'),('8-XZ014','D'),('8-XZ012','A')]:check(keys[i]==k)
    dd=V([1,2,2]); nn=V([2,1,2]); vv=dd-nn*dd.dot(nn)/nn.dot(nn)
    eq(vv.dot(nn),0);eq((dd-vv).norm()/dd.norm(),R(8,9));eq(vv.norm()/dd.norm(),s.sqrt(17)/9)
    for tt in (-2,2):
        at=V([tt,0,0]);bt=V([0,tt*tt,1]);check(bt==V([0,4,1]));check(at!=bt)
    for a in (-1,0,1,2):
        p=t*((a*a-1)*t+2*a); roots=s.solve(p,t)
        check(len(roots)==(1 if a in (-1,0,1) else 2))
qa97_c8()


# Round 23, chapter 9: independently check finite derivatives, branch constants and boundary facts.
def chapter9_round23():
    import sympy as sp
    R=sp.Rational
    x,y,z,t,h,k,a,b,c,d,u,v,p,q,m,n,lam,mu=sp.symbols('x y z t h k a b c d u v p q m n lam mu',real=True)
    x0=sp.symbols('x0',positive=True)
    y0=sp.symbols('y0',positive=True)
    k0=sp.symbols('k0',positive=True)
    V=lambda *c1:sp.Matrix(c1)
    # TK002: independent trace along y=0 and the formula for the second vertical partial.
    zz=sp.log(2/x0)
    eq(x0*sp.exp(zz),2)
    zy=-zz/2
    zyy=zz/2-zz*zz/4
    eq(zy.diff(x0).subs(x0,2),R(1,4))
    eq(zyy.diff(x0).subs(x0,2),-R(1,4))
    Z,D,W=sp.symbols('Z D W', real=True)
    eq(-(W*(-Z/D)**2+2*(-Z/D))/D,Z*(2*D-W*Z)/D**3)
    # TK011: commutator and all coefficient obstructions, checked on the general obtained candidate.
    P=lambda f:x*f.diff(x)+y*f.diff(y)
    Q=lambda f:y*f.diff(x)+f.diff(y)
    probe=sp.sin(x*y)+x**2*y**2+sp.exp(y)
    eq(P(Q(probe))-Q(P(probe)),-probe.diff(y))
    trial=mu*(2-lam)*x+mu*(lam-1)*y*y/2+c
    eq(Q(trial),mu*y)
    eq(P(trial)-lam*trial,mu*(lam-1)*(lam-2)*(x-y*y/2)-lam*c)
    for j in (1,2):
        eq((P(trial)-lam*trial).subs({lam:j,c:0}),0)
    # TK023: parametrize by the positive root instead of manipulating a radical branch.
    T=sp.symbols('T',positive=True)
    cc=T-k0/T
    eq(cc*cc+4*k0,(T+k0/T)**2)
    objective=cc*sp.log(T)-T-k0/T+q*q/2
    eq(objective.diff(T)/cc.diff(T),sp.log(T))
    eq(1/(T*cc.diff(T)),1/(T+k0/T))
    eq(sp.limit(-sp.exp(x),x,-sp.oo),0)
    check(sp.limit(-x-sp.exp(x),x,-sp.oo)==sp.oo)
    check(sp.limit(x-sp.exp(x)+sp.exp(-x),x,-sp.oo)==sp.oo)
    # PD003: a gap can survive smoothness without dense good heights; continuity at the old seam.
    branch=sp.Piecewise((y*y,y<0),(0,True))
    eq(sp.limit(branch,y,0,dir='-'),0)
    eq(sp.limit(2*y,y,0,dir='-'),0)
    eq(branch.subs(y,-1),1)
    # PD013: an explicit positive-discriminant branch agrees with the implicit candidate.
    T=2*x/(1+sp.sqrt(1-4*x*y))
    eq(T-y*T*T,x)
    eq(T.subs(y,0),x)
    den=1-2*y*T
    eq((T.diff(x)*den).subs(y,0),1)
    eq((T.diff(y)*den).subs(y,0),x*x)
    H=lambda X:sp.Matrix([[1,X**2],[X**2,X**4]])
    eq(H(R(1,2)).det(),0)
    for V0 in (H(R(1,2)),H(-R(1,2))):
        check(V0*V(-R(1,4),1)==V(0,0))
    check(H(0)*V(0,1)==V(0,0))
    check(H(0)*V(-R(1,4),1)!=V(0,0))
    # XZ021: exact cone and all critical witness signs.
    X=u*u+a*v*v;Y=u*v
    G=X*X-Y*Y+b*v**6
    eq(X*X-4*a*Y*Y,(u*u-a*v*v)**2)
    eq(G.subs(a,R(1,4)),(u*u-v*v/4)**2+b*v**6)
    eq(G.subs({a:R(1,4),u:v/2}),b*v**6)
    eq(G.subs({a:0,u:v/2}),-R(3,16)*v**4+b*v**6)
    eq(G.subs({a:-1,u:v}),-v**4+b*v**6)
    eq(G.subs(v,0),u**4)
    # PD023: exact two increments for a periodic model, and recover the mixed coefficient.
    A=sp.sin(2*sp.pi*y);B=sp.cos(2*sp.pi*x)
    F=c*x*y+x*A+y*B+sp.sin(2*sp.pi*(x+y))
    Xa=F.subs(x,x+1)-F
    Yb=F.subs(y,y+1)-F
    eq(Xa,c*y+A);eq(Yb,c*x+B)
    eq(Xa.subs(y,y+1)-Xa,c)
    eq(Yb.subs(x,x+1)-Yb,c)
    # XZ006: exact Hessian, inverse with positive y, and a midpoint outside the gradient image.
    f=x*x/(2*y0)+y0**3/6
    G=V(f.diff(x),f.diff(y0))
    H=G.jacobian((x,y0))
    eq(H.det(),1)
    W=V(a,b)
    eq(W.dot(H*W),(a-x*b/y0)**2/y0+y0*b*b)
    eq(G[0].subs(x,p*y0),p)
    eq(G[1].subs(x,p*y0),(y0*y0-p*p)/2)
    for p0 in (2,-2):
        g=G.subs({x:p0*sp.sqrt(2),y0:sp.sqrt(2)})
        eq(g[0],p0);eq(g[1],-1)
    check(2*(-1)+0**2<0)
    # XZ005: exact two constraint branches and the two different critical signs.
    for sg in (-1,1):
        Y=sg*x*x/sp.sqrt(1+x*x)
        eq((1+x*x)*Y*Y,x**4)
        eq(sp.limit((a*x*x+Y+x**4)/x**2,x,0),a+sg)
    eq(sp.limit((x*x-x*x/sp.sqrt(1+x*x)+x**4)/x**4,x,0),R(3,2))
    eq(sp.limit((-x*x+x*x/sp.sqrt(1+x*x)+x**4)/x**4,x,0),R(1,2))
    # PD018: refined dense-direction witness; its quadratic part has one irrational null slope.
    f=(x-sp.sqrt(2)*y)**2-(x+sp.sqrt(2)*y)**4
    w=V(1,R(1,2))
    check(sp.simplify(w.dot(sp.hessian(f,(x,y)).subs({x:0,y:0})*w))>0)
    eq(f.subs(x,sp.sqrt(2)*y),-64*y**4)
    # XZ016: verify the common two-jet and distinct three-jet directly as polynomial coefficients.
    A=R(3,2);c2,c3=sp.symbols('c2 c3')
    G=x**3+y**3-3*x*y
    sol=[]
    for j in (0,1):
        F=sp.Poly(sp.expand((G-j*(x-y)**3).subs({x:A+h,y:A-h+c2*h*h+c3*h**3})),h)
        rr=sp.solve([F.nth(2),F.nth(3)],[c2,c3],dict=True)[0]
        eq(rr[c2],-R(16,3))
        sol.append(rr[c3])
    eq(sol[1]-sol[0],R(32,9))
    # TK012: radial trace keeps the quadratic order in the outer coordinate explicit.
    F=sp.exp(h*h)+sp.cos(h)-sp.log(1+h*h)
    eq(sp.series(F,h,0,5).removeO(),2-h*h/2+R(25,24)*h**4)
    eq(F.diff(h,4).subs(h,0)/12,R(25,12))
    # XZ013: parameterize the optimum by y and differentiate independently using inverse slopes.
    F=2*x*x+4*x*y+3*y*y+y**4+2*x
    X=-(6*y+4*y**3)/4
    eq(F.diff(y).subs(x,X),0)
    D1=F.subs(x,X).diff(y)/X.diff(y)
    D2=sp.simplify(D1.diff(y)/X.diff(y))
    eq(D2,4-16/(6+12*y*y));eq(D2.subs(y,0),R(4,3));eq(sp.limit(D2,y,sp.oo),4)
    # JS005: product-constraint profile and boundary tie computations.
    eq(x*x+x0**0/x**2+2*a*(x+1/x),(x+1/x+a)**2-a*a-2)
    eq((2-a)**2-a*a-2,2-4*a)
    eq((2+a)**2-a*a-2,2+4*a)
    eq((2-a)**2-a*a-2-(-a*a-2),(a-2)**2)
    # ZM004: exact positive shift and nonpositive ray.
    F=sp.exp(x+y)+a*sp.exp(x-y)-2*x
    XX=-sp.log(k0)/2;YY=sp.log(k0)/2
    eq(F.subs({a:k0,x:XX,y:YY}),2+sp.log(k0))
    for v0 in (x,y):eq(F.diff(v0).subs({a:k0,x:XX,y:YY}),0)
    check(sp.limit(F.subs({a:-1,x:t/2,y:-t/2}),t,sp.oo)==-sp.oo)
    # XZ007: uniform threshold, full critical range via a continuous angular parameter, supercritical paths.
    P=sp.symbols('P',positive=True)
    xx=sp.symbols('X',positive=True)
    frac=xx**2*y/(xx**P+y*y)
    eq(frac.subs(y,c*xx**(P/2)),c*xx**(2-P/2)/(c*c+1))
    eq(frac.subs({P:4,y:xx**2}),R(1,2))
    eq(frac.subs({P:4,y:-xx**2}),-R(1,2))
    eq(sp.limit(frac.subs({P:6,y:c*xx**4}),xx,0,dir='+'),c)
    check(sp.limit(frac.subs({P:6,y:xx**3}),xx,0,dir='+')==sp.oo)
    keys={v0[0]:v0[6] for v0 in bank if len(v0)==8}
    for ident,key in {'9-PD003':'错误。','9-PD013':'错误。','9-XZ021':'D','9-PD023':'正确。','9-XZ006':'D','9-XZ005':'B','9-PD018':'错误。','9-XZ016':'B','9-XZ013':'B','9-XZ007':'D'}.items():
        check(keys[ident]==key)
chapter9_round23()


def round23_ch10():
    import sympy as S
    import math
    q=S.Rational
    x,y,z,t,u,v,w,a,b,k=S.symbols('x y z t u v w a b k',real=True)
    e=S.symbols('e',positive=True)
    # TK012: expansion from exact sine, simple-root locations and example coefficients.
    p=S.series(x*x-S.sin(x)**2,x,0,8).removeO()
    eq(p.coeff(x,4),q(1,3));eq(p.coeff(x,6),-q(2,45))
    for lam in [-2,0,3]:
        r0=S.sqrt((3*lam+S.sqrt(9*lam**2+12))/2)
        F=1+lam*u*u-u**4/3
        eq(F.subs(u,r0),0)
        check(float(S.diff(F,u).subs(u,r0))<0)
        eq(2*S.integrate(F,(u,0,r0)),2*r0+2*lam*r0**3/3-2*r0**5/15)
        eq(2*S.integrate(2*u**6/45,(u,0,r0)),4*r0**7/315)
    # XZ012: evaluate moments at the recovered parameter independently by tangent substitution.
    jj=S.integrate(1/(1+v*v/4),(v,0,S.oo))
    kk=S.integrate(1/((1+v*v)*(1+v*v/4)),(v,0,S.oo))
    eq(kk/jj,q(1,3))
    eq(S.limit(S.pi/(2*(1+S.sqrt(e))),e,0,dir='+'),S.pi/2)
    # PD010: reconstruct the designed cumulative perturbation, then evaluate all observed curves.
    P=x*y*(1-x)*(1-y)*(x-y)**2*(x+y-1)**2
    dm=S.diff(P,x,y)
    F=S.integrate(S.integrate(dm,(y,0,b)),(x,0,a))
    eq(F,P.subs({x:a,y:b}))
    for probe in ({a:1},{b:1},{a:t,b:t},{a:t,b:1-t}): eq(F.subs(probe,simultaneous=True),0)
    check(F.subs({a:q(1,5),b:q(1,3)})>0)
    # JS008: exact area of a cylinder-limited disk by CAS antiderivative, then small radius series.
    gap=2*S.integrate(t*S.asin(t),(t,0,x))
    gp=S.series(gap,x,0,6).removeO()
    eq(gp.coeff(x,3),q(2,3));eq(gp.coeff(x,5),q(1,15))
    eq(S.integrate(q(2,3)*(2*u)**q(3,2),(u,0,e))/e**q(5,2),8*S.sqrt(2)/15)
    eq(S.limit((8*S.sqrt(2)/15*e**q(5,2))/(S.pi*(e*e-e**3/3)*S.sqrt(e)),e,0,dir='+'),8*S.sqrt(2)/(15*S.pi))
    # ZM009: reconstruction of an ellipse and a data-dependent axis; strict positivity is measurable.
    mi,ma=S.symbols('mi ma',positive=True)
    prod=(16*mi*ma/S.pi**2)**q(1,4)
    rat=S.sqrt(ma/mi)
    p0=S.sqrt(prod*rat);q0=S.sqrt(prod/rat)
    eq(S.pi*p0*q0**3/4,mi)
    eq(S.pi*p0**3*q0/4,ma)
    If=lambda z:4+S.cos(2*z)+S.sin(2*z)/S.sqrt(3)
    for angle,measure in [(0,5),(S.pi/3,4),(2*S.pi/3,3),(7*S.pi/12,4-2/S.sqrt(3))]:
        eq(If(angle),measure)
    check(4-2/S.sqrt(3)>0)
    # TK018: exact values by integrating the original mapped beta monomials for m=1,2,3.
    for n in [1,2,3]:
        BI=lambda p,q0:S.integrate(S.integrate(u**p*v**q0,(v,0,1-u)),(u,0,1))
        R=BI(2*n-1,2*n-1)*BI(n-1,n-1)/BI(2*n-1,n-1)**2
        eq(R,S.factorial(3*n)**2/(S.factorial(2*n)*S.factorial(4*n)))
    n=S.symbols('n',positive=True)
    step=q(9,16)*(3*n+1)**2*(3*n+2)**2/((2*n+1)**2*(4*n+1)*(4*n+3))
    raw=((3*n+1)*(3*n+2)*(3*n+3))**2/((2*n+1)*(2*n+2)*S.prod(4*n+i for i in [1,2,3,4]))
    eq(step,raw)
    eq(S.limit(step,n,S.oo),q(729,1024))
    # ZM012: direct sample including a bilinear residual, proves attained coefficients.
    F=a*(x-q(1,2))**2/2+b*(y-q(1,2))**2/2+3+2*x-y+7*x*y
    M=S.integrate(S.integrate(F,(x,0,1)),(y,0,1))
    C=F.subs({x:q(1,2),y:q(1,2)})
    V=sum(F.subs({x:i,y:j}) for i in [0,1] for j in [0,1])/4
    eq(M-C,(a+b)/24);eq(V-M,(a+b)/12)
    # PD016: direct original coordinates for both extremal shapes at S=3, p=4.
    Irec=S.integrate(S.integrate(x*x+y*y,(x,-q(3,2),q(3,2))),(y,-q(1,2),q(1,2)))
    sh=S.sqrt(7)*y/3
    Irho=S.integrate(S.integrate(x*x+y*y,(x,sh-1,sh+1)),(y,-q(3,4),q(3,4)))
    eq(Irec,q(5,2));eq(Irho,2)
    # XZ004: compare direct projected z intervals in the original variables.
    vol=2*S.integrate(S.integrate(1-x,(x,u/2,u)),(u,0,1))
    mom=2*S.integrate(S.integrate(u*(1-x)+(1-x)**2/2,(x,u/2,u)),(u,0,1))
    eq(vol,q(1,4));eq(mom/vol,q(7,8))
    # XZ005: second derivative of complement expression and actual cap volume.
    w=1-(3-t)**3/6
    eq(w.subs(t,q(9,4)),q(119,128))
    eq(S.diff(w,t,2).subs(t,q(9,4)),-q(3,4))
    # JS009: verify both moments by direct radial and angular integrations.
    e0=S.integrate(S.cos(t)**3*S.sin(t),(t,0,S.pi/4))
    e1=S.integrate(S.cos(t)**5*S.sin(t),(t,0,S.pi/4))
    eq(16*S.pi*e0/3,S.pi)
    eq(8*S.pi*e1/(16*S.pi*e0/3),q(7,6))
    # XZ015: actual circular-cap inverse and by vertical slices (different trig representation).
    trans=S.Matrix([x/S.sqrt(1+x*x+y*y),y/S.sqrt(1+x*x+y*y)])
    eq(trans.jacobian([x,y]).det(),1/(1+x*x+y*y)**2)
    ar=S.integrate(2*S.sqrt(q(3,4)-x*x),(x,1/S.sqrt(2),S.sqrt(3)/2))
    check(abs(float(ar-q(3,4)*S.acos(S.sqrt(q(2,3)))+1/(2*S.sqrt(2))))<1e-12)
    # JS015: integrate in center-to-edge triangles of the 3-4-5 example.
    for j,expect in [(0,6),(1,2),(2,1)]:
        eq(sum(S.integrate(n*t**j*(1-t),(t,0,1)) for n in [3,4,5]),expect)
    # ZM019: test the normalized affine-label construction and both limiting rays.
    F=1/((1+t)*(2-t))
    eq(F,1/(2+t*(1-t)))
    eq(F.subs(t,0),q(1,2));eq(F.subs(t,q(1,2)),q(4,9))
    check(S.diff(F,t).subs(t,q(1,4))<0)
round23_ch10()


# Round 23 Ch11: independent parametric, moment and endpoint checks.
def check_round23_ch11():
    import sympy as s
    Q=s.Rational
    pi=s.pi
    x,y,z,t,u,v,h,a,b,c,d,r,p,k,l,e,T=s.symbols('x y z t u v h a b c d r p k l e T',real=True)
    coords=(x,y,z);X=s.Matrix(coords)
    def grad(f):return s.Matrix([f.diff(g) for g in coords])
    def div(F):return sum(s.diff(F[i],g) for i,g in enumerate(coords))
    def curl(F):return s.Matrix([F[2].diff(y)-F[1].diff(z),F[0].diff(z)-F[2].diff(x),F[1].diff(x)-F[0].diff(y)])
    # XZ017: exact equal-area bridge correction and independent direct boundary flux for the U-shape.
    dd=c/(1-e/2)
    eq(4*(1-dd)+2*dd*e,4*(1-c))
    phi=lambda x:x**3/3-x/4
    supers=s.integrate(4*(x*x-Q(1,4)),(x,c,1))
    eq(supers,Q(1,3)+c-4*c**3/3)
    # Along the U polygon use its vertical edges; horizontal edges give no work.
    Uflux=4*phi(1)-2*(2-e)*phi(dd)
    eq(s.limit(Uflux,e,0,dir='+'),supers)
    # XZ018: use independently transformed covariance, then verify threshold angles.
    R=s.Matrix([[s.cos(t),-s.sin(t)],[s.sin(t),s.cos(t)]])
    K=R*s.diag(1,Q(1,4))*R.T+s.Matrix([d,d])*s.Matrix([[d,d]])
    I1=s.trigsimp(8*pi*(K[0,0]-K[1,1]))
    I2=s.trigsimp(16*pi*K[0,1])
    eq(I1,6*pi*s.cos(2*t));eq(I2,16*pi*d*d+6*pi*s.sin(2*t))
    eq(I2.subs({d:0,t:pi/6}),3*s.sqrt(3)*pi)
    eq(I2.subs({d:0,t:5*pi/6}),-3*s.sqrt(3)*pi)
    # TK015: direct three line integrals without using exact differentials.
    zz=s.cos(t)+2*s.cos(5*t)+3*s.sin(4*t)
    eq(s.integrate((-s.cos(t)+s.cos(5*t))*zz,(t,0,2*pi)),pi)
    eq(s.integrate(Q(3,2)*(s.cos(t)+s.cos(5*t))*zz,(t,0,2*pi)),9*pi/2)
    eq(s.integrate(s.cos(2*t)**2*zz.diff(t),(t,0,2*pi)),6*pi)
    eq(s.integrate((s.sin(5*t)+s.sin(t))*zz.diff(t)/2,(t,0,2*pi)),-11*pi/2)
    # ZM004: derivative of the matching integrand is strictly positive; check closed forms.
    lam=s.symbols('lambda23',positive=True)
    A=s.sqrt(u*u-lam*lam)
    eq(s.diff(lam/A,lam),u*u/(u*u-lam*lam)**Q(3,2))
    eq(s.diff(lam*s.log(u+A),u),lam/A)
    eq(s.diff((u*A-lam**2*s.log(u+A))/2,u),A)
    eq(s.integrate(s.sqrt(u*u-1),(u,1,2))*2,2*s.sqrt(3)-s.log(2+s.sqrt(3)))
    eq((2*lam*s.log((2+s.sqrt(4-lam*lam))/(1+s.sqrt(1-lam*lam)))).subs(lam,1),2*s.log(2+s.sqrt(3)))
    # PD009: separate periodic factors; quarter-period rectangle detects the nonzero density.
    eq(s.cos(2*pi*(a+1))-s.cos(2*pi*a),0)
    eq(s.cos(s.sqrt(2)*pi*(b+s.sqrt(2)))-s.cos(s.sqrt(2)*pi*b),0)
    eq(s.integrate(s.sin(2*pi*x),(x,0,Q(1,4)))*s.integrate(s.sin(s.sqrt(2)*pi*y),(y,0,s.sqrt(2)/4)),s.sqrt(2)/(4*pi*pi))
    # PD011: boundary positivity and a negative interior example despite spherical flux.
    F=(1+k*x)*X
    eq(div(F),3+4*k*x)
    eq(div(F).subs({k:Q(9,10),x:-Q(9,10)}),-Q(6,25))
    eq(2*pi*s.integrate(r*(1+k*r*t)*r*r,(t,-1,1)),4*pi*r**3)
    # ZM007: verify the eliminating differential operator and the invariant integer shear case.
    A1=s.cos(2*pi*(x+p))-s.cos(2*pi*x)
    A2=s.cos(2*s.sqrt(2)*pi*(x+p))-s.cos(2*s.sqrt(2)*pi*x)
    D=2*pi*A1+2*s.sqrt(2)*pi*l*A2
    eq(D.diff(x,2)+4*pi*pi*D,-8*s.sqrt(2)*pi**3*l*A2)
    qq=lambda u:u+s.sin(2*pi*u)
    eq(qq(x+1)-qq(x),1)
    # XZ002: direct oriented spatial circle.
    e1=s.Matrix([-2,-4,5])/(3*s.sqrt(5)); e2=s.Matrix([2,-1,0])/s.sqrt(5)
    n=s.Matrix([1,2,2])/3
    for g in e1.cross(e2)-n:eq(g,0)
    V=s.Matrix([0,0,1])+s.sqrt(3)*(e1*s.cos(t)+e2*s.sin(t))
    eq(s.trigsimp(V[0]*V[1].diff(t)-V[1]*V[0].diff(t)),2)
    eq(s.integrate(2*V[2]**2,(t,0,2*pi)),22*pi/3)
    # XZ019: independent arc and chord at the root.
    eq(-2*s.integrate(s.sin(t)**5,(t,pi/6,5*pi/6))+2*s.sqrt(3)/16,-11*s.sqrt(3)/10)
    # ZM003: differentiate two positive-half-axis model branches without dividing by the multiplier.
    xx=s.symbols('xp23',positive=True)
    eq(xx*s.diff(xx**p,xx),p*xx**p)
    mu=s.Function('mu23')(x)
    E=x*mu*y*y/2+s.Integral(mu,(x,0,x))
    eq(E.diff(y),x*mu*y)
    eq(E.diff(x)-mu-y*y*(x*mu.diff(x)+mu)/2,0)
    # TK016: integrate the active caps and independently differentiate the two net flux branches.
    U=s.integrate(a,(x,0,1-2*a))+s.integrate(1-a-x,(x,1-2*a,1-a))
    V=s.integrate(1-a-x,(x,0,1-a))
    eq(U,a-3*a*a/2);eq(V,(1-a)**2/2)
    eq((a*U).diff(a).subs(a,Q(4,9)),0)
    eq((a*U).subs(a,Q(4,9)),Q(16,243))
    eq((a*V).subs(a,Q(1,2)),Q(1,16))
    # TK013: independent polar rate and exact closing segment.
    eq((t-s.atan(t)).diff(t)*(1+t*t),t*t)
    eq(s.integrate(t*t*(1+t*t),(t,0,2*pi))+s.integrate(1+y*y,(y,-2*pi,0)),2*pi+16*pi**3/3+32*pi**5/5)
    # PD020: perturbation lies in both kernels but does not leave an affine field.
    F=s.Matrix([x-y,x+y,z])+grad(x**3-3*x*y*y)
    eq(div(F),3)
    for item in curl(F)-s.Matrix([0,0,2]):eq(item,0)
    eq(F[0].diff(x,2),6)
check_round23_ch11()


# Round 23 chapter 12: higher-difficulty replacements and focused proof regressions.
def check_r23_c12():
    from fractions import Fraction as F
    from math import factorial, fsum, log, sin
    from itertools import combinations
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=41
    x=s.symbols('x_r23_c12',real=True)
    Q=s.Rational
    # JS001: independent generating expansion, and numerical coefficient asymptotic.
    sa=[Q(1)]
    for n in range(1,9):
        sa.append(sum(sa[n-j]/j for j in range(1,n+1))/n)
    formal=s.series(s.exp(sum(x**j/j**2 for j in range(1,9))),x,0,9).removeO().expand()
    for n in range(9):
        eq(sa[n],formal.coeff(x,n)); check(0<sa[n]<=1)
    aa=[1.0]
    for n in range(1,1401):
        aa.append(fsum(aa[n-j]/j for j in range(1,n+1))/n)
    target=float(mp0.exp(mp0.pi**2/6))
    check(abs(1400**2*aa[1400]-target)<0.2)
    check(abs(fsum(aa)-target)<0.1)
    # TK004: finite generation, coefficient stabilization and exact critical scale.
    first=[Q(0)]*10
    for n in range(1,10):
        f=sum(first[k]*x**k for k in range(n))
        first[n]=s.expand((1+f)**3).coeff(x,n-1)
    f=Q(0)
    for n in range(1,10):
        f=s.series(x*(1+f)**3,x,0,10).removeO().expand()
        eq(f.coeff(x,n),first[n])
    for n,v in enumerate([0,1,3,12,55,273,1428],0):
        eq(first[n],v)
    g=x/(1+x)**3
    eq(g.subs(x,Q(1,2)),Q(4,27))
    eq(g.diff(x).subs(x,Q(1,2)),0)
    eq(g.diff(x,2).subs(x,Q(1,2)),-Q(32,81))
    eq(s.limit((Q(4,27)-g)/(Q(1,2)-x)**2,x,Q(1,2),dir='-'),Q(16,81))
    for xx in (Q(1,12),Q(1,8),Q(4,27)):
        f0=Q(0)
        for j in range(5):
            previous=f0; f0=xx*(1+f0)**3
            check(previous<=f0<=Q(1,2))
    # PD002: check the unique maximizing recurrence and exact finite telescoping boundary.
    a=[F(0),F(2),F(1)]
    for n in range(2,30):
        a.append((1-F(3,2*n))*a[-1])
    for n in (2,3,4,12,25):
        check(n*(a[n]-a[n+1])==F(3,2)*a[n])
        check(sum(a[2:n+1])/2==a[2]-n*a[n+1])
        check(sum(j*(a[j]-a[j+1]) for j in range(2,n+1))==2*a[2]+sum(a[3:n+1])-n*a[n+1])
    eq(s.sqrt(Q(3,2))*2,s.sqrt(6))
    # TK011: two independently indexed sums and the integer shift.
    def phi(u):
        return mp0.fsum(mp0.expm1(-u*mp0.mpf(2)**k) for k in range(-95,1))+mp0.fsum(mp0.exp(-u*2**k) for k in range(1,20))
    for u in (mp0.mpf('.5'),mp0.mpf('.75'),mp0.mpf(1)):
        check(abs(phi(2*u)-phi(u)+1)<mp0.mpf('1e-25'))
    for m in (14,22,35):
        for u in (mp0.mpf('.6'),mp0.mpf('.9'),mp0.mpf(1)):
            tt=u*mp0.mpf(2)**(-m)
            direct=mp0.exp(tt)*mp0.fsum(mp0.exp(-tt*2**j) for j in range(1,m+20))
            check(abs(direct-m-phi(u))<10*m*mp0.mpf(2)**(-m))
    # XZ018 exact antiderivative and direct comparison against normalized partial sums.
    for p0 in (Q(1,4),Q(1,2),Q(3,4)):
        q=1-p0
        expr=x**q*(q*s.sin(s.log(x))-s.cos(s.log(x)))/(1+q*q)
        eq(s.diff(expr,x),x**(-p0)*s.sin(s.log(x)))
        check(float(1/s.sqrt(1+q*q))<1)
    N=8000
    for p0 in (.25,.5,.75):
        q=1-p0
        direct=fsum(sin(log(n))/n**p0 for n in range(1,N+1))
        predicted=(N+1)**q*(q*sin(log(N+1))-__import__('math').cos(log(N+1)))/(1+q*q)
        check(abs(direct-predicted)<3)
    # TK015: coefficient normalization and exact second integral.
    g=2*s.log(2/(1+s.sqrt(1-x)))
    test=s.series(g,x,0,8).removeO().expand()
    for n in range(1,8):
        eq(test.coeff(x,n),Q(__import__('math').comb(2*n,n),n*4**n))
    eq(s.limit(g,x,1,dir='-'),2*s.log(2))
    exact=mp0.quad(lambda z: 2*mp0.log(2/(1+mp0.sqrt(1-z)))/z,[0,mp0.mpf('.5'),1])
    check(abs(exact-mp0.pi**2/6+2*mp0.log(2)**2)<mp0.mpf('1e-34'))
    # XZ017 all three cancellation coefficients, plus the cosine group.
    l=s.symbols('l_r23_c12',real=True)
    Z=5*s.sin(x)-4*s.sin(2*x)+s.sin(l*x)
    eq(s.diff(Z,x).subs(x,0),l-3)
    eq(s.diff(Z.subs(l,3),x,3).subs(x,0),0)
    eq(s.diff(Z.subs(l,3),x,5).subs(x,0),s.factorial(5))
    C=5*(s.cos(x)-1)+4*(s.cos(2*x)-1)+(s.cos(l*x)-1)
    eq(s.diff(C,x,2).subs(x,0),-21-l*l)
    # Solution expansions: orientation, endpoint ratio, diagonal scale, and filtered lag.
    for n in (1,2,5,8):
        a=Q(1,n) if n%2==0 else Q(1,n*n)
        check(a/(n+1)<=Q(1,n*(n+1)))
        if n%2==0: eq(a*(-1)**n,Q(1,n))
    for a,b in ((Q(1,2),Q(1,3)),(Q(1,4),Q(2,3)),(Q(1,2),Q(1,2))):
        eq(s.integrate(x/(1-x*x),(x,-a,b)),s.log((1-a*a)/(1-b*b))/2)
    for m,n in ((2,4),(6,3),(7,6),(14,13)):
        direct=sum((F(1,j) if i==j else -F(1,j*j) if j<i<=2*j else F(0)) for i in range(1,m+1) for j in range(1,n+1))
        formula=sum((F(2,j)-F(m,j*j) for j in range(m//2+1,min(m,n)+1)),F(0))
        check(direct==formula)
    for m,n in ((1,2),(2,4),(1,4),(3,6),(2,3)):
        eq(s.integrate(s.sin(n*x)*s.cos(2*m*(x+s.pi/4)),(x,-s.pi,s.pi))/s.pi,-int(n==2*m)*s.sin(m*s.pi/2))
    by_id={(r[0]+'-'+r[1]+'001' if len(r)==7 else r[0]):r[-2] for r in bank}
    for i,a in [('12-PD002','正确。'),('12-XZ018','D'),('12-XZ017','C'),('12-PD001','错误。'),('12-XZ002','A')]:
        check(by_id[i]==a)
check_r23_c12()


print(f'第二十三批另通过 {checks-before_round23} 项；二十三批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十四批：难度与解法复评，新增独立数学断言。
before_round24=checks

# Round 24, chapter 8: check strengthened geometric branches and retained objective keys.
def qa98_c8():
    from sympy import Matrix as V
    from itertools import combinations, product
    R=s.Rational
    t,q,x,y,z=s.symbols('r24g_t r24g_q r24g_x r24g_y r24g_z',real=True)
    zero=V([0,0,0])
    for a,delta in [(R(4),R(-4)),(R(4),R(-1)),(R(4),1),(-2,0),(-2,-1),(0,2),(0,0)]:
        lo=max(0,-delta)
        best=max(lo,(R(a)-1-2*delta)/3)
        f=(t-a)**2+(1+t+delta)**2+(t+delta)**2
        for tt in [lo,best,best+1,lo+10]:check(f.subs(t,tt)>=f.subs(t,best))
        lower=(max(a,0)-a)**2+1
        check((s.simplify(f.subs(t,best)-lower)==0)==(delta==-max(a,0)))
    B,C,D=V([1,1,0]),V([1,0,1]),V([0,1,1]); H=V([R(1,2),R(1,2),R(1,2)])
    check(V.hstack(B,C,D).det()!=0)
    for v,w in combinations([B,C,D],2):eq(v.dot(w),1)
    for A0,op in [(zero,[B,C,D]),(B,[zero,C,D]),(C,[zero,B,D]),(D,[zero,B,C])]:
        eq((H-A0).dot(op[1]-op[0]),0);eq((H-A0).dot(op[2]-op[0]),0)
    for p1,p2,p3 in [(1,2,3),(2,2,3),(R(1,2),R(3,2),4)]:
        U,V1,W=V([p1,0,0]),V([0,p2,0]),V([0,0,p3])
        A=U+V1+W; B=U-V1-W; C=-U+V1-W; D=-U-V1+W
        eq((A-B).norm(),(C-D).norm());eq((A-C).norm(),(B-D).norm());eq((A-D).norm(),(B-C).norm())
        aa,bb,cc=[(A-pt).dot(A-pt) for pt in [B,C,D]]
        eq((bb+cc-aa)/8,p1*p1);eq((aa+cc-bb)/8,p2*p2);eq((aa+bb-cc)/8,p3*p3)
        check(V.hstack(B-A,C-A,D-A).det()!=0)
    for angle, cases in [(s.pi/3,[(R(1,4),4),(R(1,2),3),(R(3,4),2),(s.sqrt(3)/2,1),(R(19,20),0)]),(s.pi/2,[(R(1,2),4),(1/s.sqrt(2),2),(R(3,4),0)])]:
        S=s.sin(angle/2); C=s.cos(angle/2)
        a,b=V([C,S,0]),V([C,-S,0])
        for ss,ncount in cases:
            norms=[]
            for sign in [1,-1]:
                nx=(1+sign)*ss/(2*C); ny=(1-sign)*ss/(2*S)
                normals=[V([nx,ny,k]) for k in s.solve(nx*nx+ny*ny+z*z-1,z)]
                for n in normals:
                    eq(n.dot(a),ss);eq(n.dot(b),sign*ss)
                norms.extend(normals)
            check(len({tuple(n) for n in norms})==ncount)
    for alpha,beta,gamma,pick in [(R(1,2),R(1),R(1,2),0),(R(3,4),R(3,2),R(1,4),-1),(R(1,4),R(3,2),R(3,4),1),(R(1,2),R(3,2),R(1,2),2)]:
        boundary=gamma*q*q-beta*q+alpha
        if pick==0:check(boundary.subs(q,1)>=0)
        else:
            lo,hi=sorted(s.solve(boundary,q));check(0<lo<1<hi)
            eq(lo*hi,alpha/gamma)
            delta=s.sign(s.simplify(lo+1/lo-hi-1/hi))
            eq(delta,0 if pick==2 else pick)
            for qq1 in [lo,hi]:
                intercept=1+qq1+qq1*qq1
                eq(((1-alpha)+(1+beta)*qq1+(1-gamma)*qq1**2),intercept)
                eq(intercept**3/(6*qq1**3),(1+qq1+1/qq1)**3/6)
    for m,n in [(0,2),(2,0),(R(6,5),R(8,5)),(-2,0)]:
        u=V([1,0,m]); v=V([0,1,n]); x0=-u.dot(v)/(2*v.dot(v));w=u+2*x0*v
        eq(w.dot(v),0)
        focal=s.simplify(w.dot(w)/(4*v.norm()))
        eq(focal,5/(4*s.Pow(1+n*n,R(3,2))))
        xi=R(3,5)*w.norm();eta=R(9,25)*v.norm()
        eq(xi**2+(eta-focal)**2,(eta+focal)**2)
    cases=[((1,1,1),1,2,1),((1,1,1),-1,0,0),((1,-1,0),1,1,1),((1,-1,0),-1,1,0),((1,0,0),0,None,0),((-1,0,0),0,None,1),((0,1,0),2,1,1),((0,-1,0),-2,1,0)]
    for vec,d,ncount,ninside in cases:
        n=V(vec);S=sum(vec);N=n.norm(); radii=[];all_inside=0
        for sign in [1,-1]:
            den=S+sign*N
            if den==0 and d==0:
                radii=None;all_inside=int(sign==1);break
            if den!=0 and d/den>0:
                r=d/den;radii.append(r)
                C=V([r,r,r]);T=C+(d-S*r)*n/N**2
                eq(T.dot(n),d);eq((T-C).norm(),r)
                all_inside+=int(bool((S+N)*r<=d))
        check((None if radii is None else len(radii))==ncount and all_inside==ninside)
    lookup={}
    for row in bank:
        if len(row)==8:lookup[row[0]]=row[6]
        elif len(row)==7 and row[0]=='8':lookup['8-'+row[1]+'001']=row[5]
    for id0,a0 in [('8-XZ002','A'),('8-PD009','错误。'),('8-PD010','正确。'),('8-XZ011','D'),('8-XZ006','C'),('8-PD008','错误。'),('8-XZ009','A')]:
        check(lookup[id0]==a0)
    D=s.diag(1,2,3); C=V([R(3,4),0,R(1,4)]);N=V([1,0,1]); Perp=V([R(1,2),0,R(1,2)])
    eq((D*C).cross(N).norm(),0);eq(Perp.cross(N).norm(),0);check(C!=Perp)
    e=R(1,100); pp=s.sqrt((3-2*e)**2+e**2)*2+s.sqrt(2)*e
    check(3*s.sqrt(2)<pp<6)
    ep=s.symbols('r24ga_eps',positive=True)
    eq(s.limit(s.sqrt((3-2*ep)**2+ep**2)*2+s.sqrt(2)*ep,ep,0,dir='+'),6)
qa98_c8()


def check_r24_c9():
    x,y,z,t,u,v,a,b,c,p,q,r,d,m,L=s.symbols('x y z t u v a b c p q r d m L', real=True)
    xr,yr=s.symbols('xr yr',positive=True)
    # TK001: recover ordered traces from the Cartesian formula in the unrotated chart.
    den=x*x+y*y
    polar=2*x*y+(4*x*y*(x*x-y*y)+a*(x**4-6*x*x*y*y+y**4))/den
    eq(s.diff(polar,y).subs(y,0),6*x)
    eq(s.diff(polar,x).subs(x,0),-2*y)
    psi=s.sin(2*t)+s.sin(4*t)+a*s.cos(4*t)
    eq(s.diff(psi,t)+s.diff(psi,t).subs(t,t+s.pi/2),8*(s.cos(4*t)-a*s.sin(4*t)))
    eq(s.diff(psi,t).subs({a:0,t:s.pi/8}),s.sqrt(2))
    eq(-s.diff(psi,t).subs({a:0,t:5*s.pi/8}),s.sqrt(2))
    check(s.diff(psi,t).subs({a:1,t:0})!=-s.diff(psi,t).subs({a:1,t:s.pi/2}))
    # TK008: test the two active measurements at the positive-a crossing.
    for av in (Q(1,3),s.Integer(1),s.Integer(6)):
        uu=1/s.sqrt(1+(1+av)**2)
        vv=(1+av)*uu
        eq(uu**2+vv**2,1)
        eq(uu-vv,-av*uu)
        check(-av*uu>-1)
        eq(min(uu+vv,uu-vv,-av*uu),-av*uu)
    eq(min(1,1,Q(1,2)),Q(1,2))
    eq(min(1,1,3),1)
    eq(min(s.sqrt(2),0,0),0)
    check(min(Q(3,5)+Q(4,5),Q(3,5)-Q(4,5),0)<0)
    # XZ009: product of the two projections in the orthogonal bisector basis.
    proj_prod=((1+c)*u*u-(1-c)*v*v)/2
    eq((c+proj_prod).subs(v**2,4-u*u),u*u+3*c-2)
    eq((c+proj_prod).subs({u:0,v:2,c:Q(2,3)}),0)
    check((c+proj_prod).subs({u:0,v:2,c:Q(3,5)})<0)
    check((c+proj_prod).subs({u:0,v:2,c:Q(3,4)})>0)
    check((c+proj_prod).subs({u:2,v:0,c:Q(3,5)})>0)
    # XZ011: evaluate the parabolic invariant and one-sided regularity cases.
    inv=y-(x-1)**2
    eq(s.diff(inv,x)+2*(x-1)*s.diff(inv,y),0)
    eq(inv.subs({x:1+u,y:1}),1-u*u)
    eq(s.diff(1-inv,x).subs({x:1,y:1}),0)
    eq(s.diff(1-inv,y).subs({x:1,y:1}),-1)
    check(s.limit(s.diff((1-t)**Q(1,2),t),t,1,dir='-')==-s.oo)
    check(s.limit(s.diff((1-t)**Q(3,2),t,2),t,1,dir='-')==s.oo)
    eq(s.limit(s.diff((1-t)**Q(5,2),t,2),t,1,dir='-'),0)
    eq(s.diff((1-t)**2,t,2),2)
    # PD014: check the signed potential term and the boundary-zero counterexample.
    def op(f):
        return s.diff(f,x,2)+4*s.diff(f,y,2)+a*s.diff(f,x)+b*s.diff(f,y)-c*f
    barrier=s.exp(L*x)-s.exp(L)
    eq(op(barrier),(L**2+a*L)*s.exp(L*x)-c*barrier)
    eq(barrier.subs(x,1),0)
    check(barrier.subs({x:0,L:2})<0)
    sine=s.sin(s.pi*x)*s.sin(s.pi*y)
    eq(op(sine).subs({a:0,b:0,c:-5*s.pi**2}),0)
    eq(sine.subs({x:Q(1,2),y:Q(1,2)}),1)
    for X,Y in ((0,Q(1,2)),(1,Q(1,2)),(Q(1,2),0),(Q(1,2),1)):
        eq(sine.subs({x:X,y:Y}),0)
    # JS014: solve and independently verify both radial and original-coordinate relations.
    radial=p*r/(1-p+p*r)
    eq(r*s.diff(radial,r),radial-radial**2)
    eq(s.diff(r/radial,r),1)
    eq(radial.subs(r,1),p)
    eq(radial.subs({p:1}),1)
    eq(s.denom(radial).subs({p:2,r:Q(1,2)}),0)
    eq(s.limit(radial.subs(r,1-p),p,1,dir='-'),Q(1,2))
    rxy=x+y; uxy=(x-y)/rxy
    eq(x*s.diff(uxy,x)+y*s.diff(uxy,y),0)
    eq(x*s.diff(rxy,x)+y*s.diff(rxy,y),rxy)
    eq((a+b*uxy**2).subs(y,1-x),a+b*(2*x-1)**2)
    fval=radial.subs({p:Q(1,4)+uxy**2/4,r:rxy})
    eq(fval-x*s.diff(fval,x)-y*s.diff(fval,y),fval**2)
    # ZM002: check the exact signed derivative for the angular objective.
    J=s.atan(m+d/2)-s.atan(m-d/2)
    eq(s.diff(J,m),-2*m*d/((1+(m+d/2)**2)*(1+(m-d/2)**2)))
    eq(J.subs(m,0),2*s.atan(d/2))
    B=2*s.atan(d*s.cos(t)/2)+2*p*s.atan(d*s.sin(t)/2)
    eq(s.diff(B,t),p*d*s.cos(t)/(1+d**2*s.sin(t)**2/4)-d*s.sin(t)/(1+d**2*s.cos(t)**2/4))
    eq(s.diff(B,t).subs(t,0),p*d)
    eq(s.diff(B,t).subs(t,s.pi/2),-d)
    eq(B.subs({p:1,t:s.pi/4}),4*s.atan(s.sqrt(2)*d/4))
    eq(s.diff(B,t).subs({p:1,t:s.pi/4}),0)
    eq(v*(1+v*v/4)/u/(1+u*u/4),v**3/u**3*(1+4/v**2)/(1+4/u**2))
    # ZM019: test reconstruction on a skew triangle with unequal nonzero data.
    Points=(s.Matrix((1,2)),s.Matrix((3,3)),s.Matrix((2,5)))
    coords=s.Matrix.hstack(Points[1]-Points[0],Points[2]-Points[0]).inv()*(s.Matrix((x,y))-Points[0])
    ell=(1-sum(coords),*coords)
    vals=(3,-4,2)
    grads=tuple(map(s.Matrix,((2,-1),(0,5),(-2,4))))
    construction=sum(vals[i]*ell[i]**2*(3-2*ell[i]) for i in range(3))
    construction+=sum(grads[i].dot(Points[j]-Points[i])*ell[i]**2*ell[j] for i in range(3) for j in range(3) if j!=i)
    bubble=s.prod(ell)
    for i in range(3):
        sub={x:Points[i][0],y:Points[i][1]}
        eq(construction.subs(sub),vals[i])
        for j,var in enumerate((x,y)):
            eq(s.diff(construction,var).subs(sub),grads[i][j])
            eq(s.diff(bubble,var).subs(sub),0)
        eq(bubble.subs(sub),0)
    PP={x:1,y:2}
    Hp=s.hessian(bubble,(x,y)).subs(PP)
    D1=Points[1]-Points[0]; D2=Points[2]-Points[0]
    eq(D1.dot(Hp*D1),0); eq(D2.dot(Hp*D2),0); eq((D1+D2).dot(Hp*(D1+D2)),2)
    # Detailed-solution-only problems: numerical answers, sharpness, and identities.
    F=x*x+(x*y-1)**2+2*y*y/(1+y*y)**2
    h=(1+3*z)/(1+z)**2
    eq(F-(1+y*y)*(x-y/(1+y*y))**2,h.subs(z,y*y))
    eq(s.diff(h,z), (1-3*z)/(1+z)**3)
    eq(s.limit(h,z,s.oo),0)
    xy=(1+x*y)/(2+x+y)
    lo=(1+t*t)/(2*(2+t)); hi=(1+t*t/4)/(2+t)
    eq(xy.subs({x:(t+d)/2,y:(t-d)/2},simultaneous=True), (1+(t*t-d*d)/4)/(2+t))
    q0=s.sqrt(5)-2
    eq(lo-q0,(t-q0)**2/(2*(2+t)))
    eq(hi.subs(t,-s.sqrt(2)),3*(2+s.sqrt(2))/4)
    S=(x*x*y+x*y*y)/2
    eq(s.diff(S,x,y),x+y)
    eq(s.integrate(s.integrate(x+y,(y,0,v)),(x,0,u)),u*v*(u+v)/2)
    for sign in (1,-1):
        R=sign*S+x**3+y
        eq(R-R.subs(y,0)-R.subs(x,0)+R.subs({x:0,y:0}),sign*S)
    eq((1-2*a)**2-(1-8*a)**2,12*a*(1-5*a))
    eq((1-2*a).subs(a,Q(1,5)),Q(3,5)); eq((1-8*a).subs(a,Q(1,5)),-Q(3,5))
    check((1-2*Q(1,6))**2>Q(9,25)); check((1-8*Q(1,4))**2>Q(9,25))
    for weights, active, target in (((1,4,9),(3,),1),((1,4,9),(2,3),2),((1,4,9),(1,2,3),3)):
        R3=(p+sum(weights.index(k*k)>=0 for k in active))/sum(active)
        eq(sum(k*R3-1 for k in active),p)
        for k in active:
            eq(k*k/(k*R3)**2,1/R3**2)
        eq(len(active),target)
    eq(((p+2)/5).subs(p,Q(1,2)),Q(1,2)); eq(((p+3)/6).subs(p,3),1)
    eq(s.diff((1+t)**-1,t,2),2/(1+t)**3)
    undo=(-1+s.sqrt(1+4*(x-y*y)))/2
    eq(undo+undo*undo+y*y,x)
    eq(s.diff(x+x*x+y*y,y,2),2)
    eq(s.diff(x+x*x+y*y,x,2),2)
    flevel=s.exp(x)*(y*y-1)
    eq(s.diff(flevel,x).subs(y,0),-s.exp(x))
    eq(flevel.subs(y,1),0); eq(flevel.subs(y,-1),0)
    eq(flevel.subs({x:s.log(xr),y:0}),-xr)
    eq(flevel.subs({x:s.log(xr),y:s.sqrt(2)}),xr)
    F_y=2*y*(s.exp((x+y*y)**2)+s.exp((x-y*y)**2))
    phi=t*s.exp(t*t)
    eq(s.diff(F_y,x),4*y*(phi.subs(t,x+y*y)+phi.subs(t,x-y*y)))
    eq(s.diff(F_y,x).subs(x,0),0); eq(s.diff(F_y,x).subs(y,0),0)
    eq(phi.subs(t,-t),-phi)
    check(s.diff(phi,t).subs(t,2)>0)
    objective_keys={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for label,key in (('9-XZ009','D'),('9-XZ011','C'),('9-PD014','正确。'),('9-XZ020','B'),('9-PD022','错误。')):
        check(objective_keys[label]==key)
check_r24_c9()


def round24_ch10():
    import math
    import sympy as S
    q=S.Rational
    x,y,z,t,u,v,a,b,c=S.symbols('x y z t u v a b c',real=True)
    ep=S.symbols('ep',positive=True)
    # PD012: direct quotient for the two ends, then one interior angle via independent numerical area.
    rf=lambda th:2*(1-2*S.cos(th))-(3*th-S.pi)/S.sin(th)
    eq(rf(S.pi/3),0);eq(rf(S.pi/2),2-S.pi/2)
    th=1.30
    d=math.cos(th)
    n=6000
    width=(1-2*d)/n
    computed=2*width*math.fsum(1-1/(1+w*w-2*d*w) for w in (2*d+(j+.5)*width for j in range(n)))
    check(abs(computed-float(rf(th)))<1e-8)
    # TK016: check uniform and dwell constructions by literal piecewise integrals.
    Al=2*S.pi/3
    D=-S.cos(Al)/(S.sin(Al)/Al-S.cos(Al))
    co=(1-D)*S.cos(Al)+S.integrate(S.cos(2*Al*(t/D-q(1,2))),(t,0,D))
    si=S.integrate(S.sin(2*Al*(t/D-q(1,2))),(t,0,D))
    eq(co,0);eq(si,0)
    eq(S.integrate(S.cos(2*S.pi*t),(t,0,1)),0)
    eq(S.integrate(S.sin(2*S.pi*t),(t,0,1)),0)
    check(S.integrate(S.sin(S.pi*t),(t,0,1))>0)
    # ZM007: direct rectangle observations for a non-even polynomial and recursion.
    f=lambda x:1+x+2*x*x+3*x**3
    j=S.integrate(S.integrate(f(x-y),(y,0,2*a)),(x,0,a))
    k=S.integrate(S.integrate(f(y-x),(y,0,2*a)),(x,0,a))
    eq(j.subs(a,0),0);eq(S.diff(k,a).subs(a,0),0)
    jd,kd=S.diff(j,a,2),S.diff(k,a,2)
    eq((jd+kd).subs(a,t/2)/8,(f(t)+f(-t))/2)
    od=lambda t:(f(t)-f(-t))/2
    eq(od(t),od(t/2)/2-(jd-kd).subs(a,t/2)/8)
    eq(jd.subs(a,0),kd.subs(a,0))
    # JS014: independent scalar shell integrals for both constants; endpoint exponent comparisons.
    C=S.symbols('C',positive=True)
    v0=S.integrate(1-C*u*u,(u,0,1/S.sqrt(C)))
    v1=S.integrate(C*u*(1-C*u*u)**2/2,(u,0,1/S.sqrt(C)))
    eq(v0,q(2,3)/S.sqrt(C));eq(v1,q(1,12))
    eq(S.integrate(q(4,3),(u,0,S.pi/2)),2*S.pi/3)
    check(S.integrate(1/C,(C,1,S.oo))==S.oo)
    eq(S.integrate(C**-2,(C,1,S.oo)),1)
    # TK015: original radial kernel, curvature and numerical near-fold roots.
    h=S.symbols('h',positive=True)
    F=h/S.sqrt(h*h+1)-h/S.sqrt(h*h+64)
    hm=4/S.sqrt(5)
    eq(F.subs(h,hm),3/S.sqrt(21));eq(S.diff(F,h).subs(h,hm),0)
    K=1125/(4*21**q(5,2))
    eq(S.diff(F,h,2).subs(h,hm),-K)
    peak=3/math.sqrt(21)
    fn=lambda w:w/math.sqrt(w*w+1)-w/math.sqrt(w*w+64)
    m0=peak-1e-5
    def bisect(lo,hi,incr):
        for _ in range(45):
            mid=(lo+hi)/2
            if (fn(mid)<m0)==incr: lo=mid
            else: hi=mid
        return (lo+hi)/2
    roots=(bisect(0,4/math.sqrt(5),True),bisect(4/math.sqrt(5),10,False))
    check(abs((roots[1]-roots[0])/math.sqrt(1e-5)-2*math.sqrt(2/float(K)))<.01)
    # PD009: projection of a specific non-additive test onto both data spaces.
    f=2+y+3*x*y+x*y*y
    fx=S.integrate(f,(y,-1,1))/2;fy=S.integrate(f,(x,-1,1))/2
    mean=S.integrate(fx,(x,-1,1))/2
    g=f-fx-fy+mean
    I=lambda w:S.integrate(S.integrate(w,(x,-1,1)),(y,-1,1))
    coef=I(g*x*y)/I(x*x*y*y)
    eq(coef,3)
    p=g-coef*x*y
    eq(S.integrate(p,(y,-1,1)),0);eq(S.integrate(p,(x,-1,1)),0)
    eq(I(p*x*y),0);eq(I(p*p),q(16,135))
    # PD015: an exactly solvable convex thin plate with a small roof bulge.
    # compare the actual truncation error of the inscribed parallelogram.
    err=S.integrate(ep*2*x,(x,0,q(1,2)))+S.integrate(ep*(2-2*x),(x,q(1,2),1))
    eq(err,ep/2)
    check(err<=ep)
    # ZM006: choose m=1,n=2,k=1 and check the actual Cartesian weighted expectations.
    rho=x*y*y*(1-x-y)
    A=lambda ff:S.integrate(S.integrate(ff,(y,0,1-x)),(x,0,1))
    Z=A(rho)
    eq(A(rho*x)/Z,q(2,7));eq(A(rho*y)/Z,q(3,7))
    eq(A(rho*x*y)/Z-A(rho*x)*A(rho*y)/Z**2,-q(6,392))
    # JS002: independent reversed-order formulas and the small-endpoint limit.
    f0=S.integrate(S.asin(t-1),(t,1,q(3,2)))
    eq(f0,S.pi/12+S.sqrt(3)/2-1)
    eq(S.limit((ep*S.asin(ep)+S.sqrt(1-ep**2)-1)/ep**2,ep,0,dir='+'),q(1,2))
    # TK010: check the tilted ellipse by expanding the actual completed square and checking t.
    r=S.symbols('r',positive=True)
    square=(1-t*t)*(x+r*t/(1-t*t))**2+y*y-r*r/(1-t*t)
    eq(square,x*x+y*y-(r-t*x)**2)
    tw=2**q(2,3)
    h0=(tw-1)/(tw+1)
    eq(((1-h0)/(1+h0))**3,q(1,4))
    # TK017: direct one-dimensional threefold antiderivative verifies the logarithmic germ.
    G=lambda p:p*p*S.log(p)/2
    tail=G(ep+3)-3*G(ep+2)+3*G(ep+1)-G(ep)
    F0=S.limit(tail,ep,0,dir='+')
    F1=S.limit(S.diff(tail,ep),ep,0,dir='+')
    eq(S.limit((tail-F0-ep*F1)/(ep*ep*S.log(1/ep)),ep,0,dir='+'),q(1,2))
    # XZ019: cap formula and the contact limit at the first face.
    R=S.symbols('R',positive=True)
    cap=S.pi*S.integrate(R*R-z*z,(z,1,R))
    eq(cap,S.pi*(R-1)**2*(2*R+1)/3)
    eq(4*S.pi*R**3/3-6*cap,S.pi*(-8*R**3/3+6*R**2-2))
    # PD019: independent slanted-coordinate centroid from exact first moments.
    left=S.integrate(t*(1+t/3),(t,-3,0))
    right=S.integrate(t*(1-t/5),(t,0,5))
    breadth=S.integrate(1+t/3,(t,-3,0))+S.integrate(1-t/5,(t,0,5))
    eq((left+right)/breadth,q(2,3))
    # PD020: compute the signed mass/inertia difference globally without using parity as shortcut.
    perturb=x*y*z*z/2
    moment=((x-y)**2/2+z*z)*perturb
    ie=lambda ff:S.integrate(S.integrate(S.integrate(ff,(x,-1,1)),(y,-1,1)),(z,-1,1))
    eq(ie(perturb),0);eq(ie(moment),-q(4,27))
round24_ch10()


# Chapter 11 / round 24: independent current-edition checks.
def check_round24_ch11():
    import sympy as s
    Q=s.Rational
    pi=s.pi
    x,y,z,t,u,v,w,a,b,c,d,r,p,q,h,K,L=s.symbols("x y z t u v w a b c d r p q h K L",real=True)
    # XZ006: integrate the two sphere pieces directly, with no interface cap calculation.
    flux=2*pi*(s.integrate(1+z*z-a*z,(z,-1,h))+s.integrate(1+a*z,(z,h,1)))
    eq(flux,pi*(Q(14,3)+2*h**3/3+2*a*(1-h*h)))
    eq(flux.diff(h),2*pi*h*(h-2*a))
    eq(flux.subs(h,0)-flux.subs(h,1),2*pi*(a-Q(1,3)))
    eq(flux.subs(h,-1),4*pi)
    # XZ015: direct boundary parameter check independent of Green's formula.
    X=r*r*s.cos(2*t);Y=r*r*s.sin(2*t)
    arc=s.expand_trig(X*Y.diff(t)-Y*X.diff(t)).trigsimp()
    eq(arc,2*r**4)
    eq(s.integrate(arc.subs(r,2)-arc.subs(r,1),(t,0,5*pi/4)),75*pi/2)
    eq(X*Y.diff(r)-Y*X.diff(r),0)
    eq(pi*(4**2-1),15*pi)
    check(0<pi/4+2*pi<5*pi/2)
    check(5*pi/2<3*pi/4+2*pi)
    # JS007: test two signed traces, their tail corrections, and hand-sampled absolute integrals.
    lam=s.symbols("lam24",positive=True)
    outer=16*pi*(-Q(3,7)+lam*u)
    inner=2*pi*(Q(24,7)-lam*u)
    eq(s.integrate(outer+inner,(u,-Q(1,6),Q(1,6))),0)
    eq(s.integrate(-outer+inner,(u,-Q(1,6),Q(1,6))),32*pi/7)
    eq(2*s.integrate(outer,(u,3/(7*lam),Q(1,6))),16*pi*lam*(Q(1,6)-3/(7*lam))**2)
    eq(-2*s.integrate(inner,(u,24/(7*lam),Q(1,6))),2*pi*lam*(Q(1,6)-24/(7*lam))**2)
    eq(outer.subs({u:Q(1,6),lam:Q(18,7)}),0)
    eq(inner.subs({u:Q(1,6),lam:Q(144,7)}),0)
    # TK018: independently differentiate each mass expression, with moving endpoints.
    M1=s.integrate(s.log(p)**2*s.log(K/p)/2,(p,1,K))
    saturated2=s.integrate(s.log(p)**2*s.log(2)/2,(p,1,K/2))
    M2=saturated2+s.integrate(s.log(p)**2*s.log(K/p)/2,(p,K/2,K))
    M3=saturated2+s.integrate(s.log(p)**2*s.log(K/p)/2,(p,K/2,4))
    for Mass,lo,hi in [(M1,1,K),(M2,K/2,K),(M3,K/2,4)]:
        eq(s.simplify(Mass.diff(K)),s.integrate(s.log(p)**2,(p,lo,hi))/(2*K))
    eq(M1.diff(K).subs(K,2),M2.diff(K).subs(K,2))
    eq(M2.diff(K).subs(K,4),M3.diff(K).subs(K,4))
    # PD018: independent Fourier-support combinatorics for every monomial through several N,
    # plus a direct graph-flux calculation for cubic fields and m=3.
    for N in range(1,8):
        for i in range(N):
            for j in range(N-i):
                for k in range(N-i-j):
                    if k%2==0:
                        assert all(abs(l*N)>i+j for l in range(-(k+1),k+2,2))
    g=(x**3-3*x*y*y)*(1-x*x-y*y)
    Field=s.Matrix([x*z*z,y*z,x*z*z+z**3])
    vol=s.integrate(sum(s.diff(Field[i],v0) for i,v0 in enumerate((x,y,z))),(z,-g,g))
    lhs=Field.subs(z,g).dot(s.Matrix([-g.diff(x),-g.diff(y),1]))-Field.subs(z,-g).dot(s.Matrix([g.diff(x),g.diff(y),1]))
    A=s.integrate(Field[0],(z,-g,g));B=s.integrate(Field[1],(z,-g,g))
    eq(lhs,vol-A.diff(x)-B.diff(y))
    eq(s.integrate(s.integrate(vol.subs({x:r*s.cos(t),y:r*s.sin(t)},simultaneous=True)*r,(t,0,2*pi)),(r,0,1)),0)
    # JS008: evaluate the weighted objective directly on the extremal profiles.
    wedge=2*(s.integrate((1-2*t)*L*t,(t,0,Q(1,4)))+s.integrate((1-2*t)*L*(Q(1,2)-t),(t,Q(1,4),Q(1,2))))
    cap=2*(s.integrate((1-2*t)*L*t,(t,0,1/L))+s.integrate(1-2*t,(t,1/L,Q(1,2)-1/L))+s.integrate((1-2*t)*L*(Q(1,2)-t),(t,Q(1,2)-1/L,Q(1,2))))
    eq(wedge,L/16);eq(cap,Q(1,2)-1/L)
    eq((wedge-cap).subs(L,4),0)
    # ZM011: nontrivial harmonic sample with both first- and second-order contributions.
    f=x+x*x-y*y
    lap=sum(s.diff(f,k,2) for k in (x,y,z))
    eq(lap,0)
    avg=r*r/3+4*r**4/15
    # The two angular quartic moments are checked directly in sphere height coordinates.
    eq(s.integrate(2*pi*z**4,(z,-1,1)),4*pi/5)
    eq(s.integrate((1-z*z)**2,(z,-1,1))*pi/4,4*pi/15)
    energy=4*pi*r**3/3+8*(4*pi*r**5/15)
    eq(avg.diff(r),energy/(2*pi*r*r))
    eq(s.limit(avg/r**2,r,0),Q(1,3))
    # XZ003: both monotone turning pieces plus signed total.
    theta=s.atan(x*x-1)
    eq(theta.diff(x),2*x/(1+(x*x-1)**2))
    eq(theta.subs(x,1)-theta.subs(x,-2),-s.atan(3))
    eq(theta.subs(x,-2)+theta.subs(x,1)-2*theta.subs(x,0),s.atan(3)+pi/2)
    # XZ020: direct parametrized flux and its absolute-vs-net decomposition.
    X=s.Matrix([t,t*t,z]);N=X.diff(z).cross(X.diff(t))
    F=s.Matrix([z,z,0])
    dens=s.integrate(F.dot(N),(z,0,1+t))
    eq(s.integrate(dens,(t,0,Q(1,2))),Q(11,64))
    eq(s.integrate(dens,(t,Q(1,2),1)),-Q(27,64))
    eq(s.integrate(dens,(t,0,1)),-Q(1,4))
    # JS017: roots and derivative sign numerator are checked directly.
    work=1/(2*q+1)-1/(q+2)
    eq(s.factor((work+Q(1,20))*(2*q+1)*(q+2)),(q-2)*(2*q-11)/20)
    eq(s.factor(work.diff(q)*(2*q+1)**2*(q+2)**2),2*q*q-4*q-7)
    # XZ009: solve actual radial mass and projected lower check.
    eq(2*pi*s.integrate(r**3*s.sqrt(1+r*r),(r,0,1)),4*pi*(1+s.sqrt(2))/15)
    eq(2*pi*s.integrate(r**3,(r,0,1)),pi/2)
    # ZM016: demonstrate the exact differential construct on a nonconservative polynomial example.
    # H(x,y,z) = x z + y z^2, F = grad H + (0,x,0).
    H=x*z+y*z*z
    F=s.Matrix([H.diff(x),H.diff(y)+x,H.diff(z)])
    rec=s.integrate(F[2],(z,0,z))
    eq(rec,H)
    for term in F-s.Matrix([F[0].subs(z,0),F[1].subs(z,0),0])-s.Matrix([rec.diff(x),rec.diff(y),rec.diff(z)]):
        eq(term,0)
    # XZ021: dot products of realizing unit normals.
    V=s.Matrix([1,2,2]);n0=V/3;n1=s.Matrix([-2,-1,2])/3
    eq(n0.dot(n0),1);eq(n1.dot(n1),1);eq(n0[2],Q(2,3));eq(n1[2],Q(2,3))
    eq((V.dot(V)-V.dot(n0)**2)/2,0)
    eq((V.dot(V)-V.dot(n1)**2)/2,Q(9,2))
    # PD012: nontrivial exact sign-changing example, p=1.
    gr=r*r-Q(2,5)*r**4
    lap=gr.diff(r,2)+2*gr.diff(r)/r
    eq(lap,6-8*r*r)
    weighted=4*pi*s.integrate((Q(3,5)-gr)*lap*r*r,(r,0,1))
    eq(weighted,1072*pi/1575)
    eq(weighted,4*pi*s.integrate(gr.diff(r)**2*r*r,(r,0,1)))
check_round24_ch11()


# Round 24 chapter 12: new truncation, nonlinear probes, two windows, and exact limits.
def check_r24_c12():
    from fractions import Fraction as F
    from math import factorial, fsum, log, sin, sqrt, pi
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=58
    x=s.symbols('x_r24_c12',real=True)
    Q=s.Rational
    # JS003: independent erf evaluation and finite Taylor sum.
    for lam in ('0.24','0.5','1.3'):
        l=mp0.mpf(lam)
        for k in (35,70):
            z=k*l
            exact=mp0.sqrt(mp0.pi)*mp0.erf(mp0.sqrt(z))/(2*mp0.sqrt(z))
            partial=mp0.fsum((-z)**n/(mp0.factorial(n)*(2*n+1)) for n in range(k))
            B=(-1)**k*mp0.factorial(k)*(2*k+1)*(exact-partial)/z**k
            check(B>0 and abs(B-1/(1+l))<mp0.mpf('.025'))
    for k in (2,8,25):
        eq((2*k+1)*s.integrate(x**(2*k)*(1-x*x),(x,0,1)),Q(2,2*k+3))
    # PD013: the cubic probe and the paired quartic counterexample.
    eq(s.limit((s.sin(2*x)-2*s.sin(x))/x**3,x,0),-1)
    eq(s.limit((1-s.cos(x))**2/x**4,x,0),Q(1,4))
    for t in (1,2,-3):
        eq(s.limit((s.exp(t*x)+s.exp(-t*x)-2-t*t*x*x)/x**4,x,0),Q(t**4,12))
        eq(s.limit((s.exp(t*x)-1-t*x-t*t*x*x/2)/x**3,x,0),Q(t**3,6))
    # JS009: independent exact sliding integrals and finite pigeonhole witnesses.
    for h in (s.pi/2,s.pi/s.sqrt(2),s.pi/4):
        for n in (2,4,6):
            t=s.symbols('t_r24',real=True)
            eq(s.integrate(s.cos(n*t),(t,x-h,x+h))/(2*h),s.sin(n*h)*s.cos(n*x)/(n*h))
    for M in (8,20,35,60):
        u=mp0.sqrt(2)
        buckets={}
        witness=None
        for j in range(M+1):
            v=j*u
            slot=int(mp0.floor(M*(v-mp0.floor(v))))
            if slot in buckets:
                witness=j-buckets[slot]
                break
            buckets[slot]=j
        check(1<=witness<=M)
        delta=abs(witness*u-mp0.nint(witness*u))
        check(0<delta<mp0.mpf(1)/M)
        check(abs(mp0.sin(witness*mp0.pi*u))<=mp0.pi*delta+mp0.mpf('1e-50'))
    # XZ001: calculate the averages directly, not via the integral identity in the solution.
    for N in (100,101,300,301):
        S=mp0.mpf(0); total=mp0.mpf(0)
        for j in range(1,2*N+1):
            S+=mp0.mpf((-1)**(j-1))/j
            total+=S
            if j==N: prev=total/N
        actual=N**2*(total/N-prev-mp0.log(2))
        expected=mp0.mpf(1)/8 if N%2==0 else -mp0.mpf(3)/8
        check(abs(actual-expected)<mp0.mpf('.009'))
    for N in (1,3,5):
        z=s.integrate(x*(1-(-x)**N)/(1+x)**2,(x,0,1))
        direct=sum(sum(Q((-1)**(n-1),n) for n in range(1,j+1)) for j in range(1,N+1))-N*s.log(2)
        eq(z,direct)
    # XZ013: signed first order cancels in pairs, leaving the critical quadratic drift.
    eq(s.limit((s.log(1+x)-x)/x**2,x,0),-Q(1,2))
    eq(s.limit((s.log(1-x)+x)/x**2,x,0),-Q(1,2))
    for p,q in ((.6,0),(.5,1.5),(.1,-1)):
        a=1.
        for n in range(1,13):
            C=[1,2,6][(n-1)%3]
            direct=fsum(log(1+(-1)**(k-1)/sqrt(k))-p/k-q/(k*log(k)) for k in range(2,n+1))
            check(abs(log(a/C)-direct)<1e-12)
            a*=[2,3,1/6][(n-1)%3]*(1+(-1)**n/sqrt(n+1))*__import__('math').exp((-p-q/log(n+1))/(n+1))
    # ZM017: numerical special-function evaluations independent of the symbolic deductions.
    zeta=mp0.zeta(3)
    for t in ('.12','.27','.41','.499'):
        y=mp0.mpf(t); w=-y/(1-y); l=mp0.log1p(-y)
        check(abs(mp0.polylog(2,w)+mp0.polylog(2,y)+l*l/2)<mp0.mpf('1e-48'))
        exact=mp0.polylog(3,y)+mp0.polylog(3,1-y)+mp0.polylog(3,w)
        form=zeta+mp0.pi**2*l/6-mp0.log(y)*l*l/2+l**3/6
        check(abs(exact-form)<mp0.mpf('1e-48'))
    eq(Q(2,8)-1,-Q(3,4))
    check(abs(mp0.polylog(3,mp0.mpf('.5'))-7*zeta/8+mp0.pi**2*mp0.log(2)/12-mp0.log(2)**3/6)<mp0.mpf('1e-48'))
    # Supplemental expansions: each new calculation gets a direct finite check.
    for n in (1,2,3,4,5,6):
        expect=8/(s.pi*n*n) if n%4==2 else 0
        exact=2/s.pi*(s.integrate((s.pi/2-x)*s.cos(n*x),(x,0,s.pi/2))+s.integrate((x-s.pi/2)*s.cos(n*x),(x,s.pi/2,s.pi)))
        eq(exact,expect)
    for R in (2,3,5):
        for n in (0,1,7):
            eq(1+Q(1,R**n)-1,Q(1,R**n))
    for row in ([1,0,0,0,0,0,0],[1,-1,1,-1,1,-1,1],[1,2,3,4,5,6,7]):
        for m in (1,2,3):
            check(sum(row[2*k-2]+row[2*k-1] for k in range(1,m+1))==sum(row[:2*m]))
            check(sum(row[2*k-1]+row[2*k] for k in range(1,m+1))==sum(row[:2*m+1])-row[0])
    for r in (Q(0),Q(1,3),Q(2,3)):
        eq((1-r)/(1-r*r),1/(1+r))
    for n in (3,7,25,100):
        check(1/(n+1)<log(1+1/n)<1/n)
    ans={(r[0]+'-'+r[1]+'001' if len(r)==7 else r[0]):r[-2] for r in bank}
    for i,k in [('12-PD013','正确。'),('12-XZ001','B'),('12-XZ013','A'),('12-PD007','错误。'),('12-PD009','正确。'),('12-XZ006','B')]:
        check(ans[i]==k)
check_r24_c12()


print(f'第二十四批另通过 {checks-before_round24} 项；二十四批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十五批：难度与解法复评，新增独立数学断言。
before_round25=checks

# Round 25, chapter 8: independent exact checks of rigidity, branch counts and inverse conditions.
def qa99_ch8():
    from sympy import Matrix as V
    from itertools import product
    R=s.Rational
    x,y,z,t=s.symbols('r25g_x r25g_y r25g_z r25g_t',real=True)
    O=V([0,0,0])
    for c in (R(0),R(3,5),R(4,5)):
        u=V([1,0,0]);v=V([c,s.sqrt(1-c*c),0]);originB=V([0,0,2]);A=s.sqrt((1+c)/(1-c)); B=s.sqrt((1-c)/(1+c))
        for th in (0,s.pi/4,s.pi/2,s.pi):
            pp=2*s.cos(th)/s.sqrt(2*(1-c)); qq=2*s.sin(th)/s.sqrt(2*(1+c))
            P=(pp+qq)*u; Q=originB+(pp-qq)*v
            eq((P-Q).norm()**2,8)
            delta=(P+Q-originB)/2
            eq(delta.dot((u+v)/(u+v).norm()),A*s.cos(th))
            eq(delta.dot((u-v)/(u-v).norm()),B*s.sin(th))
        eq(A*B,1);eq((A-B)/(A+B),c)
    J=V([[0,-1],[1,0]])
    seeds=[V([1,0]),V([0,1]),V([R(3,5),R(4,5)])]
    for sign in (-1,1):
        for U in seeds:
            p=U+sign*t*J*U; eq(p.dot(p)-t*t,1)
            for W in seeds+[(-U)]:
                ss=s.solve(list(U-W+sign*t*J*(U+W)),t)
                check(bool(ss)==(W!=-U))
                if W!=-U:
                    tt=ss[t]
                    check((U+sign*tt*J*U-W+sign*tt*J*W).applyfunc(s.simplify)==V([0,0]))
                else:
                    check(sign*J*U==-sign*J*W)
    for angle in (s.pi/6,s.pi/3,s.pi/2):
        M=V([[s.cos(angle),-s.sin(angle),0],[s.sin(angle),s.cos(angle),0],[0,0,-1]])
        for D in (s.diag(1,1,3),s.eye(3)):
            check((M.T*D*M).applyfunc(s.simplify)==D)
        check((M.T*s.diag(1,2,3)*M).applyfunc(s.simplify)!=s.diag(1,2,3))
    for a,b in [(1,1),(2,1),(1,2)]:
        for h in [0,1,2,3,4]:
            for same in [True,False]:
                d=a-b if same else a+b
                expected=None if h==0 and d==0 else (0 if h==0 or abs(d)>h else (1 if abs(d)==h else 2))
                if h==0:
                    check((None if d==0 else 0)==expected)
                else:
                    vv=s.solve((R(d,h))**2+t*t-1,t)
                    check(len(vv)==expected)
                    for t0 in vv:
                        n=V([R(d,h),t0,0]);C1=V([0,0,0]);C2=V([h,0,3])
                        eq(n.norm(),1)
                        p1=C1+a*n; p2=C2+(b if same else -b)*n
                        eq((p1-C1).norm(),a);eq((p2-C2).norm(),b)
                        eq(p1.dot(n),p2.dot(n))
    for qr in [R(1),R(2),R(3)]:
        rho=s.sqrt(5); ar=2*s.sqrt(2-qr*qr/5)
        for sg in (-1,1):
            zz=sg*s.sqrt(2*rho*rho-qr*qr)
            h=(zz+qr)/2;l=(zz-qr)/2;C=V([h,0,l])
            e=V([l,0,-h])/rho; f=V([0,1,0])
            eq(C.norm(),rho);eq(C.dot(e),0);eq(C.dot(f),0)
            for theta in (0,s.pi/4,s.pi/2):
                p=C+2*(s.cos(theta)*e+s.sin(theta)*f)
                eq(p.norm(),3)
                X=p[0]-p[2];Y=p[1]
                eq((X-qr)**2/ar**2+Y**2/4,1)
    for be,ga in [(s.pi/4,s.pi/3),(s.pi/6,s.pi/2),(s.pi/3,s.pi/6)]:
        H=1+2*s.tan(be)**2; eta=4*s.sin(ga)**2/(H*H-1)
        kp=(2+eta+s.sqrt(eta*(eta+4)))/2; km=1/kp
        for k in [km,kp]:eq((H*H-1)*(k-1)**2,4*k*s.sin(ga)**2)
        for al in [0,s.pi/4,s.pi/2,s.pi,4*s.pi/3]:
            kk=(s.sin(be)**2+s.cos(be)**2*s.cos(al)**2)/(s.sin(be)**2+s.cos(be)**2*s.cos(al-ga)**2)
            check(bool(kk>=km) and bool(kk<=kp))
    units=[V(a)/s.sqrt(2) for a in [(1,1,0),(1,0,1),(0,1,1)]]
    for lengths in [[3,1,1],[1,2,2],[1,1,1],[2,2,1]]:
        qv=[1/R(ll) for ll in lengths]; total=sum(qv); lam=1/(sum(qi**2 for qi in qv)-total**2/4)
        cs=[lam*(qi-total/4) for qi in qv]
        eq(sum(qi*ci for qi,ci in zip(qv,cs)),1)
        foot=sum((u*ci for u,ci in zip(units,cs)),O)
        ends=[u*l for u,l in zip(units,lengths)]
        eq(foot.dot(ends[1]-ends[0]),0);eq(foot.dot(ends[2]-ends[0]),0)
        if lengths==[3,1,1]:check(cs[0]<0)
        if lengths==[1,2,2]:check(cs[1]==cs[2]==0)
    # Supplemental old solutions, and preserved objective answers.
    da=V([1,1,s.sqrt(2)]); db=V([1,-1,s.sqrt(2)]);eq(da.dot(db)/(da.norm()*db.norm()),R(1,2))
    for a in (-2,0,3):
        eq(V([0,a,1]).dot(V([-1,1,-a])),0);eq(V([a,-a,-1]).dot(V([0,-1,a])),0)
    for th in (0,s.pi/3,s.pi/2):
        M=V([R(3,2),s.sqrt(3)*s.cos(th)/2,s.sqrt(3)*s.sin(th)/2]);v=V([2,0,0])-M
        eq(v.norm(),1)
        for sig in (-1,1):eq((M+sig*s.sqrt(6)*v).norm(),3)
    keys={}
    for row in bank:
        if len(row)==8:keys[row[0]]=row[6]
        elif len(row)==7 and row[0]=='8':keys['8-'+row[1]+'001']=row[5]
    for ident,key in [('8-XZ005','A'),('8-PD015','错误。'),('8-PD005','正确。'),('8-XZ010','D')]:
        check(keys[ident]==key)
qa99_ch8()


def check_r25_c9():
    a,b,c,x,y,z,u,v,t,m,M,S,T,p,h,k=s.symbols('a b c x y z u v t m M S T p h k',real=True)
    # XZ001: independently recover the map as a gradient and check its null slice.
    E=(x**4+y**4)/4+(x*x+y*y)/2+a*x*y-u*x-v*y
    X=x+x**3+a*y; Y=y+y**3+a*x
    eq(s.diff(E,x)+u,X); eq(s.diff(E,y)+v,Y)
    eq((u**3-v**3)*(u-v)-(u-v)**4/4,3*(u-v)**2*(u+v)**2/4)
    eq((h**4+k**4)/4-(h*h+k*k)**2/8,(h*h-k*k)**2/8)
    for sig in (-1,1):
        eq(X.subs({a:sig,x:t,y:-sig*t}),t**3)
        eq(Y.subs({a:sig,x:t,y:-sig*t}),-sig*t**3)
        for N in (2,5):
            k0=s.sqrt(N-1)
            for sign in (-1,1):
                point={a:sig*N,x:sign*k0,y:-sig*sign*k0}
                eq(X.subs(point),0); eq(Y.subs(point),0)
    eq((2*s.sqrt(2))**3/(2*s.sqrt(2)),8)
    # TK016: eigenvalue computations and signs at the two critical circles.
    f=s.sqrt(1+t*t)+a*s.log(1+t*t)
    eq(s.diff(f,t)/t,(s.sqrt(1+t*t)+2*a)/(1+t*t))
    eq(s.diff(f,t,2),(s.sqrt(1+t*t)+2*a*(1-t*t))/(1+t*t)**2)
    eq(s.diff(f,t,2).subs(t,0),1+2*a)
    for A in (Q(1,6),Q(1,2),2):
        Z=(1+s.sqrt(1+32*A*A))/(4*A)
        eq((z+2*a*(2-z*z)).subs({a:A,z:Z}),0)
        check(Z>s.sqrt(2))
        check((z+2*a).subs({a:A,z:Z})>0)
    for A in (-Q(2,3),-2):
        Z=(-1+s.sqrt(1+32*A*A))/(-4*A)
        eq((z+2*a*(2-z*z)).subs({a:A,z:Z}),0)
        check(1<Z<s.sqrt(2) and Z<-2*A)
        eq((z+2*a*(2-z*z)).subs(z,-2*a),-2*a*(4*a*a-1))
    # PD016: distinct level lines can only have different slopes by losing the uniform gradient bound.
    g=x+x**3
    eq(s.diff(g,x),1+3*x*x); eq(s.diff(g,y),0); eq(s.diff(g,x,3),6)
    sl=x/(y+1)
    eq(sl.subs(x,t*(y+1)),t)
    eq((s.diff(sl,x)**2+s.diff(sl,y)**2).subs(x,t*(y+1)),(1+t*t)/(y+1)**2)
    eq(s.limit(((1+t*t)/(y+1)**2),y,s.oo),0)
    # TK019: derive the inner optima independently and verify every interface.
    F=(x-2*y)**2+a*(x-1)**2
    v0=(a+2*y)/(1+a)
    eq(s.diff(F,x).subs(x,v0),0)
    eq(F.subs(x,v0),a*(2*y-1)**2/(1+a))
    eq(F.subs(x,-1),(-1-2*y)**2+4*a)
    eq(F.subs(x,1),(1-2*y)**2)
    eq(v0.subs(y,-a-Q(1,2)),-1); eq(v0.subs(y,Q(1,2)),1)
    eq((1+4*a-9*a/(1+a)).subs(a,Q(1,2)),0)
    eq((4+a-9*a/(1+a)).subs(a,2),0)
    eq(4+a-9*a/(1+a),(a-2)**2/(a+1))
    eq(F.subs({x:(a-2)/(a+1),y:-1}),9*a/(1+a))
    check((4+a-(1+4*a)).subs(a,Q(1,3))>0)
    # ZM006: angle bound and exact equality in two unequal orthogonal directions.
    for m0,M0 in ((1,4),(2,7),(Q(1,4),Q(3,4))):
        d=s.Matrix((s.sqrt(M0),s.sqrt(m0)))
        g=s.diag(m0,M0)*d
        eq(d.dot(g)/(d.norm()*g.norm()),2*s.sqrt(m0*M0)/(m0+M0))
        eq(g.dot(g),m0*M0*d.dot(d))
        eq(M0*d[1]**2,m0*d[0]**2)
    eq((t-m)*(M-t),(m+M)*t-t*t-m*M)
    eq((m+M)*(u*h*h+v*k*k)-(u*u*h*h+v*v*k*k)-m*M*(h*h+k*k),
       (u-m)*(M-u)*h*h+(v-m)*(M-v)*k*k)
    # ZM007: the two active quadratic profiles cross and cannot form one quadratic.
    for polynomial,other,axis in ((x*x,y*y,{x:1,y:0}),(y*y,x*x,{x:0,y:1})):
        check(polynomial.subs(axis)>other.subs(axis))
        eq(s.diff(polynomial,x).subs({x:0,y:0}),0)
        eq(s.diff(polynomial,y).subs({x:0,y:0}),0)
    eq((x*x-y*y).subs({x:1,y:t}),1-t*t)
    eq((x*x+y*y).subs({x:1,y:1}),2)
    eq(max((x*x).subs(x,1),(y*y).subs(y,1)),1)
    # ZM011: mixed branch data and exact equality of the second jets.
    for sg in (-1,1):
        G=y-x*x+sg*x**4
        eq(G.subs(y,x*x),sg*x**4)
        eq(G.subs(y,2*x*x),x*x+sg*x**4)
        eq(s.diff(G.subs(y,x*x),x,2).subs(x,0),0)
        eq(s.diff(G.subs(y,2*x*x),x,2).subs(x,0),2)
        eq(s.diff(G,x,2).subs(x,0),-2)
        eq(s.diff(G,y),1)
        for z0 in (Q(1,10),-Q(1,10)):
            check(G.subs({y:2*z0*z0,x:z0})>0)
    prod=(y-x*x)*(y-2*x*x)
    for var in (x,y): eq(s.diff(prod,var).subs({x:0,y:0}),0)
    # Eight longer existing solutions: independent local identities and boundary cases.
    F0=x*x-y*y+2*x*y
    eq(F0**2+(x*x-y*y-2*x*y)**2,2*(x*x+y*y)**2)
    eq(F0.subs({x:s.cos(s.pi/8),y:s.sin(s.pi/8)}),s.sqrt(2))
    eq(F0.subs({x:s.cos(5*s.pi/8),y:s.sin(5*s.pi/8)}),-s.sqrt(2))
    eq((a+b)**2/2-(a*a+b*b)/2,a*b)
    eq(abs(sum((1,-1))/s.sqrt(2)),0)
    F1=x*s.exp(y)+y*z+z*z-3
    P0={x:3,y:0,z:0}
    for var,target in zip((x,y,z),(1,3,0)): eq(s.diff(F1,var).subs(P0),target)
    eq(F1.subs({x:3-t*t,y:0,z:t}),0); eq(F1.subs({x:3-t*t,y:0,z:-t}),0)
    eq(F1.subs(x,s.exp(-y)*(3-y*z-z*z)),0)
    eq(s.integrate(a+b*s.cos(t),(t,0,2*s.pi)),2*s.pi*a)
    eq(s.diff(a+b*s.sin(t),t),b*s.cos(t))
    eq((x*x+y*y-1).subs(x,1),y*y)
    eq((y+z*z).subs(y,0),z*z)
    eq(s.diff(x*x+y*y-1,y).subs(y,0),0)
    eq(s.diff(y+z*z,y),1)
    Fc=-x*x-y*y+c*x*y
    eq(Fc.subs({x:(u+v)/s.sqrt(2),y:(u-v)/s.sqrt(2)},simultaneous=True),
       (-1+c/2)*u*u+(-1-c/2)*v*v)
    eq(Fc.subs({c:3,y:x}),x*x)
    eq(Fc.subs({c:3,y:-x}),-5*x*x)
    H=s.exp(x*z)+y*z-s.E-1
    base={x:1,y:1,z:1}
    eq(-(2*s.diff(H,x)-s.diff(H,y)).subs(base)/(s.sqrt(5)*s.diff(H,z).subs(base)),
       (1-2*s.E)/(s.sqrt(5)*(1+s.E)))
    ff=6*t*t-4*t**3
    eq(s.diff(ff,t),12*t*(1-t)); eq(ff.subs(t,1),2)
    check(set(s.solve(ff,t))=={0,Q(3,2)})
    for ht,nn in ((-4,1),(0,1),(1,2),(2,1),(3,0)):
        check(sum(1 for root,multiplicity in s.Poly(ff-ht,t).real_roots(multiple=False) if root>0)==nn)
    objective={(p[0]+'-'+p[1]+'001' if len(p)==7 else p[0]):p[-2] for p in bank}
    for i,k in (('9-XZ001','C'),('9-PD016','错误。'),('9-PD002','正确。'),('9-XZ003','A'),
                ('9-PD004','正确。'),('9-PD006','错误。'),('9-PD009','错误。')):
        check(objective[i]==k)
check_r25_c9()


def check_r25_c10():
    import math
    x,y,z,t,u,v,a,b,c=s.symbols('x y z t u v a b c',real=True)
    h=s.symbols('h',positive=True)
    eps=s.symbols('eps',positive=True)
    # PD014: calculate the first three actual moments on the reference triangle.
    X=1+u+3*v
    Y=2+2*u-v
    tri=lambda f:2*s.integrate(s.integrate(f,(v,0,1-u)),(u,0,1))
    for j in (1,2,3):
        eq(tri(X**j),tri(Y**j))
    # Explicit Newton identities on a generic three-value set.
    vals=(a,b,c)
    hs=lambda n:sum(a**i*b**j*c**(n-i-j) for i in range(n+1) for j in range(n-i+1))
    e1,e2,e3=hs(1),a*b+a*c+b*c,a*b*c
    eq(e1**2-hs(2),e2)
    eq(hs(3)-e1*hs(2)+e2*e1,e3)
    # PD018: diagonal and area thresholds, with a finite-direct transverse comparison.
    for pp in [2,3,4,6]:
        ray=(x*y/((x-y)**2+(x+y)**pp)).subs({x:h,y:h})
        eq(ray,h**(2-pp)/2**pp)
    check(s.integrate(h**-1,(h,0,1))==s.oo)
    eq(s.integrate(h**0,(h,0,1)),1)
    eq(s.integrate(1/(v*v+h**4),(v,-s.oo,s.oo)),s.pi/h**2)
    # PD017: verify the logarithmic coordinate Jacobian and concrete critical models.
    P=s.Matrix([s.exp(-u),s.exp(v-2*u)])
    eq(P.jacobian([u,v]).det(),-s.exp(v-3*u))
    eq(s.integrate(s.exp(-v),(v,0,u)),1-s.exp(-u))
    eq(s.integrate(v,(v,0,u)),u*u/2)
    eq(s.integrate(s.exp(v),(v,0,u))*s.exp(-u),1-s.exp(-u))
    eq(s.integrate(1/(2*h*h),(h,1,s.oo)),Q(1,2))
    check(s.integrate(1/h,(h,1,s.oo))==s.oo)
    # PD021: leading coefficient after a real rotation and a cubic interpolation identity.
    p=lambda x,y:x*x*y+2*y**3-y
    pp=s.Poly(s.expand(p((u-2*v)/s.sqrt(5),(2*u+v)/s.sqrt(5))),u)
    eq(pp.LC(),18/(5*s.sqrt(5)))
    nodes=[-2,-1,1,3]
    cubic=lambda w:7*w**3-2*w+1
    lead=sum(cubic(q)/s.prod(q-r for r in nodes if r!=q) for q in [Q(j) for j in nodes])
    eq(lead,7)
    eq(s.integrate(1,(x,0,eps**Q(1,5))),eps**Q(1,5))
    # PD013: transformed perpendicular directions and radial angular weights.
    n1=s.Matrix([s.cos(t)/2,s.sin(t)])
    n2=s.Matrix([-s.sin(t)/2,s.cos(t)])
    eq(n1.dot(n2),3*s.sin(t)*s.cos(t)/4)
    eq(s.integrate((1+u*u)*u,(u,0,1))*s.pi/2,
       s.integrate((1+u*u)*u,(u,0,1))*2*s.pi/4)
    check(n1.dot(n2).subs(t,s.pi/4)>0)
    # JS007: exact limiting integrals and independent finite-epsilon section quadrature.
    eq(s.integrate(v*v*(1-v*v),(v,-1,1)),Q(4,15))
    eq(s.integrate(v**4*(1-v*v)/2,(v,-1,1)),Q(2,35))
    ev=1e-4
    n=4000
    vs=[-1+2*(j+.5)/n for j in range(n)]
    ws=[max(0,.5-w*w/(1+math.sqrt(1-ev*w*w))) for w in vs]
    vv=2/n*math.fsum(2*r*w*w+2*ev*r**3/3 for w,r in zip(vs,ws))
    mm=2/n*math.fsum(r*w**4+2*ev*r**3*w*w/3+ev**2*r**5/5 for w,r in zip(vs,ws))
    check(abs(vv-4/15)<3e-5);check(abs(mm/vv-3/14)<3e-5)
    # XZ021: actual piecewise primitives (positive parameter) and endpoint matching.
    L=s.symbols('L',positive=True)
    I=lambda top:(s.integrate(t*t/(1+t),(t,0,L/2))+s.integrate((L-t)**2/(1+t),(t,L/2,top)))/4
    lo,hi=I(L),I(1)
    for j in [0,1,2]:
        eq(s.diff(lo,L,j).subs(L,1),s.diff(hi,L,j).subs(L,1))
    eq(s.diff(lo,L,2).subs(L,1),s.log(Q(4,3))/2-Q(1,12))
    eq(s.diff(lo,L,3).subs(L,1)-s.diff(hi,L,3).subs(L,1),Q(1,4))
    # TK014: actual radial integrals on the full shell plus a test density tilt.
    H=s.symbols('H',positive=True)
    t0=Q(1,2)
    vol=s.integrate(s.pi*(H*H-z*z)*(1+t0*z/H),(z,-H,H))
    iv=s.integrate(s.pi*(H*H-z*z)*(a*a+(H*H-z*z)/2)*(1+t0*z/H),(z,-H,H))
    zv=s.integrate(s.pi*z*(H*H-z*z)*(1+t0*z/H),(z,-H,H))
    eq(vol,4*s.pi*H**3/3);eq(iv/vol,a*a+2*H*H/5);eq(zv/vol,H/10)
    # TK006: derivative of exact within-group error in the x part of the objective.
    W=t-t*t/2
    B=t*t/2-t**3/3
    err=Q(1,12)-B**2/W-(Q(1,6)-B)**2/(Q(1,2)-W)
    de=s.diff(err,t)
    eq(de.subs(t,(3-s.sqrt(5))/2),0)
    check(de.subs(t,Q(1,5))<0<de.subs(t,Q(4,5)))
    # TK020: independent geometric strip integration after solving for y.
    eq(2*s.integrate((x-Q(1,2))/(1+x/2),(x,Q(1,2),1)),2+10*s.log(Q(5,6)))
    # XZ007: exact integral for the roof threshold before taking two limits.
    T=s.symbols('T',positive=True)
    V=s.integrate((x-T)**2/(2*x),(x,T,1))
    M=s.integrate((x-T)**3/(6*x),(x,T,1))
    eq(s.limit(V.subs(T,1-h)/h**3,h,0,dir='+'),Q(1,6))
    eq(s.limit(M.subs(T,1-h)/(h*V.subs(T,1-h)),h,0,dir='+'),Q(1,4))
    # TK019: compute per-coordinate moments directly.
    DT=lambda f:6*s.integrate(s.integrate(s.integrate(f,(z,0,1-x-y)),(y,0,1-x)),(x,0,1))
    eq(DT(x),Q(1,4));eq(DT(x*x),Q(1,10));eq(DT(x*y),Q(1,20))
    L=(x+y+z)/s.sqrt(3)
    eq(DT(L*L)-DT(L)**2,Q(1,80))
    # JS011: actual sums at two increasing grids.
    for n in [90,360]:
        sn=math.fsum((k+1)/(n*n+k*k) for k in range(n+1))
        sm=n*n*(sn-math.log(2)/2-(1+math.pi)/(4*n))
        check(abs(sm-2/3)<1/n)
    # ZM010: exact radial model alpha=2 for large finite p and analytic limit.
    p=s.symbols('p',positive=True)
    J=s.pi*(1-s.exp(-p))/p
    eq(s.limit(p*(1-J.subs(p,p+1)/J),p,s.oo),1)
    by_id={row[0]:row for row in bank if len(row)==8}
    for ident,key in [('10-PD014','错误。'),('10-PD018','错误。'),('10-PD017','正确。'),('10-PD021','正确。'),('10-PD013','正确。'),('10-XZ021','C'),('10-XZ007','A')]:
        check(by_id[ident][6]==key)
check_r25_c10()


# Round 25 / chapter 11: independent path, moment, inverse and cutoff checks.
def check_round25_ch11():
    import sympy as s
    Q=s.Rational
    pi=s.pi
    x,y,z,t,u,v,w,a,b,c,d,r,p,q,h,k,l=s.symbols("x y z t u v w a b c d r p q h k l",real=True)
    coords=(x,y,z)
    # JS002: recover the two coefficients, then independently integrate along the actual graph.
    mm,nn=s.symbols("sumroots25 productroots25",real=True)
    g=x*(1-x)*(x*x-mm*x+nn)
    first=s.integrate(x*g.diff(x),(x,0,1))
    second=s.integrate(x*x*g.diff(x),(x,0,1))
    sol=s.solve([first,second],[mm,nn])
    eq(sol[mm],1);eq(sol[nn],Q(1,5))
    eq(s.integrate(x**3*g.subs(sol).diff(x),(x,0,1)),-Q(1,700))
    # TK017: direct integration along 16 straight edges, preserving cumulative state.
    P=[(0,0),(p,0),(p,1),(0,1),(0,0)]
    M=[(0,0),(0,1),(-q,1),(-q,0),(0,0)]
    A=B=J=0
    for L in [P,M,list(reversed(P)),list(reversed(M))]:
        for (x0,y0),(x1,y1) in zip(L,L[1:]):
            X=x0+(x1-x0)*t;Y=y0+(y1-y0)*t
            f=Y*X.diff(t); g=X**2*Y.diff(t)
            inc=s.integrate(f,(t,0,t))
            J+=s.integrate((A+inc)*g,(t,0,1))
            A+=inc.subs(t,1); B+=s.integrate(g,(t,0,1))
    eq(A,0);eq(B,0);eq(J,p*q*(p+q))
    # ZM008: independently sum oriented area vectors from the two triangle decompositions.
    L=s.Matrix([0,0,a]);M=s.Matrix([1,0,b]);N=s.Matrix([1,1,c]);P=s.Matrix([0,1,d])
    tri=lambda U,V,W:(V-U).cross(W-U)/2
    A0=tri(L,M,N)+tri(L,N,P);A1=tri(L,M,P)+tri(M,N,P)
    for w0 in A0-A1:eq(w0,0)
    data={a:1,b:3,c:6,d:2}
    for w0 in A0.subs(data)-s.Matrix([-3,-2,1]):eq(w0,0)
    VAC=(2*a+b+2*c+d)/6; VBD=(a+2*b+c+2*d)/6
    eq(VAC-VBD,(a+c-b-d)/6);eq(VAC.subs(data),Q(19,6));eq(VBD.subs(data),Q(17,6))
    # ZM009: independently check masses, both flux formulas, and continuity at the active-set switch.
    beta=s.symbols("beta25",positive=True); kk=1-beta
    psi=lambda h0: u*h0-h0*h0/2
    mass2=s.integrate(u-l,(u,l,l/kk))+s.integrate(beta*u,(u,l/kk,1))
    out2=s.integrate(psi(u-l),(u,l,l/kk))+s.integrate(psi(beta*u),(u,l/kk,1))
    out1=s.integrate(psi(u-l),(u,l,1))
    eq(mass2,beta*(1-l*l/kk)/2)
    eq(out2,(beta-beta**2/2)/3-beta*l**3/(3*kk))
    eq(out1,(1-l)**2/2-(1-l)**3/3)
    eq((out2-out1).subs(l,kk),0)
    # PD015: explicit nonlinear function-value map and actual centered disk average.
    U=x*x+y*z;V=x*z-y;y0=U**2+V;z0=U+V**2
    grad=lambda f:s.Matrix([f.diff(K) for K in coords])
    corr=grad(y0).cross(grad(z0))-(4*U*V-1)*grad(U).cross(grad(V))
    for w0 in corr:eq(w0,0)
    mu=(4*(p+l*r*s.cos(t))*(q+l*r*s.sin(t))-1)
    eq(s.integrate(mu*r,(t,0,2*pi),(r,0,1))/pi,4*p*q-1)
    # PD010: independent signed and unsigned cap integration for a sphere.
    rr=s.symbols("rr25",positive=True)
    eq(2*pi*rr*s.integrate(z/rr,(z,-rr,rr)),0)
    eq(4*pi*rr*s.integrate(z/rr,(z,0,rr)),2*pi*rr**2)
    # PD017: radial inverse for a deliberately non-radial divergence, and constants realizing both bounds.
    f=1+x*x+2*y*z-z
    X=s.Matrix(coords)
    F=X*s.integrate(t*t*f.subs({x:t*x,y:t*y,z:t*z},simultaneous=True),(t,0,1))
    eq(sum(F[i].diff(J) for i,J in enumerate(coords)),f)
    for K in F.cross(X):eq(K,0)
    eq(s.integrate(p*t*t,(t,0,1)),p/3)
    # TK002 and JS004: direct independent parameter checks.
    eq(s.integrate(2*t*s.sqrt(5),(t,0,2*pi)),4*s.sqrt(5)*pi**2)
    eq(s.integrate(s.sqrt(5)*z/2,(z,0,4*pi)),4*s.sqrt(5)*pi**2)
    eq(s.integrate(9*t**5,(t,0,1)),Q(3,2))
    eq(s.integrate(2,(t,0,1)),2)
    # XZ012 and JS021: derivative of far-field integrand and length difference.
    v=s.symbols("inverse_a25",positive=True)
    scaled=2*(1+v*t)/((1+v*t)**2+v*v)
    eq(scaled.subs(v,0),2)
    eq(pi*s.integrate(2*(1-t*t),(t,-1,1)),8*pi/3)
    hh=s.symbols("abs_h25",positive=True)
    eq((pi*r/2+hh)**2-((pi*r/2)**2+hh**2),pi*r*hh)
    # TK003: correct orientation, negative inner piece, and normalization on the ellipse.
    phi=s.integrate(s.integrate((2*(4*r*r*s.cos(t)**2+r*r*s.sin(t)**2)-1)*2*r,(r,0,1)),(t,0,2*pi))
    eq(phi,3*pi)
    neg=2*pi*s.integrate((2*r*r-1)*r,(r,0,1/s.sqrt(2)))
    eq(neg,-pi/4);eq(phi-neg,13*pi/4)
    # PD014 and XZ016: separate geometric/weighted checks and direct side closure.
    eq(2*(2-1),2);eq(8-(4**3-3**3),-29)
    x0=s.cos(t);y0=s.sin(t)
    eq(s.integrate(x0*y0*(1+x0*y0)**2,(t,0,2*pi)),pi/2)
    # Structure checks can run against any bank supplied to this standalone segment.
    known={z[0]:z for z in bank if len(z)==8}
    for key,want in (("11-PD015","正确。"),("11-PD010","正确。"),("11-PD017","正确。"),("11-XZ012","B"),("11-XZ016","C")):
        if key in known: check(known[key][6]==want)
check_round25_ch11()


# Round 25 chapter 12: exact coefficient identities, endpoint probes, and sharpness examples.
def check_r25_c12():
    from fractions import Fraction as F
    from math import fsum, log, pi, sin
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=55
    x=s.symbols('x_r25_c12',real=True)
    Q=s.Rational
    # ZM002: finite Abel identity and independent polylog test of the two logarithmic coefficients.
    for N in (2,3,5,8):
        a=[Q((-1)**j,j+1) for j in range(N+1)]
        A=[sum(a[:j+1]) for j in range(N+1)]
        eq(sum(a[n]*x**n for n in range(N+1)),(1-x)*sum(A[n]*x**n for n in range(N))+A[N]*x**N)
    for c,d,e in ((2,1,0),(0,3,1),(-1,2,-.5)):
        for v in ('1e-13','1e-23'):
            hh=mp0.mpf(v);r=1-hh
            B=d*mp0.pi**2/6+e*mp0.zeta(3)
            Ar=(-c*mp0.log(hh)+d*mp0.polylog(2,r)+e*mp0.polylog(3,r))/r
            test=(Ar+c*mp0.log(hh)-B)/(hh*mp0.log(1/hh))
            check(abs(test-(c-d))<.2)
    # ZM008: numerical small-angle Riemann sum (alpha=1/2) and positivity of a half-wave pair.
    for theta in (1/50,1/90):
        N=65000
        value=theta**.5*fsum(sin(n*theta)/n**.5 for n in range(1,N+1))
        check(abs(value-(pi/2)**.5)<.1)
    for a in (mp0.mpf('.23'),mp0.mpf('.5'),mp0.mpf('.77')):
        pair=mp0.quad(lambda u:mp0.sin(u)*(u**(-a)-(u+mp0.pi)**(-a)),[0,mp0.pi/2,mp0.pi])
        check(pair>0)
    # JS005: explicit triangle low harmonics; the two exact fixed-first-moment constructions.
    for h in (s.pi/4,s.pi/6):
        for n in (1,2):
            eq(2/h*s.integrate((1-x/h)*s.cos(n*x),(x,0,h)),2*(1-s.cos(n*h))/(n*n*h*h))
    for tt in (-.8,0,.31,.81):
        e=mp0.mpf('.15')
        b1=2*(1-mp0.cos(e))/e**2
        b2=2*(1-mp0.cos(2*e))/(4*e**2)
        c=mp0.acos(tt/b1)
        l=b2*mp0.cos(2*c);u=b2
        w=(1+tt/b1)/2
        check(abs(b1*(2*w-1)-tt)<mp0.mpf('1e-50'))
        check(2*tt**2-1<l<u<1)
    # PD016: sparse witness and the critical exponents.
    for j in (3,7,12):
        for al,p,ss in ((.7,1.,2.),(2.,.5,1.5),(.75,1.2,2.)):
            a=2**(-al*j)*j**(-ss)
            check(abs(2**(al*j)*a-j**(-ss))<1e-15)
            left=2**(j-1)*a**p
            right=2**(j*(1-al*p)-1)*j**(-ss*p)
            check(abs(left/right-1)<1e-12)
    for p in (Q(1),Q(3,2),Q(4)):
        al=1/p
        eq(1-al*(p-1),al)
    # JS011: integrate the exact kernel directly for the slope-jump benchmark.
    for d0 in ('1e-5','1e-8','1e-12'):
        d=mp0.mpf(d0);r=1-d
        K=lambda t:(1-r*r)/(d*d+2*r*(1-mp0.cos(t)))
        zero=mp0.quad(K,[0,d,mp0.mpf('.2'),mp0.pi])
        check(abs(zero-mp0.pi)<mp0.mpf('1e-31'))
        T=mp0.quad(lambda t:t*K(t),[0,d,mp0.mpf('.2'),mp0.pi])
        check(abs(T/(mp0.pi*d*mp0.log(1/d))-2/mp0.pi)<mp0.mpf('.1'))
    # PD018: finite spectral moments give the sign and exact central-difference factor.
    for N in (1,3,6):
        a=[Q(1,n+2) for n in range(1,N+1)]
        f=sum(v*s.cos(n*x) for n,v in enumerate(a,1))
        eq(s.limit(2*(f.subs(x,0)-f)/x**2,x,0),sum(n*n*v for n,v in enumerate(a,1)))
    for j in (1,2,4,7):
        n=2**j; a=F(1,2**(2*j)*j*j)
        check(n*n*a==F(1,j*j));check(n**3*a==F(2**j,j*j))
    # Thin-solution checks: normalized tail, block excursions, grid offset, staircase count and log drift.
    for N in (1,3,8):
        rr=Q(1,2)
        direct=sum(rr**n for n in range(N+1,N+12))
        eq(direct/rr**(N+1),(1-rr**11)/(1-rr))
    for vals in ((F(-2),F(1),F(3)),(F(2),F(-3),F(1),F(-4)),(F(0),F(1))):
        pos=sum(v for v in vals if v>=0)
        neg=-sum(v for v in vals if v<0)
        check(pos==(sum(map(abs,vals))+sum(vals))/2)
        check(sum(sorted(vals,reverse=True)[:sum(v>=0 for v in vals)])==pos)
        check(sum(sorted(vals)[:sum(v<0 for v in vals)])==-neg)
    eq(s.diff(1/(1+x*x),x,2),(6*x*x-2)/(1+x*x)**3)
    for N in (1,2,5,9):
        eq(sum(k*(2*k-1) for k in range(1,N+1)),Q(N*(N+1)*(4*N-1),6))
    for P in (.2,.35,.5):
        N=10000
        real=fsum(log(1+(-1)**n/n**P) for n in range(2,N+1))
        if P<.5:
            target=-N**(1-2*P)/(2*(1-2*P))
            check(abs(real/target-1)<.2)
        else:
            check(abs(real/log(N)+.5)<.2)
    ans={(r[0]+'-'+r[1]+'001' if len(r)==7 else r[0]):r[-2] for r in bank}
    for i,k in [('12-PD016','错误。'),('12-PD018','错误。'),('12-PD003','正确。'),('12-PD005','正确。')]:
        check(ans[i]==k)
check_r25_c12()


print(f'第二十五批另通过 {checks-before_round25} 项；二十五批累计 {checks} 项独立数学回归和客观题键检查。')

# 第二十六批：正文语言、分段和压轴题复评后的新增数学验证。
before_round26=checks

# 第26批编校重点：不以版式变化替代边界与系数复核。
def qa100_root():
    from sympy import Matrix as V
    x,y,t,z,r=s.symbols('qa26_x qa26_y qa26_t qa26_z qa26_r',real=True)
    q=(s.exp(x)-1)/x
    eq(s.limit(q,x,0),1)
    eq(s.limit(x*q,x,0),0)
    w=s.exp(x)-1
    eq(s.integrate(w,(x,0,1)),s.E-2)
    eq(s.integrate(x*w,(x,0,1)),s.Rational(1,2))
    eq(s.integrate(x*w/2,(x,0,1)),s.Rational(1,4))
    eq(s.integrate(x*x/2,(x,0,1)),s.Rational(1,6))
    eq(2*s.integrate(x,(x,0,s.pi/2)),s.pi**2/4)
    eq(s.integrate(x*x,(x,0,s.pi/2))+s.integrate(x*(s.pi-x),(x,s.pi/2,s.pi)),s.pi**3/8)
    eq(s.integrate(s.pi*(s.pi-2*t)/2,(t,0,s.pi/2)),s.pi**3/8)
    eq(s.integrate(s.sin(t),(t,0,s.pi)),2)
    eq(s.integrate(-s.sin(t),(t,0,s.pi)),-2)
    theta=s.pi/3
    for n in range(2,18):
        eq(s.sin((n+1)*theta)-2*s.cos(theta)*s.sin(n*theta)+s.sin((n-1)*theta),0)
    F=s.atan((2*x-1)/s.sqrt(3))+s.pi/6
    eq(s.diff(F,x),s.sqrt(3)/(2*(1-x+x*x)))
    for X,Fval in ((0,0),(1,s.pi/3),(-1,-s.pi/6)):
        eq(F.subs(x,X),Fval)
    for N in (1,2,4,11,25):
        K=range(1,N+1)
        S2=sum(k*k for k in K);S4=sum(k**4 for k in K)
        A=1/(2*N+1-2*s.Rational(S2*S2,S4))
        vals=[2*A*(1-k*k*s.Rational(S2,S4)) for k in K]
        eq(A+sum(vals),1)
        eq(sum(k*k*c for k,c in zip(K,vals)),0)
        eq(A*A+sum(c*c for c in vals)/2,A)
        check(A>0)
    eq(1/(2-2*s.Rational(1,3)**2/s.Rational(1,5)),s.Rational(9,8))
    eq(s.limit(r/(1+r),r,1,dir='-'),s.Rational(1,2))
    eq(s.limit((1-s.exp(-t))/t,t,0,dir='+'),1)
    eq(s.diff(r/(1-r),r)*r*(1-r)**2,r)
    m=s.Rational(3,2); a=s.Rational(7,5)
    f=lambda u,v: 3*u-2*v+a*v*v
    # 横坐标 b(y)=my+y²；复合的线性项减去水平偏导贡献后恰得 f_y。
    G=f(m*y+y*y,y)
    eq(s.diff(G,y).subs(y,0)-3*m,-2)
    eq(s.limit((y*y)**s.Rational(1,1)/y,y,0),0)
    rr=s.sqrt(x*x+y*y); fxy=rr**3+rr*y
    eq(-y*s.diff(fxy,x)+x*s.diff(fxy,y),rr*x)
qa100_root()

# Round 26, chapter 8: exact checks of geometric inverse conditions, regimes, and sharpness.
def qa100_c8():
    from sympy import Matrix as V
    from itertools import product
    R=s.Rational
    x,y,z,t,p=s.symbols('r26g_x r26g_y r26g_z r26g_t r26g_p',real=True)
    O=V([0,0,0]); C=V([1,-1,2]); n=V([1,1,1]); H=V([R(4,3),-R(2,3),R(7,3)])
    high,low,Xmax=V([R(2,3),-R(4,3),R(11,3)]),V([2,0,1]),V([R(8,3),-R(4,3),R(5,3)])
    for v in (high,low,Xmax):
        eq(v.dot(n),3);eq((v-C).norm()**2,3)
    eq((C-H).norm()**2,R(1,3))
    for a in (R(0),R(2,3),R(1),R(3,2),R(2),R(7,3),R(8,3)):
        zp=3-a/2+s.sqrt(a*(8-3*a))/2; zm=3-a/2-s.sqrt(a*(8-3*a))/2
        for rr in (zp,zm):
            v=V([a,3-a-rr,rr])
            eq(v.dot(n),3);eq((v-C).norm()**2,3)
        check(zp<=high[2] and zm>=low[2])
    # Tangent cells from independently expanded distances.
    rr=s.symbols('r26g_R',positive=True)
    radius2=(p-t)**2+y*y
    eq((t+rr)**2-(t-x)**2,(x+rr)*(2*t+rr-x))
    eq((t-rr)**2-(t-x)**2,(x-rr)*(2*t-x-rr))
    for h,r,tan_type,yes in [(R(-3),R(1),0,False),(R(-2),R(1),0,True),(R(0),R(2),0,True),(R(5),R(1),0,False),(R(5),R(3,2),0,True),(R(2),R(3),1,True),(R(3),R(5,2),1,True),(R(1),R(1,2),-1,True),(R(-1),R(1,4),-1,True),(R(3),R(1),-1,False)]:
        R0=R(2)
        sq=(r+R0)**2-(r-h)**2 if tan_type==0 else (r-R0)**2-(r-h)**2
        ok=bool(sq>=0) and (tan_type==0 or tan_type==1 and r>R0 or tan_type==-1 and r<R0)
        check(ok==yes)
    # A half-turn about a horizontal axis acts by reflection in the horizontal coordinates.
    first=V([1,0,0]); gap=V([0,0,2])
    for ang in (s.pi/6,s.pi/4,s.pi/2):
        other=V([s.cos(ang),s.sin(ang),0]);v=V([x,y,z])
        half=lambda P,C0,n0:C0+2*n0*n0.dot(P-C0)-(P-C0)
        once=half(half(v,O,first),gap,other)
        eq(once[0],x*s.cos(2*ang)-y*s.sin(2*ang));eq(once[1],x*s.sin(2*ang)+y*s.cos(2*ang));eq(once[2],z+4)
    # Orthocenter: verify exact oblique-plane linear model and both leg cases.
    a,b,s0=s.symbols('r26g_a r26g_b r26g_s',real=True)
    U=V([a,s0*b]);W=V([-b,s0*a]);eq(U.dot(W),(s0*s0-1)*a*b)
    E=V([1,0]);F=V([0,R(2,3)]);eq(E.dot(F),0)
    check((E+F).dot(-E+F)!=0)
    for a,b,c in [(3,2,1),(3,3,1),(2,2,2)]:
        ds=[]
        for e1,e2,e3 in product((-1,1),repeat=3):
            A=e1*a;B=e2*b;C=e3*c
            P=V([A+B-C,A+C-B,B+C-A])/s.sqrt(2)
            eq(s.Abs(P[0]+P[1])/s.sqrt(2),a)
            eq(s.Abs(P[0]+P[2])/s.sqrt(2),b)
            eq(s.Abs(P[1]+P[2])/s.sqrt(2),c)
            ds.append(P.dot(P))
        base=R(3,2)*(a*a+b*b+c*c)
        eq(min(ds),base-a*b-a*c-b*c);eq(max(ds),base+a*b+a*c-b*c)
        check(ds.count(min(ds))==2 and ds.count(max(ds))==2*[a,b,c].count(a))
    for phi in (s.pi/3,s.pi/4,s.pi/6):
        C0=s.cos(phi/2); S0=s.sin(phi/2); cc=s.cos(phi); A=V([C0,S0,0]);B=V([C0,-S0,0])
        for zz,want in [(S0/C0,2),(S0/(2*C0),4)]:
            rho2=1-zz*zz
            sp=s.sqrt(s.simplify(cc+S0*S0*rho2)); sm=s.sqrt(s.simplify(C0*C0*rho2-cc))
            normals={tuple(V([ep*sp,em*sm,zz]).applyfunc(s.simplify)) for ep,em in product((-1,1),repeat=2)}
            check(len(normals)==want)
            for coords in normals:
                N=V(coords); U=A-N*N.dot(A);W=B-N*N.dot(B)
                eq(N.norm()**2,1);eq(U.dot(W),0)
                check(U.norm()>0 and W.norm()>0)
    for t0,u0 in product((R(1,2),R(1),R(3,2)),repeat=2):
        A=V([-1,0,0]);B=V([1,0,0]);C=V([0,t0,0]);D=V([0,0,u0])
        hh=max(0,(t0*t0-1)/(2*t0));kk=max(0,(u0*u0-1)/(2*u0))
        center=V([0,hh,kk]); rad2=1+hh*hh+kk*kk
        wC=hh/t0;wD=kk/u0;w0=(1-wC-wD)/2
        vertices=[A,B,C,D];weights=[w0,w0,wC,wD]
        check(sum((q*w for q,w in zip(vertices,weights)),O)==center)
        actual=[(v-center).dot(v-center) for v in vertices]
        check(actual[0]==rad2==actual[1]);check((actual[2]==rad2)==(t0>=1));check((actual[3]==rad2)==(u0>=1))
        X=V([R(1,3),R(-2,7),R(5,9)])
        eq(sum(w*(v-X).dot(v-X) for v,w in zip(vertices,weights)),rad2+(X-center).dot(X-center))
    # Selected explanatory checks and unchanged keys.
    e1=V([1,0,0]);e2=V([R(3,5),R(4,5),0]);P=V([3,4,1])
    dproj=lambda X,d:X.dot(d)*d
    P1=dproj(dproj(P,e1),e2);P2=dproj(dproj(P1,e1),e2)
    eq(P2.norm(),P1.norm()*R(9,25))
    for bb,aa in [(R(0),R(0)),(R(1),R(1)),(R(1),R(0)),(R(3),R(0))]:
        if bb>0:
            rad2=1-aa*aa; hh=(bb*bb+rad2-1)/(2*bb)
            eq(rad2-hh*hh,(((1+s.sqrt(rad2))**2-bb*bb)*(bb*bb-(1-s.sqrt(rad2))**2))/(4*bb*bb))
    key={}
    for row in bank:
        if len(row)==8:key[row[0]]=row[6]
        elif len(row)==7 and row[0]=='8':key['8-'+row[1]+'001']=row[5]
    for i,k in [('8-XZ013','A'),('8-PD014','正确。'),('8-XZ015','A'),('8-PD006','正确。'),('8-PD002','错误。')]:
        check(key[i]==k)
qa100_c8()

def check_r26_c9():
    x,y,z,u,v,w,k,a,b,c,h,t,r,p,q,L=s.symbols('x y z u v w k a b c h t r p q L',real=True)
    # JS007: minimize the squared distance on both envelope pieces.
    D=(u-k)**2+w+((u*u-w)/2-a)**2
    W0=u*u-2*a-2
    eq(s.diff(D,w).subs(w,W0),0);eq(s.diff(D,w,2),Q(1,2))
    eq(D.subs(w,W0),(u-k)**2+u*u-2*a-1)
    eq(D.subs(w,W0).subs(u,k/2),k*k/2-2*a-1)
    eq(s.diff(D.subs(w,0),u),u**3+2*(1-a)*u-2*k)
    eq(s.diff(D.subs(w,0),u).subs(a,u*u/2-1),4*u-2*k)
    eq(W0.subs(u,k/2),2*(k*k/8-1-a))
    eq((u**3+2*(1-a)*u-2*k).subs(u,k/2).subs(a,k*k/8-1),0)
    # XZ004: verify dyadic cancellation, and the sharp distinction from a symmetric difference.
    f=1+a*t+b*t*t/2+t**3
    eq(f.subs(t,2*t)-2*f+f.subs(t,0),b*t*t+6*t**3)
    eq((t*s.Abs(t)).subs(t,-t)+t*s.Abs(t),0)
    for n in range(1,6):
        eq(2**n*(t/s.Integer(2)**n)**3+sum(2**(j-1)*6*(t/s.Integer(2)**j)**3 for j in range(1,n+1)),t**3)
        eq(sum(Q(1,2**(j+1)) for j in range(1,n+1)),Q(1,2)-Q(1,2**(n+1)))
    # ZM009: differentiate a polynomial difference quotient independently from integration.
    H=s.div(x**5-y**5,x-y,x)[0]
    eq(H,s.integrate(5*(t*x+(1-t)*y)**4,(t,0,1)))
    d=s.Matrix((h,k))
    eq(d.dot(s.hessian(H,(x,y))*d),s.integrate(60*(t*x+(1-t)*y)**2*(t*h+(1-t)*k)**2,(t,0,1)))
    eq(s.det(s.hessian(H,(x,y)).subs({x:0,y:0})),0)
    for X,Y in ((1,1),(1,2),(-2,2)):
        check(s.det(s.hessian(H,(x,y)).subs({x:X,y:Y}))>0)
    for poly in (x**4,x*x-x**4):
        if poly==x**4:
            check(s.diff(poly,x,2).subs(x,0)==0)
        else:
            check(s.diff(poly,x,2).subs(x,1)<0)
    # PD024: cutoff matching and positivity, and values in the three separate regions.
    chi=10*t**3-15*t**4+6*t**5
    eq(chi.subs(t,0),0); eq(chi.subs(t,1),1)
    eq(s.diff(chi,t),30*t*t*(1-t)**2)
    for j in (1,2):
        eq(s.diff(chi,t,j).subs(t,0),0);eq(s.diff(chi,t,j).subs(t,1),0)
    bump=(Q(1,4)-t)**3
    for j in (0,1,2):
        eq(s.diff(bump,t,j).subs(t,Q(1,4)),0)
    eq(2*bump.subs(t,0),Q(1,32))
    # TK015: coefficients and the mixed radial/angular derivatives at all six roots.
    F=s.exp(r*s.cos(t))*s.cos(r*s.sin(t))
    for j in range(5):
        eq(s.expand_trig(s.diff(F,r,j).subs(r,0)-s.cos(j*t)),0)
    for i in range(6):
        theta=s.pi/6+i*s.pi/3
        A=s.cos(3*t)/6; B=s.cos(4*t)/24
        der=s.diff(A,t).subs(t,theta)
        eq(A.subs(t,theta),0)
        check(der!=0)
        offset=s.cos(4*theta)/(12*s.sin(3*theta))
        eq(der*offset+B.subs(t,theta),0)
    # TK018: symbolic determinant for a general perspective, and test all sign regimes.
    yp=s.symbols('yp',positive=True)
    G=s.Function('G')(t)
    A=s.diff(G,t,2)
    B=(a-1)*s.diff(G,t)-t*A
    C=a*(a-1)*G-2*(a-1)*t*s.diff(G,t)+t*t*A
    eq(A*C-B*B,(a-1)*(a*G*A-(a-1)*s.diff(G,t)**2))
    H=(1+t*t)**b
    # Rewrite with a positive auxiliary base rather than imposing unneeded exponents on symbols.
    eq(s.diff(H,t,2)/(2*b*(1+t*t)**(b-2)),1+(2*b-1)*t*t)
    eq((a*H*s.diff(H,t,2)-(a-1)*s.diff(H,t)**2)/(2*b*(1+t*t)**(2*b-2)),
       a+(2*b-a)*t*t)
    eq((1+(2*b-1)*t*t).subs(t*t,a/(a-2*b)),2*b*(a-1)/(a-2*b))
    for aa,bb,xx,sgn in ((1,2,2,0),(2,2,5,1),(3,1,0,1),(3,1,3,-1),
                         (3,1,s.sqrt(3),0),(Q(1,2),1,0,-1),(-2,1,2,-1)):
        f=yp**aa*(1+x*x/yp**2)**bb
        HD=s.hessian(f,(x,yp)).subs({x:xx,yp:1})
        eq(s.sign(s.simplify(HD.det())),sgn)
    # ZM020: certify the extremal contacts and gap of the semi-disc approximation.
    lam=s.symbols('lam',positive=True)
    c0=lam-1
    delta=(lam-1)**2/(4*lam)
    affine=(1-delta)/2+c0*y
    error=x*x+lam*y*y-affine
    for X,Y in ((-1,0),(1,0),(0,1)):
        eq(error.subs({x:X,y:Y}), (1+delta)/2)
    eq(error.subs({x:0,y:c0/(2*lam)}),-(1+delta)/2)
    eq(s.diff(1+(lam-1)*y*y-c*y,y,2),2*(lam-1))
    eq((lam*y*y-c*y).subs(y,c/(2*lam)),-c*c/(4*lam))
    # Explanation-only details: direct substitution, orientation and all objective promises.
    G=b*t-a**3*t**3
    eq(s.diff(G,t).subs(t,0),b)
    eq((y-x**3).subs(y,x**3),0)
    equation=z*z+(2+a*h)*z-(-1+b*h)
    eq((2+a*h)**2+4*(-1+b*h),4*(a+b)*h+a*a*h*h)
    eq(equation.subs(b,-a),(z+1)*(z+1+a*h))
    V=s.log(u)**2+s.log(u)+c*(v-u*u)
    eq(V.subs(v,u*u),s.log(u)**2+s.log(u))
    eq(s.diff(V,u).subs(u,1),1-2*c);eq(s.diff(V,v),c)
    eq(s.diff(V.subs(v,u*u),u).subs(u,1),1)
    for (X,Y), (gx,gy), obs in (((0,0),(1,2),3),((1,0),(2,1),-3),((0,1),(1,-1),0)):
        eq(gx*(3*Y-1)+gy*(-3*X+2),obs)
    plane=2*a*x+4*b*y-z-1
    eq(plane.subs({x:0,y:0,z:2}),-3)
    eq((1+4*a*a+16*b*b).subs(a*a,1-2*b*b),5+8*b*b)
    eq(3/s.sqrt((5+8*b*b).subs(b,1/s.sqrt(2))),1)
    Ea,Eb=s.exp(h)-1,s.exp(k)-1
    eq(s.det(s.Matrix(((Ea,Eb),(Ea+h*h,Eb-k*k)))),-Ea*k*k-Eb*h*h)
    eq(s.limit(Ea/h,h,0),1)
    opt=s.Matrix((3,-2,-1))
    obs=s.Matrix((4,-1,0))
    eq((obs-opt).dot(obs-opt),3)
    eq(sum(opt),0)
    guess=s.Matrix((3,-3/Q(2)+s.sqrt(3)*(-1/s.sqrt(3))/2,-3/Q(2)-s.sqrt(3)*(-1/s.sqrt(3))/2))
    check(guess==opt)
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for i,k0 in (('9-XZ004','B'),('9-PD024','错误。'),('9-PD005','错误。'),
                 ('9-XZ017','C'),('9-XZ018','D')):
        check(objective[i]==k0)
check_r26_c9()

def ga100_ch10():
    from collections import defaultdict
    from itertools import product
    x,y,z,r,t,theta=s.symbols('x y z r t theta', real=True)
    A,m,v,b,c=s.symbols('A m v b c', positive=True)

    # ZM001: exact annulus moments, entire ray parameter, endpoint.
    u=m/A-A/2
    eq(s.integrate(1,(x,u,u+A)),A)
    eq(s.integrate(x,(x,u,u+A)),m)
    eq(s.integrate(x*x,(x,u,u+A)),m*m/A+A**3/12)
    eq((m*m/A+A**3/12).subs(m,A*A/2),A**3/3)
    e=s.symbols('e', positive=True)
    L=A-b+e/b
    eq(s.integrate(x,(x,0,A-b))+s.integrate(x,(x,L,L+b)),A*A/2+e)
    tail=s.integrate(x*x,(x,0,A-b))+s.integrate(x*x,(x,L,L+b))
    eq(tail.subs({A:2,b:2,e:3}),79*Q(1,6))  # directly integrate over [3/2,7/2]
    check(s.limit(tail.subs({A:2,e:3}),b,0,dir='+')==s.oo)

    # ZM014: rational parameter endpoints; nontrivial frustum placement.
    for alpha in [Q(-1,2),0,3]:
        for width, goal in [((1-z)**2,(alpha+1)/(alpha+4)),(z*z,(alpha+3)/(alpha+4))]:
            eq(s.integrate(z**(alpha+1)*width,(z,0,1))/s.integrate(z**alpha*width,(z,0,1)),s.sympify(goal) if alpha==Q(-1,2) else Q(alpha+(1 if width==(1-z)**2 else 3),alpha+4))
    eq(s.integrate(z*Q(1,4),(z,0,1))/s.integrate(Q(1,4),(z,0,1)),Q(1,2))

    # ZM016: exact ramp meeting both moments; lower/upper residual identities.
    eps,w=s.symbols('eps w', positive=True)
    e0=Q(1,8); k0=Q(3,4); b0=Q(1,3)
    moms=[s.integrate((k0*x/e0)**j,(x,0,e0))+s.integrate(k0**j,(x,e0,e0+b0)) for j in (1,2,3)]
    vv,mm,nn=moms
    eq(vv,k0*(b0+e0/2));eq(mm,k0*k0*(b0+e0/3));eq(nn,k0**3*(b0+e0/4))
    eq(vv*k0-e0*k0*k0/6,mm)
    check(vv**2<mm<vv and mm**2/vv<nn<mm-(vv-mm)**2/(1-vv))
    lower=s.expand(w*(w-m/v)**2)
    upper=s.expand((1-w)*(w-(v-m)/(1-v))**2)
    eq(lower.coeff(w,3),1);eq(upper.coeff(w,3),-1)
    eq(s.expand(1-3*v+3*m-(1-2*v+m)**2/(1-v))-(m-(v-m)**2/(1-v)),0)

    # JS001: radial moments independently by t=1-r^2; angle reversal.
    eq(s.integrate(s.sqrt(t),(t,0,1)),Q(2,3))
    eq(s.integrate((1-t)*s.sqrt(t),(t,0,1)),Q(4,15))
    alpha,beta=s.symbols('alpha beta', real=True)
    eq(s.integrate(s.cos(2*theta),(theta,beta-alpha,beta+alpha)),s.cos(2*beta)*s.sin(2*alpha))
    eq(s.integrate(s.sin(2*theta),(theta,beta-alpha,beta+alpha)),s.sin(2*beta)*s.sin(2*alpha))
    eq((s.sin(2*alpha)/(5*alpha)).subs(alpha,s.pi/6),3*s.sqrt(3)/(5*s.pi))

    # JS013: pointwise closed forms independently using geometric generating function.
    aa=s.symbols('aa', positive=True)
    tt=s.exp(-aa)
    G=1/(aa*(1+tt))
    eq(-s.diff(s.log(G),aa),1/aa-tt/(1+tt))
    pp=tt**2/(1+tt**2)
    eq(1/aa-tt/(1+tt)+pp,1/aa-tt*(1-tt)/((1+tt)*(1+tt**2)))
    eq((1-pp)*pp**2+pp*(1-pp)**2,tt**2/(1+tt**2)**2)
    eq(s.limit(tt*(1-tt)/(aa*(1+tt)*(1+tt**2)),aa,0,dir='+'),Q(1,4))

    # PD011: even-center hole test and explicit asymmetry survives.
    eq(s.cos(3*(theta+s.pi))+s.cos(3*theta),0)
    eq(s.integrate(s.cos(3*theta),(theta,0,2*s.pi)),0)
    eq(s.integrate(s.cos(3*theta)**2,(theta,0,2*s.pi)),s.pi)

    # TK021: curved-chord data, critical parameter and inverse kernel integral.
    lam=s.symbols('lam', real=True)
    rho=Q(1,2)+3*lam*(1-r*r)/4
    eq(s.integrate(Q(1,2)+3*lam*(b*b-y*y)/4,(y,-b,b)),b+lam*b**3)
    eq(rho.subs({lam:-Q(2,3),r:0}),0)
    eq(rho.subs(lam,-Q(2,3)),r*r/2)
    eq(s.integrate(2,(theta,0,s.pi/2)),s.pi)

    # Seven explanations; independent exact checks for representative claims.
    eq(Q(8,3)*s.integrate(s.cos(theta)**4,(theta,-s.pi/2,s.pi/2)),s.pi)
    eq(6*s.pi*s.integrate(1-z*z,(z,-1,1)),8*s.pi)
    eq(s.integrate(1+x,(x,0,1)),s.integrate(2-x,(x,0,1)))
    for k in range(1,11):
        vals=[Q(2*j+1,2*k*k) for j in range(k)]
        eq(2*sum(vals),1)
        eq(2*sum(vals[j]*(j-Q(2*k-1,2))**2 for j in range(k)),Q(2*k*k+1,12))
    eq(s.integrate(t*s.exp(-t),(t,0,1))/3,(1-2/s.E)/3)
    kk=s.symbols('k',nonnegative=True)
    xx=(3*kk-4)/(4*kk+30)
    eq(Q(3,4)-xx,53/(2*(4*kk+30)))
    eq((4+30*xx)/(3-4*xx),kk)
    f=x*x*y+x*y*y
    eq(s.integrate(s.diff(f,y).subs(y,0),(x,0,1)),s.integrate(s.diff(f,x).subs(x,0),(y,0,1)))

    # Metadata assertions against the merged bank, including legacy format.
    tracked={'10-ZM001','10-ZM014','10-ZM016','10-JS001','10-JS013','10-PD011','10-TK021',
             '10-TK001','10-TK003','10-PD003','10-XZ016','10-JS017','10-JS020','10-ZM017'}
    want={'10-PD011':'错误。','10-PD003':'错误。','10-XZ016':'B'}
    rows={}
    counts=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            chapter,kind=row[:2]
            counts[chapter,kind]+=1
            row=[f'{chapter}-{kind}{counts[chapter,kind]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(tracked<=rows.keys())
    for i,key in want.items():
        check(rows[i][6]==key)
    for i in tracked:
        row=rows[i]
        solution=row[7]
        paragraph_breaks=solution.count(r'\smallskip')+solution.count(r'\par ')
        # Accept two explicit breaks, or the prior one-break/two-display layout
        # for XZ016. The revised proof has three prose blocks and one display.
        structure_ok=paragraph_breaks>=2 or (i=='10-XZ016' and
                     paragraph_breaks>=1 and solution.count(r'\[')>=2)
        check(len(row)==8 and structure_ok)

ga100_ch10()

# Round 26, chapter 11: fresh inverse, direction and limiting checks.
def check_round26_ch11():
    import sympy as s
    Q=s.Rational; pi=s.pi
    x,y,z,t,u,v,w,a,b,c,d,r,p,q,h,k,l,e=s.symbols("x y z t u v w a b c d r p q h k l e",real=True)
    coords=(x,y,z)
    Vec=s.Matrix(coords)
    def grad(f): return s.Matrix([f.diff(j) for j in coords])
    def div(F): return sum(F[i].diff(j) for i,j in enumerate(coords))
    def curl(F): return s.Matrix([F[2].diff(y)-F[1].diff(z),F[0].diff(z)-F[2].diff(x),F[1].diff(x)-F[0].diff(y)])
    # TK010: direct differential conformality and independent total-mass integral at a=sqrt(3).
    R2=x*x+y*y
    jac=(s.Matrix([x,y])/R2).jacobian([x,y])
    for ent in jac.T*jac-s.eye(2)/R2**2:eq(ent,0)
    dc=a/(a*a-1);rr2=1/(a*a-1)**2
    # d must be negative/positive according to a; squared expression gives the actual absolute distance.
    eq((1-dc*dc-rr2)*(a*a-1)**2/(2*a),a*(a*a-3)/2)
    eq((a*(a*a-3)/2).subs(a,s.sqrt(3)),0)
    eq(s.integrate(2/((1+s.sqrt(3))**2+(1-s.sqrt(3))**2*t*t),(t,-s.oo,s.oo)),pi)
    # PD019: construct exact g and verify failure after dropping the highest moment.
    for n in (1,2,3,4,5):
        prof=s.diff((x*x-1)**n,x,n-1)
        kk=prof.diff(x)
        eq(prof.subs(x,-1),0);eq(prof.subs(x,1),0)
        check(s.Poly(kk,x).count_roots(-1,1)==n)
        for j in range(n-1):eq(s.integrate(x**j*prof,(x,-1,1)),0)
        check(s.integrate(x**(n-1)*prof,(x,-1,1))!=0)
    # JS014: an explicit cubic resonance and incompatibility moment.
    H=x**3-3*x*y*y
    eq(div(grad(H)),0)
    eq(grad(H).dot(Vec),3*H)
    P=1/a+z/(1+a)
    eq(grad(P).dot(Vec)+a*P,1+z)
    eq(2*pi*s.integrate(z*(1+z),(z,-1,1)),4*pi/3)
    # JS011: expand second moments and two-dimensional extremization independently.
    rho=r+a*s.cos(t)
    eq(s.integrate(rho**3,(t,0,2*pi)),2*pi*r*(r*r+3*a*a/2))
    eq(s.integrate(a*a*s.sin(t)**2*rho,(t,0,2*pi)),pi*r*a*a)
    delta=s.symbols("Delta26",positive=True)
    AA=(h*h-d*d-delta)/2; BB=-d*h
    ob=delta*s.sin(t)**2-(d*s.cos(t)+h*s.sin(t))**2
    eq(s.trigsimp(ob-(delta-d*d-h*h)/2-AA*s.cos(2*t)-BB*s.sin(2*t)),0)
    eq(s.Matrix([[-d*d,-d*h],[-d*h,delta-h*h]]).det(),-d*d*delta)
    # TK014: recover both angle-dependent measurements and check the clamp-free edge cancellation.
    th=pi/6
    eq(s.sqrt(3)*(pi-th)/2,5*pi*s.sqrt(3)/12)
    eq((pi/2+th)/2,pi/3)
    normals=s.Matrix([0,-a])+s.Matrix([b,a])+s.Matrix([-b,0])
    for ent in normals:eq(ent,0)
    # TK011: derive three coefficients from independent disk moments and verify exact diagonal symmetry.
    qx=4*s.cos(t)**2+s.sin(t)**2
    qy=4*s.sin(t)**2+s.cos(t)**2
    eq(qx.subs(t,pi/6)/qy.subs(t,pi/6),Q(13,7))
    eq((pi*qx*(qx-qy)/96).subs(t,pi/6),13*pi/256)
    eq((qx-qy).subs(t,pi/4),0)
    eq((qx-qy).subs(t,3*pi/4),0)
    # ZM010: change of volume variables, integrating the f' term, and trial-function energy.
    f=s.Function('f26')
    F=s.Matrix([x*(z-f(x)),0,z**3])
    eq(div(F).subs(z,w+f(x)),w-x*f(x).diff(x)+3*(w+f(x))**2)
    eq((x*(1-x*x)).diff(x),1-3*x*x)
    A=1-u*u;B=3*u*u-1;trial=B/(6*(A+e))
    eq(3*A*trial*trial-B*trial,-B*B*(A+2*e)/(12*(A+e)**2))
    # PD003: signed flux cancels on the sphere although the polar normal component is nonzero.
    eq(2*pi*s.integrate(z,(z,-1,1)),0)
    eq(2*pi*s.integrate(z,(z,0,1)),pi)
    # TK007 and TK005: independent one-dimensional substitutes and opposite parameter orientation.
    eq(s.integrate(s.cos(t)+s.sin(t),(t,0,pi/2)),2)
    for K in s.Matrix([0,0,1]).cross(s.Matrix([1,0,0]))-s.Matrix([0,1,0]):eq(K,0)
    eq(s.integrate(s.integrate(x+z,(z,0,x)),(x,0,1)),Q(1,2))
    # PD005: direct curl plus independent cap circulation.
    F=s.Matrix([-y*z,x*z,0])
    eq(F.dot(Vec),0)
    eq(curl(F).dot(Vec).subs(y*y,1-x*x-z*z),3*z*z-1)
    eq(2*pi*s.integrate(3*z*z-1,(z,Q(1,2),1)),3*pi/4)
    # TK004 and TK009: full cylinder area weighting and positive/negative split.
    eq(s.integrate(s.integrate(s.cos(t)**2+z,(z,0,2)),(t,0,2*pi)),6*pi)
    aa=s.symbols('a_pos26',positive=True)
    eq(2*pi*s.integrate((2*r*r-aa)*r,(r,s.sqrt(aa/2),1)),pi*(2-aa)**2/4)
    eq(2*pi*s.integrate((2*r*r-aa)*r,(r,0,s.sqrt(aa/2))),-pi*aa*aa/4)
    # TK019: identify the precise fold threshold and integrate the physical correction.
    A=s.sqrt(1+x*x)
    n=s.Matrix([-x,1])/A
    tau=s.Matrix([1,x])/A
    for ent in n.diff(x)+tau/(1+x*x):eq(ent,0)
    aa=5*s.sqrt(5)/8
    eq((1-aa/(1+x*x)**Q(3,2)).subs(x,Q(1,2)),0)
    value=4*(aa*s.atan(Q(1,2))-s.sqrt(5)/8-s.asinh(Q(1,2)).rewrite(s.log)/2)
    eq(value,4*aa*s.atan(Q(1,2))-s.sqrt(5)/2-2*s.log((1+s.sqrt(5))/2))
check_round26_ch11()

# Round 26 chapter 12: independent exact identities and direct evaluation of the new scales.
def check_r26_c12():
    from fractions import Fraction as F
    from math import comb, cos, exp, fsum, log, pi, sqrt
    import mpmath as mp
    mp0=mp.mp.clone();mp0.dps=47
    x=s.symbols('x_r26_c12',real=True)
    Q=s.Rational
    # XZ010: exact positions under the proposed floor schedule and harmonic prefix balance.
    for eta in (F(1,4),F(2,3),F(5,7)):
        p=q=0
        y=F(0)
        H=lambda n:sum((F(1,i) for i in range(1,n+1)),F(0))
        for m in range(1,13):
            nextp=int(eta*m)
            if nextp>p:
                p+=1; pos=2*p-1; y+=F(1,pos)
                check(pos-m==p-q-1)
            else:
                q+=1; pos=2*q; y-=F(1,pos)
                check(pos-m==q-p)
            check(y==H(2*p)-(H(p)+H(q))/2)
    # PD015: exact finite greedy envelopes followed by additional targets using a fresh suffix.
    s0=[F(3,17),F(5,17),F(8,17)]
    left=s0.copy(); k=0
    for m in range(1,5):
        eps=F(1,2**m)
        for j in range(3):
            if left[j]<=eps: continue
            while F(1,3*k+1)>=eps:k+=1
            while left[j]>eps:
                left[j]-=F(1,3*k+1);k+=1
            check(0<left[j]<=eps)
    check(all(0<v<=F(1,16) for v in left))
    # JS004: Pascal-based summation and an independent beta-integral check.
    a=[F((-1)**(n-1),n+2) for n in range(1,11)]
    S=[F(0)]+[sum(a[:j]) for j in range(1,11)]
    B=F(0)
    for n in range(1,10):
        B+=sum(F(comb(n-1,j-1),2**n)*a[j-1] for j in range(1,n+1))
        check(B==sum(F(comb(n,j),2**n)*S[j] for j in range(n+1)))
        eq(s.integrate(x*(1-x)**(n-1),(x,0,1)),Q(1,n*(n+1)))
        eq(sum(Q(comb(n-1,j-1)*(-1)**(j-1),2**n*(j+1)) for j in range(1,n+1)),Q(1,2**n*n*(n+1)))
    # PD017: explicit power-law coefficients reproduce the large-radius growth scale.
    for n in range(1,8):
        eq(sum((j+1)**2-j*j for j in range(n+1)),(n+1)**2)
    eq((1-x)*(x*s.diff(x/(1-x)**2,x)+2*x/(1-x)**2+1/(1-x)),(1+x)/(1-x)**2)
    for N in (1,4,12):
        r=mp0.exp(-mp0.mpf(1)/(N+1))
        check((1+r)/(1-r)**2>=mp0.exp(-1)*(N+1)**2)
    # TK016: constant from the two explicit regularizations and direct Lambert tests.
    R=1/(s.exp(x)-1)-s.exp(-x)/x
    eq(s.limit(R,x,0),Q(1,2))
    eq(s.limit((-s.log(1-s.exp(-x))+s.log(x))/x,x,0,dir='+'),Q(1,2))
    for d in ('0.08','0.04','0.015'):
        h=mp0.mpf(d);M=int(60/h)
        v=h*mp0.fsum(1/mp0.expm1(n*h) for n in range(1,M+1))
        check(abs((v-mp0.log(1/h)-mp0.euler)/h-mp0.mpf('.25'))<h/10)
    # PD010: exact finite-chain identity, including the longest residue class as an extremizer.
    for m in (2,3,4,5):
        t=s.pi/(m+1);v=[s.sin(n*t) for n in range(1,m+1)]
        u=[Q((-1)**j*(j+2),j+1) for j in range(m)]
        left=s.cos(t)*sum(a*a for a in u)-sum(u[j]*u[j+1] for j in range(m-1))
        right=sum(v[j]*v[j+1]*(u[j]/v[j]-u[j+1]/v[j+1])**2/2 for j in range(m-1))
        eq(left,right)
        eq(sum(v[j]*v[j+1] for j in range(m-1))/sum(a*a for a in v),s.cos(t))
    # JS008: exact point values from Gram coefficients, and numerical two-scale checks.
    for n in (1,2,3):
        D=lambda u:1+2*sum(s.cos(j*u) for j in range(1,n+1))
        d=2*n+1;h=s.pi/2;c=D(h)
        p=(d*D(x)-c*D(x-h))/(d*d-c*c)
        eq(p.subs(x,0),1);eq(p.subs(x,h),0)
        eq(s.integrate(s.expand(p*p),(x,-s.pi,s.pi))/(2*s.pi),Q(d,d*d-c*c))
    for lam in ('0.6','1.5','2.8'):
        l=mp0.mpf(lam);N=700;d=2*N+1
        for scale in (1,2):
            h=l/N**scale
            c=1+2*mp0.fsum(mp0.cos(j*h) for j in range(1,N+1))
            val=d/(d*d-c*c)
            if scale==1:
                target=1/(2*(1-(mp0.sin(l)/l)**2))
                check(abs(N*val-target)<.02)
            else:
                target=3/(2*l*l)
                check(abs(val/N-target)<.02)
    # ZM001: finite part with moving exponent, using an independent stable rationalized sum.
    N=40000
    K=fsum(1/(sqrt(n+1)+sqrt(n))**2-0.25/n for n in range(1,N+1))
    gamma=float(mp0.euler)
    for a in (-1.25,0.,.8):
        p=2+2*a/log(N)
        V=fsum((sqrt(n+1)+sqrt(n))**(-p) for n in range(1,N+1))
        phi=(1-exp(-a))/a if a else 1
        wanted=K+gamma/4-log(2)*(1-exp(-a))/2
        check(abs(V-phi*log(N)/4-wanted)<.09)
    # Pure solution expansions: precise finite tails and endpoint or equality checks.
    for N in (2,3,5):
        S=sum(n*n*x**n for n in range(1,N+1))
        eq((1-x)**3*S,x+x*x-(N+1)**2*x**(N+1)+(2*N*N+2*N-1)*x**(N+2)-N*N*x**(N+3))
        check(sum(F(1,k*(k+1)) for k in range(1,N+1))==1-F(1,N+1))
    for a,b,c in ((2,4,6),(1,-2,3),(-6,-2,-2)):
        h=max(a,b,c);l=min(a,b,c);mu=F(a+b+c,3)
        check(F(h-l,3)<=h-mu<=F(2*(h-l),3))
        check(F(h-l,3)<=mu-l<=F(2*(h-l),3))
    for k in (1,3,5):
        v=Q((-1)**k,2*k)/s.log(2*k)
        eq(2*k*v,(-1)**k/s.log(2*k))
        eq(2*k*v*(-1)**(2*k-1),-(-1)**k/s.log(2*k))
    for n in (2,4,9):
        a=(-1)**n/s.sqrt(n)
        for g in (-2,0,1):
            eq((a+Q(g,n))/a,1+g*(-1)**n/s.sqrt(n))
    for a in ([4,4,4,0], [0,1,0], [4,9,1,0]):
        E=sum((s.sqrt(v)-s.sqrt(u))**2 for u,v in zip(a,a[1:]))
        eq(E,2*sum(a)-a[0]-2*sum(s.sqrt(u*v) for u,v in zip(a,a[1:])))
    by_id={(row[0]+'-'+row[1]+'001' if len(row)==7 else row[0]):row[-2] for row in bank}
    for ident,k in [('12-XZ010','D'),('12-PD015','正确。'),('12-PD017','正确。'),('12-PD010','正确。'),('12-PD004','正确。'),('12-PD006','错误。'),('12-XZ007','A')]:
        check(by_id[ident]==k)
check_r26_c12()

print(f'第二十六批另通过 {checks-before_round26} 项；二十六批累计 {checks} 项数学回归和客观题键检查。')

# 第二十七批：正文语言、分段和压轴题复评后的新增数学验证。
before_round27=checks

# 第二十七批：重新编校的典型公式，用独立计算复核。
def qa101_root_editorial():
    x,y,z,u,v,a,w,k=s.symbols('qa27x qa27y qa27z qa27u qa27v qa27a qa27w qa27k', real=True)
    Q=s.Rational
    eq(s.Matrix([(u+v)/2,(u-v)/2]).jacobian([u,v]).det(),-Q(1,2))
    eq(s.integrate((x-y)**2,(x,0,1),(y,0,1)),Q(1,6))
    eq(s.integrate(u**3/3,(u,0,1))+s.integrate((2-u)**3/3,(u,1,2)),Q(1,6))
    eq(2*s.integrate(s.integrate(y/x,(y,x*x,x)),(x,0,1)),Q(1,4))
    eq(s.integrate(s.atan(u),(u,0,1)),s.pi/4-s.log(2)/2)
    eq(s.integrate(s.cos(u)**3/4,(u,-s.pi/2,s.pi/2)),Q(1,3))
    eq(s.integrate(s.cos(u)**2/4,(u,-s.pi/2,s.pi/2)),s.pi/8)
    eq(s.integrate(w**Q(1,2)/8,(w,1,5)),(5*s.sqrt(5)-1)/12)
    eq(s.integrate((w-1)*w**Q(1,2)/32,(w,1,5)),(25*s.sqrt(5)+1)/120)
    expr=x*x+2*y+a*x*y
    hel=s.integrate(expr.subs(y,u-x),(x,0,u))
    direct=s.integrate(s.integrate(expr,(y,0,v-x)),(x,0,v))
    eq(s.diff(direct,v),hel.subs(u,v))
    for n in (1,2,3,4):
        mat=s.Matrix([u+v,u-v,u])
        aa=s.Rational(n,2)
        F=x**4+y**4-4*aa*x*y
        S,T=s.symbols('qa27s qa27t',real=True)
        v0=F.subs({x:(S+T)/s.sqrt(2),y:(S-T)/s.sqrt(2)},simultaneous=True)
        v1=v0.subs({S:s.sqrt(2*aa)*u,T:s.sqrt(2*aa)*v},simultaneous=True)
        eq((v1+2*aa**2)/(2*aa**2)-((u-1)**2+v**2),u*(u+2)*(u-1)**2+v**4+(6*u**2+1)*v**2)
        # 12-JS013：非公共频率始终区分；公共倍频在参数 -4/9 时抵消。
        eq(1/(9*n*n)-Q(4,9)/(4*n*n),0)
    eq(2*sum(Q(1,k*k) for k in (2,4,6,8)),sum(Q(1,2*k*k) for k in range(1,5)))
    t=s.symbols('qa27_t',positive=True)
    g=(1-1/t**2)/2
    coeff=s.Matrix([g/2,(1-g)/2,(1-2*g)/2,g])
    eq(sum(coeff),1)
    eq(2*coeff[1]+coeff[3],1)
    eq(2*coeff[2]+2*coeff[3],1)
    eq(s.limit(coeff[2],t,s.oo),0)
qa101_root_editorial()

# Round 27 chapter 8: independent rebuilds and exact branch checks.
def qa101_ch8():
    from sympy import Matrix as V
    from itertools import product
    R=s.Rational
    a,b,c,t,x,y,z=s.symbols('r27g_a r27g_b r27g_c r27g_t r27g_x r27g_y r27g_z',real=True)
    O=V([0,0,0])
    # Reconstruction: actual distances and the independently derived radical-axis system.
    C=V([2,0,2]); sampled=[V([2,2,2]),V([2,-2,2]),V([3,0,2+s.sqrt(3)])]
    rr,hh=s.symbols('r27g_r r27g_h',real=True)
    cir=[]
    for P in sampled:
        eq((P-C).norm()**2,4)
        cx=P[0]+P[2]; cy=P[1]; rad2=2*P[0]*P[2]
        check(cx>0 and cx*cx>rad2)
        cir.append(s.expand((rr-cx)**2+(hh-cy)**2-rad2))
    sol=s.solve([cir[1]-cir[0],cir[2]-cir[0]],[rr,hh])
    check(sol=={rr:2,hh:0});eq(cir[0].subs(sol),0)
    P=V([1,5,3]);Q=V([3,5,1])
    eq(P[0]+P[2],Q[0]+Q[2]);eq(2*P[0]*P[2],2*Q[0]*Q[2])
    # Ellipsoid inverse data: all indicated section points are on the recovered ellipsoid.
    for eta in (R(1,4),R(1,2),R(3,4)):
        rr0=2; d=1; rsq=rr0*rr0-2*eta*(1-eta)*d*d; center=-eta*d
        for angle in (0,s.pi/4,s.pi/2,s.pi):
            xx=center+s.sqrt(rsq/2)*s.cos(angle);yy=s.sqrt(rsq)*s.sin(angle);zz=xx+d
            eq(2*(1-eta)*xx**2+yy**2+2*eta*zz**2,rr0**2)
        eq(2*(1-eta)*center+2*eta*(center+d),0)
    # Rank-one inverse cross products checked directly for several free parameters.
    U=V([0,0,2])
    for B in (V([1,2,0]),V([0,3,0])):
        for v,w,mu in [(0,1,0),(2,-3,R(1,2)),(-4,0,2)]:
            C=U.cross(B)/B.dot(B)+mu*B; A=-v*B-w*C
            check(B.cross(C)==U and C.cross(A)==v*U and A.cross(B)==w*U)
    UU,VV,WW=V([1,0,0]),V([1,2,0]),V([0,1,3])
    delta=UU.dot(VV.cross(WW))
    for D in (s.sqrt(delta),-s.sqrt(delta)):
        A=VV.cross(WW)/D; B=WW.cross(UU)/D;C=UU.cross(VV)/D
        check(B.cross(C)==UU and C.cross(A)==VV and A.cross(B)==WW)
        eq(A.dot(B.cross(C)),D)
    # Unit vectors reconstructed from their three independent measured sums.
    for m,eta,xi in [(R(1),R(1,2),R(1,2)),(R(2),1,1),(R(3),0,R(1,2)),(R(3),1,-R(1,2))]:
        P=V([s.sqrt(m),0,0]); Q=V([0,s.sqrt(4-m),0]); A=(P+Q)/2; B=(P-Q)/2
        for sign in (-1,1):
            C=V([eta/s.sqrt(m),xi/s.sqrt(4-m),sign*s.sqrt(1-eta*eta/m-xi*xi/(4-m))])
            eq(A.norm(),1);eq(B.norm(),1);eq(C.norm(),1)
            eq((A+B+C).norm()**2,m+1+2*eta);eq((A+B-C).norm()**2,m+1-2*eta);eq((A-B+C).norm()**2,5-m+2*xi)
            eq(A.cross(B).dot(C)**2,(m*(4-m)-(4-m)*eta**2-m*xi**2)/4)
    # Mirror ambiguity really can preserve every observed chord.
    for f,d in [(R(3,5),R(1,2)),(R(4,5),2),(R(1),R(5,3))]:
        U=V([f,0,s.sqrt(1-f*f)])
        A=V([0,d,1]); B=V([0,-d,1]); P=V([0,0,t])
        da=(P-A).cross(U).norm()**2;db=(P-B).cross(U).norm()**2
        eq(da,db);eq(da,d*d+f*f*(t-1)**2)
    C=V([1/(2*s.sqrt(2)),0,0]);D=s.diag(4,1,2)
    for sign1,sign2 in product((-1,1),repeat=2):
        E=V([sign1/s.sqrt(21),sign2*s.sqrt(R(20,21)),0])
        p=C+t*E; poly=s.Poly(p.dot(D*p)-1,t); ca,cb,cc=poly.all_coeffs()
        eq((cb*cb-4*ca*cc)/(ca*ca),R(49,24))
    eq(49*(1+3*x)**2-24*(2+14*x),(21*x-1)**2)
    # Independent sanity checks for selected prose items and frozen objective answers.
    normal1=V([0,1,1]);normal2=V([1,0,1])
    eq(normal1.dot(normal2)/(normal1.norm()*normal2.norm()),R(1,2))
    for d,n in [(0,1),(2,2),(3,2),(4,1),(5,0)]:
        check(int(bool(0<=R(d,3)<=1))+int(bool(0<=R(d-2,2)<=1))==n)
    v=V([3,-1,2*s.sqrt(3)]);eq(v.norm(),s.sqrt(22));eq(v.dot(V([1,0,0])),3)
    keys={}
    for row in bank:
        if len(row)==8:keys[row[0]]=row[6]
        elif len(row)==7 and row[0]=='8':keys['8-'+row[1]+'001']=row[5]
    for code,answer in [('8-PD011','正确。'),('8-PD012','错误。'),('8-XZ004','D'),('8-PD001','错误。'),('8-XZ008','C'),('8-PD007','错误。'),('8-XZ001','B'),('8-XZ016','D')]:
        check(keys[code]==answer)
qa101_ch8()

def check_r27_c9():
    x,y,z,t,u,v,r,a,b,c,d,h,k,j,w=s.symbols('x y z t u v r a b c d h k j w',real=True)
    # JS012: direct inversion on both coordinate branches and the cubic contact scale.
    U=x*x-y*y+2*x
    V=2*y*(x-1)
    eq(s.Matrix((U,V)).jacobian((x,y)).det(),4*(x*x+y*y-1))
    for sig in (1,-1):
        eq(U.subs({x:-1+sig*s.sqrt(u+1),y:0}),u)
        eq(U.subs({x:1,y:sig*s.sqrt(3-u)}),u)
        eq(V.subs({x:1,y:sig*s.sqrt(3-u)}),0)
    for i,q in ((-1,-1),(1,3)):
        eq(U.subs({x:i,y:0}),q)
        eq((4*(x*x+y*y-1)).subs({x:i,y:0}),0)
    X=-1+s.sqrt(4+y*y)
    expr=V.subs(x,X)
    eq(U.subs(x,X),3)
    eq(expr,2*y**3/(s.sqrt(4+y*y)+2))
    eq(s.limit(expr/y**3,y,0),Q(1,2))
    for R in (Q(1,10),-Q(1,10),Q(1,2)):
        check(s.diff(expr,y).subs(y,R)>0)
    # ZM013: exact minimizer and the complete zero-through-eighth split.
    F=s.exp(y)-1-y-x*x*y+a*x**4+b*x**5+c*x**6+d*x**8
    Y=s.log(1+x*x)
    eq(s.diff(F,y).subs(y,Y),0)
    eq(F.subs(y,Y),x*x-(1+x*x)*s.log(1+x*x)+a*x**4+b*x**5+c*x**6+d*x**8)
    gen=w-(1+w)*s.log(1+w)
    eq(s.diff(gen,w),-s.log(1+w))
    eq(s.series(gen,w,0,6).removeO(),-w*w/2+w**3/6-w**4/12+w**5/20)
    eq(s.series(F.subs({a:Q(1,2),b:0,c:-Q(1,6),d:Q(1,12)}).subs(y,Y),x,0,11).removeO(),x**10/20)
    # XZ019: exact projection, lift compatibility and the common endpoint.
    n=s.Matrix((-2,0,1)); W=s.Matrix((1,1,1))
    T=W-(W.dot(n)/n.dot(n))*n
    eq(T.dot(n),0);eq(T.dot(T),Q(14,5))
    V0=T/T.norm()
    eq(V0[0]**2+V0[1]**2,Q(17,35))
    eq(-Q(2,5)*(V0[0]**2+V0[1]**2),-Q(34,175))
    X=1+t*u+t*t*h/2;Y=t*v+t*t*k/2;Z=X*X+Y*Y
    vel=s.Matrix((X,Y,Z)).diff(t).subs(t,0)
    acc=s.Matrix((X,Y,Z)).diff(t,2).subs(t,0)
    eq(vel.dot(n),0);eq(acc.dot(n),2*(u*u+v*v))
    eq(n.cross(vel).dot(vel),0); eq(n.cross(vel).dot(n),0)
    # PD020: construct and test the transition under exact rational changes.
    R=(y-x*x)**2+a*x**4
    eq(s.diff(R,y,2),2)
    eq(s.diff(R,x).subs(y,x*x),4*a*x**3)
    Dr=x*s.diff(R,x)+y*s.diff(R,y)
    eq(Dr,2*(y-3*x*x/2)**2+(4*a-Q(1,2))*x**4)
    eq(Dr.subs({a:Q(1,8),y:3*x*x/2}),0)
    for A,sg in ((Q(1,16),-1),(Q(1,8),0),(Q(1,4),1)):
        eq(s.sign(Dr.subs({a:A,y:Q(3,200),x:Q(1,10)})),sg)
    # ZM016: rank of the two six-direction measurement systems.
    def row(P):
        x0,y0,z0=P
        return (x0*x0,y0*y0,z0*z0,x0*y0,x0*z0,y0*z0)
    good=((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1))
    eq(s.Matrix([row(P) for P in good]).det(),1)
    cone=[(s.cos(i*s.pi/3),s.sin(i*s.pi/3),1) for i in range(6)]
    for P in cone: eq(row(P)[0]+row(P)[1]-row(P)[2],0)
    check(s.Matrix(cone[:3]).det()!=0)
    # JS020: exact stationary function derivative and all three asymptotic regimes.
    A=(1-r/v+2*r*v)/s.sqrt(1-v*v)
    eq(s.diff(A,v),(v+r/v**2)/(1-v*v)**Q(3,2))
    M=(1+r*v)*s.sqrt(1-v*v)+b*v*v
    eq(s.diff(M,v),v*(2*b-A))
    eq(s.series(M.subs(b,Q(1,2)),v,0,6).removeO(),1+r*v-r*v**3/2-v**4/8-r*v**5/8)
    K=s.root(2,3)
    eq(K-K**4/8,Q(3,4)*K)
    eq(s.limit((1-s.sqrt(1-v*v))/v**2,v,0),Q(1,2))
    for B,x0,s0 in ((0,.1,.5),(Q(1,2),.125,.65),(1,.8,.95)):
        R=Q(1,8)
        fun=(2*b-A).subs({r:R,b:B})
        check(fun.subs(v,x0)>0 and fun.subs(v,s0)<0)
    # Detailed existing solutions: independently recover the displayed constraints and numbers.
    zz=x+y-2*x*x-3*x*y-y*y
    polynomial=s.Poly(s.expand(zz+x*zz+zz**2-x-y),x,y)
    check(all(i+j0>=3 for (i,j0),coeff in polynomial.terms() if coeff!=0))
    m=2/(a*a+2)
    eq(((1-a*y)**2+2*y*y)-((a*a+2)*(y-a/(a*a+2))**2+m),0)
    eq(s.diff(m,a).subs(a,1)/(Q(1,3)),-Q(4,3))
    eq(-(-2),2);eq(-Q(-6,-2),-3);eq(-Q(1,-6),Q(1,6))
    fx=s.Function('q')(x,y)
    G=(s.diff(fx,x)**2+s.diff(fx,y)**2)/2
    qq=s.Matrix((s.diff(fx,x),s.diff(fx,y)))
    dG=s.Matrix((G,)).jacobian((x,y)).T
    check(all(s.simplify(K1)==0 for K1 in dG-s.hessian(fx,(x,y))*qq))
    DD=1+s.exp(x)+s.exp(y)
    U0,V0=Q(1,5),Q(1,4)
    P={x:s.log(U0/(1-U0-V0)),y:s.log(V0/(1-U0-V0))}
    eq((s.exp(x)/DD).subs(P),U0);eq((s.exp(y)/DD).subs(P),V0)
    eq(s.limit(s.log(2+s.exp(-t)),t,s.oo),s.log(2))
    prod=x*(x+y)*s.exp(y)
    base={x:2,y:0}
    eq(s.diff(prod,x).subs(base),4);eq(s.diff(prod,y).subs(base),6)
    eq((5-Q(2,3))/(1-2*Q(2,3)),-13)
    matrix=s.Matrix(((1,2),(2,1)))
    check(matrix.inv()*s.Matrix((3,4))==s.Matrix((Q(5,3),Q(2,3))))
    rs=s.Matrix(((2,2),(2,6)))
    eq(rs.det(),8)
    val=rs.inv()*s.Matrix((-2,-1))
    check(val==s.Matrix((-Q(5,4),Q(1,4))))
    eq((2+val[0]+2*val[1])/s.Matrix((1,*val)).norm(),5/s.sqrt(42))
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for i,k0 in (('9-XZ019','A'),('9-PD020','错误。'),('9-PD010','正确。'),
                 ('9-XZ010','C'),('9-XZ014','C')):
        check(objective[i]==k0)
check_r27_c9()

def ga101_ch10():
    from collections import defaultdict
    x,y,z,u,r,b,n=s.symbols('x y z u r b n', real=True)
    t=s.symbols('t',positive=True)
    h=s.symbols('h', positive=True)
    eq(-s.integrate((1+x)**2-(1-x)**2,(x,0,1))**2,-4)
    eq(s.integrate(((1+x*x)*(1+t*t/x**2)+4*t)/x,(x,t,1)),(1+4*t+t*t)*s.log(1/t)+1-t*t)
    eq(s.integrate(1-u,(u,0,1)),Q(1,2))
    eq(s.integrate(-(1-u)*s.log(u),(u,0,1)),Q(3,4))
    eq(s.limit(h*s.log(1/h),h,0,dir='+'),0)
    # Verify both logarithmic terms and finite part without using the expansion in the text.
    v=s.symbols('v',positive=True)
    I=s.integrate((h-v)*((1+4*v+v*v)*s.log(1/v)+1-v*v),(v,0,h))*4
    eq(s.limit((I-2*h*h*s.log(1/h))/h**2,h,0,dir='+'),5)

    # Shifted disk and two best-approximation error values.
    a,R=s.symbols('a R',positive=True)
    theta=s.symbols('theta',real=True)
    f=(a*a+2*a*r*s.cos(theta)+r*r)**2
    eq(s.integrate(s.integrate(f*r,(theta,0,2*s.pi)),(r,0,R))/(s.pi*R*R),a**4+2*a*a*R*R+R**4/3)
    eq(s.integrate((a+s.sqrt(R*R-y*y))**2+y*y-((a-s.sqrt(R*R-y*y))**2+y*y),(y,-R,R)),2*s.pi*a*R*R)
    eq(s.integrate(x*x-Q(1,4),(x,0,1))+2*s.integrate(Q(1,4)-x*x,(x,0,Q(1,2))),Q(1,4))
    eq(s.integrate((x*x-Q(1,3))**2,(x,0,1)),Q(4,45))
    eq(s.integrate(x*x,(x,0,1)),Q(1,3))

    # Clipped shifts: exact volume, uncontrollable energy, optimum candidate.
    w=1-y*y
    V=s.integrate(2*w,(y,-1,1))
    eq(V,Q(8,3))
    eq(s.integrate(2*w**3/3,(y,-1,1))/V,Q(8,35))
    clip2=4*(s.integrate(w*(2*y)**2,(y,0,Q(1,2)))+s.integrate(w,(y,Q(1,2),1)))
    eq(clip2/V,Q(21,40))
    clipmom=4*(s.integrate(w*2*y*y,(y,0,Q(1,2)))+s.integrate(w*y,(y,Q(1,2),1)))
    eq(clipmom,Q(203,240))
    eq(y*u-u*u/4,y*y-(u-2*y)**2/4)

    # Orthogonality construction, one explicit positive pair and two-direction unlock.
    for j in range(1,6):
        H=s.diff(x**j*(1-x)**j,x,j)
        check(s.degree(H,x)==j)
        for k in range(j):
            eq(s.integrate(x**k*H,(x,0,1)),0)
        check(s.integrate(x**j*H,(x,0,1))!=0)
    pp=Q(1,2)+x; qq=Q(3,2)-y
    eq(s.integrate(s.integrate((x+y)**2*pp*qq,(x,0,1)),(y,0,1)),Q(83,72))
    a1,a2,b1,b2=s.symbols('a1 a2 b1 b2')
    eq((a2+4*b2+4*a1*b1)-(a2+b2+2*a1*b1)-2*a1*b1,3*b2)

    # Strip area derivative, junction, interior optimum and equality case.
    S=s.symbols('S',positive=True)
    out=(S-h)**2/(2*(S*S-1))
    eq(s.diff(out,S),(S-h)*(S*h-1)/(S*S-1)**2)
    eq(s.simplify(1-out.subs(S,1/h)),(1+h*h)/2)
    eq((1-(s.sqrt(2)-h)**2/2).subs(h,1/s.sqrt(2)),Q(3,4))
    eq(1/h**2-(2-h**2),(1-h*h)**2/h**2)
    eq((1-out).subs({S:Q(5,4),h:Q(4,5)}),Q(41,50))

    # Explanations by independent elementary identities.
    eq(s.pi*(s.integrate(z,(z,0,1))+s.integrate(2-z,(z,1,2))),s.pi)
    eq(s.integrate(2*s.pi*r,(r,0,h)),s.pi*h*h)
    eq(s.expand_trig(s.sin(3*theta)),3*s.sin(theta)-4*s.sin(theta)**3)
    eq(s.pi*(4-1),3*s.pi)
    eq(s.integrate((x*x+x/2)*x*(1-x),(x,0,1)),Q(11,120))
    eq(6*s.integrate(s.integrate(x*y*(1-x-y),(y,0,1-x)),(x,0,1)),Q(1,20))
    eq(2*s.pi*s.integrate(s.cos(theta)*s.sin(theta),(theta,0,s.pi/2)),s.pi)
    eq(2*s.pi*s.integrate(s.cos(theta)**2*s.sin(theta),(theta,0,s.pi/2)),2*s.pi/3)

    ids={'10-XZ001','10-ZM005','10-XZ010','10-JS005','10-PD010','10-TK002',
         '10-XZ002','10-PD002','10-PD005','10-PD006','10-PD007','10-TK007','10-TK009','10-JS016'}
    lock={'10-XZ001':'D','10-XZ010':'D','10-PD010':'错误。','10-XZ002':'D','10-PD002':'正确。',
          '10-PD005':'错误。','10-PD006':'错误。','10-PD007':'正确。'}
    rows={}
    cnt=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            c,k=row[:2]
            cnt[c,k]+=1
            row=[f'{c}-{k}{cnt[c,k]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(ids<=rows.keys())
    for i in ids:
        check(rows[i][7].count(r'\par')>=2)
    for i,k in lock.items():
        check(rows[i][6]==k)

ga101_ch10()

# Round 27 Chapters 11: analytic identities, independent parameter and sign checks.
def ga101_verify_11():
    x,y,z,t,u,a,b,mu,nu=s.symbols('x y z t u a b mu nu',real=True)
    r=s.sqrt(x*x+y*y+z*z)
    pi=s.pi
    # ZM002: vector constraints and each moment from a slice of the independently given test field.
    f0=s.Matrix([0,0,z*z-1]); w1=s.Matrix([-y,x,0]); w2=s.Matrix([0,-z,y])
    q=s.Matrix([x,y,z])
    f=f0+15*(mu*w1+nu*w2)/(4*pi)
    eq(sum(s.diff(c,v) for c,v in zip(f,(x,y,z))),2*z)
    eq(f.dot(q),z**3-z)
    eq(w1.dot(w2),-x*z)
    m2=s.integrate(pi*z*z*(1-z*z),(z,-1,1))
    eq(m2,4*pi/15)
    eq(15*mu*m2/(4*pi),mu)
    eq(15*nu*m2/(4*pi),nu)
    eq(s.integrate(pi*(1-z*z)**3,(z,-1,1)),32*pi/35)
    eq((15/(4*pi))**2*2*m2,15/(2*pi))
    # JS009: direct boundary and the curl subtraction with arbitrary fixed cutoff.
    for p in (1,2):
        eq(s.integrate((1+s.cos(t))**(2-p),(t,-pi,pi)),2*pi)
    p0=Q(9,4)
    rr=s.symbols('rr',positive=True)
    vx,vy=-y*(x*x+y*y)**(-p0/2),x*(x*x+y*y)**(-p0/2)
    eq(s.diff(vy,x)-s.diff(vx,y),(2-p0)*(x*x+y*y)**(-p0/2))
    lo,hi=s.symbols('lo hi',positive=True)
    eq((2-p0)*s.integrate(rr**(1-p0),(rr,lo,hi))+lo**(2-p0),hi**(2-p0))
    eq(s.limit((1-s.cos(t))/t**2,t,0),Q(1,2))
    # TK012: quadratic equation of ellipse, strip area and inverse datum.
    h,v=s.symbols('h v',positive=True)
    eq((1-a*a)*(x-a*h/(1-a*a))**2+y*y-h*h/(1-a*a),x*x+y*y-(h+a*x)**2)
    eq(s.integrate(2*x*x*s.sqrt(1-x*x),(x,-1,1)),pi/4)
    eq((5/(4*v)-3*v/4).subs(v,Q(1,2)),Q(17,8))
    check(s.diff(5/(4*v)-3*v/4,v).is_negative)
    eq((Q(1,2))**Q(3,2),1/(2*s.sqrt(2)))
    # XZ014: exact ODE, radial minimum, opposite terminal phases.
    rho=s.exp((t*t-4)/2); th=pi*(t+2)/2
    xx,yy=rho*s.cos(th),rho*s.sin(th)
    eq(s.diff(xx,t),t*xx-pi*yy/2)
    eq(s.diff(yy,t),t*yy+pi*xx/2)
    eq(yy.subs(t,-1),s.exp(-Q(3,2)))
    eq(yy.subs(t,1),-s.exp(-Q(3,2)))
    eq(rho.subs(t,0),s.exp(-2))
    check(rho.subs(t,0)<rho.subs(t,-1))
    # PD013: counterexample with divergence not identically zero.
    F=s.Matrix([r**-2,0,1])
    d=sum(s.diff(c,w) for c,w in zip(F,(x,y,z)))
    eq(d,-2*x/r**4)
    eq(d.subs({x:2*x,y:2*y,z:2*z},simultaneous=True),d/8)
    check(F[2]!=F[2]/4)
    # JS010: direct tangent-cross-product radicand, primitive, winding check.
    ang=s.Function('ang')(t); cx=s.Function('cx')(t); cy=s.Function('cy')(t)
    T=s.Matrix([cx+u*s.cos(ang),cy+u*s.sin(ang),t])
    cross=T.diff(u).cross(T.diff(t))
    shift=-s.diff(cx,t)*s.sin(ang)+s.diff(cy,t)*s.cos(ang)
    eq(cross.dot(cross),1+(shift+u*s.diff(ang,t))**2)
    w=s.symbols('w',positive=True)
    eq(s.diff(u*s.sqrt(1+w*w*u*u)/2+s.asinh(w*u)/(2*w),u),s.sqrt(1+w*w*u*u))
    w0=pi/3
    check(all(abs(w0+k*pi)>w0 for k in (-3,-2,-1,1,2,3)))
    cc=s.integrate(s.cos(w0*t)**2,(t,0,1))
    ss=s.integrate(s.sin(w0*t)**2,(t,0,1))
    cs=s.integrate(s.sin(w0*t)*s.cos(w0*t),(t,0,1))
    check((cc*ss-cs**2).evalf()>0)
    # JS013: length and energy from their independent quadrants, stationarity and derivative jump.
    eq(4*(s.integrate(2*s.cos(t),(t,0,pi/3))+pi/2-pi/3),4*s.sqrt(3)+2*pi/3)
    eq(4*(s.integrate(s.cos(t)/2,(t,0,pi/3))+s.integrate(s.cos(t)**2,(t,pi/3,pi/2))),pi/3+s.sqrt(3)/2)
    eq(s.diff(s.cos(t)**2/v+v/4,v).subs(v,2*s.cos(t)),0)
    eq(s.diff(2*s.cos(t),t).subs(t,pi/3),-s.sqrt(3))
    # PD004, TK006, TK008.
    eq(s.integrate(2*x*s.sqrt(1-x*x),(x,0,1)),Q(2,3))
    eq(s.integrate(2*pi*u,(u,Q(1,2),1)),3*pi/4)
    H=s.sqrt(4+9*t*t)
    eq(s.diff(H+s.log((H-2)/(H+2)),t),H/t)
    eq(s.limit(H+s.log((H-2)/(H+2))-2*s.log(t),t,0,dir='+'),2+2*s.log(Q(3,4)))
    # ZM015, JS015, JS016, JS019.
    c=s.Matrix([a,b,u]); g=s.Matrix([t,mu,nu])
    A=(g.dot(q))*(q-c)
    eq(s.diff(A[1],z)-s.diff(A[2],y),((q-c).cross(g))[0])
    eq(s.integrate(1+u/4,(u,-1,1)),2)
    eq(s.integrate(u*(1+u/4),(u,-1,0)),-Q(5,12))
    eq(s.integrate(u*(1+u/4),(u,0,1)),Q(7,12))
    eq(s.sqrt(2)*s.integrate(1/s.sqrt(1-u*u),(u,0,1)),pi/s.sqrt(2))
    eq(s.sqrt(2)*s.integrate(u/s.sqrt(1-u*u),(u,0,1)),s.sqrt(2))
    M=1+2*s.sqrt(2); m=2*s.sqrt(2)/M
    eq(a*a+b*b+s.sqrt(2)*s.integrate((t-a)**2+(t-b)**2,(t,0,2)),16*s.sqrt(2)/3-16/M+M*((a-m)**2+(b-m)**2))
    # ZM020: take generic smooth tube functions, independent dot/div computations.
    R=s.Function('R')(z); C=s.Function('C')(z); V=s.Function('V')(z)
    wall=(x-C)**2+y*y-R*R
    F=s.Matrix([s.diff(C,z)*V+s.diff(R,z)*(x-C)*V/R,s.diff(R,z)*y*V/R,V])
    eq(F.dot(s.Matrix([s.diff(wall,vv) for vv in (x,y,z)])),2*s.diff(R,z)*V/R*wall)
    eq(sum(s.diff(c,vv) for c,vv in zip(F,(x,y,z))),s.diff(R*R*V,z)/R**2)
ga101_verify_11()

def check_r27_c12():
    from fractions import Fraction as F
    import mpmath as mp

    # Historical TK013 convolution checks retired in R36; see round36().

    # TK017: exact polynomial moments and a direct asymptotic evaluation by the series.
    for n in range(1,13):
        m0=F(1,n)*F(1,n+2)-F(1,n+1)**2
        mx=(F(1,n)*F(1,n+3)-F(1,n+1)*F(1,n+2))/2
        eq(m0,F(1,n*(n+1)**2*(n+2)))
        eq(2*(m0-mx),F(4,n+3)*m0)
    with mp.workdps(55):
        for q in map(mp.mpf,('0.25','0.6')):
            n=10000
            r=lambda a: mp.fsum(q**k/(a+k) for k in range(600))
            det=r(n)*r(n+2)-r(n+1)**2
            check(det>0)
            check(abs(n**4*det-(1-q)**-2)<mp.mpf('0.015'))
            check(abs(n**5*(det-(1-q)**-2/mp.mpf(n)**4)+4*(1-q)**-3)<mp.mpf('0.1'))

    # PD011: manufactured sequences genuinely induce the desired relative increments.
    for t in (F(1,4),F(1,3),F(2,5),F(1,2)):
        S0=F(3,2); S1=S0/(1-t)
        eq((S1-S0)/S1,t)
        with mp.workdps(35):
            tm=mp.mpf(t.numerator)/t.denominator
            rem=-mp.log1p(-tm)-tm-tm**2/2
            check(tm**3/3<rem<tm**3/(3*(1-tm)))
    for n in range(2,12):
        eq((s.Integer(n)**(-Q(1,2)))**2,Q(1,n))
        eq((s.Integer(n)**(-Q(1,3)))**3,Q(1,n))

    # ZM010: independently compare nested gap directly at the two scales.
    with mp.workdps(100):
        Fnum=lambda x: 1+(1-x)*mp.log1p(-x)/x
        for delta in (mp.mpf('1e-18'),mp.mpf('1e-29')):
            L=-mp.log(delta)
            goal=(1-Fnum(Fnum(1-delta))-delta*(L**2-L*mp.log(L)))/(delta**2*L**3)
            formula=(1-mp.log(L)/L)*(1+1/L)/(1-delta*(1+L))+mp.log(1-delta)/delta/(L**2*(1-delta*(1+L)))
            check(abs(goal-formula)<mp.mpf('1e-38'))
            check(mp.mpf('0.90')<goal<1)
    x=s.symbols('x')
    f=sum(x**n/Q(n*(n+1)) for n in range(1,9))
    for b,a,n in zip([s.expand(f**j).coeff(x,j) for j in range(1,7)], [Q(1,2)**j for j in range(1,7)], range(1,7)):
        eq(b,a)

    # XZ014: the kernel derivative, plus independent numeric integrations at three scales.
    r,t=s.symbols('r t', real=True)
    eq(s.diff(s.atan(r*s.sin(t)/(1-r*s.cos(t))),r),s.sin(t)/(1-2*r*s.cos(t)+r*r))
    with mp.workdps(45):
        h=mp.mpf('1e-8'); l=mp.mpf('1.7')
        def A(z):
            return z*mp.quad(lambda v: mp.atan2((1-h)*mp.sin(z*v),1-(1-h)*mp.cos(z*v)),[0,1])
        for z,expect,tol in ((h**2,h**3/2,'1e-7'),(l*h,h*(l*mp.atan(l)-mp.log1p(l*l)/2),'1e-7'),(mp.sqrt(h),mp.pi*mp.sqrt(h)/2,'0.002')):
            check(abs(A(z)/expect-1)<mp.mpf(tol))

    # ZM016: clear denominators, test uniqueness of the linear correction, sample limiting values.
    y,c,q=s.symbols('y c q',real=True)
    D=1-2*q*y+q*q; K=D.subs(y,c)
    eq(1/D-1/K-2*q*(y-c)/K**2,4*q*q*(y-c)**2/(K*K*D))
    H=Q(1,2)+(1-q*q)/(2*D)
    eq(s.diff(H,y).subs(y,c),q*(1-q*q)/K**2)
    with mp.workdps(45):
        h=mp.mpf('1e-8'); ratio=mp.mpf('1.3'); qn=1-h
        Kn=1-2*qn*mp.cos(h*ratio)+qn**2
        for u in (mp.mpf(0),ratio,mp.mpf(-2)):
            val=h**5*2*qn**2*(1-qn**2)/(Kn**2*(1-2*qn*mp.cos(h*u)+qn**2))
            check(abs(val-4/((1+ratio**2)**2*(1+u**2)))<mp.mpf('1e-7'))

    # Detail-only proofs: exact block sums, feet, integrals, and endpoint values.
    for m in range(1,16):
        vals=[F(k,m) for k in range(1,m+1)]+[F(k,m) for k in range(m-1,-1,-1)]
        eq(sum(vals),m)
        eq(sum(v*v for v in vals),F(2*m,3)+F(1,3*m))
    for N in range(1,6):
        eq(s.integrate((1-x)*x**(2*N+2),(x,0,1)),Q(1,(2*N+3)*(2*N+4)))
        sum_=sum(F(2**k,3**(2**k)+1) for k in range(N))
        eq(sum_,Q(1,2)-Q(2**N,3**(2**N)-1))
    eps=s.symbols('eps',positive=True)
    eq(2*s.integrate((1-x/eps)*s.cos(x),(x,0,eps)),2*(1-s.cos(eps))/eps)
    for n in range(1,5):
        h=s.symbols('h', real=True)
        eq(-2*s.integrate(s.cos(n*x),(x,s.pi-h,s.pi))/h,-2*(-1)**n*s.sin(n*h)/(n*h))
        eq(-2*s.integrate(s.sin(n*x),(x,s.pi-h,s.pi))/h,2*(-1)**n*(1-s.cos(n*h))/(n*h))
        eq(s.integrate(x*s.sin(n*x),(x,-s.pi,s.pi))/s.pi,Q(2*(-1)**(n+1),n))
    for n in (1,2,3,8):
        check(any(len(row)==8 and row[0]=='12-JS012' and row[3]=='M' for row in bank))
        check(sum(s.log(k) for k in range(1,n+1)).evalf()+1e-12 >= (n*s.log(n)-n+1).evalf())
        check(sum(s.log(k) for k in range(1,n+1)).evalf() <= (n*s.log(n)-n+1+s.log(n)).evalf()+1e-12)

check_r27_c12()

print(f'第二十七批另通过 {checks-before_round27} 项；二十七批累计 {checks} 项数学回归和客观题键检查。')

# 第二十八批：正文语言、分段和压轴题复评后的新增数学验证。
before_round28=checks

# 第二十八批：独立复算新替换题的阈值与正文补证的常数。
def qa102_root():
    Q=s.Rational
    v,a,l,u,c=s.symbols('qa28_v qa28_a qa28_l qa28_u qa28_c',real=True)
    eq(2*(1-Q(2,3)),Q(2,3))
    for la in (Q(1,3),Q(1,2),1,2):
        for mu in (-2*la,-la,-la/2,0,la,2*la,3*la):
            f=lambda U: la*max(U,2*(1-U))+mu*U
            vals=[f(U) for U in (0,Q(2,3),1)]
            goal=min(vals)
            if mu<-la:
                check(f(0)>goal and f(Q(2,3))>goal and f(1)==goal)
            elif mu==-la:
                eq(f(Q(3,4)),goal)
                check(f(Q(1,2))>goal)
            elif mu<2*la:
                check(f(0)>goal and f(Q(2,3))==goal and f(1)>goal)
            elif mu==2*la:
                eq(f(Q(1,2)),goal)
                check(f(Q(3,4))>goal)
            else:
                check(f(0)==goal and f(Q(2,3))>goal and f(1)>goal)
    for aa in (-2,-1,Q(-1,3),0,Q(1,3),1,2):
        for C in (-1,0,Q(1,2),1,Q(3,2),2):
            f=lambda z: (z-aa)**2+C*(1-z*z)
            zz=max(-1,min(1,aa/(1-C))) if C<1 else (1 if aa>=0 else -1)
            check(all(f(zz)<=f(Q(k,16)) for k in range(-16,17)))
    eq(s.diff((v-a)**2+c*(1-v*v),v),2*((1-c)*v-a))
    eq(s.diff((v-a)**2+c*(1-v*v),v,2),2*(1-c))
    eq(s.Matrix([u,v]).jacobian([u,v]).det(),1)
    eq(s.Matrix([1-u,1-v]).jacobian([u,v]).det(),1)
    eq(s.Matrix([1-v,u]).jacobian([u,v]).det(),1)
    eq(4*s.integrate(2*v*v*(1-v*v),(v,0,Q(1,2)))+4*s.integrate(v*(1-v*v),(v,Q(1,2),1)),Q(203,240))
    t,x,y=s.symbols('qa28_t qa28_x qa28_y',real=True)
    h=x*t+y*t*t
    eq(s.integrate(h,(t,0,1)),x/2+y/3)
    eq(s.integrate(h*h,(t,0,1)),x*x/3+x*y/2+y*y/5)
    T=s.Matrix([[2,3],[3,4]]);vec=s.Matrix([-1,3])
    eq(T.charpoly().as_expr().factor().subs(T.charpoly().gen,3+s.sqrt(10)),0)
    eq(v*(1-v)+v*v/2+((1-v)**2)/2,Q(1,2))
qa102_root()

# Round 28, chapter 8: independent exact checks of circle sections, tangent spheres and global extrema.
def qa102_ch8():
    from sympy import Matrix as V
    from itertools import product, combinations
    R=s.Rational
    x,y,z,t,u=s.symbols('q28g_x q28g_y q28g_z q28g_t q28g_u',real=True)
    O=V([0,0,0])
    torus=lambda aa:(x*x+y*y+3)**2-16*(aa*x*x+y*y)
    for aa,g,h in [(1,x*x+y*y-1,x*x+y*y-9),(0,x*x+(y-2)**2-1,x*x+(y+2)**2-1),(R(3,4),x*x+(y-1)**2-4,x*x+(y+1)**2-4)]:
        eq(torus(aa),g*h)
        for center,rad in ([(0,1),(0,3)] if aa==1 else [(2,1),(-2,1)] if aa==0 else [(1,2),(-1,2)]):
            for phi in (0,s.pi/4,s.pi/2):
                eq(torus(aa).subs({x:rad*s.cos(phi),y:center+rad*s.sin(phi)}),0)
    # Four concrete tetrahedra, signed-height reconstruction, and nonzero radius count.
    tetra_sets=[
        ([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],5),
        ([(1,0,0),(-1,0,0),(0,2,1),(0,-2,1)],6),
        ([(0,0,0),(2/s.sqrt(5),0,0),(0,3/s.sqrt(5),0),(0,0,s.sqrt(5))],7),
        ([(0,0,0),(1,0,0),(0,1,0),(0,0,1)],8)]
    for points,count in tetra_sets:
        A=[V(q) for q in points]; A0=A[0]
        V6=s.Abs(V.hstack(*(q-A0 for q in A[1:])).det())
        check(V6>0)
        normals=[]; heights=[]; faces=[]
        for i,P in enumerate(A):
            ww=[j for j in range(4) if j!=i]; Q,B,C=[A[j] for j in ww]
            cross=(B-Q).cross(C-Q); n=cross/cross.norm()
            if n.dot(P-Q)<0:n=-n
            normals.append((Q,n)); heights.append(n.dot(P-Q)); faces.append(cross.norm()/2)
            eq(n.dot(P-Q),V6/cross.norm())
        feasible=0
        for flags in product((-1,1),repeat=4):
            den=s.simplify(sum(si*aa for si,aa in zip(flags,faces)))
            if den<=0: continue
            feasible+=1
            rad=V6/(2*den)
            coeffs=[si*rad/h for si,h in zip(flags,heights)]
            eq(sum(coeffs),1)
            K=sum((q*c for q,c in zip(A,coeffs)),O)
            for i,(Q,n) in enumerate(normals):eq(n.dot(K-Q),flags[i]*rad)
        check(feasible==count)
    # Monge point counterexample: all six planes hold but an altitude fails.
    A,B,C,D=[V(q) for q in [(0,0,0),(1,0,0),(0,1,0),(1,0,1)]]
    center=V([R(1,2),R(1,2),R(1,2)]); G=(A+B+C+D)/4; M=2*G-center
    for i,j in combinations(range(4),2):
        vertices=[A,B,C,D]; rest=[k for k in range(4) if k not in [i,j]]
        mid=(vertices[i]+vertices[j])/2
        eq((M-mid).dot(vertices[rest[1]]-vertices[rest[0]]),0)
    eq((M-A).dot(C-B),-R(1,2))
    # Four facet planes are exactly the four equality normals up to common sign.
    for p,q,r in [(1,1,1),(1,2,3),(R(1,2),3,4)]:
        vertices=[V(v) for v in [(p,q,r),(p,-q,-r),(-p,q,-r),(-p,-q,r)]]
        height=1/s.sqrt(1/R(p)**2+1/R(q)**2+1/R(r)**2)
        for signs in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]:
            n=height*V([R(signs[0],p),R(signs[1],q),R(signs[2],r)])
            eq(n.norm(),1)
            proj=[s.simplify(n.dot(q0)) for q0 in vertices]
            check(proj.count(-height)==3 and proj.count(3*height)==1)
            eq(sum(s.Abs(v+height) for v in proj),4*height)
    # Orthogonal tangent normals at and above the first two-plane threshold.
    m,M0=R(4),R(9)
    for lam in (m,R(8),m+M0,R(16)):
        den=s.sqrt(lam+m); n1=V([s.sqrt(m),s.sqrt(lam),0])/den
        raw=V([-s.sqrt(lam),s.sqrt(m),0])/den; ez=V([0,0,1])
        n2=(s.sqrt(M0)*raw+s.sqrt(lam-m)*ez)/s.sqrt(lam-m+M0)
        n3=n1.cross(n2); form=s.diag(lam,-m,-M0)
        for n in (n1,n2,n3):eq(n.norm(),1)
        eq(n1.dot(n2),0);eq(n1.dot(form*n1),0);eq(n2.dot(form*n2),0)
        eq(n3.dot(form*n3),lam-m-M0)
    # Conic signed standard forms and focus scale, with actual horizontal displacement.
    for a,b in [(R(0),R(2)),(R(1,2),R(3)),(R(-2),R(1)),(R(2),R(-3))]:
        e2=2*a*a/(1+a*a)
        if s.Abs(a)<1:
            L=s.Abs(b)*s.sqrt(1+a*a)/(1-a*a); W=s.Abs(b)/s.sqrt(1-a*a)
            eq(1-W**2/L**2,e2)
            for ang in (0,s.pi/6,s.pi/2):
                x0=a*b/(1-a*a)+L*s.cos(ang)/s.sqrt(1+a*a);y0=W*s.sin(ang)
                eq(x0*x0+y0*y0,(a*x0+b)**2)
        else:
            L=s.Abs(b)*s.sqrt(1+a*a)/(a*a-1); W=s.Abs(b)/s.sqrt(a*a-1)
            eq(1+W**2/L**2,e2)
            for k in (0,R(1,2),1):
                x0=-a*b/(a*a-1)+L*s.cosh(k)/s.sqrt(1+a*a); y0=W*s.sinh(k)
                eq(x0*x0+y0*y0,(a*x0+b)**2)
    # Objective keys preserved and simple numerical checks for the expanded solutions.
    keys={}
    for row in bank:
        if len(row)==8:keys[row[0]]=row[6]
        elif len(row)==7 and row[0]=='8':keys['8-'+row[1]+'001']=row[5]
    for ident,key in [('8-PD009','错误。'),('8-PD013','错误。'),('8-XZ012','A'),('8-XZ003','C'),('8-XZ014','D'),('8-XZ009','A')]:
        check(keys[ident]==key)
    eq((V([0,3,1])-V([0,0,1])).norm(),3)
    eq(V([1,0,0]).cross(V([1,2,2])).norm(),2*s.sqrt(2))
qa102_ch8()

def check_r28_c9():
    x,y,z,u,v,w,h,k,t,a,b,c,d,r=s.symbols('x y z u v w h k t a b c d r',real=True)
    Q=s.Rational
    # PD011: isolate the exact homogeneous quartics and the determinant on the joining segment.
    A=(x*x-1)**4; B=(x*x-1)**3
    F=A+B*y-s.diff(A,x,2)*y*y/2+300*y**4
    for sig in (-1,1):
        P=s.Poly(s.expand(F.subs({x:sig+t*u,y:t*v})),t)
        eq(P.nth(0),0); eq(P.nth(1),0); eq(P.nth(2),0); eq(P.nth(3),0)
        eq(P.nth(4),16*u**4+sig*8*u**3*v-96*u*u*v*v+300*v**4)
    eq(12*u**4-100*u*u*v*v+300*v**4,12*(u*u-Q(25,6)*v*v)**2+Q(275,3)*v**4)
    eq(s.hessian(F,(x,y)).subs(y,0).det(),-s.diff(A,x,2)**2-s.diff(B,x)**2)
    check(set(s.solve(s.diff(B,x),x))=={-1,0,1})
    eq(s.diff(A,x,2).subs(x,0),-8)
    # PD019: determinant estimate and gradient values on two flat lines.
    G=(y*y-1)**2
    K=(1+x*x)*G+20*(y**4+y*y)
    HD=s.hessian(K,(x,y))
    eq(s.diff(G,y)**2,16*y*y*G)
    eq(HD.det(),2*G*HD[1,1]-64*x*x*y*y*G)
    for yy in (-1,1):
        eq(HD.det().subs(y,yy),0)
        eq(s.diff(K,x).subs(y,yy),0)
        eq(s.diff(K,y).subs(y,yy),120*yy)
        check(HD[1,1].subs({y:yy,x:Q(1,2)})>0)
    for xx,yy in ((0,0),(Q(1,2),3),(Q(1,5),Q(3,4))):
        check(HD.det().subs({x:xx,y:yy})>0)
    # XZ013: completing the square and the optimality-elimination curve.
    J=x*x+2*a*x*y+y*y+y**4
    eq(J,(x+a*y)**2+(1-a*a)*y*y+y**4)
    eq(s.diff(J,y)/2,y+2*y**3+a*x)
    for A0 in (2,-2,3):
        for sign in (1,-1):
            Y0=sign*s.sqrt(Q(A0*A0-1,2)); X0=-A0*Y0
            eq(J.subs({a:A0,x:X0,y:Y0}),-Q((A0*A0-1)**2,4))
            eq(s.diff(J,y).subs({a:A0,x:X0,y:Y0}),0)
            eq(s.diff(J,x).subs({a:A0,x:X0,y:Y0}),0)
    eq(s.diff(J,x,2)-s.diff(J,x,y)**2/s.diff(J,y,2),2-2*a*a/(1+6*y*y))
    # TK003: the three legal weighted monomials and the lower-regularity extension.
    tt=s.symbols('tt',positive=True)
    for expr in (x**5,x**3*y,x*y*y):
        eq(expr.subs({x:tt*x,y:tt**2*y}),tt**5*expr)
    P=(x**4+y*y)**Q(5,4)
    eq(P.subs({x:tt*x,y:tt**2*y}),tt**5*P)
    eq(s.diff(P,y).subs(x,0),Q(5,2)*y*s.Abs(y)**Q(1,2))
    rp=s.symbols('rp',positive=True)
    eq(s.diff(P.subs(x,0),y,3).subs(y,rp),Q(15,8)/s.sqrt(rp))
    eq(s.diff(x**5,x,4).subs(x,0),0)
    eq(s.diff(x**5,x,5),120)
    # PD015: midpoint test by directional derivatives; simple quasiconvex non-minimum.
    ell=s.Function('ell')(t)
    for U in (-2,-1,1,2):
        eq(s.diff(x**3,x).subs(x,U),3*U*U)
    eq(s.diff(x**3,x).subs(x,0),0)
    check((-Q(1,10))**3<0<Q(1,10)**3)
    # ZM018: verify the global-in-direction coefficient algebra without reusing the proof.
    m=s.symbols('m',positive=True)
    root=r/s.sqrt(m)-b*r*r/(2*m*m)
    S=s.Poly(s.expand(m*root**2+b*root**3),r)
    eq(S.nth(2),1); eq(S.nth(3),0)
    eq((root+root.subs(b,-b))/2,r/s.sqrt(m))
    eq((root-root.subs(b,-b))/2,-b*r*r/(2*m*m))
    model=x*x+4*y*y+x**3+x*y*y
    eq(model.subs({x:t*u,y:t*v}),t*t*(u*u+4*v*v)+t**3*(u**3+u*v*v))
    for U,V in ((1,0),(0,1),(Q(3,5),Q(4,5))):
        qm=U*U+4*V*V
        pm=U**3+U*V*V
        rr=r/s.sqrt(qm)-pm*r*r/(2*qm*qm)
        expr=s.Poly(s.expand(model.subs({x:rr*U,y:rr*V})),r)
        eq(expr.nth(2),1);eq(expr.nth(3),0)
    # Existing detailed explanations: direct boundary checks, regressions and sharpness.
    psi=t*(1-t*t)**2
    for tt0 in (-1,1):
        eq(psi.subs(t,tt0),0);eq(s.diff(psi,t).subs(t,tt0),0)
    eq(s.diff(psi,t).subs(t,0),1)
    cut=x**3*psi.subs(t,(y-x*x)/x**3)
    eq(s.diff(cut,y).subs(y,x*x),1)
    Rp=s.exp(-r)-1+r
    eq(s.integrate((r-t)*s.exp(-t),(t,0,r)),Rp)
    eq(s.limit(Rp/r**2,r,0),Q(1,2))
    g=x*x*y*y
    eq(x*s.diff(g,x)-y*s.diff(g,y),0)
    eq((s.exp(t)*x)*(s.exp(-t)*y),x*y)
    eq((-c*k)*h+(c*h)*k,0)
    f=2*y-1-3/s.pi*s.sin(s.pi*(x-Q(1,2)))
    eq(s.diff(f,y),2)
    eq(s.diff(f,x).subs(x,Q(1,2)),-3)
    g=(1+3/s.pi*s.sin(s.pi*(x-Q(1,2))))/2
    eq(f.subs(y,g),0);eq(s.diff(g,x).subs(x,Q(1,2)),Q(3,2))
    rr=s.sqrt(x*x+y*y); theta=s.atan(y/x)
    eq(s.diff(rr,x)*s.diff(theta,x)+s.diff(rr,y)*s.diff(theta,y),0)
    eq(s.diff(rr,x,2)+s.diff(rr,y,2),1/rr)
    eq(s.diff(theta,x,2)+s.diff(theta,y,2),0)
    for H,ans in ((rr**3,9*rr), (x*(x*x+y*y),8*x)):
        eq(s.diff(H,x,2)+s.diff(H,y,2),ans)
    MA=y*y+y*t+t*t
    MB=x*x+x*t+t*t
    eq((y-t)*MA,y**3-t**3)
    eq((x-t)*MB,x**3-t**3)
    check((s.Matrix((x+y**3,y+x**3)).jacobian((x,y))).subs({x:0,y:0})==s.eye(2))
    eq(MA.subs(y,t),3*t*t)
    f=x*x+y;g=s.sin(f)
    eq(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x),0)
    eq(g.subs(y,u-x*x),s.sin(u))
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for id,key in (('9-PD011','错误。'),('9-PD019','正确。'),('9-XZ013','B'),('9-PD015','正确。'),('9-PD001','错误。'),('9-PD007','正确。')):
        check(objective[id]==key)
check_r28_c9()

def ga102_ch10():
    from collections import defaultdict
    x,y,z,u,r,a,b,c,d,ss,t=s.symbols('x y z u r a b c d ss t',real=True)
    e=s.symbols('e',positive=True)

    # XZ014: independent branch mass and finite-part coefficient.
    eq(s.integrate((1+u)*u,(u,0,1))+s.integrate((1+u)*(1-u),(u,0,1)),Q(3,2))
    vcoef=s.integrate((1+u)**2,(u,e,1-e))+(s.integrate((1+u)**2,(u,0,e))+s.integrate((1+u)**2,(u,1-e,1)))/4
    eq(s.limit(vcoef,e,0,dir='+'),Q(7,3))
    eq(s.expand(vcoef),Q(7,3)-Q(15,4)*e+Q(3,4)*e**2-Q(1,2)*e**3)
    eq(s.integrate(r**(-Q(1,2)),(r,0,1)),2)
    check(s.limit(s.integrate(1/r,(r,e,1)),e,0,dir='+')==s.oo)
    check(s.integrate(r**(-Q(3,2)),(r,0,1))==s.oo)

    # PD019: centroid integration on four triangles; inverse.
    eq(2*s.integrate(s.integrate(x,(y,0,1-x)),(x,0,1)),Q(1,3))
    vol=ss*(a*b+b*c+c*d+d*a)/2
    eq(vol,ss*(a+c)*(b+d)/2)
    eq(ss*(a*a*b-c*c*b-c*c*d+a*a*d)/(6*vol),(a-c)/3)
    eq(ss*(b*b*a+b*b*c-d*d*c-d*d*a)/(6*vol),(b-d)/3)
    pp,qq,xi,eta=s.symbols('pp qq xi eta',real=True)
    eq((pp+3*xi)/2-(pp-3*xi)/2,3*xi)
    eq((qq+3*eta)/2+(qq-3*eta)/2,qq)

    # JS009: disjoint antipodal pattern, explicit special-angle model.
    p=s.symbols('p',real=True)
    eq(((Q(1,2)-p)+3*p-Q(1,2))/2,p)
    n1=s.Matrix([1,0,0]);n2=s.Matrix([0,1,0]);n3=s.Matrix([Q(1,2),Q(1,2),s.sqrt(2)/2])
    eq(n3.norm(),1)
    eq(s.acos(n1.dot(n3)),s.pi/3)
    eq(s.acos(n2.dot(n3)),s.pi/3)
    eq((2*s.pi-s.pi/2-s.pi/3-s.pi/3)/3,5*s.pi/18)
    eq((2*s.pi-s.pi-2*s.pi/2)/3,0)

    # ZM012: triangular kernel, explicitly evaluate normalized contrast.
    cut=s.symbols('cut',positive=True)
    eq(s.integrate(x/cut,(x,0,cut))+s.integrate((1-x)/(1-cut),(x,cut,1)),Q(1,2))
    eq(s.integrate(x,(x,cut,1))/(1-cut)-s.integrate(x,(x,0,cut))/cut,Q(1,2))
    f=x**2*y**3+x+y**2
    term=lambda l,r,lo,hi:s.integrate(s.integrate(f,(x,l,r)),(y,lo,hi))
    H=term(ss,1,t,1)-(1-ss)*term(0,1,t,1)-(1-t)*term(ss,1,0,1)+(1-ss)*(1-t)*term(0,1,0,1)
    eq(s.diff(H,ss,t),ss**2*t**3-t**3/3-ss**2/4+Q(1,12))
    eq(s.diff(H,ss,ss,t,t),6*ss*t**2)

    # ZM004: test inverse differential equation on unit ball; zero-moment perturbation.
    AA=1-z*z
    S=s.integrate(AA,(z,0,c))
    T=s.integrate(z*AA,(z,c,1))
    L=s.factor(S/T)
    eq(s.diff(L,c)*T,(1+c*L)*(1-c*c))
    eq(s.diff(s.log(T),c),-c*s.diff(L,c)/(1+c*L))
    g=(z-Q(3,4))**3*(Q(7,8)-z)**3
    D=s.diff(g,z,2)
    eq(s.integrate(D,(z,Q(3,4),Q(7,8))),0)
    eq(s.integrate(z*D,(z,Q(3,4),Q(7,8))),0)
    check(s.integrate(z*z*D,(z,Q(3,4),Q(7,8)))>0)

    # XZ019: use orthogonal order for equivalent volume and compare offsets.
    eq(s.integrate((1-z*z)**2/8,(z,-1,1)),Q(2,15))
    eq(12*s.integrate(s.integrate(2*s.sqrt(1-2*x-2*y),(y,0,Q(1,2)-x)),(x,0,Q(1,2))),Q(8,5))
    eq(s.limit((1-e/4)**Q(5,2),e,0,dir='+'),1)

    # Expanded existing proofs: separate integration routes/security of endpoints.
    eq((s.pi/4-s.pi/16)/16,3*s.pi/256)
    eq(s.integrate((x+1)**2-x*x,(x,0,1)),2)
    eq(s.integrate(x**3*(1-x)**2,(x,0,1)),Q(1,60))
    eq(s.integrate(s.integrate((u*u-r*r)/2,(r,0,u)),(u,0,1)),Q(1,12))
    eq(s.integrate(r**5,(r,0,1)),Q(1,6))
    eq(s.integrate(s.cos(2*z)**2,(z,0,2*s.pi)),s.pi)
    eq(2*s.integrate(x*x*(1-x),(x,0,1)),Q(1,6))
    eq(s.integrate(x*(1-x)**2,(x,0,1)),Q(1,12))
    eq(s.integrate((1+4*x/3)*(x*x-x/2),(x,Q(1,2),1)),s.integrate((1+4*x/3)*x*x,(x,0,1))/3)
    eq(s.integrate(s.integrate((x-y)**2,(x,0,1)),(y,0,1)),Q(1,6))

    ids={'10-XZ014','10-PD019','10-JS009','10-ZM012','10-ZM004','10-XZ019','10-PD001','10-PD004',
         '10-TK004','10-XZ009','10-JS010','10-ZM008','10-TK011','10-ZM011'}
    want={'10-XZ014':'D','10-PD019':'正确。','10-XZ019':'B','10-PD001':'正确。','10-PD004':'正确。','10-XZ009':'A'}
    rows={}
    cnt=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            c,k=row[:2]
            cnt[c,k]+=1
            row=[f'{c}-{k}{cnt[c,k]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(ids<=rows.keys())
    for i in ids:
        check(rows[i][7].count(r'\par')>=2)
    for i,key in want.items():
        check(rows[i][6]==key)

ga102_ch10()

# R28 chapter 11. Independent analytic identities and discriminating samples.
def ga102_verify_11(s,Q,eq,check,bank):
    x,y,z,t,u,v=s.symbols('x y z t u v',real=True); pi=s.pi
    a,r=s.symbols('a r',positive=True)
    records={}
    for row in bank:
        if isinstance(row,str):
            fs=row.rstrip('\n').split('|')
            if len(fs)==8:
                records[fs[0]]=fs
        elif isinstance(row,(tuple,list)) and len(row)==8:
            records[row[0]]=row
        elif isinstance(row,dict) and 'id' in row:
            records[row['id']]=row
    # ZM006: explicit globally smooth local-angle one-form.
    X=x-s.cos(z); Y=y-s.sin(z)
    dX=s.Matrix([1,0,s.sin(z)]); dY=s.Matrix([0,1,-s.cos(z)])
    P=(-Y*dX+X*dY)/(X**2+Y**2)
    for i,j in ((0,1),(0,2),(1,2)):
        eq(s.diff(P[i],(x,y,z)[j]),s.diff(P[j],(x,y,z)[i]))
    # Flat unit loop and both strict half-plane tests, independently of lifting machinery.
    circle={x:1+s.cos(t),y:s.sin(t),z:0}
    eq(P.subs(circle,simultaneous=True).dot(s.Matrix([-s.sin(t),s.cos(t),0])),1)
    eq(s.cos(t)**2+s.sin(t)**2,1)
    eq((3*t).subs(t,2*pi)-(3*t).subs(t,0),6*pi)
    eq((s.sin(t)+pi).subs(t,2*pi)-(s.sin(t)+pi).subs(t,0),0)
    # TK019: signed relative velocity and double point evaluated independently.
    R=s.Matrix([x,x*x/2])+a*s.Matrix([-x,1])/s.sqrt(1+x*x)
    expected=(1-a/(1+x*x)**Q(3,2))*s.Matrix([1,x])
    eq(s.diff(R[0],x),expected[0])
    eq(s.diff(R[1],x),expected[1])
    x0=s.sqrt(2)-1
    eq(s.tan(pi/8),x0)
    eq(4*s.atan(x0)-pi/2,0)
    av=(1+x0*x0)**Q(3,2)
    check(av.evalf()<s.sqrt(2))
    d=s.sqrt(a*a-1)
    eq(R[0].subs(x,d),0)
    eq(R[1].subs(x,d),(1+a*a)/2)
    # PD021: directional derivative matrix and one-family counterexamples.
    w=t+pi/10
    eq(s.Matrix([[-s.sin(t),s.cos(t),0],
                 [-s.sin(w),s.cos(w),0],
                 [-s.sin(t),0,s.cos(t)]]).det(),s.sin(pi/10)*s.cos(t))
    eq(s.Matrix([s.cos(t),s.sin(t),0]).dot(s.Matrix([0,0,1])),0)
    eq(s.Matrix([s.cos(t),0,s.sin(t)]).dot(s.Matrix([0,1,0])),0)
    # ZM005: coefficients derived by an exact three-row linear system.
    W=s.Matrix([[1,1,1],[1,4,9],[1,16,81]]).inv()*s.Matrix([1,0,0])
    for a0,b0 in zip(W,(Q(3,2),-Q(3,5),Q(1,10))):
        eq(a0,b0)
    eq(s.integrate(x**6,(x,-r,r))/(2*r),r**6/7)
    eq(sum(w0*j**6 for j,w0 in zip((1,2,3),W)),36)
    # ZM017: verify moving graph identity pointwise before integrating x,y.
    f,g,h=x*y*z+x*z**2,x*y**2+z*y,y*z**3+x*z
    k=s.Function('k')(x,y,t)
    V=s.diff(k,t); X0=s.diff(k,x); Y0=s.diff(k,y)
    F0=lambda fn:fn.subs(z,k)
    Phi=F0(h)-F0(f)*X0-F0(g)*Y0
    eq(s.diff(Phi,t)+s.diff(V*F0(f),x)+s.diff(V*F0(g),y),V*F0(s.diff(f,x)+s.diff(g,y)+s.diff(h,z)))
    eq(s.integrate(2*pi*r*(1-r*r)**2,(r,0,1)),pi/3)
    # A signed affine interpolation check with negative coefficient; positiveness is only for backgrounds.
    lhs=s.Matrix([[1,1,1],[0,1,0],[0,0,1]])*s.Matrix([-2,2,1])
    for x0,y0 in zip(lhs,(1,2,1)): eq(x0,y0)
    # XZ019: cubic rotation, triangle slice and limiting cases.
    H=lambda uu,vv:uu**3-3*uu*vv**2
    U=u*s.cos(t)-v*s.sin(t); V=u*s.sin(t)+v*s.cos(t)
    eq(s.trigsimp(s.expand(H(U,V)-H(u,v)*s.cos(3*t)+(3*u*u*v-v**3)*s.sin(3*t)),method='fu'),0)
    lim=(1-u)/s.sqrt(3)
    area=s.integrate(2*lim,(u,-Q(1,2),1))
    moment=s.integrate(s.integrate(H(u,v),(v,-lim,lim)),(u,-Q(1,2),1))
    eq(area,3*s.sqrt(3)/4); eq(moment/area,Q(1,10))
    eq(s.cos(3*pi/3),-1); eq(s.cos(3*pi/6),0); eq(s.cos(3*pi/2),0)
    # M solution updates.
    eq(s.integrate(1+s.sin(t),(t,0,pi)),pi+2)
    eq(s.integrate(1-s.sin(t),(t,0,pi)),pi-2)
    eq(s.diff(s.atan(x*x-1),x),2*x/(1+(x*x-1)**2))
    eq(s.integrate(9*t**5,(t,0,1)),Q(3,2))
    eq(s.diff(2*x*y,y)-s.diff(x*z,z),x)
    eq(s.integrate(2/(9+u*u),(u,-s.oo,s.oo)),2*pi/3)
    eq(s.integrate(2/(1+9*u*u),(u,-s.oo,s.oo)),2*pi/3)
    rr=s.Matrix([u*u,v,u*u+v]); area_vec=rr.diff(u).cross(rr.diff(v))
    eq(area_vec[2],2*u)
    eq(area_vec.dot(area_vec),12*u*u)
    eq(s.integrate(area_vec[2],(u,-1,1)),0)
    n=s.symbols('n',integer=True,positive=True)
    xx=s.cos(n*n*t)/n; yy=s.sin(n*n*t)/n
    eq(-yy*s.diff(xx,t)+xx*s.diff(yy,t),1)
    eq(s.diff(xx,t)**2+s.diff(yy,t)**2,n*n)
    h=s.symbols('h',real=True); R0=s.symbols('R0',positive=True)
    eq((pi*R0/2+s.Abs(h))**2-((pi*R0/2)**2+h*h),pi*R0*s.Abs(h))
    # Use actual raw bank rows to confirm preserved objective keys and revised fields.
    target={'11-PD021':'错误。','11-XZ019':'C','11-PD002':'错误。','11-XZ003':'D','11-XZ005':'A','11-XZ011':'A','11-PD007':'错误。','11-PD008':'正确。'}
    for k,value in target.items():
        row=records[k]
        check((row['answer'] if isinstance(row,dict) else row[6])==value)
ga102_verify_11(s,Q,eq,check,bank)

def check_r28_c12():
    from fractions import Fraction as F
    from math import factorial
    import mpmath as mp
    x=s.symbols('x',real=True)

    # Use precisely the raw seven/eight-field list shape used by verify_math.py.
    ids={}
    for row in bank:
        rid=f'{row[0]}-{row[1]}001' if len(row)==7 else row[0]
        ids[rid]=row
    check(len(ids)==len(bank)==500)
    newkeys={'12-XZ015':'A','12-PD012':'错误。','12-PD013':'正确。'}
    for rid,key in newkeys.items():
        check(ids[rid][3]=='H' and ids[rid][6]==key)
    for rid in ('12-TK003','12-TK005','12-ZM003'):
        check(ids[rid][1]=='12' and ids[rid][3]=='H')

    # TK003: independent exact binary sign convolution.
    for m in range(1,7):
        c=[1]
        for k in range(m):
            c=c+[-v for v in c]
        check(all(c[n]==(-1)**bin(n).count('1') for n in range(2**m)))
        for z in (F(1,3),F(2,5)):
            pos=sum(val*z**n for n,val in enumerate(c))
            neg=sum(val*(-z)**n for n,val in enumerate(c))
            eq(neg/pos,(1+z)/(1-z))
    with mp.workdps(55):
        for L in map(mp.mpf,(15,30,48)):
            delta=mp.exp(-L); j=int(L/mp.log(2))
            logprod=mp.fsum(mp.log(-mp.expm1(-delta*2**k)) for k in range(j+25))
            residue=logprod+L**2/(2*mp.log(2))+L/2
            check(abs(residue)<2)

    # TK005: direct Fourier averaging of t^2, independent of the log-sine integral.
    with mp.workdps(45):
        integ=mp.quad(lambda t: t*t/mp.sin(t/2)**2,[0,mp.pi])
        check(abs(integ-8*mp.pi*mp.log(2))<mp.mpf('1e-38'))
        for nn in (35,150,801):
            # Tail of the alternating n^-2 series controls finite averaging.
            val=nn*(mp.pi**2/3+4*mp.fsum((1-mp.mpf(k)/nn)*(-1)**k/(mp.mpf(k)**2) for k in range(1,nn)))
            check(abs(val-4*mp.log(2))<mp.mpf('0.006'))

    # ZM003: signs and exact derivative coefficient relation; numerical sharp case.
    for m in range(1,6):
        P=s.prod(x-Q(j,m+2) for j in range(1,m+1))
        c=s.Poly(P,x)
        check(all(c.nth(k)*(-1)**(m-k)>0 for k in range(m+1)))
        q=0
        eq(s.cancel(x**(q+1)*s.diff(x**(-q)*P,x)),sum(k*c.nth(k)*x**k for k in range(m+1)))
        eps=Q(1,10**12)
        Z=P+eps*x**(m+1)/(1-x)
        for j in range(1,m+1):
            left=Q(4*j-1,4*(m+2)); right=Q(4*j+1,4*(m+2))
            check(Z.subs(x,left)*Z.subs(x,right)<0)

    # XZ015: verify block widths, rectangle bounds, and the sharp slow endpoint.
    for j in (2,3,5,10,20):
        a=j*j;b=(j+1)**2
        eq(len(range(a,b)),2*j+1)
        val=sum(F(1,n) for n in range(a,b))
        logint=mp.log(mp.mpf(b)/a)
        diff=mp.mpf(val.numerator)/val.denominator-logint
        check(0<diff<1/a-1/b)
    j=300
    for p,q in ((.5,0),(.5,1),(1.,-1)):
        raw=mp.fsum(n**(-p)*mp.log(n+1)**(-q) for n in range(j*j,(j+1)**2))
        expect=2*j**(1-2*p)*mp.log(j*j+1)**(-q)
        check(abs(raw/expect-1)<mp.mpf('0.005'))

    # PD012: fully executable finite partial model at a smaller per-block target.
    chosen=[]
    prev=0
    for j in range(2,6):
        Qj=factorial(j); k=max(1,(prev-1)//Qj+1)
        group=[]; total=0.
        while total<.03:
            n=Qj*k+1; k+=1
            group.append(n); total+=1/n
        check(group[0]>prev and total>=.03)
        check(all(n%m for m in range(2,j+1) for n in group))
        chosen.extend(group); prev=group[-1]
    check(chosen==sorted(set(chosen)))

    # PD013: odd nonlinearity is not enough, and the construction zeros each original block.
    for j in range(2,12):
        u=F(1,j); v=F(2,j)
        defect=u**3+v**3+(-u-v)**3
        eq(defect,-18*u**3)
        repeat=(1/abs(defect)).__ceil__()
        eq(repeat*(u+v-u-v),0)
        check(repeat*defect<=-1)
        eq(3*u+3*v+3*(-u-v),0)

    # Proof expansions: check critical endpoint and explicit intermediate numbers.
    r=s.symbols('r',positive=True)
    for z in (Q(1,3),Q(1,2),Q(3,4)):
        eq(((1-r)**2*s.diff(r**7/(1-r),r)).subs(r,z),z**6*(7-6*z))
    eq(s.diff(x/(1-x)**2,x).subs(x,Q(1,2))/4,3)
    eq(-Q(1,8)/(1+Q(1,8)**2),-Q(8,65))
    for k in (1,2,3,4,5):
        eq(s.integrate(x*x*s.cos(k*x),(x,0,s.pi))*2/s.pi,Q(4*(-1)**k,k*k))
    check(1-Q(10,18)+Q(81,600)-Q(1000,35280)>Q(1,2))
    with mp.workdps(30):
        for N in (10,20,50):
            check(mp.mpf(1)/(N*mp.expm1(mp.mpf(1)/N))<1)

check_r28_c12()

print(f'第二十八批另通过 {checks-before_round28} 项；二十八批累计 {checks} 项数学回归和客观题键检查。')

# 第二十九批：正文语言、分段和压轴题复评后的新增数学验证。
before_round29=checks

# 第二十九批：对换题、临界角及补写详解做独立复算。
def qa103_root():
    x,y,r,t,d,b,h,u,k,G=s.symbols('qa29_x qa29_y qa29_r qa29_t qa29_d qa29_b qa29_h qa29_u qa29_k qa29_G',real=True)
    R=s.symbols('qa29_R',positive=True)
    Rint=s.Rational
    P=x**4-6*x*x*y*y+y**4+4*G*x*y*(x*x-y*y)
    eq(s.diff(P,x,2)+s.diff(P,y,2),0)
    eq(s.diff(P,y).subs({x:1,y:0}),4*G)
    for th in (0,s.pi/12,s.pi/8,s.pi/6,s.pi/4,s.pi/3):
        eq(P.subs({x:s.cos(th),y:s.sin(th)}),s.cos(4*th)+G*s.sin(4*th))
    numerator=1-(2+b*d)*s.cos(2*d)+s.cos(4*d)
    eq(s.limit(4*numerator/(-s.sin(4*d)),d,0),b)
    eq(s.limit(4*d*(1-h*s.cos(2*d)+s.cos(4*d))/(-s.sin(4*d)),d,0),h-2)
    for A in (0,1,2):
        j=s.integrate(t**A/(t*t+R*R),(t,0,1))
        if A==0: eq(s.limit(j*R,R,0,dir='+'),s.pi/2)
        if A==1: eq(s.limit(j/(-s.log(R)),R,0,dir='+'),1)
        if A==2: eq(s.limit((j-1)/R,R,0,dir='+'),-s.pi/2)
    for N in (1,2,3,4,5,7,10):
        tn=3*s.pi/(2*N+1)
        # Approximate only the explicitly signed evaluation, not the proof.
        val=(1+2*sum(s.cos(k0*tn) for k0 in range(1,N+1))).evalf(60)
        expected=(-1/s.sin(tn/2)).evalf(60)
        check(abs(val-expected)<s.Float('1e-55'))
        check(val<0)
        eq(s.integrate(1+2*sum(s.cos(k0*t) for k0 in range(1,N+1)),(t,-s.pi,s.pi)),2*s.pi)
    eq(s.expand((4-h)**2-(1-h)**2),15-6*h)
    A,B=s.symbols('qa29_A qa29_B',real=True)
    eq(s.integrate((2*A+2*B*t)*(1-t*t),(t,h,1))+ B*h*h*(1-h*h),2*A*(Rint(2,3)-h+h**3/3)+B*(1-h**4)/2)
    eq(s.Matrix([[Rint(4,3),Rint(1,2)],[Rint(5,12),Rint(15,32)]]).det(),Rint(5,12))
    eq(s.integrate(r**3,(r,0,1))*s.integrate(s.sin(t)*s.cos(t),(t,0,s.pi/4)),Rint(1,16))
    eq(s.integrate(r**4,(r,0,1))*s.integrate(s.sin(t)*s.cos(t)*(s.cos(t)-s.sin(t)),(t,0,s.pi/4)),(1-1/s.sqrt(2))/15)
    eq(s.sin(s.atan(1/s.sqrt(3)))**2/8,Rint(1,32))
qa103_root()

# Round 29, chapter 8. Independent exact checks of reversibility, counts and sharp cases.
def qa103_ch8():
    from itertools import product, permutations
    V=s.Matrix
    R=s.Rational
    # 8-PD016: actual direction witnesses, sharp diagonal, and the concrete counterexample.
    for n in (V([1,0,0]),V([0,1,0]),V([0,0,1])):
        u=V([1,1,1])/s.sqrt(3)
        p=u-n*(n.dot(u))
        d=p/s.sqrt(p.dot(p))
        eq(d.dot(n),0)
        eq(d.dot(u)**2,R(2,3))
        for sin2,witness in [(R(1,4),False),(R(1,3),True),(R(4,9),True)]:
            check(bool(sin2>=n.dot(u)**2)==witness)
    check(R(1,3)<R(4,9)<R(1,2))
    # 8-XZ012: reflected angles, double-cover exception, loss at both endpoints.
    for h,count in [(R(-3),1),(R(-1),0),(R(-1,2),0),(R(0),0),(R(1,4),0),
                    (R(1,3),0),(R(1,2),1),(R(2),1),(R(1),None)]:
        if h==0:
            check(V([1,0])-V([-1,0])==V([2,0]))
            continue
        c=(h-1)/(2*h)
        if h==1:
            for a,b in [(1,0),(0,1),(R(3,5),R(4,5))]:
                eq((a*a-b*b),((-a)*(-a)-(-b)*(-b)))
                eq(2*a*b,2*(-a)*(-b))
        else:
            check(int(bool(abs(c)<1))==count)
            if count:
                w=s.sqrt(1-c*c)
                f=lambda x,y: V([(1-h)*x+h*(x*x-y*y),(1-h)*y+2*h*x*y])
                check(f(c,w)==f(c,-w))
                check(f(c,w)==V([-h,0]))
                check(w>0)
    # 8-JS007: real-root counts from a square-free Sturm count, plus exact off-plane witnesses.
    x=s.symbols('qa103_cubic_x',real=True)
    for k in (R(1,4),R(1,2),R(3,4)):
        p=4*k**3
        H1=R(1,2)+3*k*k
        H2=R(1,4)+4*p*p
        eq(H2-H1,(4*k*k-1)*(16*k**4+4*k*k+R(1,4)))
        F=lambda h: (2*x**3+(1-2*h)*x-p)
        eq(F(H1),2*(x+k)**2*(x-2*k))
        for h in {H1-1,H1,H2,H2+1,(H1+H2)/2,H1+1,H2-1}:
            q=s.Poly(F(h),x).sqf_part()
            roots=q.count_roots(-s.oo,s.oo)
            eq(roots,1+int(bool(h>=H1))+int(bool(h>H1)))
            if h>=H2:
                for y in set([s.sqrt((h-H2)/2),-s.sqrt((h-H2)/2)]):
                    T=V([2*p,y,4*p*p+2*y*y])
                    n=V([-4*p,-4*y,1])
                    check(T+n/4==V([p,0,h]))
        if k==R(1,2):
            eq(H1,H2)
            eq(F(H1).subs(x,2*p),0)
    # 8-TK012: signed barycentric displacement, sharp direction classes, and exact ratio sweep.
    vertices=[V(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
    a2=8
    ds=s.symbols('qa103_d0 qa103_d1 qa103_d2')
    d=ds+(-sum(ds),)
    w=sum((j*v for j,v in zip(d,vertices)),V([0,0,0]))
    eq(w.dot(w),a2*sum(j*j for j in d)/2)
    def length_sq(d):
        m,n=max(d),-min(d)
        v=sum((j*w for j,w in zip(d,vertices)),V([0,0,0]))
        return v.dot(v)*(1/R(4*m)+1/R(4*n))**2
    for d in set(permutations((3,-1,-1,-1))):
        eq(length_sq(d),R(16,3))
    for d in set(permutations((1,-1,0,0))):
        eq(length_sq(d),2)
    for d0 in product(range(-2,3),repeat=3):
        if any(d0):
            value=length_sq(d0+(-sum(d0),))
            check(2<=value<=R(16,3))
    # 8-PD004: independent intersection count of a circle with slab walls.
    cases=[(R(0),R(1,2),R(1,2),4),(R(3,5),R(3,5),R(7,25),3),
           (R(12,13),R(12,13),R(119,169),1),(R(12,13),R(12,13),R(4,5),2),
           (R(12,13),R(12,13),R(1,2),0)]
    for alpha,c1,c2,wanted in cases:
        radius2=(1-alpha**2)*(1-c1**2)
        cnt=0
        for sign in [-1,1]:
            delta2=(sign*c2-alpha*c1)**2
            cnt+=2 if delta2<radius2 else int(delta2==radius2)
        eq(cnt,wanted)
    for j,k in product([-1,1],repeat=2):
        w=V([R(j,2),k/s.sqrt(2),R(1,2)])
        eq(w.dot(w),1)
        eq(1-w[0]**2,R(3,4))
        eq(1-w[2]**2,R(3,4))
    # 8-ZM005: edge dot products, area identity, sharp and limiting ratios.
    a,b,c=s.symbols('qa103_a qa103_b qa103_c',positive=True)
    A,B,C=V([a,0,0]),V([0,b,0]),V([0,0,c])
    eq((B-A).dot(C-A),a*a)
    eq((A-B).dot(C-B),b*b)
    eq((A-C).dot(B-C),c*c)
    area2cross=(B-A).cross(C-A)
    eq(area2cross.dot(area2cross),a*a*b*b+b*b*c*c+c*c*a*a)
    u=s.symbols('qa103_ratio',positive=True)
    ratio=2*u/(1+u)**2
    eq(ratio.subs(u,1),R(1,2))
    eq(s.limit(ratio,u,0,dir='+'),0)
    eq(s.diff(ratio,u),2*(1-u)/(1+u)**3)
    # Main checks for explanation-only changes.
    d,n=V([1,2,2]),V([2,1,2])
    proj=d-R(8,9)*n
    eq(proj.dot(n),0)
    eq(d.dot(proj),R(17,9))
    theta=s.symbols('qa103_theta',positive=True)
    # 8-PD003 perpendicular distance and the variable in-plane displacement.
    eq(1+s.cot(theta)**2,1/s.sin(theta)**2)
    k=s.symbols('qa103_cone_k',positive=True)
    n1=V([1,s.sqrt(k*k-1),k]); n2=V([1,-s.sqrt(k*k-1),k])
    eq(n1.dot(n2),2)
    eq(n1.dot(n1),2*k*k)
    D=s.diag(1,2,3)
    v=V([1,0,1])
    C=(D.inv()*v)/(v.dot(D.inv()*v))
    check(C==V([R(3,4),0,R(1,4)]))
    s0,t0=s.symbols('qa103_mom_s qa103_mom_t',real=True)
    sec=V([(t0-s0)/(t0-s0),(t0*t0-s0*s0)/(t0-s0),(t0**3-s0**3)/(t0-s0)])
    for i,val in enumerate([1,s0+t0,s0**2+s0*t0+t0**2]):
        eq(sec[i],val)
    eq((2*s.cos(theta))*(1/(2*s.cos(theta))),1)
    r=s.symbols('qa103_centroid_weight',real=True)
    eq((1-r)*((1-2*r)/(1-r))+2*r,1)
    S=s.symbols('qa103_section_area',real=True)
    for sign in [-1,1]:
        lam=(1+sign*s.sqrt(1-4*S))/2
        eq(lam*(1-lam),S)
    byid={row[0]:row for row in bank if len(row)==8}
    for i,key in [('8-PD004','正确。'),('8-PD016','错误。'),('8-XZ012','A')]:
        check(byid[i][6]==key)
qa103_ch8()

def check_r29_c9():
    x,y,z,u,v,t,r,a,b,c,d,h,k,p,q,w=s.symbols('x y z u v t r a b c d h k p q w',real=True)
    Q=s.Rational
    # ZM004: invert the critical equations and validate exact minimum values for several nonzero triples.
    lam=s.symbols('lam',real=True)
    F=s.exp(x)+s.exp(y)+lam*s.exp(-x-y)-a*x-b*y
    for A,B,T in ((1,2,1),(-1,3,2),(0,0,1),(-2,-3,4)):
        G={a:A,b:B,lam:T*(T+A)*(T+B),x:s.log(A+T),y:s.log(B+T)}
        eq(s.diff(F,x).subs(G),0);eq(s.diff(F,y).subs(G),0)
        eq(F.subs(G),A+B+3*T-A*s.log(A+T)-B*s.log(B+T))
    eq(F.subs({x:s.log(Q(3)),y:s.log(Q(2)),a:3,b:2,lam:0}),5-3*s.log(3)-2*s.log(2))
    check(s.limit(F.subs({x:-t,y:-t,lam:-1,a:2,b:3}),t,s.oo)==-s.oo)
    # PD017: coefficient and both sharp endpoints for the star-shaped equality test.
    R=1+a*s.cos(2*t)
    N=R**2+2*s.diff(R,t)**2-R*s.diff(R,t,2)
    eq(s.expand_trig(N)-(1+8*a*a+6*a*s.cos(2*t)-3*a*a*s.cos(2*t)**2),0)
    eq(N.subs(t,s.pi/2),(1-a)*(1-5*a))
    eq(N.subs({t:s.pi/2,a:Q(1,5)}),0)
    check(N.subs({t:s.pi/2,a:Q(1,4)})<0)
    check(N.subs({t:s.pi/2,a:Q(1,6)})>0)
    eq(s.diff(t-s.atan(s.diff(R,t)/R),t),N/(R**2+s.diff(R,t)**2))
    # XZ007: curvature is exactly locked to the scaled gradients.
    ep=s.symbols('ep',positive=True)
    G=s.sqrt(x*x+ep*ep)+s.sqrt(y*y+ep*ep)
    gx=s.diff(G,x); gy=s.diff(G,y)
    eq(ep*s.diff(gx,x),(1-gx**2)**Q(3,2))
    eq(ep*s.diff(gy,y),(1-gy**2)**Q(3,2))
    eq(s.diff(G,x,y),0)
    eq(s.limit(gx.subs(x,s.sqrt(ep)),ep,0,dir='+'),1)
    eq(s.limit(gx.subs(x,-s.sqrt(ep)),ep,0,dir='+'),-1)
    for P in (-Q(4,5),0,Q(3,5)):
        eq(gx.subs(x,ep*P/s.sqrt(1-P**2)),P)
        eq((ep*s.diff(gx,x)).subs(x,ep*P/s.sqrt(1-P**2)),(1-P**2)**Q(3,2))
    # JS016: stationary equations, second-order types, endpoint at a=4, and all minimum values.
    P=(u+v-1)**2+a*u*v+u-v
    eq(s.diff(P,u).subs({u:Q(1,2),v:0}),0)
    eq(s.diff(P,v).subs({u:0,v:Q(3,2)}),0)
    eq(s.diff(P,v).subs({u:Q(1,2),v:0}),a/2-2)
    eq(s.diff(P,u).subs({u:0,v:Q(3,2)}),2+3*a/2)
    eq(P.subs({a:4,u:Q(1,2)-3*v})-P.subs({a:4,u:Q(1,2),v:0}),-8*v*v)
    eq(s.hessian(P,(u,v)).det(),-a*(a+4))
    U=2/(a+4)+1/a; V=2/(a+4)-1/a
    eq(s.diff(P,u).subs({u:U,v:V}),0);eq(s.diff(P,v).subs({u:U,v:V}),0)
    eq(P.subs({u:U,v:V}),1-4/(a+4)+1/a)
    eq(U.subs(a,-Q(4,3)),0);eq(V.subs(a,4),0)
    eq(P.subs({u:0,v:Q(3,2)}),-Q(5,4))
    eq(P.subs(u,v).subs(a,-4),1-4*v)
    # PD013: direct rank-one Hessian and different nonparallel gradient fibers.
    F=s.sqrt(x*x+y*y)
    HD=s.hessian(F,(x,y))
    hh=s.Matrix((h,k))
    eq(hh.dot(HD*hh),(y*h-x*k)**2/(x*x+y*y)**Q(3,2))
    eq(HD.det(),0)
    for U,V in ((1,2),(1,1),(-1,2)):
        eq(s.diff(F,x).subs({x:U*t,y:V*t}).subs(t,1),U/s.sqrt(U*U+V*V))
        eq(s.diff(F,y).subs({x:U*t,y:V*t}).subs(t,2),V/s.sqrt(U*U+V*V))
    # XZ015: radial angular competitor and exact critical coincidence.
    H=r*r*(1+a*t*(1-c*c)+r*c**3)
    eq(s.diff(H,c)/r**2,c*(-2*a*t+3*r*c))
    eq(H.subs(c,0),r*r*(1+a*t))
    eq(H.subs(c,1),r*r*(1+r))
    eq(H.subs({c:0,a:r/t}),H.subs(c,1))
    eq(s.series(r*s.sqrt(1+r),r,0,4).removeO(),r+r*r/2-r**3/8)
    eq(s.series((r-r*r/2)*s.sqrt(1+r-r*r/2),r,0,3).removeO(),r)
    # Detail-only questions: exactly the factorization, key coefficients, and tight evidence.
    eq(1-x*y+(x+y)**2,1+x*x+x*y+y*y)
    eq(((x+y)-(x+y)/(1-x*y))/(1+(x+y)**2/(1-x*y)),
       -x*y*(x+y)/(1+x*x+x*y+y*y))
    eq(s.integrate(1,(u,0,1)),1)
    eq(s.diff((x*x+y*y)**3,x,2).subs({x:0,y:0}),0)
    eq(s.diff((x*x+y*y)**3,x,y).subs({x:0,y:0}),0)
    gg=x*y-s.log(x+y)
    eq(s.diff(gg,x).subs({x:1,y:2}),Q(5,3));eq(s.diff(gg,y).subs({x:1,y:2}),Q(2,3))
    eq((5*u+4*v).subs({u:1,v:0})/3,Q(5,3))
    f=x*x+y*y
    for var in (x,y):
        eq(s.diff(f,var).subs(var,0),0);eq(s.diff(f,var).subs(var,1),2)
    X=s.Matrix((s.exp(x)*s.cos(y),s.exp(x)*s.sin(y)))
    L=X.jacobian((x,y))
    check(s.simplify(L.T*L)==s.exp(2*x)*s.eye(2))
    eq(3*x*x-4*x*y+3*y*y-(x*x+y*y),2*(y-x)**2)
    eq(s.diff(x*x+y*y,y,2),2);eq(s.diff(3*x*x-4*x*y+3*y*y,y,2),6)
    d1=-(p*p+q*q)/4
    d2=1-p*p/8-q*q/2
    eq(d1-d2,(2*q*q-p*p-8)/8)
    eq(x*x+y*y-(p*x+q*y+d1),(x-p/2)**2+(y-q/2)**2)
    eq(2*x*x+y*y/2+1-(p*x+q*y+d2),2*(x-p/4)**2+(y-q)**2/2)
    P0=s.log(s.exp(x)); eq(s.diff(P0,x),1)
    eq(s.diff(s.log(t),t)*t,1)
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for i,key in (('9-PD017','正确。'),('9-XZ007','D'),('9-PD013','错误。'),('9-XZ015','A'),
                  ('9-XZ002','C'),('9-PD008','错误。'),('9-XZ012','B'),('9-XZ024','B')):
        check(objective[i]==key)
check_r29_c9()

def ga103_ch10():
    from collections import defaultdict
    x,y,z,r,t,h,L,s0,u,alpha=s.symbols('x y z r t h L s0 u alpha',real=True)
    k=s.symbols('k',positive=True)
    a=1/s.sqrt(2)

    # JS008: first two mass function branches, moments, and cusp order.
    low=24*s.integrate(x*x,(x,0,t))
    high=24*(s.integrate(x*x,(x,0,a))+s.integrate(1-x*x,(x,a,t)))
    eq(low,8*t**3)
    eq(high,24*(t-t**3/3-s.sqrt(2)/3))
    eq(high.subs(t,1),16-8*s.sqrt(2))
    eq(low.subs(t,a),high.subs(t,a))
    eq(s.diff(low,t).subs(t,a),s.diff(high,t).subs(t,a))
    eq(s.diff(high,t,2).subs(t,a)-s.diff(low,t,2).subs(t,a),-48*s.sqrt(2))
    eq(24*(s.integrate(x**3,(x,0,a))+s.integrate(x*(1-x*x),(x,a,1))),3)

    # JS006: exact normalization, first moment, improper tail, finite part.
    ex=s.integrate(s.exp(-k*z)*s.sin(z),(z,0,s.oo))
    eq(ex,1/(1+k*k))
    eq(-s.diff(ex,k),2*k/(1+k*k)**2)
    c=(2/k**2+2*k/(1+k*k)**2)/(2/k+1/(1+k*k))
    eq(s.limit(c-1/k,k,0,dir='+'),-Q(1,2))
    tail=s.exp(-k*t)*(k*s.sin(t)+s.cos(t))/(1+k*k)
    eq(s.diff(tail,t),-s.exp(-k*t)*s.sin(t))
    eq(tail.subs(t,0),ex)
    eq(s.limit(tail,t,s.oo),0)

    # XZ005: twice integrate the logarithmic simplex slice and keep the second small cap term.
    F=s.integrate(s0*s0*s.exp(-s0)/2,(s0,0,L))
    eq(F,1-s.exp(-L)*(1+L+L*L/2))
    eq(s.limit((1-F)/(s.exp(-L)*L**2),L,s.oo),Q(1,2))
    g=(L**3/6-L**4/8).subs(L,-s.log(1-h))
    eq(s.series(g,h,0,5).removeO(),h**3/6+h**4/8)

    # TK020: exact sample and the two endpoint constants by dominant scaling.
    U=(1-t)/(1+t)
    t0=Q(1,2)
    A=lambda T:2*((1-T)/T+(1+1/T**2)*s.log(1-T*(1-T)/(1+T)))
    eq(s.integrate(2*(1-(y+t0)/(1-t0*y)),(y,0,U.subs(t,t0))),A(t0))
    eq(A(t0),2+10*s.log(Q(5,6)))
    eq(s.limit((1-A(t))/t,t,0,dir='+'),Q(8,3))
    eq(s.limit(A(t)/(1-t)**2,t,1,dir='-'),Q(1,2))
    eq(2*s.integrate(1+y*y,(y,0,1)),Q(8,3))

    # ZM002: coordinate Jacobian, endpoint-integrability fixture, separation families.
    u,v,m,j=s.symbols('u v m j',real=True)
    eq(s.Matrix([r*u,r*v,r*(1-u-v)]).jacobian([r,u,v]).det(),r*r)
    for m0 in (Q(-1,2),0,1,2):
        U0=s.symbols('U0',positive=True)
        inner=s.integrate(t**m0*(1-t)**m0,(t,0,1))
        if m0>=0:
            eq(s.integrate(U0**m0*v**m0*(1-U0-v)**m0,(v,0,1-U0)),U0**m0*(1-U0)**(2*m0+1)*inner)
        else:
            eq(inner,s.pi)
    eq(s.expand(s.exp(j*x)*s.exp(j*y)*s.exp(j*z)),s.exp(j*(x+y+z)))
    eq(s.integrate(u*(1-u)**3,(u,0,1)),Q(1,20))

    # XZ004: passage through active-face change, exact mass integrals and derivative jump.
    fm=s.integrate(x*x*(x-1)**2/2,(x,0,1))
    fp=s.integrate(h*h*(1-2*h)**2/2,(h,0,Q(1,2)))
    eq(fm,Q(1,60));eq(fp,Q(1,480));eq(fm/(fm+fp),Q(8,9))
    P=s.integrate(h*h*(1+h)**2/2,h)
    Qp=s.integrate(h*h*(1-2*h)**2/2,h)
    for j0 in range(4):
        eq(s.diff(P,h,j0).subs(h,0),s.diff(Qp,h,j0).subs(h,0))
    eq(s.diff(Qp,h,4).subs(h,0)-s.diff(P,h,4).subs(h,0),-18)

    # Independent calculations behind the shorter original explanations.
    eq(s.integrate(x*2*s.cos(x)**2,(x,0,s.pi/2))/(s.pi/2),s.pi/4-1/s.pi)
    u1=x/(1+x+y); v1=y/(1+x+y)
    eq(s.Matrix([u1,v1]).jacobian([x,y]).det(),(1+x+y)**-3)
    eq(s.integrate(s.integrate((1+x+y)**-3,(x,0,1)),(y,0,1)),Q(1,6))
    eq(s.integrate(x,(x,-1,1))*2,0)
    eq(s.integrate((y-s.sin(y))/2,(y,0,s.pi/2)),s.pi*s.pi/16-Q(1,2))
    eq(s.integrate((1+x*x)/2,(x,0,1)),Q(2,3))
    check(Q(5,8)**3<Q(1,4) and Q(5,8)**3+3*Q(5,8)>2)
    rr,aa=s.symbols('rr aa',positive=True)
    bb=s.sqrt(aa**2+rr)
    eq(s.diff(2*(bb**3-aa**3)/(3*rr),aa),2*aa*(bb-aa)/rr)
    eq(s.integrate(-r*s.log(r),(r,0,1)),Q(1,4))
    ll=2*(1-y)+5*y
    eq(s.integrate(y*ll,(y,0,1))/s.integrate(ll,(y,0,1)),Q(12,21))

    ids={'10-JS008','10-JS006','10-XZ005','10-TK020','10-ZM002','10-XZ004','10-TK013',
         '10-ZM013','10-ZM015','10-XZ020','10-JS021','10-ZM018','10-ZM020','10-ZM021'}
    want={'10-XZ005':'C','10-XZ004':'B','10-XZ020':'D'}
    rows={}
    cnt=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            c,k=row[:2]
            cnt[c,k]+=1
            row=[f'{c}-{k}{cnt[c,k]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(ids<=rows.keys())
    for i in ids:
        check(rows[i][7].count(r'\par')>=2)
    for i,key in want.items():
        check(rows[i][6]==key)

ga103_ch10()

# Chapter 11 R29: independent parametrizations, polynomial projections and boundary tests.
def ga103_verify_11(s,Q,eq,check,bank):
    x,y,z,t,u,v,a,b,l=s.symbols('x y z t u v a b l',real=True)
    pi=s.pi
    fields={j[0]:j for j in bank if len(j)==8}
    # JS006 direct curl on the cylindrical wall; separate route using upper edge and seam.
    F=s.Matrix([-y*z,x*z,l*y])
    curl=s.Matrix([s.diff(F[2],y)-s.diff(F[1],z),s.diff(F[0],z)-s.diff(F[2],x),s.diff(F[1],x)-s.diff(F[0],y)])
    p=s.Matrix([-s.sin(t),s.cos(t),z])
    n=p.diff(t).cross(p.diff(z))
    g=2+a*t/(2*pi)+s.sin(t)
    ff=lambda W,Z: W.subs({x:p[0],y:p[1],z:Z},simultaneous=True)
    direct=s.integrate(s.integrate(ff(curl,z).dot(n),(z,0,g)),(t,0,2*pi))
    eq(direct,-(4+a)*pi+l*(a-pi))
    top=p.subs(z,g)
    line=-s.integrate(ff(F,g).dot(top.diff(t)),(t,0,2*pi))
    seam=s.integrate(F[2].subs(y,1),(z,2,2+a))
    eq(line,-(4+a)*pi-l*pi); eq(seam,l*a); eq(direct,line+seam)
    eq(direct.subs(a,pi),-(4+pi)*pi)
    eq(direct.subs(l,(4+a)*pi/(a-pi)),0)
    # TK003 take the graph normal first, then rotate the quadratic and integrate unit-disk moments.
    G=s.Matrix([(5*x+3*y)/2,(3*x+5*y)/2,1])
    ndown=s.Matrix([2*x,2*y,-1])
    eq(G.dot(ndown),2*((x-y)/s.sqrt(2))**2+8*((x+y)/s.sqrt(2))**2-1)
    expr=2*(a*u*s.cos(t)-v*s.sin(t)/a)**2+8*(a*u*s.sin(t)+v*s.cos(t)/a)**2-1
    integ=s.Poly(s.expand(expr),u,v)
    J=integ.coeff_monomial(1)*pi+(integ.coeff_monomial(u*u)+integ.coeff_monomial(v*v))*pi/4
    eq(J,pi*(a*a/2+2/a**2-1+Q(3,2)*(a*a-a**-2)*s.sin(t)**2))
    eq(J.subs(a,1),3*pi/2)
    eq(J.subs({a:s.sqrt(2),t:0}),pi)
    eq(s.diff(u/2+2/u-1,u).subs(u,2),0)
    # PD020 exact polynomial counterexample, and degree-four homogeneous impossibility.
    U=x**4*(y*y-z*z)+y**4*(z*z-x*x)+z**4*(x*x-y*y)
    gs=s.Matrix([s.diff(U,i) for i in (x,y,z)])
    eq(sum(s.diff(U,i,2) for i in (x,y,z)),0)
    for i,j,k in ((x,y,z),(y,z,x),(z,x,y)):
        eq(s.diff(U,i).subs(i,0),0)
        for q in gs: eq(q.subs({j:0,k:0},simultaneous=True),0)
    check(all(s.Poly(q,x,y,z).total_degree()==5 for q in gs))
    A,B,C=s.symbols('A B C',real=True)
    U4=A*x*x*y*y+B*x*x*z*z+C*y*y*z*z
    lap4=s.Poly(sum(s.diff(U4,i,2) for i in (x,y,z)),x,y,z)
    check(s.solve(lap4.coeffs(),[A,B,C])=={A:0,B:0,C:0})
    # PD016 exact wall calculation, vanishing circular sector and nonzero Laplacian.
    H=x**4-6*x*x*y*y+y**4
    J=(3-2*(x*x+y*y))*H
    eq((x*s.diff(J,x)+y*s.diff(J,y)).subs({x:s.cos(t),y:s.sin(t)},simultaneous=True).trigsimp(),0)
    eq(s.diff(J,x,2)+s.diff(J,y,2),-40*H)
    ag=s.symbols('ag',real=True)
    eq(s.integrate(s.cos(4*t),(t,ag,ag+pi/2)),0)
    check((s.diff(J,x,2)+s.diff(J,y,2)).subs({x:Q(1,2),y:0})!=0)
    # TK021 calibrate independently through both actual integrals, then verify cumulative coefficients.
    p0,q0=s.symbols('p0 q0')
    field_poly=z**4-p0*z*z+q0
    V=s.solve([s.integrate(field_poly,(z,0,1)),s.integrate(z*field_poly,(z,0,1))],(p0,q0))
    check(V=={p0:Q(4,5),q0:Q(1,15)})
    poly=field_poly.subs(V)
    eq(s.integrate(poly,(z,0,b)),b*(b*b-1)*(3*b*b-1)/15)
    eq(s.integrate(z*poly,(z,0,b)),b*b*(b*b-1)*(5*b*b-1)/30)
    check(poly.subs(z,0)>0)
    check(poly.subs(z,s.sqrt(Q(2,5)))<0)
    check(poly.subs(z,1)>0)
    # XZ008 integrate the triangle prior to adding the independent disc formula.
    for mon in (x,y,x*x+y*y):
        eq(s.integrate(s.integrate(mon,(y,0,1-x)),(x,0,1)),Q(1,6))
    ss=s.symbols('ss',positive=True)
    r=s.symbols('r',nonnegative=True)
    ud=Q(1,256)/ss
    eq(s.integrate(s.integrate(((ud+r*s.cos(t))**2+(ud+r*s.sin(t))**2)*r,(r,0,s.sqrt(ss))),(t,0,2*pi))/pi,2*ss*ud*ud+ss**2/2)
    eq(8192*ss*(2*ss*ud*ud+ss**2/2-Q(17,8192)),(64*ss-1)*(64*ss**2+ss-Q(1,4)))
    check(Q(1,32)**Q(3,2)>Q(1,256))
    check(Q(1,8)<(1-Q(1,4)-Q(1,4))/s.sqrt(2))
    # Selected M solution sanity checks.
    eq(s.integrate(2*t*s.sqrt(5),(t,0,2*pi)),4*s.sqrt(5)*pi*pi)
    eq(s.integrate(2*pi*r**3*s.sqrt(1+r*r),(r,0,1)),4*pi*(s.sqrt(2)+1)/15)
    eq(s.integrate(2*pi*r**5,(r,0,1)),pi/3)
    check(pi/2+(s.sqrt(2)-1)*pi/3<4*pi*(s.sqrt(2)+1)/15)
    check(4*pi*(s.sqrt(2)+1)/15<2*pi/3)
    ph=s.symbols('ph',real=True)
    E=s.Matrix([s.sin(ph)*s.cos(t),s.sin(ph)*s.sin(t),s.cos(ph)])
    eq(E.dot(E.diff(ph).cross(E.diff(t))).trigsimp(),s.sin(ph))
    Q1=s.Matrix([-y,x,0])
    eq(s.diff(Q1[1],x)-s.diff(Q1[0],y),2)
    q=s.symbols('q')
    eq(s.factor(20*(1-q)+(2*q+1)*(q+2)),(q-2)*(2*q-11))
    eq(s.diff(x-y,x)+s.diff(x+y,y),2)
    eq(s.diff(x+y,x)-s.diff(x-y,y),2)
    for key,value in {'11-PD020':'错误。','11-PD016':'错误。','11-XZ008':'D','11-XZ009':'B'}.items():
        check(fields[key][6]==value)
ga103_verify_11(s,Q,eq,check,bank)

def check_r29_c12():
    from fractions import Fraction as F
    from math import factorial
    import mpmath as mp
    x,t=s.symbols('x t',real=True)
    ids={rr[0]:rr for r in bank for rr in ([f'{r[0]}-{r[1]}001']+r if len(r)==7 else r,)}
    check(len(ids)==len(bank)==500)
    for rid,key in {'12-PD002':'正确。','12-XZ001':'B','12-XZ012':'C'}.items():
        check(ids[rid][3]=='H' and ids[rid][6]==key)
    for rid in ('12-JS002','12-TK006','12-ZM004'):
        check(ids[rid][1]=='12' and ids[rid][3]=='H')

    # JS002: independent moments, derivative determinant and unique transition.
    alpha=s.symbols('alpha',positive=True)
    M0=alpha/s.pi
    M1=s.sin(alpha)/s.pi
    M2=(alpha+s.sin(alpha)*s.cos(alpha))/(2*s.pi)
    I0=M1-s.cos(alpha)*M0; I1=M2-s.cos(alpha)*M1
    eq(s.diff(I0,alpha),s.sin(alpha)*M0)
    eq(s.diff(I1,alpha),s.sin(alpha)*M1)
    eq(s.diff(I1,alpha)*I0-s.diff(I0,alpha)*I1,s.sin(alpha)*(M1*M1-M0*M2))
    eq(s.integrate((1+2*t*s.cos(x))**2,(x,-s.pi,s.pi))/(2*s.pi),1+2*t*t)
    with mp.workdps(35):
        last=mp.mpf(1)
        for a in map(mp.mpf,('0.2','0.5','1.0','2.0','2.9')):
            I=mp.quad(lambda x:mp.cos(x)-mp.cos(a),[-a,a])/(2*mp.pi)
            J=mp.quad(lambda x:(mp.cos(x)-mp.cos(a))*mp.cos(x),[-a,a])/(2*mp.pi)
            E=mp.quad(lambda x:((mp.cos(x)-mp.cos(a))/I)**2,[-a,a])/(2*mp.pi)
            check(mp.mpf('0.5')<J/I<last)
            check(abs(E-(J/I-mp.cos(a))/I)<mp.mpf('1e-29'))
            last=J/I

    # PD002: exact normalized weights, equality and the counterexample block arithmetic.
    for w in ((1,2,3),(2,4,7,9),(1,3)):
        W=sum(k*k for k in w)
        eq(sum(Q(k*k,W) for k in w),1)
        eq(sum(k*s.sqrt(Q(k*k,W)) for k in w),s.sqrt(W))
        for j in range(1,7):
            scale=2**j
            weights=[scale*k for k in w]
            Wj=sum(k*k for k in weights)
            mass=[Q(k*k,2**j*Wj) for k in weights]
            eq(sum(mass),Q(1,2**j))
            check(sum(k*s.sqrt(val) for k,val in zip(weights,mass))>=2**Q(j,2))

    # XZ001: compare coefficients, check the common summable bound, and approach its sum.
    for q in (Q(1,3),Q(1,2),Q(2,3),Q(9,10)):
        for n in range(1,11):
            eq((1-q**n)/(n*(1-q**n)),Q(1,n))
            eq((1-q)*q**n/(n*(1-q**n)),q**n/(n*sum(q**j for j in range(n))))
            check((1-q)*q**n/(n*(1-q**n))<=Q(1,n*n))
    with mp.workdps(38):
        for q in map(mp.mpf,('0.99','0.999')):
            out=(1-q)*mp.fsum(q**n/(n*(1-q**n)) for n in range(1,9001))
            check(0<mp.zeta(2)-out<mp.mpf('.055'))

    # TK006: recurrence from the coefficients and independent finite beta moments.
    for n in range(1,14):
        eq(Q(factorial(n+1),factorial(2*n+2))/Q(factorial(n),factorial(2*n)),Q(1,2*(2*n+1)))
        eq((4*n-2)*Q(factorial(n),factorial(2*n)),Q(factorial(n-1),factorial(2*n-2)))
    for n in range(1,8):
        eq(s.integrate((1-t*t)**(n-1),(t,0,1)),Q(2**(2*n-1)*factorial(n)*factorial(n-1),factorial(2*n)))
    with mp.workdps(55):
        for X in (700,1800):
            pos=mp.quad(lambda u:mp.exp(-u*u),[0,mp.sqrt(X)/2])
            neg=1-mp.mpf(X)/2*mp.quad(lambda t:mp.exp(-X*(1-t*t)/4),[0,.99,1])
            check(abs(pos-mp.sqrt(mp.pi)/2)<mp.mpf('1e-35'))
            check(abs(X*neg+2)<mp.mpf('.03'))

    # XZ012: direct adjacent-cosine evaluations at a fixed and two moving frequencies.
    from math import cos, pi, sin
    N=28000; p=.3
    def exact(x0):
        return N**(p-1)*sum((cos(n*x0)-cos((n+1)*x0))**2/n**p for n in range(1,N+1))
    for theta in (.4,pi/2,2.6):
        check(abs(exact(theta)-2*sin(theta/2)**2/(1-p))<.012)
    for lam in (0,.9,-2.1):
        expect=4*mp.quad(lambda u:u**(-p)*mp.cos(lam*u)**2,[0,1])
        check(abs(exact(pi+lam/N)-expect)<.02)

    # ZM004: use direct finite double sums and diagonal parity separately.
    with mp.workdps(35):
        LL=mp.log(2)-mp.mpf('.5')
        for n in (80,81,250,251):
            small=sum((-1)**(i+j)/(i+j) for i in range(1,n+1) for j in range(1,n+1))
            check(abs(n*(small-LL)-(mp.mpf(5)/8 if n%2 else -mp.mpf(3)/8))<mp.mpf('.018'))
            tri=sum(F((-1)**j*(j-1),j) for j in range(2,n+1))
            check(abs(mp.mpf(tri.numerator)/tri.denominator-mp.log(2)+(n%2))<mp.mpf('.012'))

    # Expanded solutions: polynomial truncation, grid identity and impulse.
    for k in range(2,9):
        SN=sum(n*n*x**n for n in range(1,k+1))
        eq((1-x)**3*SN,x+x*x-(k+1)**2*x**(k+1)+(2*k*k+2*k-1)*x**(k+2)-k*k*x**(k+3))
        eq(s.expand(sum(3*((-2)**(n-1))*x**n for n in range(1,k+1))).coeff(x,k),3*(-2)**(k-1))
        eq(sum(F(1,4*k*k) for j in range(1,5)),Q(1,k*k))
    for k in (1,2,3,6):
        check(abs(sum(cos(2*pi*j/k) for j in range(k))-(k if k==1 else 0))<1e-12)
        P=[1]*k+[0]
        eq(sum((s.sqrt(P[j+1])-s.sqrt(P[j]))**2 for j in range(k))/Q(k),Q(1,k))

check_r29_c12()

print(f'第二十九批另通过 {checks-before_round29} 项；二十九批累计 {checks} 项数学回归和客观题键检查。')

# 第三十批：正文语言、分段和压轴题复评后的新增数学验证。
before_round30=checks

# 第三十批：对角点奇性的逐次积分、绝对值下界和角向截断独立复算。
def qa104_corner():
    x,y=s.symbols('ga104qx ga104qy',positive=True)
    th=s.symbols('ga104theta',real=True)
    ff=(x*x-y*y)/(x*x+y*y)**2
    eq(s.diff(y/(x*x+y*y),y),ff)
    eq(s.diff(-x/(x*x+y*y),x),ff)
    eq(s.integrate(1/(1+x*x),(x,0,1)),s.pi/4)
    eq(s.integrate(-1/(1+y*y),(y,0,1)),-s.pi/4)
    for k in range(17):
        r=s.Rational(k,32)
        check(ff.subs(y,r*x)*x**2>=s.Rational(12,25))
    for k in (2,3,4,6,8):
        e=s.Rational(1,k)
        expect=s.pi/4-s.atan(e)-s.atan(1/e)+s.pi/4
        check(abs(expect.evalf(60))<s.Float('1e-53'))
    eq(s.integrate(s.cos(2*th),(th,0,s.pi/2)),0)
    eq(s.integrate(s.cos(2*th)**2,(th,0,s.pi/2)),s.pi/4)
    ra=s.symbols('rr104',positive=True)
    eq(s.trigsimp(ff.subs({x:ra*s.cos(th),y:ra*s.sin(th)})*ra),s.cos(2*th)/ra)
    for num in (-9,-1,0,1,2,10):
        # Independent numerical quadrature of the one-dimensional truncated integral.
        import mpmath as mp
        with mp.workdps(42):
            ev=mp.exp(-2-abs(num))
            def polar(a):
                R=1/max(mp.cos(a),mp.sin(a))
                c=mp.cos(2*a)
                return c*(mp.log(R)-mp.log(ev*mp.exp(num*c)))
            check(abs(mp.quad(polar,[0,mp.pi/4,mp.pi/2])+num*mp.pi/4)<mp.mpf('1e-38'))
qa104_corner()

# Round 30, chapter 8. Exact geometric and symbolic regressions.
def qa104_ch8():
    from itertools import product
    V=s.Matrix
    R=s.Rational
    # 8-XZ007: actual intersections of each axis with the sphere, deduplicating O.
    x,y,z,r=s.symbols('qa104_sphere_x qa104_sphere_y qa104_sphere_z qa104_r',real=True)
    vars=(x,y,z)
    expr=(x-1)**2+(y-2)**2+(z-2)**2-r*r
    for radius,want in [(s.sqrt(5),2),(s.sqrt(8),5),(s.Integer(3),3),(s.Integer(4),6)]:
        points=set()
        for i,t in enumerate(vars):
            section=expr.subs({r:radius,**{u:0 for u in vars if u!=t}})
            for q in s.solve(section,t):
                if q.is_real is True and q!=0:
                    point=tuple(q if j==i else 0 for j in range(3))
                    eq(expr.subs(dict(zip((x,y,z,r),(*point,radius)))),0)
                    points.add(point)
        eq(len(points),want)
    Q0,V0=V([0,2,0]),V([R(8,5),0,R(14,5)])
    O=V([1,2,2])
    for point in [Q0,V0]:
        eq((point-O).dot(point-O),5)
    check(all(w!=0 for w in V0-Q0))
    # 8-TK004: maximizing candidate is feasible in each branch; exact corner checks above the threshold.
    a,b=R(2),R(2)
    D=s.sqrt(1+a*a+b*b)
    H=1-b+D
    for h in (R(-5),R(0),H,H+R(1,2),H+2*b,H+4*b):
        rr=min(1,(h+a+2*b)/(1+a+b+D))
        p=V([rr-1,rr-2,rr])
        check(rr>0)
        check(abs(p[0])+rr<=1 and abs(p[1])+rr<=2 and p[2]>=rr)
        check(p[2]+a*p[0]+b*p[1]+rr*D<=h)
        if rr<1 or h==H:
            eq(p[2]+a*p[0]+b*p[1]+rr*D,h)
        for y0 in [-1,0,1]:
            zmax=h-D-b*y0
            check(bool(zmax>=1)==bool(b*(y0+1)<=h-H))
    # 8-XZ006: unit metric on generator directions, and four sample angle count regimes.
    t,s0,z0=s.symbols('qa104_hip_t qa104_hip_s qa104_hip_z',real=True)
    rho=s.sqrt(1+4*z0*z0)
    p=V([rho,0,z0])
    v,w=V([0,1,0]),V([4*z0,0,rho])
    d=p+s0*v+t*w
    eq(d[0]**2+d[1]**2-4*d[2]**2,1+s0*s0-4*t*t)
    eq((w+2*v).dot(w-2*v),20*z0*z0-3)
    for q,n in [(R(4,5),2),(R(3,5),3),(R(1,2),4),(R(0),2)]:
        roots=set()
        for M in [4*(1+q)/(1-q),4*(1-q)/(1+q)]:
            if M>=1:
                roots.update([s.sqrt((M-1)/20),-s.sqrt((M-1)/20)])
        eq(len(roots),n)
        for zz in roots:
            eq(abs(20*zz*zz-3)/(5+20*zz*zz),q)
    # 8-JS006: certified orthogonality of radius to the tangent line and distance to the fixed unit circle.
    u,v,t,h,aa,bb=s.symbols('qa104_line_u qa104_line_v qa104_line_t qa104_line_h qa104_line_a qa104_line_b',real=True)
    direction=V([u,v,1])
    centre=V([0,0,h])
    path=V([aa,bb,0])+t*direction
    actual=(path-centre).dot(path-centre)-(1+h*h)
    eq(actual,(1+u*u+v*v)*t*t+2*(aa*u+bb*v-h)*t+(aa*aa+bb*bb-1))
    for aa0,bb0,n in [(R(0),R(0),0),(R(1),R(0),1),(R(1),R(1),2),(R(2),R(0),2)]:
        d=V([1,2,1]); A=aa0*aa0+bb0*bb0-1; B=aa0+2*bb0; D=d.dot(d)
        roots=s.solveset((B-h)**2-D*A,h,domain=s.S.Reals)
        eq(len(roots),n)
        for hh in roots:
            centre=V([0,0,hh]); P=V([aa0,bb0,0])+((hh-B)/D)*d
            eq((P-centre).dot(d),0)
            eq((P-centre).dot(P-centre),1+hh*hh)
    for delta,c in product([0,1,2],[-2,-1,1,2]):
        hh=R(delta*delta+c*c-1,2*c)
        eq(delta*delta+(c-hh)**2,1+hh*hh)
    # 8-ZM003: exact projected edge lengths, signed pair areas, and extremal directions.
    E=[V([1,0,0]),V([0,1,0]),V([0,0,1])]
    for n in [E[0],(E[0]+E[1])/s.sqrt(2),sum(E,V([0,0,0]))/s.sqrt(3),
              V([R(1,3),R(2,3),R(-2,3)])]:
        ps=[e-e.dot(n)*n for e in E]
        for i in range(3):
            eq(ps[i].dot(ps[i]),1-n[i]**2)
            eq(ps[i].cross(ps[(i+1)%3]).dot(n),n[(i+2)%3])
        S=sum(abs(g) for g in n)
        C=2*sum(s.sqrt(w.dot(w)) for w in ps)
        check(S>=1 and S<=s.sqrt(3))
        check(C>=4 and C<=2*s.sqrt(6))
        if n==E[0]:
            eq(S,1); eq(C,4)
        if n[0]==n[1]==n[2]:
            eq(S,s.sqrt(3)); eq(C,2*s.sqrt(6))
            eq(ps[0].dot(ps[1])/ps[0].dot(ps[0]),-R(1,2))
    # 8-ZM004: stationary endpoint changes and inverse samples.
    k=R(16,25)
    angle_s=R(3,5)
    y=s.symbols('qa104_circle_y',real=True)
    for b in [-2,-1,-k,-R(1,2),0,R(1,2),k,1,2]:
        F=(1-k)*(1-y*y)+(y-b)**2
        p0=max(-1,min(1,R(b)/k))
        eq(F.subs(y,p0),(1-k)*(1-b*b/k) if abs(b)<=k else (abs(b)-1)**2)
        eq(max(F.subs(y,-1),F.subs(y,1)),(1+abs(b))**2)
    for d,n in [(R(0),2),(R(1,5),4),(R(9,25),4),(angle_s,3),(R(4,5),2)]:
        pos={1+d}
        if 0<=d<=1-k:
            pos.add(1-d)
        if 1-k<=d<=angle_s:
            p=s.sqrt(k*(1-d*d/(1-k)))
            pos.add(p)
        eq(len(pos|{-p for p in pos}),n)
    # Representative explanation checks.
    eq((1-R(1,2))*R(1,2)+R(1,4),R(1,2))
    M=V([R(3,2),s.sqrt(3)/2,0]); P=V([2,0,0])
    eq(M.dot(P-M),0)
    eq(M.dot(M)+(P-M).dot(P-M),P.dot(P))
    for m in [R(1),R(2,3)]:
        eq((V([m,-2*m])).dot(V([m,-2*m])),5*m*m)
    for sigma in [1,-1]:
        eq(V([1,0,sigma]).dot(V([1,0,-sigma])),0)
    for values,want in [([R(-1,4),R(1,2),R(1,2)],R(1,2)),
                        ([R(-1,4),R(-1,4),R(1,2)],R(1))]:
        l=values+[1-sum(values)]
        eq(sum(abs(q) for q in l)-1,want)
    byid={row[0]:row for row in bank if len(row)==8}
    for i,key in [('8-XZ007','B'),('8-XZ006','C'),('8-PD005','正确。'),('8-XZ010','D')]:
        check(byid[i][6]==key)
qa104_ch8()

def check_r30_c9():
    x,y,z,p,q,r,u,v,w,h,k,t,a,b,c,d,A,B,C,E=s.symbols('x y z p q r u v w h k t a b c d A B C E',real=True)
    Q=s.Rational
    # JS018: independent verification of the mixed derivative and all three traces.
    U=lambda T:-b*T*T/4+c*T*s.sin(s.pi*T)/2+s.cos(s.pi*T)
    Eu=U(y)-U(x)+x*x+x-y
    F=s.exp(x+y)+s.cos(x-y)+Eu
    eq(s.diff(F,x,y),s.exp(x+y)+s.cos(x-y))
    eq(Eu.subs({x:t,y:t}),t*t)
    eq(Eu.subs({x:t,y:-t}),t*t+2*t)
    eq(Eu.subs({x:t,y:2-t}),t*t+2*t-2+b*(t-1)+c*s.sin(s.pi*(t-1)))
    test=a*(t-1)**2+b*(t-1)+c*s.sin(s.pi*(t-1))
    eq(test+test.subs(t,2-t),2*a*(t-1)**2)
    # PD022: monotone branches, strict cut points, and exact sample inverse points.
    pol=x**3-3*x
    eq(s.diff(pol,x),3*(x*x-1));eq(pol.subs(x,-1),2);eq(pol.subs(x,1),-2)
    for yy in (-2,-1,0,1,2):
        check(s.diff(2*s.atan(y)/s.pi,y).subs(y,yy)>0)
    eq(pol.subs(x,s.sqrt(3)),0);eq(pol.subs(x,-s.sqrt(3)),0);eq(pol.subs(x,0),0)
    for cc,nn in ((0,3),(1,3),(Q(5,4),2),(Q(5,2),2),(3,1),(4,1)):
        intervals=[(-s.oo,-1,-s.oo,2),(-1,1,-2,2),(1,s.oo,-2,s.oo)]
        hits=sum(1 for _,__,l0,h0 in intervals if max(l0,cc-1)<min(h0,cc+1))
        glued=sum(1 for threshold in (2,-2) if cc-1<threshold<cc+1)
        check(hits-glued==nn)
    # XZ020: unique line minimizer, next proportion and endpoint sharpness.
    R=(1-t)*(1-2*a)**2+t*(1-8*a)**2
    alpha=(1+3*t)/(2*(1+15*t))
    eq(s.diff(R,a).subs(a,alpha),0)
    red=9*t*(1-t)/(1+15*t)
    eq(R.subs(a,alpha),red)
    tnext=(1-t)/(1+15*t)
    eq(t*(1-8*alpha)**2/R.subs(a,alpha),tnext)
    eq(red.subs(t,tnext),red)
    eq(tnext.subs(t,tnext),t)
    eq(Q(9,25)-red,9*(5*t-1)**2/(25*(1+15*t)))
    eq(red.subs(t,Q(1,5))**2,Q(81,625))
    # TK012: even Taylor jet, matching of reflections, and explicit C3 non-C2 case.
    J=A+B*h*h/2+C*h**4/24
    left=(h*s.diff(J,h,2)-s.diff(J,h))/(4*h**3)
    eq(left,C/12)
    pos=A+B*t/2+C*t*t/24+E*t**3
    neg=6*pos.subs(t,-t)-8*pos.subs(t,-2*t)+3*pos.subs(t,-3*t)
    for j in (0,1,2):
        eq(s.diff(neg,t,j).subs(t,0),s.diff(pos,t,j).subs(t,0))
    tp=s.symbols('tp',positive=True)
    check(s.limit(s.diff(tp**Q(7,4),tp,2),tp,0,dir='+')==s.oo)
    eq(s.limit(s.diff(tp**Q(7,2),tp,3),tp,0,dir='+'),0)
    # JS010: verify original operator, not only the straightened equation.
    V=(p*p+3*p+2)*q*q+(p**4/6+A*p+B)*q+p**6/60+C*p+E
    J=V.subs({p:x,q:y-x*x/2})
    Lop=lambda f:s.diff(f,x)+x*s.diff(f,y)
    eq(Lop(Lop(J)),2*y*y)
    eq(s.diff(J,y,2),2*x*x+6*x+4)
    deriv=s.Function('S')(p); data=s.Function('N')(p)
    general=(t*p*p+6*p+4)*q*q/2+deriv*q+data
    eq(s.Poly(s.diff(general,p,2)-2*(q+p*p/2)**2,q).nth(2),t-2)
    # ZM001: sharpness of exponent on the negative axis and vertical multiplier elsewhere.
    pp=s.symbols('pp',positive=True)
    Z=(y*y-x**3)**2
    eq(Z.subs({x:-pp,y:0}),pp**6)
    eq(s.limit(Z.subs({x:-pp,y:0})/pp**5,pp,0,dir='+'),0)
    eq(Z.subs(y,pp*s.sqrt(pp)).subs(x,pp),0)
    H=pp**3+t-(pp*pp+t)**Q(3,2)
    eq(H.subs(t,0),0)
    eq(s.diff(H,t),1-Q(3,2)*s.sqrt(pp*pp+t))
    eq((y*y-x**3).subs({y:v,x:u*u}),(v-u**3)*(v+u**3))
    # Detail-only: verify the supplementary independent identities.
    J=x*x-y*y+2*x*y
    eq(J**2+(x*x-y*y-2*x*y)**2,2*(x*x+y*y)**2)
    for P0 in (s.pi/8,9*s.pi/8):
        eq(J.subs({x:s.cos(P0),y:s.sin(P0)}),s.sqrt(2))
    for P0 in (5*s.pi/8,13*s.pi/8):
        eq(J.subs({x:s.cos(P0),y:s.sin(P0)}),-s.sqrt(2))
    eq(s.integrate(a+b*s.cos(t),(t,0,2*s.pi)),2*s.pi*a)
    eq((a+b*s.sin(t)).subs(t,s.pi/2)-(a+b*s.sin(t)).subs(t,0),b)
    JJ=t*s.exp(t*t)
    eq(s.diff(JJ,t),(1+2*t*t)*s.exp(t*t))
    eq(JJ.subs(t,-t),-JJ)
    eq(s.integrate(s.diff(JJ,t),(t,y*y-x,y*y+x)),JJ.subs(t,y*y+x)-JJ.subs(t,y*y-x))
    eq((-x*x-y*y+c*x*y).subs({x:(u+v)/s.sqrt(2),y:(u-v)/s.sqrt(2)},simultaneous=True),(-1+c/2)*u*u+(-1-c/2)*v*v)
    eq((-a/c)*(-b/a)*(-c/b),-1)
    eq((-Q(-2,1))*(-Q(-6,-2))*(-Q(1,-6)),-1)
    M=s.Matrix(((1,2),(1,1)))
    check(M.inv()*s.Matrix((1,-1))==s.Matrix((-3,2)))
    eq(s.Matrix((5,1)).dot(M.inv()*s.Matrix((1,-1))),-13)
    G=w*w+a*h*w-(a+b)*h
    eq(G.subs(b,-a),w*(w+a*h))
    realpos=s.symbols('realpos',positive=True)
    branch=(-a*h+s.sqrt(a*a*h*h+4*realpos*h))/2
    eq(s.limit(branch/s.sqrt(h),h,0,dir='+'),s.sqrt(realpos))
    N=s.Matrix((1,2,3)).cross(s.Matrix((2,1,4)))
    check(N==s.Matrix((5,2,-3)))
    eq(N[0]/(-N[2]),Q(5,3));eq(N[1]/(-N[2]),Q(2,3))
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for id,key in (('9-PD022','错误。'),('9-XZ020','B'),('9-PD004','正确。'),('9-PD009','错误。'),('9-XZ010','C'),('9-XZ014','C')):
        check(objective[id]==key)
check_r30_c9()

def ga104_ch10():
    from collections import defaultdict
    x,y,u,v,r,t,z=s.symbols('x y u v r t z', real=True)
    e=s.symbols('e',positive=True)

    # TK006: direct two distributions, derivative, exact numerical minimum.
    m=s.integrate(u,(u,0,t))
    n=s.integrate(u*u,(u,0,t))
    eq(m,t*t/2);eq(n,t**3/3)
    p=n/m;q=(1-n)/(1-m)
    eq(2*t-p-q,-(t-1)*(t*t+t-3)/(3*(1-t*t/2)))
    eq(p.subs(t,1),Q(2,3));eq(q.subs(t,1),Q(4,3))
    eq(2*s.integrate(u*(u-Q(2,3))**2,(u,0,1)),Q(1,18))
    eq(2*s.integrate(u*(u-1)**2,(u,0,1)),Q(1,6))

    # ZM006: two sharp endpoints and periodized kernel normalization.
    eq(s.integrate(x*x,(x,0,1)),Q(1,3))
    eq(s.integrate(x*(1-x),(x,0,1)),Q(1,6))
    eq(2*s.integrate((1-u/e)/e,(u,0,e)),1)
    eq(s.integrate(u*u*(1-u)**3,(u,0,1)),Q(1,60))
    check(Q(1,60)<s.integrate(u**5,(u,0,1)))

    # JS002: exact chord-overlap integrals and critical coefficient.
    eq(s.integrate(r*s.sqrt(4-r*r),(r,0,2)),Q(8,3))
    eq(s.integrate(r**3*s.sqrt(4-r*r),(r,0,2))/3,Q(64,45))
    eq(4*s.integrate(s.sqrt(1-x*x),(x,0,1)),s.pi)
    A=2*s.acos(r/2)-r*s.sqrt(4-r*r)/2
    eq(s.diff(A,r),-s.sqrt(4-r*r))
    eq(s.limit(e*s.integrate(r**(e-1),(r,0,1)),e,0,dir='+'),1)

    # ZM003: validate moment inverse and boundary-only vs interior zeros.
    moment=lambda j:s.integrate(2*(1-u)*u**j,(u,0,1))
    matrix=s.Matrix([[moment(i+j) for j in range(3)] for i in range(3)])
    inv=s.Matrix([[6,-30,30],[-30,210,-240],[30,-240,300]])
    check(matrix*inv==s.eye(3))
    coeff=inv*s.Matrix([1,Q(1,3),Q(1,6)])
    check(coeff==s.Matrix([1,0,0]))
    raw=(u-Q(2,3))**2
    normal=s.integrate(2*(1-u)*raw,(u,0,1))
    mu=s.integrate(2*(1-u)*u*raw,(u,0,1))/normal
    nu=s.integrate(2*(1-u)*u*u*raw,(u,0,1))/normal
    cc=inv*s.Matrix([1,mu,nu])
    eq(sum(cc[j]*u**j for j in range(3)),raw/normal)
    eq(cc[0]-cc[1]**2/(4*cc[2]),0)

    # XZ015: complement-form circle recovery and inversion determinant.
    T=s.Matrix([x/(x*x+y*y),y/(x*x+y*y)])
    eq(T.jacobian([x,y]).det(),-1/(x*x+y*y)**2)
    aa,bb=s.symbols('aa bb',positive=True)
    den=aa*aa-bb*bb
    U=aa/den;R=bb/den
    eq(U/(U*U-R*R),aa)
    eq(R/(U*U-R*R),bb)
    eq(2*s.pi*s.integrate(r**3,(r,0,e))/(s.pi*e*e),e*e/2)

    # PD016: noncongruence via side length, and invariance of second moment under right rotation.
    points=[s.Matrix([1,0]),s.Matrix([-Q(1,2),s.sqrt(3)/2]),s.Matrix([-Q(1,2),-s.sqrt(3)/2])]
    A=s.diag(2,1)
    O=s.Matrix([[s.sqrt(3)/2,-Q(1,2)],[Q(1,2),s.sqrt(3)/2]])
    check(O*O.T==s.eye(2))
    check((A*O)*(A*O).T==A*A.T)
    norm2=lambda P:(P.T*P)[0]
    sides=lambda T:sorted(norm2(T*(points[i]-points[(i+1)%3])) for i in range(3))
    check(sides(A)==[3,Q(39,4),Q(39,4)])
    check(sides(A*O)==[Q(21,4),Q(21,4),12])
    eq((A*O).det(),A.det())

    # Nuanced supporting checks for the eight detailed derivations.
    eq(s.integrate(x*(t-x),(x,0,t)),t**3/6)
    eq(s.integrate(s.atan(t),(t,0,1)),s.pi/4-s.log(2)/2)
    eq(s.integrate(t/s.cos(t)**2,(t,0,s.pi/4)),s.pi/4-s.log(2)/2)
    eq(2*s.integrate(v*s.integrate(x,(x,0,v)),(v,0,1)),Q(1,4))
    eq((s.integrate(u**3,(u,0,1))+s.integrate((2-u)**3,(u,1,2)))/3,Q(1,6))
    eq(s.integrate(s.cos(u)**3,(u,-s.pi/2,s.pi/2))/4,Q(1,3))
    eq(s.integrate(s.cos(u)**2,(u,-s.pi/2,s.pi/2))/4,s.pi/8)
    eq(Q(8,3)*s.integrate(s.cos(u)**4,(u,-s.pi/2,s.pi/2)),s.pi)
    eq((3*s.integrate((1-t)**2,(t,0,1))-3*s.integrate((1-2*t)**2,(t,0,Q(1,2)))+s.integrate((1-3*t)**2,(t,0,Q(1,3))))/2,Q(11,36))
    eq(Q(3,16)+Q(3,2)*s.integrate((1-t)**2,(t,Q(1,2),1)),Q(1,4))
    eq(s.integrate(s.exp(x)-1,(x,0,1)),s.E-2)
    eq(s.integrate(x*(s.exp(x)-1),(x,0,1)),Q(1,2))

    ids={'10-TK006','10-ZM006','10-JS002','10-ZM003','10-XZ015','10-PD016',
         '10-PD008','10-TK008','10-XZ011','10-XZ013','10-XZ018','10-TK001','10-JS019','10-JS012'}
    want={'10-XZ015':'A','10-PD016':'错误。','10-PD008':'正确。','10-XZ011':'B','10-XZ013':'A','10-XZ018':'D'}
    rows={}
    cnt=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            c,k=row[:2]
            cnt[c,k]+=1
            row=[f'{c}-{k}{cnt[c,k]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(ids<=rows.keys())
    for i in ids:
        check(rows[i][7].count(r'\par')>=2)
    for i,key in want.items():
        check(rows[i][6]==key)

ga104_ch10()

# R30 chapter 11: independent inputs and exact endpoint/sign checks.
def ga104_verify_11(s,Q,eq,check,bank):
    x,y,z,t,u,v,a,b,c,l=s.symbols('x y z t u v a b c l',real=True)
    pi=s.pi
    fields={j[0]:j for j in bank if len(j)==8}
    # JS005: the least positive root and the pullback of the actual Stokes density.
    w=s.symbols('w',positive=True)
    rr=2/(1+s.sqrt(1+4*b))
    eq(rr+b*rr**2,1)
    check((s.Rational(1,4)+Q(1,100))>Q(1,4))
    eq(s.sqrt(1+s.cos(2*t)).subs(t,pi/2),0)
    f=1+a*(x*x-y*y)
    eq(s.diff(x*f,x)+s.diff(y*f,y),2+4*a*(x*x-y*y))
    eq(s.integrate(2*u+4*b*u**3,(u,0,w)),w*w+b*w**4)
    eq(s.integrate(1,(t,0,2*pi)),2*pi)
    # XZ013: check metric by two independent tangent derivatives, and both winding thresholds.
    rr=s.Matrix([u*s.cos(t)/3,u*s.sin(t)/3,2*s.sqrt(2)*u/3])
    T=rr.diff(t); U=rr.diff(u)
    eq(T.dot(T),u*u/9); eq(U.dot(U),1); eq(T.dot(U),0)
    eq(s.sqrt((1-s.cos(pi/3))**2+s.sin(pi/3)**2),1)
    for k in (-4,-3,-2,1,2,3): check(abs((1+2*k)*pi/3)>=pi)
    check(abs((1+2*(-1))*pi/3)<pi)
    eq(s.limit(2*(1-u)+4*pi*u/3,u,0),2)
    # TK020: enumerate all six time orders and separately integrate a simultaneous diagonal.
    from itertools import permutations
    weights=(2,5,3)
    def cost(seq):
        x0,y0,z0=map(seq.index,'xyz')
        return tuple(map(int,(y0<x0,z0<y0,x0<z0)))
    seqs=list(permutations('xyz'))
    values={seq:sum(p*q for p,q in zip(cost(seq),weights)) for seq in seqs}
    eq(max(values.values()),8)
    check([seq for seq in seqs if values[seq]==8]==[('x','z','y')])
    check(all(sum(cost(seq)) in (1,2) for seq in seqs))
    eq(s.integrate((a+b+c)*t,(t,0,1)),(a+b+c)/2)
    # PD018: two exact reflection involutions, equal metric, distinguishing mixed flux.
    q=x*y*(1-x*x)*(1-y*y)
    g,h=1+q,1-q
    eq(g.subs(y,-y),h); eq(g.subs(x,-x),h)
    eq(sum(s.diff(g,r)**2 for r in (x,y)),sum(s.diff(h,r)**2 for r in (x,y)))
    eq(g.subs(x,1),h.subs(x,1)); eq(g.subs(y,1),h.subs(y,1))
    eq(s.integrate(s.integrate(x*y*(g-h),(y,-1,1)),(x,-1,1)),Q(32,225))
    # ZM003: PDE reproduced for an arbitrary profile and test independently different C1 branches.
    F=s.Function('F')
    m=F(x*y)
    eq(s.diff(y*m,y),s.diff(x*m,x))
    eq(s.diff(s.integrate(1+t+t*t,(t,0,x*y)),x),y*(1+x*y+(x*y)**2))
    eq(s.limit(s.diff(1+t+t**3,t),t,0),s.limit(s.diff(1+t+2*t*t,t),t,0))
    # XZ015: rotate both tangents first, take independent Cartesian cross/dot.
    psi=z*z-z
    A=a*s.cos(t); B=b*s.sin(t)
    S=s.Matrix([A*s.cos(psi)-B*s.sin(psi),A*s.sin(psi)+B*s.cos(psi),z])
    M=S.diff(t).cross(S.diff(z))
    eq(s.trigsimp(M[2]),(2*z-1)*(b*b-a*a)*s.sin(t)*s.cos(t))
    density=M.dot(s.Matrix([-l*S[1],l*S[0],1]))
    eq(s.trigsimp(density),(a*a-b*b)*(l-(2*z-1))*s.sin(t)*s.cos(t))
    eq(s.integrate(s.sin(t)*s.cos(t),(t,0,2*pi)),0)
    eq(4*s.integrate(s.sin(t)*s.cos(t),(t,0,pi/2)),2)
    eq(s.integrate(l-u,(u,-1,l))+s.integrate(u-l,(u,l,1)),1+l*l)
    eq(s.integrate(l-u,(u,-1,1)),2*l)
    # JS019: line integrals with explicit orientation and independent divergence integral.
    eq(s.integrate(4,(t,0,1)),4)
    eq(s.integrate((2*t)**2-2*t*t,(t,0,1)),Q(2,3))
    eq(s.integrate(s.integrate(2*x+2*y,(y,0,x/2)),(x,0,2)),Q(10,3))
    # Selected new detail-only identities.
    eq(2*s.integrate(s.cos(t)**2,(t,0,2*pi))+2*pi*s.integrate(z,(z,0,2)),6*pi)
    eq(s.integrate(s.integrate(x+z,(x,z,1)),(z,0,1)),Q(1,2))
    eq(s.integrate(s.sin(t)+s.cos(t),(t,0,pi/2)),2)
    eq(pi*s.integrate(2*u-a,(u,a/2,1)),pi*(2-a)**2/4)
    eq(2*pi*s.integrate(3*z*z-1,(z,Q(1,2),1)),3*pi/4)
    eq(s.integrate(z*z,(z,-a,a))/(2*a),a*a/3)
    eq(s.integrate(z*z*(a*a-z*z),(z,-a,a))/s.integrate(a*a-z*z,(z,-a,a)),a*a/5)
    eq(s.integrate((1-2*t)*(1+t)**2/2,(t,0,1)),-Q(1,4))
    for key,value in {'11-XZ013':'A','11-XZ015':'B','11-PD018':'错误。','11-PD005':'错误。','11-PD006':'正确。','11-XZ020':'D'}.items():
        check(fields[key][6]==value)
ga104_verify_11(s,Q,eq,check,bank)

def check_r30_c12():
    from fractions import Fraction as F
    from math import factorial, comb
    import mpmath as mp
    x,r,t=s.symbols('x r t',real=True)
    ids={rr[0]:rr for z in bank for rr in ([f'{z[0]}-{z[1]}001']+z if len(z)==7 else z,)}
    check(len(ids)==len(bank)==500)
    for rid,key in {'12-PD010':'正确。','12-XZ011':'C'}.items():
        check(ids[rid][3]=='H' and ids[rid][6]==key)
    check(ids['12-JS010'][3]=='M')
    for rid in ('12-TK014','12-JS004','12-JS005','12-ZM002'):
        check(ids[rid][1]=='12' and ids[rid][3]=='H')

    # JS005: exact paired kernel numerator; numerical monotone example with two harmonics.
    y=s.symbols('y',real=True)
    Dm=1-2*r*s.cos(x-y)+r*r
    Dp=1-2*r*s.cos(x+y)+r*r
    eq(s.trigsimp(Dp-Dm),4*r*s.sin(x)*s.sin(y))
    eq((1-r*r)*(1/Dm-1/Dp),4*r*(1-r*r)*s.sin(x)*s.sin(y)/(Dm*Dp))
    for a in (Q(1,10),Q(1,7)):
        for rr in (Q(1,20),Q(1,2),Q(9,10)):
            # f=cos(x)+a cos(2x), non-increasing on [0,pi], preserved with strict derivative.
            for z in (s.pi/6,s.pi/2,5*s.pi/6):
                b=1+4*a*rr*s.cos(z)
                eq((-s.diff(r*s.cos(x)+a*r*r*s.cos(2*x),x)/(r*s.sin(x))).subs({r:rr,x:z}),b)
                check(b>0)

    # TK014: exact finite binomial identity and independent scaled samples.
    for aa in (Q(1,3),Q(3,5)):
        for N in range(1,15):
            PN=sum((-1)**k*s.binomial(aa,k) for k in range(N+1))
            AN=s.prod(1-aa/j for j in range(1,N+1))
            eq(PN,AN)
            eq(AN-s.prod(1-aa/j for j in range(1,N)),(-1)**N*s.binomial(aa,N))
    with mp.workdps(55):
        aa=mp.mpf('.4')
        def at(N,lam):
            zz=1+lam/N
            coeff=mp.mpf(1)
            total=mp.mpf(1)
            den=mp.mpf(1)
            for n in range(1,N+1):
                coeff*=-(aa-n+1)/n
                total+=coeff*zz**n
                den*=1-aa/n
            return total/den
        def limit(lam):
            return 1-aa*mp.quad(lambda u:mp.expm1(lam*u)*u**(-1-aa),[0,1])
        for lam in map(mp.mpf,('-1.1','.2','1.3')):
            check(abs(at(2500,lam)-limit(lam))<mp.mpf('.018'))
        root=mp.findroot(limit,(.3,1.1))
        check(at(2000,root-mp.mpf('.06'))>0 and at(2000,root+mp.mpf('.06'))<0)

    # JS004: exact bounds for arbitrary finite sample support, with near-extremizers.
    for rr in (Q(1,4),Q(1,2),Q(2,3),Q(3,4),Q(4,5)):
        m=int(s.floor(rr/(1-rr)))+1
        W=lambda n:rr**n*(n*(1-rr)-rr)
        eq(sum(W(n) for n in range(1,m)),rr-m*rr**m)
        for k in (m+2,m+7,m+20):
            eq(sum(W(n) for n in range(m,k+1)),m*rr**m-(k+1)*rr**(k+1))
            check(sum(W(n) for n in range(m,k+1))<m*rr**m)
    eq(s.limit((1-r)*(r/(1-r))*r**(r/(1-r)),r,1,dir='-'),s.exp(-1))

    # PD010: Pascal monotonicity and the exact special geometric endpoint sums.
    for R in (Q(1,2),Q(3,2),Q(4,1)):
        u=1/(1+R); r0=1-u
        for n in range(1,9):
            d=sum(comb(n,k)*u**k*(1-u)**(n-k)/Q((k+1)**2) for k in range(n+1))
            dn=sum(comb(n+1,k)*u**k*(1-u)**(n+1-k)/Q((k+1)**2) for k in range(n+2))
            eq(d,r0**n*sum(comb(n,k)*R**(-k)/Q((k+1)**2) for k in range(n+1)))
            check(Q(1,(n+1)**2)<=d<=1 and dn<=d)
        eq(r0/(R*(1-r0)),1)

    # XZ011: mass shell containment and exact pulse encounter counts.
    for j in range(1,10):
        for n in (2**j,2**(j+1)-1):
            check(2**j<=n and 2*n<=2**(j+2)-1)
        hits=sum(1 for n in range(2**(j-1),2**j) if n<=2**j<=2*n)
        eq(hits,2**(j-1))
        check(sum(F(1,n) for n in range(2**(j-1),2**j))>=F(1,2))

    # ZM002: exact factorial digits and the shrinking error for each of the three phases.
    for mode in ('absolute','conditional','positive'):
        L=3
        M=32
        digits={}
        for k in range(L+1,M+1):
            if mode=='absolute':
                digits[k]=1
            else:
                target=F(3,4) if mode=='conditional' and (k-1)%2 else F(1,4)
                digits[k]=int(k*target)
        X=sum(F(digits[k],factorial(k)) for k in digits)
        for n in range(L,24):
            frac=(X*factorial(n))%1
            d=F(digits[n+1],n+1)
            check(0<frac<1 and 0<=frac-d<=F(1,n+1))
            if mode=='absolute':
                check(frac<=F(2,n+1))
            else:
                target=F(3,4) if mode=='conditional' and n%2 else F(1,4)
                check(abs(frac-target)<=F(1,n+1))

    # JS010 and proof details: differentiation, direct endpoints and finite identities.
    H=lambda n:sum(Q(1,k) for k in range(1,n+1))
    for n in range(2,17):
        d=sum(Q(1,k*(n-k+1)) for k in range(1,n))
        eq(d,(H(n-1)+H(n)-1)/(n+1))
        check(d>=Q(1,n))
        dn=(H(n)+H(n+1)-1)/(n+2)
        eq((n+1)*(n+2)*(dn-d),2+Q(1,n)-(H(n-1)+H(n)-1))
    with mp.workdps(35):
        for N in (400,801):
            hs=[mp.mpf(0)]
            for n in range(1,N+1):
                hs.append(hs[-1]+1/mp.mpf(n))
            trial=mp.fsum((-1)**(n-1)*(hs[n-1]+hs[n]-1)/(n+1) for n in range(2,N+1))
            check(abs(trial-mp.log(2)*(mp.log(2)-1))<mp.mpf('.02'))
    for n in range(1,8):
        SN=sum(s.ceiling(s.sqrt(k))*x**(k-1) for k in range(1,n*n+1))
        eq((1-x)*SN+n*x**(n*n),sum(x**(k*k) for k in range(n)))
    for q in (Q(1,4),Q(1,3),Q(3,4)):
        eq(Q(1,9)+q*(Q(1,4)),Q(4,36)+q*Q(1,4))
    eq(s.diff(1/(1+t*t),t,2),(6*t*t-2)/(1+t*t)**3)
    eq(s.integrate(s.diff(1/(1+t*t),t),(t,0,s.oo)),-1)
    for j in range(2,9):
        for k in (3*j-2,3*j-1,3*j):
            check(abs(Q(1,k)-Q(1,3*j))<=Q(2,(3*j-2)*3*j))

check_r30_c12()

print(f'第三十批另通过 {checks-before_round30} 项；三十批累计 {checks} 项数学回归和客观题键检查。')

# 第三十一批：新增数学回归，包括阈值、等号、正负定向及边界。
before_round31=checks

# 第三十一批：复核两轴梯度构造中的自由数据及相容性。
def qa105_axes():
    x,y,t,m,A,D,K,U,V=s.symbols('ga105axes_x ga105axes_y ga105axes_t ga105axes_m ga105axes_A ga105axes_D ga105axes_K ga105axes_U ga105axes_V')
    for i,j in ((2,2),(2,4),(7,3),(9,6),(5,11)):
        a=lambda z:A+3*z+z**j
        b=lambda z:D+m*z+U*z**i
        c=lambda z:A+m*z+V*z**j
        d=lambda z:D-4*z+z**i
        f=K+s.integrate(a(t),(t,0,x))+s.integrate(d(t),(t,0,y))+y*(b(x)-D)+x*(c(y)-A)-m*x*y
        eq(f.subs({x:0,y:0}),K)
        eq(s.diff(f,x).subs(y,0),a(x))
        eq(s.diff(f,y).subs(y,0),b(x))
        eq(s.diff(f,x).subs(x,0),c(y))
        eq(s.diff(f,y).subs(x,0),d(y))
        eq(s.diff(f,x,y).subs({x:0,y:0}),m)
qa105_axes()

def qa105_cutoff():
    import mpmath as mp
    x,b=s.symbols('ga105rx ga105rb',positive=True)
    eq(s.diff(s.atan(x)-s.atan(x/b),x),1/(1+x*x)-b/(x*x+b*b))
    with mp.workdps(30):
        eps=mp.mpf('1e-9')
        for rho in (mp.mpf('0.2'),mp.mpf('0.5'),1,2,7):
            a=rho*eps
            val=mp.quad(lambda t: 1/(1+t*t)-eps/(t*t+eps*eps),[a,eps*3,eps*10,eps*1000,mp.sqrt(eps),1] if rho<3 else [a,eps*30,mp.sqrt(eps),1])
            ref=mp.atan(rho)-mp.pi/4+mp.atan(eps)-mp.atan(a)
            check(abs(val-ref)<mp.mpf('1e-27'))
        for a,b in ((eps**2,eps),(eps,eps**2)):
            val=mp.atan(a/b)-mp.pi/4+mp.atan(b)-mp.atan(a)
            check(abs(val-(mp.pi/4 if a>b else -mp.pi/4))<3*eps)
qa105_cutoff()

# Round 31 chapter 8: exact independent geometry checks.
def qa105_ch8():
    from itertools import product, combinations
    V=s.Matrix
    R=s.Rational
    # 8-TK013: maximize a face-height product and verify all six edges at the extremizer.
    u=s.symbols('qa105_volume_t',real=True)
    eq(s.diff((1-u)*(1+u)**3,u),2*(1+u)**2*(1-2*u))
    eq(s.diff((1-u)*(1+u)**2,u),(1+u)*(1-3*u))
    inc=2*s.sqrt(2)/3
    pts=[V([inc,0,R(1,3)]),V([-inc/2,inc*s.sqrt(3)/2,R(1,3)]),
         V([-inc/2,-inc*s.sqrt(3)/2,R(1,3)]),V([0,0,-1])]
    for P in pts:
        eq(P.dot(P),1)
    for P,Q0 in combinations(pts,2):
        eq((P-Q0).dot(P-Q0),R(8,3))
    eq(abs(V.hstack(*(P-pts[0] for P in pts[1:])).det())/6,8*s.sqrt(3)/27)
    # 8-XZ003: independent perspective mapping, the same two removed points, and distinct circles.
    p,q,h,g,l=s.symbols('qa105_screen_p qa105_screen_q qa105_screen_h qa105_screen_g qa105_l',real=True)
    O=V([p,q,h])
    W1,W2=V([1,0,1]),V([0,1,1])
    U1,U2=V([0,0,0]),V([0,-1,0])
    def shadow(T): return O+(-h/(T[2]-h))*(T-O)
    E1=V([p-h,q]); E2=V([p,q+1-h])
    for U,W,E in [(U1,W1,E1),(U2,W2,E2)]:
        Q0=shadow(U+l*W)
        eq(Q0[2],0)
        eq(V.hstack((Q0-U)[:2,0],E).det(),0)
    A=E1.dot(E2); B=V.hstack(E1,E2).det()
    for hh in [-2,R(1,2),1,2]:
        for ee in [(hh,0),(0,hh-1)]:
            for z in [A,B]:
                eq(z.subs({p:ee[0],q:ee[1],h:hh}),0)
        check(V([hh,0])!=V([0,hh-1]))
        for g0 in [R(1,2),R(1),R(2)]:
            F=(A+g0*B).subs(h,hh)
            G=(A-g0*B).subs(h,hh)
            check(F!=G)
            for z in [F,G]:
                eq(s.diff(z,p,2),2); eq(s.diff(z,q,2),2); eq(s.diff(z,p,q),0)
    # 8-PD015: distance identity and exclusion of translations parallel to any direction.
    x,y,z,c=s.symbols('qa105_dis_x qa105_dis_y qa105_dis_z qa105_dis_c',real=True)
    C,S=R(4,5),R(3,5)
    P=V([x,y,z]); C1,C2=V([0,0,c]),V([0,0,-c])
    D1,D2=V([C,S,0]),V([C,-S,0])
    f=lambda X,n:X.dot(X)-(X.dot(n))**2
    diff=f(P-C1,D1)-f(P-C2,D2)
    eq(diff,-4*C*S*x*y-4*c*z)
    eq(diff.subs(z,-C*S*x*y/c),0)
    eq(diff.subs({x:0,y:0}),-4*c*z)
    a,b,d=s.symbols('qa105_dx qa105_dy qa105_dz')
    st=s.Poly((x+a)*(y+b)-x*y-d,x,y)
    eq(st.coeff_monomial(x),b)
    eq(st.coeff_monomial(y),a)
    # 8-JS004: all nine possible cardinalities and both restored tangent point conditions.
    for dd,want in [(R(2),0),(s.sqrt(5),1),(R(3),2),(s.sqrt(13),3),
                    (R(4),4),(s.sqrt(17),5),(R(9,2),6),(R(5),7),(R(6),8)]:
        found=set()
        for e2,e3 in product([-1,1],repeat=2):
            p0=V([(1-2*e2)/dd,(1-3*e3)/dd,0])
            delta=s.simplify(1-p0.dot(p0))
            if delta<0:
                continue
            for z0 in set([s.sqrt(delta),-s.sqrt(delta)]):
                N=p0+V([0,0,z0])
                eq(N.dot(N),1)
                for ci,r,eps in [(V([0,0,0]),1,1),(V([dd,0,0]),2,e2),(V([0,dd,0]),3,e3)]:
                    T=ci+eps*r*N
                    eq(T.dot(N),1)
                    eq((T-ci).dot(T-ci),r*r)
                found.add(tuple(s.simplify(t) for t in N))
        eq(len(found),want)
    # 8-ZM008: actual projected coordinates, both isometries and degenerate permitted images.
    ex,ey=V([1,0,0]),V([0,1,0])
    k=R(3,4); N=V([-k,0,1])
    for sign in [-1,1]:
        w=sign*V([1,0,k])/s.sqrt(1+k*k)
        dr=w-ex
        eq(N.dot(dr),k)
        eq(w.dot(w),1); eq(w.dot(ey),0)
        for X in [V([1,2,0]),V([-2,3,0]),ey]:
            Y=X-N.dot(X)/N.dot(dr)*dr
            eq(N.dot(Y),0)
            eq(Y.dot(Y),X.dot(X))
    V0=V([3,4,0])
    for tangent in [5*ey,-5*ey,V([4,0,3])]:
        w=(tangent-4*ey)/3
        eq(N.dot(w),0)
        check(w-ex!=V([0,0,0]))
        Y=V0-N.dot(V0)/N.dot(w-ex)*(w-ex)
        check(Y==tangent)
        eq(Y.dot(Y),25)
    # 8-PD008: equally high, opposite latitudes, with exact unsquared distance sums.
    for x0 in [0,R(3,5),-R(3,5),1,-1]:
        PA,PB=s.sqrt(2+2*x0),s.sqrt(2-2*x0)
        eq((PA+PB)**2,4+4*s.sqrt(1-x0*x0))
        if x0 in [-1,1]: eq(PA+PB,2)
        if x0==0: eq(PA+PB,2*s.sqrt(2))
    # 8-XZ002: independently triangulate the solid section and check the interior maximum.
    AA,BB,CC,DD=[V(v) for v in [(1,0,0),(-1,0,0),(0,1,1),(0,-1,1)]]
    for m in [R(-3,8),R(-1,4),R(0),R(1,5),R(2,5)]:
        def lerp(U,W):
            g=lambda P:P[2]-m*P[1]-R(1,2)
            p0=U+(W-U)*(-g(U))/(g(W)-g(U))
            eq(g(p0),0)
            return p0
        K,L,M,N=[lerp(U,W) for U,W in [(AA,CC),(BB,CC),(BB,DD),(AA,DD)]]
        triangles=(L-K).cross(M-K)+(M-K).cross(N-K)
        eq(s.sqrt(triangles.dot(triangles))/2,(1-2*m*m)*s.sqrt(1+m*m)/(1-m*m)**2)
    F=(1-2*u)*s.sqrt(1+u)/(1-u)**2
    eq(s.diff(F,u)/F,(1-7*u-2*u*u)/(2*(1+u)*(1-2*u)*(1-u)))
    u0=(s.sqrt(57)-7)/4
    eq(1-7*u0-2*u0*u0,0)
    check(0<u0<R(1,4))
    # Additional checks of solution-only revisions.
    eq(V([1,2,-1]).dot(V([1,2,-1])),6)
    kk=s.symbols('qa105_k',real=True)
    a0=V([2,2*kk,2*kk])/(2-kk); b0=V([0,R(1,2),0])
    eq(a0.cross(b0).dot(V([1,2,2])),1)
    eq(R(1,2)*(1+R(1,3))-R(1,2),R(1,6))
    for r0,D0,rad in [(2,s.sqrt(5),2/s.sqrt(5)),(1,s.sqrt(2),1/s.sqrt(2))]:
        eq(r0*r0-(r0*r0/D0)**2,rad*rad)
    for v0,w0 in [(R(2),R(2)),(R(3),R(3,2)),(R(0),R(0))]:
        v1=V([1,0,0]); v2=V([0,1,0]); v3=V([v0,w0,1])
        a1,b1,c1=v1.cross(v2),v2.cross(v3),v3.cross(v1)
        eq(a1.dot(b1)+b1.dot(c1)+c1.dot(a1),0)
    byid={row[0]:row for row in bank if len(row)==8}
    for i,key in [('8-XZ002','A'),('8-XZ003','C'),('8-PD008','错误。'),('8-PD015','错误。')]:
        check(byid[i][6]==key)
qa105_ch8()

def check_r31_c9():
    x,y,z,u,v,w,h,k,t,a,b,c,d,r,s0,l,eps=s.symbols('x y z u v w h k t a b c d r s0 l eps',real=True)
    Q=s.Rational
    # TK005: check the endpoint Jacobian and its exact small parameter scale.
    X=s.exp(v)-s.exp(u)
    Y=(v-1)*s.exp(v)-(u-1)*s.exp(u)
    jac=s.Matrix((X,Y)).jacobian((u,v))
    eq(jac.det(),-(v-u)*s.exp(u+v))
    S=s.symbols('S',positive=True)
    W=s.symbols('W',positive=True)
    V1=(S+W)*s.log(S+W)-S*s.log(S)-W
    eq(V1,s.integrate(s.log(t),(t,S,S+W)))
    eq(s.diff(V1,S),s.log(S+W)-s.log(S))
    for xx in (Q(1,2),1,2):
        eq(s.limit(V1.subs(W,xx),S,0,dir='+'),xx*(s.log(xx)-1))
        dd=V1.subs(W,xx)-xx*(s.log(xx)-1)
        j0=-1/(S*(S+xx)*s.log((S+xx)/S))
        eq(s.limit(dd*j0,S,0,dir='+'),-1/xx)
    # JS005: exact restricted minimizer and smooth fit at the weighted target.
    R=s.symbols('R',positive=True)
    L=s.symbols('L',positive=True)
    pos=L/s.sqrt(4-L*L)
    G=2*s.sqrt(1+y*y)+L*(R-y)
    gl=2*s.sqrt(1+R*R)
    beta=2*R/s.sqrt(1+R*R)
    for Vw in (Q(1,2),1,Q(3,2)):
        eq(s.diff(G,y).subs(y,pos).subs(L,Vw),0)
        eq(G.subs(y,pos).subs(L,Vw),L.subs(L,Vw)*R+s.sqrt(4-Vw*Vw))
    M=L*R+s.sqrt(4-L*L)
    eq(M.subs(L,beta),gl)
    eq(s.diff(M,L).subs(L,beta),0)
    eq(s.diff(M,L,2),-4/(4-L*L)**Q(3,2))
    # ZM008: area-preserving shears and their independent quadratic effects.
    ZZ=s.Matrix((x,y))
    CC=[]
    for n,tv in ((s.Matrix((0,1)),s.Matrix((1,0))),
                 (s.Matrix((1,1))/s.sqrt(2),s.Matrix((1,-1))/s.sqrt(2)),
                 (s.Matrix((1,-1))/s.sqrt(2),s.Matrix((1,1))/s.sqrt(2))):
        S1=ZZ+k*n.dot(ZZ)**2*tv/2
        eq(S1.jacobian((x,y)).det(),1)
        check(S1.jacobian((x,y)).subs({x:0,y:0})==s.eye(2))
        check(all(s.simplify(z1)==0 for z1 in S1-k*n.dot(S1)**2*tv/2-ZZ))
        CC.append(s.Poly(n.dot(ZZ)**2,x,y))
    mat=s.Matrix([[P.coeff_monomial(T) for T in (x*x,x*y,y*y)] for P in CC])
    check(mat.det()!=0)
    # PD014: direct exact test of tilts at positive determinant and both saddle/flat cases.
    for cof in (1,-1):
        J=cof*(x*x+y*y)+a*x+b*y
        eq(s.hessian(J,(x,y)).det(),4)
        eq(J-a*x-b*y,cof*(x*x+y*y))
        eq((J-a*x-b*y).subs({x:r*s.cos(t),y:r*s.sin(t)}),cof*r*r)
    JS=x*x-y*y+a*x+b*y
    eq(s.hessian(JS,(x,y)).det(),-4)
    eq(s.hessian(x*x,(x,y)).det(),0)
    eq(s.hessian(JS+eps*(x*x+y*y),(x,y)).det(),4*(eps*eps-1))
    # ZM021: Schur-free explicit sharp eigenvector and the critical examples.
    H=s.Matrix((s.sqrt(2),-1,-1))
    F=(x*x+y*y+z*z)/2+a*(x*y+x*z)
    H0=s.hessian(F,(x,y,z))
    check(all(s.simplify(z1)==0 for z1 in H0*H-(1-s.sqrt(2)*a)*H))
    eq(H.dot(H0*H),(1-s.sqrt(2)*a)*H.dot(H))
    FT=F.subs(a,1/s.sqrt(2))
    eq(FT.subs({x:s.sqrt(2)*r,y:-r,z:-r}),0)
    eq((FT+x).subs({x:s.sqrt(2)*r,y:-r,z:-r}),s.sqrt(2)*r)
    eq(FT,((x+(y+z)/s.sqrt(2))**2+(y-z)**2/2)/2)
    # XZ008: sharp products, boundary threshold and admissible branches.
    for sign in (-1,1):
        T=(1+sign*t)/3
        Z=(1-2*sign*t)/3
        eq(2*T+Z,1);eq(2*T*T+Z*Z,(1+2*t*t)/3)
        eq(T*T*Z,(1-3*t*t-sign*2*t**3)/27)
    eq((1+2*t*t).subs(t,Q(1,2))/3,Q(1,2))
    eq((x*x+(1-x)**2).subs(x,Q(1,2)),Q(1,2))
    eq(s.diff(x*x+(1-x)**2,x).subs(x,Q(1,2)),0)
    # Existing eight solutions: independent calculations and exact option preservation.
    eq(((a*u+b*v)**2-a*a*u*u-b*b*v*v)/(2*u*v),a*b)
    eq((a+b)**2-a*a-b*b,2*a*b)
    G=x*s.exp(y)+y*z+z*z-3
    eq(G,(z+y/2)**2-(3-x*s.exp(y)+y*y/4))
    eq(G.subs({x:3-eps**2,y:0,z:eps}),0)
    eq(G.subs({x:3-eps**2,y:0,z:-eps}),0)
    eq(s.diff(G,x).subs({x:3,y:0,z:0}),1)
    eq(s.diff((y-x**3).subs({x:a*t,y:b*t}),t).subs(t,0),b)
    eq((y-x**3).subs(y,x**3),0)
    base={x:1,y:0,z:0}
    vec=lambda g:s.Matrix([s.diff(g,w0).subs(base) for w0 in (x,y,z)])
    check(vec(x*x+y*y-1)==s.Matrix((2,0,0)))
    check(vec(x-1)==s.Matrix((1,0,0)))
    check(vec(y+z*z)==s.Matrix((0,1,0)))
    Z=x+y-2*x*x-3*x*y-y*y
    q0=s.Poly(s.expand(Z+x*Z+Z*Z-x-y),x,y)
    check(all(i+j>=3 for (i,j),cof in q0.terms() if cof!=0))
    eq(s.sqrt(5)*((1-2*s.E)/(s.sqrt(5)*(1+s.E))),(1-2*s.E)/(1+s.E))
    F=s.exp(x*z)+y*z-s.E-1
    bd={x:1,y:1,z:1}
    eq(-(2*s.diff(F,x)-s.diff(F,y)).subs(bd)/s.diff(F,z).subs(bd),(1-2*s.E)/(1+s.E))
    x0=2/(a*a+2);y0=a/(a*a+2)
    eq(x0+a*y0,1)
    eq(x0*x0+2*y0*y0,2/(a*a+2))
    eq(s.diff(x0*x0+2*y0*y0,a).subs(a,1)/y0.subs(a,1),-Q(4,3))
    X1=x+x**3-x*y*y
    check(s.hessian(X1,(x,y)).subs({x:0,y:0})==s.zeros(2))
    eq(s.diff(X1,x).subs(y,0),1+3*x*x)
    eq(s.diff(X1,x).subs(x,0),1-y*y)
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for id,key in (('9-PD014','正确。'),('9-XZ008','B'),('9-PD002','正确。'),('9-XZ003','A'),
                  ('9-PD005','错误。'),('9-PD006','错误。'),('9-PD010','正确。')):
        check(objective[id]==key)
check_r31_c9()

def ga105_ch10():
    from collections import defaultdict
    x,y,z,r,t,u,v,h,a,b,c=s.symbols('x y z r t u v h a b c',real=True)
    R,eps=s.symbols('R eps',positive=True)
    k=s.symbols('k',nonnegative=True)

    # TK010: square completion, volume, vertical moment.
    eq(1-k+k*x-x*x-y*y,(1-k/2)**2-(x-k/2)**2-y*y)
    eq(2*s.pi*s.integrate(r*(R*R-r*r),(r,0,R)),s.pi*R**4/2)
    eq(s.integrate(r**3*(R*R-r*r),(r,0,R))/s.integrate(r*(R*R-r*r),(r,0,R)),R**2/3)
    x0=k/2+u
    eq(((x0*x0+v*v)+(1-k+k*x0))/2,(1-k+3*k*k/4)/2+k*u+(u*u+v*v)/2)
    eq(((1-k+3*k*k/4)/2 + (1-k/2)**2/6).subs(k,0),Q(2,3))

    # PD013: explicit hemisphere of disk, first moments survive only parallel to normal.
    eq(2*s.integrate(s.sqrt(1-x*x),(x,0,1)),s.pi/2)
    eq(2*s.integrate(x*s.sqrt(1-x*x),(x,0,1)),Q(2,3))
    eq(s.integrate(s.integrate(y,(y,-s.sqrt(1-x*x),s.sqrt(1-x*x))),(x,0,1)),0)
    eq(s.integrate(s.integrate(1+x/2,(y,-s.sqrt(1-x*x),s.sqrt(1-x*x))),(x,0,1)),s.pi/2+Q(1,3))

    # TK017: total reference mass, scale and nonzero coefficient, both signs.
    eq(s.pi*s.integrate(r*eps**2/(eps**2+r*r)**2,(r,0,1)),s.pi/(2*(1+eps*eps)))
    eq(s.limit((s.pi/2-s.pi/(2*(1+eps*eps)))/eps,eps,0,dir='+'),0)
    eq(s.integrate(u*u/(1+u*u)**2,(u,-s.oo,s.oo)),s.pi/2)
    eq(s.limit(s.integrate(1/u**2,(u,R,s.oo)),R,s.oo),0)
    eq(s.det(s.diag(eps,eps))*((eps**2/(eps**2+x*x+y*y)**2).subs({x:eps*u,y:eps*v})),1/(1+u*u+v*v)**2)

    # ZM019: moments of standard simplex, volume factor and sharp cases.
    eq(s.integrate(s.integrate(s.integrate(1,(z,0,1-x-y)),(y,0,1-x)),(x,0,1)),Q(1,6))
    eq(6*s.integrate(s.integrate(s.integrate(x,(z,0,1-x-y)),(y,0,1-x)),(x,0,1)),Q(1,4))
    eq(s.expand((1+u)*(1+v)*(1+z)).subs(z,1-u-v),s.expand(2+u*v+v*z+z*u+u*v*z).subs(z,1-u-v))
    eq(((1+u)*(1+v)*(1+z)).subs({u:Q(1,3),v:Q(1,3),z:Q(1,3)}),Q(64,27))
    eq(((1+u)*(1+v)*(1+z)).subs({u:1,v:0,z:0}),2)

    # XZ003: derivatives from a spherical-coordinate characterization.
    q=s.symbols('q',positive=True)
    F=s.sqrt(q/(1+q))
    eq(s.diff(F,q).subs(q,1),1/(4*s.sqrt(2)))
    eq(s.diff(F,q,2).subs(q,1),-5/(16*s.sqrt(2)))
    eq(-s.diff(F,q).subs(q,1)*s.integrate(s.sin(t)**2,(t,0,2*s.pi))/3,-s.pi/(12*s.sqrt(2)))
    eq(-s.diff(F,q,2).subs(q,1)*s.integrate(s.sin(t)**4,(t,0,2*s.pi))/3,5*s.pi/(64*s.sqrt(2)))
    eq(2*s.pi*(1-F.subs(q,1))/3,2*s.pi*(1-1/s.sqrt(2))/3)

    # JS004: independently integrate radii for two models with identical exterior mass.
    aa=s.symbols('aa',positive=True)
    g1=s.Integer(1)
    g2=Q(1,2)+r*r
    eq(s.integrate(r*g1,(r,0,1)),s.integrate(r*g2,(r,0,1)))
    for g in (g1,g2,1-r*r):
        M=2*s.pi*s.integrate(r*g,(r,0,1))
        U=2*s.pi*(s.log(aa)*s.integrate(r*g,(r,0,aa))+s.integrate(r*g*s.log(r),(r,aa,1)))
        eq(s.diff(aa*s.diff(U,aa),aa)/(2*s.pi*aa),g.subs(r,aa))
        eq(s.diff(U,aa).subs(aa,1),M)
        eq(s.diff(U,aa,2).subs(aa,1)+M,2*s.pi*g.subs(r,1))
    eq(s.integrate(2/(Q(1,4)+Q(9,4)*v*v),(v,-s.oo,s.oo)),8*s.pi/3)

    # Eight detailed derivations, alternate routes and data.
    eq(6*s.pi*s.integrate(1-z*z,(z,-1,1)),8*s.pi)
    eq(s.integrate(1+x,(x,0,1)),s.integrate(2-x,(x,0,1)))
    eq(s.integrate(x*(1+x),(x,0,1))-s.integrate(x*(2-x),(x,0,1)),Q(1,6))
    eq(s.integrate((1-x)*s.integrate(y,(y,x*x,x*x+x)),(x,0,1)),Q(11,120))
    eq(6*s.integrate(b*b*(1-b)**2/4,(b,0,1)),Q(1,20))
    for m in (1,2,4,9):
        local=[i+j+Q(1,2) for i in range(m) for j in range(m)]
        mean=sum(local)/m**2
        eq(mean,(2*m-1)*Q(1,2))
        eq(sum((v0-mean)**2 for v0 in local)/m**2+Q(1,4),Q(2*m*m+1,12))
    eq(2*s.pi*s.integrate(s.cos(t)**2*s.sin(t),(t,0,s.pi/2)),2*s.pi/3)
    eq(s.integrate(x**-3,(x,1,s.oo))*s.integrate(s.exp(-t),(t,0,1)),(1-1/s.E)/2)
    eq(s.integrate(x**-4,(x,1,s.oo))*s.integrate(t*s.exp(-t),(t,0,1)),(1-2/s.E)/3)
    eq(s.integrate(x*(1-x),(x,-1,0))+s.integrate(x*(1+4*x*x/3),(x,0,1)),0)
    eq(s.integrate(1-x,(x,-1,0))+s.integrate(1+4*x*x/3,(x,0,1)),Q(53,18))

    ids={'10-TK010','10-PD013','10-TK017','10-ZM019','10-XZ003','10-JS004',
         '10-TK003','10-PD003','10-TK007','10-TK009','10-XZ016','10-JS016','10-JS017','10-JS020'}
    want={'10-PD013':'正确。','10-XZ003':'B','10-PD003':'错误。','10-XZ016':'B'}
    rows={}
    cnt=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            c0,k0=row[:2]
            cnt[c0,k0]+=1
            row=[f'{c0}-{k0}{cnt[c0,k0]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(ids<=rows.keys())
    for i in ids:
        check(rows[i][7].count(r'\par')>=2)
    for i,key in want.items():
        check(rows[i][6]==key)

ga105_ch10()

# Round 31 chapter 11: independent exact local identities, limits, signs, and raw-bank keys.
def ga105_verify_11(s,Q,eq,check,bank):
    x,y,z,t,u,v,a,b,w=s.symbols('x y z t u v a b w',real=True)
    r,h,k=s.symbols('r h k',positive=True); pi=s.pi
    fields={j[0]:j for j in bank if len(j)==8}
    qq=s.Matrix([x,y,z])
    # PD011: exact nonzero odd divergence independent of the small-cap recovery.
    F=(1+Q(3,4)*x**3)*qq
    DD=sum(s.diff(c,i) for c,i in zip(F,(x,y,z)))
    eq(DD,3+Q(9,2)*x**3)
    eq((DD+DD.subs(x,-x))/2,3)
    check(DD.subs(x,-Q(9,10))<0)
    check((1+Q(3,4)*x**3).subs(x,-1)>0)
    eq(s.diff(s.integrate(r*r*(3+a*r*r),(r,0,t*b)),t),t*t*b**3*(3+a*t*t*b*b))
    # ZM012: compare all components with the proposed radial correction.
    G=s.Matrix([x*x+y*z+y,y*y+x*z+1,x*y+z*z+x*x])
    Gt=G.subs({x:t*x,y:t*y,z:t*z},simultaneous=True)
    A=t*Gt.cross(qq)
    curl=lambda U:s.Matrix([s.diff(U[2],y)-s.diff(U[1],z),s.diff(U[0],z)-s.diff(U[2],x),s.diff(U[1],x)-s.diff(U[0],y)])
    div=sum(s.diff(c,i) for c,i in zip(G,(x,y,z)))
    dvt=div.subs({x:t*x,y:t*y,z:t*z},simultaneous=True)
    for i in range(3):
        eq(curl(A)[i],s.diff(t*t*Gt[i],t)-t*t*qq[i]*dvt)
    AA=A.applyfunc(lambda u:s.integrate(u,(t,0,1)))
    eq(AA.dot(qq),0)
    for i in range(3):
        eq(curl(AA)[i],G[i]-qq[i]*s.integrate(t*t*dvt,(t,0,1)))
    # XZ002: field on all three orientations plus Stokes on the wedge.
    F=s.Matrix([-y,x,a*z*x*x])
    equ=s.Matrix([s.cos(t),s.sin(t),0])
    eq(F.subs(dict(zip((x,y,z),equ)),simultaneous=True).dot(equ.diff(t)),1)
    m=s.Matrix([s.sin(t)*s.cos(b),s.sin(t)*s.sin(b),s.cos(t)])
    eq(F.subs(dict(zip((x,y,z),m)),simultaneous=True).dot(m.diff(t)),-a*s.cos(t)*s.sin(t)**3*s.cos(b)**2)
    eq(s.integrate(-a*s.cos(t)*s.sin(t)**3*s.cos(b)**2,(t,0,pi/2)),-a*s.cos(b)**2/4)
    M=m.diff(t).cross(m.diff(b))
    den=curl(F).subs(dict(zip((x,y,z),m)),simultaneous=True).dot(M)
    eq(s.integrate(s.integrate(s.trigsimp(den),(t,0,pi/2)),(b,0,h)),h-a*s.sin(h)**2/4)
    eq((4*h/s.sin(h)**2).subs(h,pi/2),2*pi)
    eq(s.diff(4*h/s.sin(h)**2,h),4*(s.sin(h)-2*h*s.cos(h))/s.sin(h)**3)
    check((4*h/s.sin(h)**2).subs(h,pi/3)<2*pi)
    # TK015: check each oriented edge and the constrained quadratic threshold.
    edge=[(s.Matrix([0,0]),s.Matrix([w,0])),(s.Matrix([w,0]),s.Matrix([w,h])),
          (s.Matrix([w,h]),s.Matrix([0,h])),(s.Matrix([0,h]),s.Matrix([0,0]))]
    tot=0
    for p,q in edge:
        line=p+t*(q-p)
        tot+=s.integrate(s.Matrix([-line[1],line[0]]).dot(line.diff(t)),(t,0,1))
    eq(tot,2*w*h)
    eq(tot.subs(h,k/2-w),w*(k-2*w))
    eq(k*k/8-w*(k-2*w),2*(w-k/4)**2)
    # TK016: face normal computed from Cartesian graph, plus the two limiting primitives.
    X=s.Matrix([x,y,(x*x+y*y)**(a/2)])
    normal=X.diff(x).cross(X.diff(y))
    eq(s.powsimp(s.trigsimp(normal.dot(X).subs({x:r*s.cos(t),y:r*s.sin(t)},simultaneous=True))/r**a,force=True),1-a)
    eq((a+1-3*a)+1,2-2*a)
    eq((a+1-3)+1,a-1)
    eq(s.integrate((1+u*u)**(-Q(3,2)),(u,1,s.oo)),1-1/s.sqrt(2))
    eq(s.integrate((1+u*u)**(-Q(3,2)),(u,0,1)),1/s.sqrt(2))
    eps=s.symbols('eps',positive=True)
    eq(s.limit(1/(3/eps-1),eps,0),0)
    # ZM007: rotation of each fibre preserves radius, its polar-canonical area, and exact radial residue.
    ang=t+r*r
    rot=s.Matrix([r*s.cos(ang),r*s.sin(ang)])
    eq(rot.dot(rot),r*r)
    eq(s.det(s.Matrix.hstack(rot.diff(r),rot.diff(t))),r)
    eq(rot[0]*rot[1].diff(t)-rot[1]*rot[0].diff(t),r*r)
    eq(rot[0]*rot[1].diff(r)-rot[1]*rot[0].diff(r),2*r**3)
    eq(s.integrate(2*r**5,r).diff(r),2*r**5)
    # M addenda: direct numerical/symbolic checks of the added examples.
    eq(2*pi*s.integrate(t,(t,Q(1,2),1)),3*pi/4)
    eq(2*pi*s.integrate((1-t*t)*(t*t-1),(t,-1,1)),-32*pi/15)
    eq(-a*b*2*pi*s.integrate(r**3,(r,0,1)),-a*b*pi/2)
    eq((7*s.sqrt(1-Q(25,49))/24)**2,Q(1,24))
    eq(s.Matrix([0,s.sin(t),0]).dot(s.Matrix([0,0,1])),0)
    for u0 in (0, Q(3,4), Q(9,2)):
        check(-1<=(3*s.sqrt(9-2*u0)-4)/5<=1)
    A=s.Function('A')(z); C=s.Function('C')(z); V=s.Function('V')(z)
    FF=s.Matrix([C.diff(z)*V+A.diff(z)/A*(x-C)*V,A.diff(z)/A*y*V,V])
    for K in ((x-C)/A,y/A):
        eq(FF.dot(s.Matrix([s.diff(K,i) for i in (x,y,z)])),0)
    for key,value in {'11-PD011':'错误。','11-XZ002':'B','11-XZ012':'B','11-XZ016':'C','11-XZ021':'C'}.items():
        check(fields[key][6]==value)
ga105_verify_11(s,Q,eq,check,bank)

def check_r31_c12():
    import mpmath as mp
    from math import comb, exp, sin, pi, log
    x=s.symbols('ga105c12x',real=True)
    ids={rr[0]:rr for r in bank for rr in ([f'{r[0]}-{r[1]}001']+r if len(r)==7 else r,)}
    check(len(ids)==len(bank)==500)
    for key,ans in {'12-PD017':'正确。','12-PD018':'错误。','12-XZ013':'A'}.items():
        check(ids[key][3]=='H' and ids[key][6]==ans)
    for key in ('12-TK016','12-ZM010','12-JS009'):
        check(ids[key][1]=='12' and ids[key][3]=='H')
    for n in range(2,10):
        a=[Q(1,j+1) for j in range(n+1)]; h=Q(1,7)
        eq(sum(a[j]*(1+h)**j for j in range(n+1)),sum(h**k*sum(comb(j,k)*a[j] for j in range(k,n+1)) for k in range(n+1)))
    for k in range(4):
        for j in range(3,9):
            check(sum(n**k*exp(-n**.5) for n in range(j*j,(j+1)**2))<=(2*j+1)*(j+1)**(2*k)*exp(-j))
    for N in (15,60,120):
        b=lambda n:1/(n*log(n+1))
        val=sum(b(n)*sin(pi*n/(4*N)) for n in range(N,2*N+1))
        check(val>=(N+1)*b(2*N)/(2**.5))
        for xx in (pi/(7*N),3/N,.7,2.8):
            val=sum(b(n)*sin(n*xx) for n in range(N,3*N+1))
            check(abs(val)<(1+pi)/log(N+1))
    h=s.symbols('ga105c12h',real=True)
    for n in range(1,7):
        eq(s.trigsimp(s.cos(n*(x+h))+s.cos(n*(x-h))-2*s.cos(n*x)),2*(s.cos(n*h)-1)*s.cos(n*x))
    for N in range(2,10):
        for n in range(N):
            eq(sum(1 for i in range(N) for j in range(N) if i-j==n)/Q(N),1-Q(n,N))
    with mp.workdps(39):
        for m in range(1,6):
            for p,ref in ((1,mp.mpf(3)/(4*m*m)),(2,mp.pi**2/(12*m*m)-mp.mpf(11)/(16*m**4))):
                val=mp.fsum(1/mp.mpf(n*n-m*m)**p for n in range(1,m))
                val+=mp.nsum(lambda n:1/(n*n-m*m)**p,[m+1,mp.inf])
                check(abs(ref-val)<mp.mpf('1e-29'))
    m=s.symbols('ga105c12m',positive=True)
    expr=1/(2*(m+h)**2)-(1/h-s.pi**2*h/3)/(2*(m+h))-1/(m*m-(m+h)**2)
    poly=s.series(expr,h,0,2).removeO().expand()
    eq(poly.coeff(h,0),3/(4*m*m))
    eq(poly.coeff(h,1)/(2*m),s.pi**2/(12*m*m)-11/(16*m**4))
    for mu,nu in ((1,Q(5,2)),(2,Q(11,2)),(3,Q(13,1))):
        ss=nu/mu; k=int(s.floor(ss))
        ak=mu*(k+1-ss)/k; ak1=mu*(ss-k)/(k+1); a0=1-ak-ak1
        check(min(a0,ak,ak1)>=0)
        eq(k*ak+(k+1)*ak1,mu); eq(k*k*ak+(k+1)**2*ak1,nu)
        L=s.interpolate([(0,1),(k,Q(1,2)**k),(k+1,Q(1,2)**(k+1))],x)
        for n in range(20):
            if n in (0,k,k+1): eq(L.subs(x,n),Q(1,2)**n)
            else: check(L.subs(x,n)>Q(1,2)**n)
        N=20; D=nu-mu*mu
        aN=D/(N*(N-mu)); a0=D/(mu*N); amu=1-aN-a0
        eq(mu*amu+N*aN,mu); eq(mu*mu*amu+N*N*aN,nu)
    q=Q(2,3)
    for m in range(5):
        H=Q(1,3)*x**m+Q(1,4)*x**(m+1)
        for k in range(1,8):
            z=q**k
            check(H.subs(x,z)/z**m>=Q(1,3)); check(Q(1,2)*z**m<=z**m)
        eq(s.limit(H/x**m,x,0),Q(1,3))
check_r31_c12()

print(f'第三十一批另通过 {checks-before_round31} 项；三十一批累计 {checks} 项数学回归和客观题键检查。')

# 第三十二批：新增数学回归，包括阈值、等号、正负定向及边界。
before_round32=checks

# 第三十二批：检查椭圆焦距、弧长权的消去、保留弧的临界和质量矩。
def qa106_elliptic_wire():
    X,Y,A,C=s.symbols('r32wX r32wY r32wA r32wC',real=True)
    B2=A*A-C*C
    eq(s.expand((A*X-C)**2+B2*(1-X*X)-(A-C*X)**2),0)
    eq(s.expand((A*X+C)**2+B2*(1-X*X)-(A+C*X)**2),0)
    eq(A*A*(1-X*X)+B2*X*X,(A-C*X)*(A+C*X))
    t,Z=s.symbols('r32wt r32wZ',real=True)
    eq(s.integrate(A*s.cos(t),(t,-Z,Z)),2*A*s.sin(Z))
    eq(s.integrate(s.sin(t),(t,-Z,Z)),0)
    eq(s.integrate(1,(t,-Z,Z)),2*Z)
    for a,c in [(5,3),(5,4),(13,5),(10,1),(29,21)]:
        for x in [Q(-1),Q(-3,5),Q(0),Q(5,8),Q(1)]:
            tau=(a-c*x)/(a+c*x)
            eq(a*(1-tau)/(c*(1+tau)),x)
            check(Q(a-c,a+c)<=tau<=Q(a+c,a-c))
        eq(Q(a-c,a+c)*Q(a+c,a-c),1)
qa106_elliptic_wire()

# Round 32 chapter 8: exact tests of tangent branches, sharp cases and projections.
def qa106_ch8():
    from itertools import product
    V=s.Matrix
    Q0=s.Rational
    # Historical octahedron cases retired in R37 after replacing 8-TK011.
    # 8-JS003: verify tangent point membership and offset multiplicities.
    rr,RR=Q0(1),Q0(2)
    for m,want in [(Q0(1,3),4),(Q0(1,2),3),(Q0(3,4),4),(Q0(1),4)]:
        n=V([m,0,s.sqrt(1-m*m)])
        offsets=[]
        for delta,eps in product([-1,1],repeat=2):
            X=V([delta*RR,0,0])+eps*rr*n
            f=abs(X[0])-RR
            eq(f*f+X[2]*X[2],rr*rr)
            n0=V([delta*f/rr,0,X[2]/rr])
            check(n0==eps*n)
            offsets.append(s.simplify(X.dot(n)))
        eq(len(set(offsets)),want)
        eq(offsets.count(0),2 if m==Q0(1,2) else 0)
    m=Q0(1,2); z0=s.sqrt(3)/2
    for a,h,n in [(2,0,2),(2,2/s.sqrt(3),1),(2,2,0),(1,1,0)]:
        q=-z0*h/(m*a)
        eq(2 if abs(q)<1 else int(bool(abs(q)==1)),n)
    # 8-PD010: sampled valid equal-edge realizations and full factor identity.
    u,w,k=s.symbols('qa106_tripod_u qa106_tripod_w qa106_tripod_k',real=True)
    eq((u*u+w*w-2*k*u*w)-2*u*u*(1-k),(w-u)*(w-(2*k-1)*u))
    for mu in [Q0(-1,4),Q0(0),Q0(1,2),Q0(2,3),Q0(4,5)]:
        ns=s.solve((w-1)*(w-(2*mu-1)),w)
        eq(sum(int(bool(z>0)) for z in ns),2 if mu>Q0(1,2) else 1)
        for z in ns:
            if z>0:
                eq(1+z*z-2*mu*z,2*(1-mu))
    # 8-XZ005: the exact slope-to-area and ellipse-center identities for both branches.
    x,y,a,b,h=s.symbols('qa106_par_x qa106_par_y qa106_par_a qa106_par_b qa106_par_h')
    eq((x-a/2)**2+2*(y-b/4)**2-(a*a/4+b*b/8-h),x*x+2*y*y-a*x-b*y+h)
    eq(V([1,0,a]).cross(V([0,1,b])).dot(V([1,0,a]).cross(V([0,1,b]))),1+a*a+b*b)
    for delta,want in [(0,4),(Q0(1,8),4),(Q0(1,4),4),(Q0(1,2),2),(Q0(3,4),0)]:
        sols=set()
        a2=8*(delta+Q0(1,2)); b2=8-a2
        if a2>=0 and b2>=0:
            for sign1,sign2 in product([-1,1],repeat=2):
                a0,b0=sign1*s.sqrt(a2),sign2*s.sqrt(b2)
                eq(a0*a0+b0*b0,8)
                eq(a0*a0/4+b0*b0/8-Q0(3,2),delta)
                sols.add((a0,b0))
        eq(len(sols),want)
    # 8-PD011: predicted lifts, collapsed vs permitted shadows, and 2-view ambiguity.
    z=s.symbols('qa106_shadow_z')
    eq(s.Matrix([[1,0,0],[0,0,1]]).rank(),2)
    check(s.Matrix([[1,0,0],[0,0,1]]).nullspace()[0]==V([0,1,0]))
    d=V([1,1,2])
    check(s.Matrix([[-1,1,0],[-2,0,1]]).nullspace()[0]==d/2)
    for slope,shift in [(1,0),(-2,1),(2,-1),(3,0)]:
        za=slope*z+shift
        U=V([1,z,za])
        check(U[:2]==[1,z])
        eq(s.diff(U[2],z),slope)
        check(slope!=0)
    # 8-XZ011: cylinder-radius discriminants and independent local tangent vectors.
    t=s.symbols('qa106_cyl_t',real=True)
    for d,b in [(3,2),(4,1),(5,2)]:
        X,Y=d+b*s.cos(t),b*s.sin(t)
        eq(s.trigsimp(X*X+Y*Y),d*d+b*b+2*d*b*s.cos(t))
        Z=2*s.sqrt(d*b)*s.sin(t/2)
        eq(s.trigsimp(Z*Z+X*X+Y*Y,method='fu'),(d+b)**2)
        u=V([X,Y,Z]).diff(t).subs(t,0)
        v=V([X,Y,-Z]).diff(t).subs(t,0)
        eq(abs(u.dot(v))/(s.sqrt(u.dot(u))*s.sqrt(v.dot(v))),Q0(d-b,d+b))
        for R,k in [(Q0(d-b,2),0),(d-b,1),(d,2),(d+b,1),(d+b+1,0)]:
            w=Q0(R*R-d*d-b*b,2*d*b)
            equals=0 if abs(w)>1 else 1 if abs(w)==1 else 2
            eq(equals,k)
    # Additional explanation regressions.
    eq(V([1,-s.sqrt(3)]).dot(V([3,s.sqrt(3)])),0)
    w=s.symbols('qa106_ratio_w')
    eq((25*(1-w)**2-16*(1+w*w)).expand(),9*w*w-50*w+9)
    eq((z-Q0(1,2))**2+(y-x/2)**2-(1+x*x)/4,z*(z-1)+y*(y-x))
    eq(V([0,2,0]).cross(V([-1,0,2])).dot(V([0,2,0]).cross(V([-1,0,2]))),20)
    th=s.symbols('qa106_hinge_angle',real=True)
    P=V([0,3,0]); W=V([3,4*s.cos(th),4*s.sin(th)])
    eq(s.trigsimp((P-W).dot(P-W)),34-24*s.cos(th))
    c=V([0,w,1])-V([-z,0,0])
    check(c==V([z,w,1]))
    byid={row[0]:row for row in bank if len(row)==8}
    for ident,key in [('8-PD010','正确。'),('8-PD011','正确。'),('8-XZ005','A'),('8-XZ011','D')]:
        check(byid[ident][6]==key)
qa106_ch8()

def check_r32_c9():
    x,y,z,u,v,w,h,k,t,a,b,c,d,r,p,q,e,f,m,n=s.symbols('x y z u v w h k t a b c d r p q e f m n',real=True)
    Q=s.Rational
    # PD003: validate the two-column determinant and the sharp failure of collinear sampling.
    F=s.Matrix((u+a*x+b*y+c*x*y,v+d*x+e*y+f*x*y))
    Jac=F.jacobian((x,y))
    B=s.Matrix((a,d));C=s.Matrix((b,e));D=s.Matrix((c,f))
    eq(Jac.det(),s.Matrix.hstack(B,C).det()+x*s.Matrix.hstack(B,D).det()+y*s.Matrix.hstack(D,C).det())
    T=s.Matrix((x,(1+x)*y))
    eq(T.jacobian((x,y)).det(),1+x)
    for Y in (-Q(1,3),Q(1,4)):
        eq(T.jacobian((x,y)).det().subs({x:0,y:Y}),1)
    check(T.jacobian((x,y)).det().subs(x,Q(1,4))!=1)
    eq(s.diff(T[1],x,y),1)
    P0=s.Matrix(((1,0,0),(1,1,0),(1,0,1)))
    eq(P0.det(),1)
    # TK004: check all minimizing pieces and both gradient matches, plus jumps of second order.
    Phi=t+((a-t)**2+(b-t)**2)/2
    T0=(a+b-1)/2
    eq(s.diff(Phi,t).subs(t,T0),0)
    small=(a*a+b*b)/2; one=a-Q(1,2)
    tied=(a+b)/2-Q(1,4)+(a-b)**2/4
    eq(Phi.subs(t,T0),tied)
    eq((t+(a-t)**2/2).subs(t,a-1),one)
    for I,J,cut in ((small,tied,1-a),(one,tied,a-1)):
        eq((I-J).subs(b,cut),0)
        for V in (a,b): eq(s.diff(I-J,V).subs(b,cut),0)
        check(s.hessian(I,(a,b))!=s.hessian(J,(a,b)))
    # PD012: tests of two limiting examples and a genuinely nonconstant, invertible accretive map.
    H=s.Matrix((h,k))
    for F0,expected in ((s.Matrix((-y,x)),1),(s.Matrix((x,0)),0)):
        K=F0.jacobian((x,y))
        eq(K.det(),expected)
        check(s.simplify(H.dot(K*H)) in (0,h*h))
    F0=s.Matrix((x**3-y,x+y**3))
    K=F0.jacobian((x,y))
    eq(H.dot(K*H),3*x*x*h*h+3*y*y*k*k)
    eq(K.det(),1+9*x*x*y*y)
    HH=s.Matrix((-k,h))
    eq(H.dot(HH),0);eq(HH.dot(HH),H.dot(H))
    # JS003: envelope parameter and derivative, plus explicit rational points verifying both sides.
    k0=h-2*r*d+d*d
    W=d*d+k0*k0
    eq(s.diff(W,d),2*d-4*(r-d)*k0)
    eq(s.diff(W,d,2),2+4*k0+8*(r-d)**2)
    eq(k0.subs(d,2*r-d),k0)
    eq(r*r-(r-d)**2,d*(2*r-d))
    eq((u-v)**2+(h-u*u+v*v)**2,((u-v)**2+(h-(u-v)*(u+v))**2))
    for U,V in ((3,Q(5,2)),(-3,-Q(5,2))):
        eq(U**2-V**2,Q(11,4))
        eq((U-V)**2+(1-U**2+V**2)**2,(Q(1,2))**2+Q(7,4)**2)
    # XZ016: nontrivial double rescaling, derivatives of simple roots, and real branch counts.
    poly=y**3-x*y+x*x
    eq(poly.subs(y,x*w)/x**2,x*w**3-w+1)
    eq(poly.subs({x:r*r,y:r*w},simultaneous=True)/r**3,w**3-w+r)
    C=x*w**3-w+1
    eq((-s.diff(C,x)/s.diff(C,w)).subs({x:0,w:1}),1)
    D=w**3-w+r
    for ss in (-1,1):
        eq(D.subs({w:ss,r:0}),0)
        eq((-s.diff(D,r)/s.diff(D,w)).subs({w:ss,r:0}),-Q(1,2))
    eq(s.Poly(poly,y).discriminant(),4*x**3-27*x**4)
    check(s.Poly(poly.subs(x,Q(1,100)),y).discriminant()>0)
    check(s.Poly(poly.subs(x,-Q(1,100)),y).discriminant()<0)
    # TK002: verify inverse response and weighted Hessian reducing exactly to J.
    pos=s.symbols('pos',positive=True)
    g1=pos/(pos-1)
    eq(1/s.diff(pos-s.log(pos),pos),g1)
    eq(s.diff(g1,pos)*g1,-pos/(pos-1)**3)
    S=s.exp(x)+y*y
    V=s.Matrix((s.diff(S,x),s.diff(S,y)))
    M=s.hessian(S,(x,y))-V*V.T/(pos-1)**2
    eq(M.det(),2*s.exp(x)*(1-(s.exp(x)+2*y*y)/(pos-1)**2))
    J=(pos-1)**2-pos+s.log(pos)
    eq(s.diff(J,pos),(2*pos-1)*(pos-1)/pos)
    C=(pos-1)**2-2*(pos-s.log(pos))
    eq(s.diff(C,pos),2*(pos-1)**2/pos)
    eq(C.subs(pos,1),-2)
    # Existing exercises: independently verify both observed values and supplemental examples.
    for X,Y,gx,gy,T0 in ((0,0,1,2,3),(1,0,2,1,-3),(0,1,1,-1,0)):
        eq(gx*(3*Y-1)+gy*(-3*X+2),T0)
    eq(s.Matrix(((1,2,0),(2,1,1),(-1,1,1))).det(),-6)
    d1=-(p*p+q*q)/4;d2=1-p*p/8-q*q/2
    eq(d1-d2,(2*q*q-p*p-8)/8)
    eq(x*x+y*y-(p*x+q*y+d1),(x-p/2)**2+(y-q/2)**2)
    eq(2*x*x+y*y/2+1-(p*x+q*y+d2),2*(x-p/4)**2+(y-q)**2/2)
    U=s.sqrt(x*x+y*y+1)
    W=s.integrate(t,(t,1,u))
    for var in (x,y):eq(s.diff(W.subs(u,U),var),U*s.diff(U,var))
    test=(x*s.diff(x*x+y*y,x)+y*s.diff(x*x+y*y,y))
    eq(test,2*(x*x+y*y))
    eq((x*(-1)-y).subs({x:3,y:4})/25,-Q(7,25))
    eq((x*(-x/y)-y).subs({x:3,y:4})/25,-Q(1,4))
    eq(s.diff((x*x+y*y)**3,x,2).subs({x:0,y:0}),0)
    eq(s.diff((x*x+y*y)**3,x,y).subs({x:0,y:0}),0)
    F=s.exp(t)+s.exp(-t)-2
    eq(F,(s.exp(t/2)-s.exp(-t/2))**2)
    eq(s.limit(s.log(2+s.exp(-u)),u,s.oo),s.log(2))
    expr=s.exp(-u)-1+u
    eq(s.integrate((u-t)*s.exp(-t),(t,0,u)),expr)
    eq(s.limit(expr/u**2,u,0),Q(1,2))
    ef=x*x+y*y
    eq(s.diff(ef,x).subs(x,0),0);eq(s.diff(ef,x).subs(x,1),2)
    eq(s.diff(ef,y).subs(y,0),0);eq(s.diff(ef,y).subs(y,1),2)
    objective={(l[0]+'-'+l[1]+'001' if len(l)==7 else l[0]):l[-2] for l in bank}
    for i,key in (('9-PD003','错误。'),('9-PD012','正确。'),('9-XZ016','B'),('9-XZ023','A'),('9-PD008','错误。')):
        check(objective[i]==key)
check_r32_c9()

def ga106_ch10():
    from collections import defaultdict
    x,y,u,v,t,r,p,q,h,a,b,theta=s.symbols('x y u v t r p q h a b theta',real=True)
    m=s.symbols('m',positive=True)
    e=s.symbols('e',positive=True)

    # XZ006: area-normalized ray map and landmarks.
    eq(8*s.integrate(s.sec(theta)**2/2,(theta,0,s.pi/4)),4)
    eq(s.pi/4*s.integrate(s.sec(theta)**2,(theta,0,s.atan(Q(1,2)))),s.pi/8)
    eq(s.pi/4*s.integrate(s.sec(theta)**2,(theta,0,s.pi/4)),s.pi/4)
    R=x;yangle=(s.pi/4)*y/x
    eq(R*s.Matrix([R,yangle]).jacobian([x,y]).det(),s.pi/4)

    # JS015: exact side length model, convexity, corner split.
    antider=(s.sec(theta)*s.tan(theta)+s.log(s.sec(theta)+s.tan(theta)))/2
    eq(s.diff(antider,theta),s.sec(theta)**3)
    eq((antider.subs(theta,s.pi/4)-antider.subs(theta,0))/3,(s.sqrt(2)+s.log(1+s.sqrt(2)))/6)
    P=s.exp(2*t)*u*u;Qv=s.exp(-2*t)*v*v
    eq(s.diff(s.sqrt(P+Qv),t,2),(P*P+6*P*Qv+Qv*Qv)/(P+Qv)**Q(3,2))

    # PD014: matching triples of projection multisets, independent area check.
    T1=[s.Matrix(A) for A in [(0,1),(1,2),(2,0)]]
    T2=[s.Matrix(A) for A in [(0,2),(1,0),(2,1)]]
    area=lambda S:abs(s.Matrix.hstack(S[1]-S[0],S[2]-S[0]).det())/2
    eq(area(T1),Q(3,2));eq(area(T2),Q(3,2))
    for n in [s.Matrix([1,0]),s.Matrix([0,1]),s.Matrix([1,1])]:
        check(sorted(n.dot(Y) for Y in T1)==sorted(n.dot(Y) for Y in T2))
    check(set(map(tuple,T1))!=set(map(tuple,T2)))

    # TK015: original radial integrals, null-height threshold, next term.
    hh=s.symbols('hh',positive=True)
    g=hh*r/(hh**2+r*r)**Q(3,2)
    I=1-hh/s.sqrt(hh*hh+1)
    O=hh/s.sqrt(hh*hh+1)-hh/s.sqrt(hh*hh+4)
    eq(s.integrate(g,(r,0,1)),I);eq(s.integrate(g,(r,1,2)),O)
    eq(s.limit(I/O,hh,s.oo),Q(1,3))
    eq(s.limit(hh*hh*(I/O-Q(1,3)),hh,s.oo),1)
    check(s.limit(I/O,hh,0,dir='+')==s.oo)

    # TK018: original simplex moments and complete first finite-size correction.
    for mm in (1,2,3,4):
        triangle=lambda i,j:s.factorial(i)*s.factorial(j)/s.factorial(i+j+2)
        A=triangle(mm-1,mm-1)
        B=triangle(2*mm-1,mm-1)
        C=triangle(2*mm-1,2*mm-1)
        eq(C*A/(B*B),s.factorial(3*mm)**2/(s.factorial(2*mm)*s.factorial(4*mm)))
        eq(s.prod(Q(2*mm+i,3*mm+i) for i in range(1,mm+1)),C*A/(B*B))
    eq(s.limit((1-(1/e+Q(1,2))*s.log(1+e))/e**2,e,0,dir='+'),-Q(1,12))
    eq((2*Q(1,3)-Q(1,2)-Q(1,4))/12,-Q(1,144))
    eq(3**6/Q(2**2*4**4),Q(729,1024))

    # XZ017: trace determinant and selected angular inverse.
    Rot=s.Matrix([[s.cos(theta),-s.sin(theta)],[s.sin(theta),s.cos(theta)]])
    S=s.diag(1,1/m)
    Bmat=S*Rot*s.diag(1,m*m)*Rot.T*S
    eq(Bmat.det(),1)
    eq(s.trace(Bmat),2+(m-1/m)**2*s.sin(theta)**2)
    eq((2+s.sqrt(5))-1/(2+s.sqrt(5)),4)
    eq(4*s.atan(s.sqrt(2)-1),s.pi/2)
    eq(4*s.atan(1),s.pi)

    # Detailed proofs: exact representative substitutions and moments.
    eq((s.pi/4-s.pi/16)/16,3*s.pi/256)
    eq(s.integrate((x+1)-x,(x,0,1)),1)
    eq(s.integrate(x**3*(1-x)**2,(x,0,1)),Q(1,60))
    eq(s.integrate((y**4-y**5)/2,(y,0,1)),Q(1,60))
    eq(2*s.integrate(s.integrate(v*(1-u),(v,0,u)),(u,0,1)),Q(1,12))
    eq(s.integrate(r**5,(r,0,1))*s.integrate(s.sin(2*theta)**2/4,(theta,0,2*s.pi)),s.pi/24)
    eq(s.integrate(r**5,(r,0,1))*s.integrate(s.cos(2*theta)**2,(theta,0,2*s.pi)),s.pi/6)
    eq(2*s.integrate(s.integrate(x*y*(1-x-y),(y,0,1-x)),(x,0,1)),Q(1,60))
    eq(s.integrate(x*x-x/2,(x,Q(1,2),1)),Q(5,48))
    eq(s.integrate(x*(x*x-x/2),(x,Q(1,2),1)),Q(17,192))
    eq(s.integrate(s.integrate((x-y)**2,(x,0,1)),(y,0,1)),Q(1,6))

    ids={'10-XZ006','10-JS015','10-PD014','10-TK015','10-TK018','10-XZ017',
         '10-PD001','10-PD004','10-TK004','10-XZ009','10-JS010','10-ZM008','10-TK011','10-ZM011'}
    want={'10-XZ006':'A','10-PD014':'错误。','10-XZ017':'C','10-PD001':'正确。','10-PD004':'正确。','10-XZ009':'A'}
    rows={}
    cnt=defaultdict(int)
    for raw in bank:
        row=list(raw)
        if len(row)==7:
            c,k=row[:2]
            cnt[c,k]+=1
            row=[f'{c}-{k}{cnt[c,k]:03d}',*row]
        if len(row)==8:
            rows[row[0]]=row
    check(ids<=rows.keys())
    for i in ids:
        check(rows[i][7].count(r'\par')>=2)
    for i,key in want.items():
        check(rows[i][6]==key)

ga106_ch10()

# Round 32 Ch. 11 rigorous symbolic checks, direct sample integrations and exact original keys.
def ga106_verify_11(s,Q,eq,check,bank):
    x,y,z,t,u,v,a,b,c,d,e,f=s.symbols('x y z t u v a b c d e f',real=True)
    r,R,p,q=s.symbols('r R p q',positive=True); pi=s.pi
    fields={j[0]:j for j in bank if len(j)==8}
    xyz=(x,y,z); X=s.Matrix(xyz)
    div=lambda V:sum(s.diff(h,i) for h,i in zip(V,xyz))
    grad=lambda f0:s.Matrix([s.diff(f0,i) for i in xyz])
    curl=lambda V:s.Matrix([s.diff(V[2],y)-s.diff(V[1],z),s.diff(V[0],z)-s.diff(V[2],x),s.diff(V[1],x)-s.diff(V[0],y)])
    # PD012: Cartesian divergence identity for a polynomial with nonvanishing mixed terms.
    F=s.Matrix([x*y+z*z,x*x-y*z,y*y+2*x*z])
    lhs=div(F)**2+curl(F).dot(curl(F))-sum(s.diff(v0,i)**2 for v0 in F for i in xyz)
    G=div(F)*F-F.jacobian(X)*F
    eq(lhs,div(G))
    F=s.Matrix([-y,x,0])
    eq(F.dot(X),0)
    eq(div(F)**2+curl(F).dot(curl(F))-sum(s.diff(v0,i)**2 for v0 in F for i in xyz),2)
    eq((div(F)*F-F.jacobian(X)*F).dot(X),x*x+y*y)
    eq(2*pi*s.integrate(1-z*z,(z,-1,1)),8*pi/3)
    # ZM011: take a nonhomogeneous harmonic sample so the monotonicity is strict.
    U=x+x*x-y*y; E=grad(U)
    eq(div(E),0)
    V=X*E.dot(E)-2*X.dot(E)*E
    eq(div(V),E.dot(E))
    sph=s.Matrix([r*s.sin(t)*s.cos(v),r*s.sin(t)*s.sin(v),r*s.cos(t)])
    up=U.subs(dict(zip(xyz,sph)),simultaneous=True)
    hh=s.integrate(s.integrate(s.expand(up**2*r*r*s.sin(t)),(v,0,2*pi)),(t,0,pi))
    dd=s.integrate(s.integrate(s.expand(up*s.diff(up,r)*r*r*s.sin(t)),(v,0,2*pi)),(t,0,pi))
    ee=s.integrate(s.integrate(s.expand(s.diff(up,r)**2*r*r*s.sin(t)),(v,0,2*pi)),(t,0,pi))
    eq(hh,4*pi*r**4/3+16*pi*r**6/15)
    eq(dd,4*pi*r**3/3+32*pi*r**5/15)
    eq(s.diff(r*dd/hh,r),2*r*(hh*ee-dd*dd)/(hh*hh))
    check(s.simplify(s.diff(r*dd/hh,r).subs(r,Q(1,2)))>0)
    # TK018: independently integrate the spherical density for interior, exterior, and tangent cases.
    def sphere_flux(a0):
        if not a0: return 2*pi
        # Put r = 1+a0^2-2*a0*z > 0 before the integration,
        # to avoid branch choices of CAS indefinite antiderivatives in z.
        density=(1-a0*a0+r)/(4*a0*r**Q(3,2))
        return 2*pi*s.integrate(density,(r,(a0-1)**2,1+a0*a0))
    eq(sphere_flux(Q(1,2)),2*pi*(1+1/s.sqrt(5)))
    eq(sphere_flux(2),2*pi*(-1+2/s.sqrt(5)))
    eq(sphere_flux(-1),2*pi*(1-1/s.sqrt(2)))
    eq(sphere_flux(0),2*pi)
    eq(sphere_flux(1),s.sqrt(2)*pi)
    eq(2*pi*(-1+1/s.sqrt(2))-2*pi*(1+1/s.sqrt(2)),-4*pi)
    # TK013: derive the loop expression from the parameter differentiation, not a copied primitive.
    xx=t-a*s.sin(t); yy=1-a*s.cos(t)
    integr=(1+a-yy)*s.diff(xx,t)
    eq(s.integrate(integr,(t,-pi,pi)),pi*a*(2-a))
    def lformula(a0,k): return -2*a0*((1-a0/2)*k+(1-a0)*s.sin(k)-(a0/4)*s.sin(2*k))
    eq(s.integrate(integr,(t,-b,b)),-lformula(a,b))
    eq(xx.subs({a:pi/2,t:pi/2}),0)
    check(s.simplify(lformula(pi/2,pi/2)).evalf()>0)
    eq(s.integrate(integr.subs(a,2),(t,-pi,pi)),0)
    # XZ004: measure the actual chord and the exact degeneracies if one reading drops.
    F=s.Matrix([a*x+b*y+c,b*x-a*y+d])
    chord=F.subs({x:1-t,y:t},simultaneous=True)
    val1=s.integrate(F[0].subs(y,0),(x,-1,1))
    val2=s.integrate(F[1].subs(x,0),(y,-1,1))
    val3=s.integrate(chord.dot(s.Matrix([-1,1])),(t,0,1))
    val4=s.integrate(chord.dot(s.Matrix([1,1])),(t,0,1))
    for A0,B0 in zip((val1,val2,val3,val4),(2*c,2*d,-a-c+d,b+c+d)): eq(A0,B0)
    rows=s.Matrix([val1,val2,val3,val4]).jacobian([a,b,c,d])
    check(rows.det()!=0)
    check(all(rows.copy().extract([j for j in range(4) if j!=i],range(4)).rank()==3 for i in range(4)))
    # XZ010: exact cross/dot for an independently chosen twist and direct angular/ radial checks.
    twist=a*u+b*v; rho=R+u
    surface=s.Matrix([rho*s.cos(twist),rho*s.sin(twist),v])
    azimuth=s.Matrix([-s.sin(twist),s.cos(twist),0])
    cross=surface.diff(v).cross(surface.diff(u))
    eq(s.trigsimp(cross.dot(azimuth)),1)
    eq(s.trigsimp(cross.dot(azimuth/rho)),1/rho)
    eq(s.integrate(2/(3+t*t),(t,-s.oo,s.oo)),2*pi/s.sqrt(3))
    eq(2*pi*s.integrate(r/s.sqrt(4-r*r),(r,0,1)),2*pi*(2-s.sqrt(3)))
    eq(s.limit(2*pi*(R-s.sqrt(R*R-1)),R,1,dir='+'),2*pi)
    # M checks: projections, same-radius mixed work, path interpolation, and folded parameter parity.
    eq((X+s.Matrix([-y,x,0])).dot(X),x*x+y*y+z*z)
    eq(s.integrate(2*x*s.sqrt(1-x*x),(x,0,1)),Q(2,3))
    eq(s.integrate(2/(9+t*t),(t,-s.oo,s.oo)),2*pi/3)
    eq(s.limit((t*s.sqrt(4+9*t*t))/t,t,0),2)
    eq(1+s.integrate(a,(t,0,1)),1+a)
    folded=s.Matrix([u*u,v,u*u+v])
    cross=folded.diff(u).cross(folded.diff(v))
    for j in range(3): eq(cross[j].subs(u,-u),-cross[j])
    P,Q0=x,-y
    eq(s.diff(P,x)+s.diff(Q0,y),0); eq(s.diff(Q0,x)-s.diff(P,y),0)
    for key,value in {'11-PD012':'正确。','11-XZ004':'D','11-XZ010':'C','11-PD003':'正确。','11-PD004':'错误。','11-PD006':'正确。','11-XZ005':'A','11-XZ011':'A'}.items():
        check(fields[key][6]==value)
ga106_verify_11(s,Q,eq,check,bank)

def check_r32_c12():
    import math
    import mpmath as mp
    x,t=s.symbols('ga106c12x ga106c12t',real=True)
    ids={rr[0]:rr for r in bank for rr in ([f'{r[0]}-{r[1]}001']+r if len(r)==7 else r,)}
    check(len(ids)==len(bank)==500)
    for rid,key in {'12-PD015':'正确。','12-XZ017':'C'}.items():
        check(ids[rid][3]=='H' and ids[rid][6]==key)
    for rid in ('12-JS011','12-TK015','12-ZM014','12-ZM016'):
        check(ids[rid][1]=='12' and ids[rid][3]=='H')
    for a,b in ((.4,1.1),(.9,1.9),(1.4,2.3),(1.7,1.7)):
        def wl(z):return max(0.,min(2*a,a+b-z))
        for tt in (0.,b-a,.9,2.7,math.pi):
            raw=math.fsum(math.sin(n*a)*math.sin(n*b)*math.cos(n*tt)/(n*n) for n in range(1,15001))
            direct=math.pi*(wl(tt)+wl(2*math.pi-tt))/4-a*b/2
            check(abs(raw-direct)<1/15000)
    for N in (1,2,4,7,10):
        for j in range(N+1):
            K=(N+1)*s.binomial(N,j)*t**j*(1-t)**(N-j); mu=Q(j+1,N+2)
            eq(s.integrate(K,(t,0,1)),1); eq(s.integrate(t*K,(t,0,1)),mu)
            eq(s.integrate((t-mu)**2*K,(t,0,1)),s.integrate(t*(1-t)*K,(t,0,1))/(N+2))
    for N in (25,100,300):
        for j in (0,1,N//2,N-1,N):
            b=Q((j+1)*(j+2),(N+2)*(N+3)); check(abs(b-Q(j,N)**2)<Q(4,N))
    with mp.workdps(50):
        for N,M in ((3,2),(5,4),(12,3),(30,12)):
            def SN(k):return mp.fsum((-1)**(n-1)/mp.mpf(n) for n in range(1,k+1))
            B=mp.fsum(math.comb(M,j)*SN(N+j) for j in range(M+1))/2**M
            I=mp.quad(lambda u:u**N*(1-u)**M/(1+u),[0,1])/2**M
            check(abs(abs(mp.log(2)-B)-I)<mp.mpf('1e-45'))
        for N,M in ((300,600),(500,500),(600,300)):
            L=N+M; ss=mp.mpf(N)/L
            upper=mp.exp((mp.log(mp.beta(N+1,M+1))-M*mp.log(2))/L)
            ref=2**(ss-1)*ss**ss*(1-ss)**(1-ss)
            check(abs(upper-ref)<mp.mpf('.008') and abs(upper*2**(-mp.mpf(1)/L)-ref)<mp.mpf('.008'))
    S=s.symbols('ga106c12S',positive=True)
    eq(s.diff((S-1)*s.log(2)+S*s.log(S)+(1-S)*s.log(1-S),S).subs(S,Q(1,3)),0)
    for n in range(2,14):
        I=sum((-1)**j*s.binomial(n,j)/Q(j-1) for j in range(2,n+1))
        eq(I,n*sum(Q(1,j) for j in range(1,n))-(n-1))
    for n in (60,120,220):
        aa=Q(3,2); I=sum((-1)**j*s.binomial(n,j)/(j-aa) for j in range(2,n+1))
        check(0<4*math.sqrt(math.pi)/3-float(I/n**aa)<.3)
    for c,A,B in ((0.,(2.,1.),(1.,-.5)),(3.,(4.,-1.),(1.,3.))):
        angles=(2*math.pi/12,4*math.pi/12)
        L=[c+sum(aa*math.cos(n*z)+bb*math.sin(n*z) for aa,bb,z in zip(A,B,angles)) for n in range(1,121)]
        D=c*c+sum(v*v for v in A+B)/2
        check(abs(math.fsum(L)/len(L)-c)<1e-12)
        check(abs(math.fsum(v*v for v in L)/len(L)-D)<1e-12)
    for i in range(5):
        for j in range(i+1,12):
            eq(sum(n+1 for n in range(i,j)),Q(j*(j+1)-i*(i+1),2))
            check(sum(n+1 for n in range(i,j))<Q((i+1)**2+(j+1)**2,2))
    for J in (20,100,1000):
        check(Q(47,100)<Q(J*(J+1),2*(1+(J+1)**2))<Q(1,2))
    for k in range(1,6):
        eq(sum(Q(1,j)-Q(1,j)+Q(1,j*(j+1)) for j in range(1,k))+Q(1,k),1)
        eq(-sum(Q(1,j*(j+1)) for j in range(1,k))+Q(1,k),-1+Q(2,k))
    for L in range(1,9):
        eq(Q(1,L)-sum(Q(1,L*L) for j in range(L)),0)
        eq(Q(1,2)+Q(1,2)*sum(Q(1,L)**2 for _ in range(L)),Q(1,2)+Q(1,2*L))
    eq(s.series(-s.log(s.sin(x)/x),x,0,6).removeO(),x*x/6+x**4/180)
    for lam,bound in ((.4,0.),(.5,0.),(.7,2*math.log(1.4)+1/.7-2),(1.5,2*math.log(2)-1)):
        M=1200; N=int(lam*M)
        val=math.fsum(2/j-M/(j*j) for j in range(M//2+1,min(M,N)+1))
        check(abs(val-bound)<.002)
check_r32_c12()

print(f'第三十二批另通过 {checks-before_round32} 项；三十二批累计 {checks} 项数学回归和客观题键检查。')

# 第三十三批：五道盲审后改题的独立回归。
before_round33=checks
# R33: independently recompute the five questions revised after the blind audit.
def qa107_revisions():
    x,y,u,v,a,L,T=s.symbols('qa107x qa107y qa107u qa107v qa107a qa107L qa107T',real=True)
    z=s.Matrix([x+L*v*x*y,y+L*u*x*y])
    eq(s.det(z.jacobian([x,y])),1+L*(u*x+v*y))
    eq(s.det(z.jacobian([x,y])).subs({x:-v,y:u}),1)
    eq(s.diff(z[0],x,y),L*v)
    eq(s.diff(z[1],x,y),L*u)
    for m in (1,2,3,7):
        f=(1+a*x/m)**m
        eq((1+a*x/m)*s.diff(f,x),a*f)
        row=[f.expand().coeff(x,k) for k in range(m+2)]
        for k in range(m+1):
            eq((k+1)*row[k+1],a*(1-Q(k,m))*row[k])
        check(row[m]>0 if a.is_positive else row[m].subs(a,1)>0)
    for beta in (Q(1,3),Q(1),Q(2),Q(7,3)):
        for k in range(8):
            check(((k+1/beta)/(k+1)<1)==(beta>1))
    eq(s.limit((s.cos(x)**2-1)/x**2,x,0),-1)
    for p0 in (Q(1,4),Q(1,2),Q(3,4)):
        eq(4*s.integrate(u**(2-p0),(u,0,1)),4/(3-p0))
        for n in (400,1200):
            avg=4*sum(float(Q(k,n)**(-p0)*Q(2*k+1,2*n)**2) for k in range(1,n+1))/n
            check(abs(avg-float(4/(3-p0)))<.022)
    lo=(1-T)**2/2
    hi=T*T/2
    eq(1+hi-lo,Q(1,2)+T)
    eq(lo+hi-(hi-lo)**2,Q(1,4))
    for m in (1,2,5,9):
        for theta in (Q(0),Q(1,4),Q(1,2),Q(4,5),Q(1)):
            p0=lo.subs(T,theta);p2=hi.subs(T,theta)
            dist=[p0,1-p0-p2,p2]
            vals=[(i+j+k,dist[k]/m**2) for i in range(m) for j in range(m) for k in range(3)]
            mu=sum(t*w for t,w in vals)
            eq(mu,m-Q(1,2)+theta)
            eq(sum(w*(t-mu)**2 for t,w in vals),Q(2*m*m+1,12))
    for alpha,power in ((Q(1),Q(1)),(Q(1,2),Q(2)),(Q(2),Q(1,2))):
        eq(alpha*power,1)
        for k in (1,2,5):
            eq(2**(k-1)*(2**(-alpha*k))**power,Q(1,2))
    r=next(r for r in bank if r[0]=='10-XZ016')
    check(r[-1].count(r'\par')>=2 and r[6]=='B')
qa107_revisions()

print(f'第三十三批另通过 {checks-before_round33} 项；三十三批累计 {checks} 项数学回归和客观题键检查。')

# R34: independent computations for the released revision.
before_round34=checks
def round34():
    X,T,A,B=s.symbols('qa108x qa108t qa108a qa108b',real=True)
    g=X*(1-X)**2/(1+X)
    a=(s.sqrt(17)-3)/4
    eq(s.diff(g,X),(1-X)*(1-3*X-2*X**2)/(1+X)**2)
    eq(s.diff(g,X).subs(X,a),0)
    eq(g.subs(X,0),0)
    eq(g.subs(X,1),0)
    check(g.subs(X,a).evalf()>g.subs(X,(s.sqrt(17)-1)/8).evalf())
    eq((1-(T/2+X)**2)*(1-(T/2-X)**2),(1-T**2/4)**2-2*(1+T**2/4)*X**2+X**4)
    for v in (Q(-2),Q(-5,4),Q(0),Q(1,2),Q(2)):
        z=1-abs(v)/2
        eq(((1-(v/2)**2)**2)**Q(3,2),(1-v*v/4)**3)
        for w in (z/4,z/2,z):
            p0,q0=v/2+w,v/2-w
            exact=(1-p0**2)*(1-q0**2)
            eq(exact,(1-v*v/4)**2-2*(1+v*v/4)*w**2+w**4)
            check((exact<(1-v*v/4)**2)==(w!=0))
    # Compute the exact remainder by integrating the polynomial in t=1−x.
    for n in range(1,14):
        w=s.Poly(s.expand((1-T)**n*(1+n*T)),T)
        rem=sum(v/Q(j+1)**2 for (j,),v in w.terms())
        eq(rem,2*sum(Q(1,k) for k in range(1,n+2))/(n+2)-Q(n,(n+2)**2))
    P=(A**2+B**2)/2-(A**3+B**3)/3
    eq(P.subs(B,1-A),Q(1,6))
    for m in (1,2,4,8):
        eq((Q(m*m-1,6)+P.subs({A:Q(3,7),B:Q(4,7)}))/m,Q(m,6))
    d={r[0]:r for r in bank}
    for ident,key in [('9-XZ007','D'),('9-XZ014','C'),('12-XZ015','A'),
                      ('10-XZ021','C'),('12-XZ012','C'),('10-XZ016','B'),('12-XZ017','C')]:
        r=d[ident]
        check(r[6]==key and r[5].count(r'\opts')==1)
    check('临界截尾量' in d['12-TK007'][4] and d['12-TK007'][6]=='$(1,2)$。')
    check('二阶连续可微' in d['11-ZM020'][5])
    check(r'只有 $\varphi(\pi)\ne0$' in d['12-JS016'][7])
round34()
print(f'第三十四批另通过 {checks-before_round34} 项；三十四批累计 {checks} 项数学回归和客观题键检查。')

# R35: independent checks of rebuilt problems and newly clarified boundary cases.
before_round35=checks
def round35():
    x,y,alpha,t=s.symbols('qa109x qa109y qa109a qa109t',real=True)
    g=s.Function('g');h=s.Function('h')
    f=y*g(x/y)+h(y)
    QH=s.hessian(f,(x,y))
    eq(QH.det(),s.Subs(s.diff(g(t),t,2),t,x/y)*s.diff(h(y),y,2)/y)
    F=x*x/(2*y)+y**3/6
    eq(s.hessian(F,(x,y)).det(),1)
    eq(s.diff(F,y).subs({x:2,y:2}),Q(3,2))
    for a,b in [(2,-1),(-2,-1),(0,1),(Q(1,2),Q(2,3))]:
        Y=s.sqrt(2*b+a*a);X=a*Y
        eq(s.diff(F,x).subs({x:X,y:Y}),a)
        eq(s.diff(F,y).subs({x:X,y:Y}),b)
    HH=s.exp(t)*(s.exp(t)-1)
    ss=s.series(t*s.exp(alpha*t)-HH,t,0,4).removeO().expand()
    eq(ss.coeff(t,2),alpha-Q(3,2))
    eq(ss.coeff(t,3).subs(alpha,Q(3,2)),Q(-1,24))
    eq(s.diff(HH,t).subs(t,0),1)
    for N in range(1,9):
        P=sum(int(s.ceiling(s.sqrt(k)))*t**(k-1) for k in range(1,N*N+1))
        eq(((1-t)*P+N*t**(N*N)).expand(),sum(t**(k*k) for k in range(N)))
        eq(P.subs(t,1),Q(N*(N+1)*(4*N-1),6))
    for n in (2,3,4,5):
        ev=Q(n+1,12)*2*s.integrate(t**n,(t,0,1))
        eq(ev,Q(1,6))
    # Distinguish the two L1 and two L2 possibilities after a1,a2 are identified.
    eq(s.integrate(Q(1,4)-t*t,(t,0,Q(1,2)))+s.integrate(t*t-Q(1,4),(t,Q(1,2),1)),Q(1,4))
    eq(s.integrate((t*t-Q(1,3))**2,(t,0,1)),Q(4,45))
    for A,R in [(-1,1),(1,1),(2,1),(4,1)]:
        f=1+A*(1-t*t)+R*t**3
        for t0 in (Q(1,4),Q(1,2),Q(3,4)):
            check(f.subs(t,t0)<max(f.subs(t,0),f.subs(t,1)))
    d={r[0]:r for r in bank}
    for ident,key in [('9-XZ006','D'),('9-XZ022','C'),('10-XZ013','A'),('10-XZ010','D'),('12-XZ014','D')]:
        check(d[ident][6]==key and d[ident][5].count(r'\opts')==1)
    check('完整截线' in d['10-PD014'][5] and '峰位' in d['10-PD014'][7])
    check('黎曼和' in d['12-TK010'][7] and r'c\downarrow0' in d['12-TK010'][5])
round35()
print(f'第三十五批另通过 {checks-before_round35} 项；三十五批累计 {checks} 项数学回归和客观题键检查。')

# R36: derive sample answers by exact arithmetic from the definitions, not the book formulas.
before_round36=checks
def round36():
    from fractions import Fraction as F
    def value(a,t):
        pos=t%1
        visited={}
        digits=[]
        while pos not in visited:
            visited[pos]=len(digits)
            digits.append(min(pos,1-pos))
            pos=3*pos%1
        k=visited[pos]
        return (sum(a**i*d for i,d in enumerate(digits[:k]))
                +sum(a**i*digits[i] for i in range(k,len(digits)))/(1-a**(len(digits)-k)))
    x0=F(1,4)
    for a in (F(1,9),F(1,4),F(1,3),F(2,5),F(2,3),F(13,14)):
        for m in range(23):
            h=F(1,4*3**m)
            observed=(value(a,x0+h)-value(a,x0))/h
            eq(observed,1/(1+3*a)+(-3*a)**m*(1/(1-a)-1/(1+3*a)))
            if a==F(1,3):
                eq(observed,F(3,2) if m%2==0 else -F(1,2))
    x,y,u,v,a,t=s.symbols('qa110x qa110y qa110u qa110v qa110a qa110t',real=True)
    G=(u+v-1)**2+a*u*v+u-v
    H=s.hessian(G,(u,v))
    eq(H.det(),-a*(a+4))
    eq((G.subs(a,4).subs({u:F(1,2)-3*v})-G.subs({a:4,u:F(1,2),v:0})).expand(),-8*v*v)
    eq(G.subs({a:-4,u:t,v:t}).expand(),1-4*t)
    e=s.symbols('qa110e',positive=True)
    eq(2*s.integrate((1-t/e)/e,(t,0,e)),1)
    for m in (1,2,3,4,5):
        eq(s.integrate(t**(m-1)*s.diff((t*t-1)**m,t,m-1),(t,-1,1)),
           -s.factorial(m-1)*s.integrate((1-t*t)**m,(t,-1,1)))
    eq(2*s.integrate(t*t-t**4,(t,-1,1))**2,F(32,225))
    for m in range(2,12):
        P=sum((-1)**j*s.binomial(m,2*j)*x**(m-2*j)*y**(2*j) for j in range(m//2+1))
        eq(s.diff(P,x,2)+s.diff(P,y,2),0)
        eq(P.subs(y,0),x**m)
    R=9*t*(1-t)/(1+15*t)
    eq(R.subs(t,(1-t)/(1+15*t)),R)
    eq(F(9,25)-R,9*(5*t-1)**2/(25*(1+15*t)))
    for sign in (-1,1):
        b=s.symbols('qa110b')
        d=s.symbols('qa110d',real=True)
        tau=2+b*d
        coeff=(1-tau*s.cos(2*d)+s.cos(4*d))/(-s.sin(4*d)/4)
        eq(s.limit(coeff,d,0,dir='+' if sign>0 else '-'),b)
    assert_key={r[0]:r[6] for r in bank}
    for k,w in {'9-XZ004':'B','9-XZ005':'B','9-XZ006':'D','9-XZ013':'B',
                '9-XZ019':'A','9-XZ020':'B','11-XZ018':'B'}.items():
        check(assert_key[k]==w)
    rows={r[0]:r for r in bank}
    check('折线级数' in rows['12-TK013'][4] and '$3/2$' in rows['12-TK013'][6])
    check('二阶偏导数矩阵' in rows['9-JS016'][7] and '一半' in rows['9-JS016'][7])
    check('圆心为 $(x_0,y_0,0)$' in rows['11-PD015'][7])
round36()
print(f'第三十六批另通过 {checks-before_round36} 项；三十六批累计 {checks} 项数学回归和客观题键检查。')

# R37: checks of the new tangent-sphere mechanism, nontrivial option variants and limits.
before_round37=checks
def round37():
    from itertools import combinations
    from collections import Counter
    import math
    t,u,v,h,q=s.symbols('r37t r37u r37v r37h r37q',real=True)
    A,B,C,d=s.symbols('r37A r37B r37C r37d',real=True)
    explicit=t**6+t**4-2*C*t**3+(1-2*B)*t**2-2*A*t+d
    for x,y in combinations(map(Q,[-3,-2,-1,0,1,2,3]),2):
        eqs=[obj.subs(t,j) for j in (x,y) for obj in (explicit,s.diff(explicit,t))]
        sols=s.solve(eqs,(A,B,C,d))
        check(len(sols)==4)
        P=(t-x)**2*(t-y)**2*(t*t+2*(x+y)*t+1+3*(x+y)**2-2*x*y)
        eq(explicit.subs(sols),P)
        eq(sols[C],(x+y)*(1+2*(x+y)**2-3*x*y))
        R2=(x-sols[A])**2+(x*x-sols[B])**2+(x**3-sols[C])**2
        check(R2>0)
        check(s.diff(P,t,2).subs(t,x)>0 and s.diff(P,t,2).subs(t,y)>0)
    B0=(1+2*h*h+3*h**4)/2
    eq((t*t-h*h)**2*(t*t+1+2*h*h),(t**6+t**4+(1-2*B0)*t*t+(1+2*h*h)*h**4))
    eq(6*B0-2,(1+3*h*h)**2)
    eq(explicit.subs({A:0,B:Q(1,2),C:0,d:0}),t**4*(1+t*t))
    for c in (Q(0),Q(1,5),Q(2,3),Q(4,5)):
        S=s.sqrt(3*(1-c*c))
        x=(S+c)/2;y=(S-3*c)/(2*s.sqrt(3))
        eq(x*x+y*y,1)
        eq(x*(x+s.sqrt(3)*y)/2,(3-4*c*c)/4)
        check(S>c)
    for n,p,r in [(2,.5,.25),(5,.5,.5),(20,.6,.7),(100,.3,.3)]:
        a=(-1)**n*n**(-p)
        actual=a*math.exp((-1)**n*n**(-r))-a
        check(actual>0)
        check(math.exp(-1)*n**(-p-r)<actual<math.exp(1)*n**(-p-r))
    written={row[0]:row for row in bank if len(row)==8}
    keys={'8-XZ008':'C','8-XZ011':'D','8-XZ014':'D','8-XZ016':'D','9-XZ008':'B','9-XZ011':'C','9-XZ015':'A',
          '9-XZ016':'B','9-XZ019':'A','9-XZ021':'D','10-XZ013':'A','10-XZ016':'B',
          '11-XZ008':'D','11-XZ013':'A','11-XZ018':'B','12-XZ004':'A','12-XZ007':'A',
          '12-XZ012':'C','12-XZ018':'D'}
    for k,key in keys.items():
        check(written[k][6]==key and written[k][5].count(r'\opts')==1)
    check('二重零点' in written['8-TK011'][7] and r'\sqrt{6b-2}' in written['8-TK011'][6])
    check('对整个参数范围' in written['9-XZ008'][5])
    check('跨越' in written['12-XZ018'][7])
    for n,k,z in [(3,Q(1,3),Q(1,90)),(1,Q(1,6),Q(1,36)),
                  (2,Q(1,4),Q(1,60)),(4,Q(5,12),Q(1,126))]:
        eq(2*k*s.integrate(t**n,(t,0,1)),Q(1,6))
        eq(k*s.integrate(t**n*(t+2-t),(t,0,1)),Q(1,6))
        eq(2*k*s.integrate(t**n*(1-t)**2,(t,0,1)),z)
    check(r'\cos^2(\lambda u)' in written['12-XZ012'][7])
    check('以原点为中心' in written['11-TK003'][5])
    for param,n in [(Q(-4),0),(Q(0),4),(Q(1),8),(Q(7),8),(Q(8),4),(Q(9),0)]:
        obs=(Q(5)+param/2,Q(4)-param/2,param/2)
        count=0 if min(obs)<0 else 2**sum(1 for amount in obs if amount>0)
        check(count==n)
        eq(obs[0]+obs[1],9)
        eq(obs[1]+obs[2],4)
        eq(obs[0]+obs[2],5+param)


    check(Counter(row[2] for row in written.values())=={'TK':95,'XZ':95,'PD':95,'JS':95,'ZM':95})
round37()
print(f'第三十七批另通过 {checks-before_round37} 项；三十七批累计 {checks} 项数学回归和客观题键检查。')
