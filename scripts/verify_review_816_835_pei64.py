#!/usr/bin/env python3
"""Local exact calculations for the implicit-function review batch."""
from pathlib import Path
import sys,json
import sympy as s

checks=[]
def verify(name,expr):
    value=s.simplify(expr)
    assert value==0,(name,value)
    checks.append({'check':name,'residual':str(value),'status':'passed'})

x,y,z,u,v,w,a,b,c,d,e,f=s.symbols('x y z u v w a b c d e f',real=True)
xp=s.symbols('xp',positive=True)
zz=xp**(xp**y)
verify('819 derivative x',s.diff(zz,xp)-zz*xp**(y-1)*(1+y*s.log(xp)))
verify('819 derivative y',s.diff(zz,y)-zz*xp**y*s.log(xp)**2)
rr,tt=s.symbols('rr tt',real=True)
F=s.Function('F')(u,v)
Dr=lambda q:s.diff(q,rr)+s.diff(q,u)+s.cos(tt)*s.diff(q,v)
Dt=lambda q:s.diff(q,tt)-rr*s.sin(tt)*s.diff(q,v)
verify('820 mixed derivative',Dt(Dr(F))+s.sin(tt)*(s.diff(F,v)+rr*s.diff(F,u,v)+rr*s.cos(tt)*s.diff(F,v,2)))
S=x*y
D=z*z-S
zx=y*z/D;zy=x*z/D
result=z*(z**4-2*x*y*z*z-x*x*y*y)/D**3
verify('826 implicit mixed derivative',s.diff(zx,y)+s.diff(zx,z)*zy-result)
q=s.symbols('q')
zp=z/(z*z-q)
verify('826 second derivative in product variable',s.diff(zp,q)+s.diff(zp,z)*zp+2*q*z/(z*z-q)**3)
W=s.Function('W')(u,v)
Dx=lambda q:s.diff(q,x)+2*x*s.diff(q,u)+2*y*s.diff(q,v)
Dy=lambda q:s.diff(q,y)-2*y*s.diff(q,u)+2*x*s.diff(q,v)
verify('832 harmonic quadratic composition',Dx(Dx(W))+Dy(Dy(W))-4*(x*x+y*y)*(s.diff(W,u,2)+s.diff(W,v,2)))
Y=lambda q:s.diff(q,y)-x/y**2*s.diff(q,u)
Z=y/x+W/x
verify('833 full PDE transform',y*Y(Y(Z))+2*Y(Z)-2/x-x/y**3*s.diff(W,u,2))
verify('835 degenerate Jacobian',s.Matrix([x,x*x]).jacobian([x,y]).det())

T=s.Matrix([(s.exp(x)+1)*s.sin(y),(s.exp(x)-1)*s.cos(y)])
verify('6.4.1 inverse-map determinant',T.jacobian([x,y]).det()+s.exp(x)*((s.exp(x)-1)*s.sin(y)**2+(s.exp(x)+1)*s.cos(y)**2))
FG=s.Matrix([u*y+v*x+w+x*x,u*v*w+x+y+1])
P={u:2,v:1,w:0,x:-1,y:0}
J=-FG.jacobian([x,y]).subs(P).inv()*FG.jacobian([u,v,w]).subs(P)
verify('6.4.2 implicit Jacobian',sum((J-s.Matrix([[0,-s.Rational(1,3),-1],[0,s.Rational(1,3),-1]])).applyfunc(lambda t:t*t)))
G=x*y+z*s.log(y)+s.exp(x*z)-1
P={x:0,y:1,z:1}
for var,val in ((x,2),(y,1),(z,0)):
    verify('6.4.10 partial '+str(var),s.diff(G,var).subs(P)-val)
verify('6.4.10 entire vertical fiber',G.subs({x:0,y:1}))
verify('6.4.10 no continuous branch through z=1',s.limit(s.log(1-x)/x,x,0)+1)

R=s.symbols('R',positive=True)
angles=s.symbols('t1:4',real=True)
for n in (2,3,4):
    coords=[R*s.prod(s.sin(angles[i]) for i in range(j))*s.cos(angles[j]) for j in range(n-1)]
    coords.append(R*s.prod(s.sin(angles[i]) for i in range(n-1)))
    determinant=s.Matrix(coords).jacobian([R,*angles[:n-1]]).det()
    verify(f'6.4.13 spherical determinant n={n}',s.trigsimp(determinant-R**(n-1)*s.prod(s.sin(angles[i])**(n-2-i) for i in range(n-2))))

Q=a*x*x+2*b*x*y+c*y*y+2*d*x+2*e*y+f
Delta=s.Matrix([[a,b,d],[b,c,e],[d,e,f]]).det()
A=a*x+b*y+d;B=b*x+c*y+e
verify('6.4.15 conic determinant identity',a*B*B-2*b*A*B+c*A*A-(a*c-b*b)*Q+Delta)
verify('6.4.15 quadratic reduction',B*B-c*Q-((b*b-a*c)*x*x+2*(b*e-c*d)*x+e*e-c*f))
U=x*s.log((x*x+y*y)/2)/2
V=y*s.atan(y/x)
point={x:1,y:1}
for name,expr,gradient,hessian in (
    ('u',U,[s.Rational(1,2),s.Rational(1,2)],s.Matrix([[1,0],[0,0]])),
    ('v',V,[-s.Rational(1,2),s.pi/4+s.Rational(1,2)],s.Matrix([[s.Rational(1,2),-s.Rational(1,2)],[-s.Rational(1,2),s.Rational(1,2)]]))):
    for i,var in enumerate((x,y)):verify('6.4.16 '+name+' first '+str(var),s.diff(expr,var).subs(point)-gradient[i])
    H=s.hessian(expr,(x,y)).subs(point)-hessian
    for i,j in ((0,0),(0,1),(1,1)):verify(f'6.4.16 {name} Hessian {i},{j}',H[i,j])
verify('6.4.16 corrected point cosine',s.cos(s.pi/4)-1/s.sqrt(2))
verify('6.4.16 corrected point sine',s.sin(s.pi/4)-1/s.sqrt(2))

r=s.sqrt(x*x+y*y)
radial=s.Matrix([(2-1/r)*x/r,(2-1/r)*y/r])
verify('6.4.18 radial counterexample determinant',radial.jacobian([x,y]).det()-(2-1/r)/r**3)
verify('6.4.18 missing outer boundary limit',s.limit(2-1/R,R,s.oo)-2)
values=s.Matrix([(x-y)/(x-z),(y-z)/(y-x),(z-x)/(z-y)])
verify('6.4.22 first group relation',s.prod(values)+1)
verify('6.4.22 first group determinant',values.jacobian([x,y,z]).det())
values=s.Matrix([x,y,z])/(1-x-y-z)
verify('6.4.22 second group determinant',values.jacobian([x,y,z]).det()-(1-x-y-z)**(-4))
aa=s.Matrix(2,3,s.symbols('a0:6'));bb=s.Matrix(3,2,s.symbols('b0:6'))
verify('6.4.24 Cauchy-Binet', (aa*bb).det()-sum(aa[:,[i,j]].det()*bb[[i,j],:].det() for i in range(3) for j in range(i+1,3)))

report={'scope':'Exact local calculations, not proof certification','status':'passed','count':len(checks),'checks':checks}
text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(text,encoding='utf-8')
print(text,end='')
