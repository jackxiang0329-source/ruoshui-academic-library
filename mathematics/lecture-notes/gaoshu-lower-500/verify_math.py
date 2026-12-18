"""Independent symbolic and numerical regressions for the first 25 examples."""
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

