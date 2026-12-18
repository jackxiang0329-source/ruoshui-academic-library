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
