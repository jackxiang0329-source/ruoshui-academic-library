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

