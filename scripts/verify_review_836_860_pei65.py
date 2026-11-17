#!/usr/bin/env python3
"""Exact local calculations; universal claims still require the written proofs."""
import json,sys
from pathlib import Path
import sympy as s
checks=[]
def check(name,residual):
 value=s.simplify(residual)
 assert value==0,(name,value)
 checks.append({'check':name,'residual':str(value),'status':'passed'})
x,y,z,u,v,a,b,c,t=s.symbols('x y z u v a b c t',real=True)
# A generic twice differentiable function, with exact differential operators.
F=s.Function('F')(u,v)
yy=s.symbols('yy',positive=True)
Dx=lambda q:s.diff(q,u)+s.diff(q,v)
Dy=lambda q:s.diff(q,yy)+(-s.diff(q,u)+s.diff(q,v))/s.sqrt(yy)
check('838 transformed PDE',Dx(Dx(F))-yy*Dy(Dy(F))-Dy(F)/2-4*s.diff(F,u,v))
w=s.symbols('w');G=s.Function('G')(u,v,w)
check('839 xx',(s.diff(G,u,2)-2*s.diff(G,u,w)+s.diff(G,w,2))-(s.diff(s.diff(G,u)-s.diff(G,w),u)-s.diff(s.diff(G,u)-s.diff(G,w),w)))
check('839 yz',-s.diff(-s.diff(G,u)+s.diff(G,v),v)+s.diff(-s.diff(G,u)+s.diff(G,v),w)-(s.diff(G,u,v)-s.diff(G,v,2)+s.diff(G,v,w)-s.diff(G,u,w)))
for m,n in [(1,0),(0,1),(1,1),(3,2),(0,4)]:
 k=m+n;check(f'836 derivative {m},{n}',s.diff(s.log(a*x+b*y),x,m,y,n)-(-1)**(k-1)*s.factorial(k-1)*a**m*b**n/(a*x+b*y)**k)
C=s.Matrix([1,t,t*t]);M=s.Matrix.hstack(C.subs(t,x),C.subs(t,y),C.subs(t,z));det=M.det()
check('837 determinant derivatives', (s.diff(det,y)-s.diff(det,z)-s.diff(det,x)).subs({x:0,y:1,z:0}))
for val in (s.Matrix([[x,-y],[y,x]])*s.Matrix([[x,y],[-y,x]])-(x*x+y*y)*s.eye(2)):
 check('841 inverse matrix entry',val)
H=3*x+2*y*y+z**3-6*x*y*z;at={x:1,y:1,z:1}
check('851 branch z',(-s.diff(H,x)/s.diff(H,z)).subs(at)+1)
check('851 branch y',(-s.diff(H,x)/s.diff(H,y)).subs(at)+s.Rational(3,2))
phi=s.Function('phi');Z=x*y*phi(s.sin(y/x))
check('840 Euler identity',x*s.diff(Z,x)+y*s.diff(Z,y)-2*Z)
f=s.Function('f');S=x-y;T=x*y*y
expr=x*f(S,T)
expected=-s.Derivative(f(u,v),u)+4*x*y*s.Derivative(f(u,v),v)-x*s.Derivative(f(u,v),(u,2))+(2*x*x*y-x*y*y)*s.Derivative(f(u,v),u,v)+2*x*x*y**3*s.Derivative(f(u,v),(v,2))
Dxx=lambda q:s.diff(q,x)+s.diff(q,u)+y*y*s.diff(q,v)
Dyy=lambda q:s.diff(q,y)-s.diff(q,u)+2*x*y*s.diff(q,v)
check('850 mixed derivative',Dyy(Dxx(x*f(u,v)))-expected)
P=s.exp(x)*s.cos(y)
check('852 nondegenerate periodic gradient',s.hessian(P,(x,y)).det()+s.exp(2*x))
U,V=s.symbols('U V');D=9*U**2*V**2-x*y
ux=(-3*V**3-x)/D;vx=(3*U**2+y*V)/D
check('854 first implicit equation',3*U*U*ux+x*vx+V)
check('854 second implicit equation',y*ux+3*V*V*vx-1)
p,q,A,B,C=s.symbols('p q A B C');den=a*p+b*q
qp=s.Matrix([b*c*q/den,-b*c*p/den]);HH=s.Matrix([[A,B],[B,C]])
check('855 implicit second derivative',(qp.T*HH*qp)[0]/den-b*b*c*c*(q*q*A-2*p*q*B+p*p*C)/den**3)
ht=t**3/2-t**5/4
check('857 derivative',s.diff(ht,t)-t*t*(6-5*t*t)/4)
check('857 local extreme',ht.subs(t,s.sqrt(s.Rational(6,5)))-s.Rational(6,25)*s.sqrt(s.Rational(6,5)))
check('858 boundary counterexample k=1',(y**3+z*x).subs({x:0,y:1,z:0})-1)
check('859 equality constraint',b*c/(a*b+a*c+b*c)+a*c/(a*b+a*c+b*c)+a*b/(a*b+a*c+b*c)-1)
check('860 global sum of squares',x*x+y*y+(x*y-1)**2-1-(x-y)**2-x*x*y*y)
aa,bb=s.symbols('aa bb',positive=True)
grad=s.Matrix([-s.sqrt(2)/aa,-s.sqrt(2)/bb]);normal=s.Matrix([-bb,-aa])/s.sqrt(aa*aa+bb*bb)
check('6.5.2 inward derivative',grad.dot(normal)-s.sqrt(2*(aa*aa+bb*bb))/(aa*bb))
check('6.5.2 unit normal',normal.dot(normal)-1)
for sign in [1,-1]:
 check(f'6.5.5 extremum {sign}',3*sign/s.sqrt(3)-sign*s.sqrt(3))
# Fixed direction second derivative and variable-field correction.
J=x*x*y+s.exp(z);L=s.Matrix([a,b,c]);hess=s.hessian(J,(x,y,z))
check('6.5.3 line derivative',s.diff(J.subs({x:x+t*a,y:y+t*b,z:z+t*c}),t,2).subs(t,0)-(L.T*hess*L)[0])
check('6.5.3 variable-field warning', (s.cos(x)*s.diff(s.sin(x),x)).subs(x,0)-1)
check('body example 6.5.2 quotient',s.limit(a*a*b/(t*t*a**4+b*b),t,0)-a*a/b)
check('body example 6.5.2 parabola', (x*x*y/(x**4+y*y)).subs(y,x*x)-s.Rational(1,2))
report={'scope':'Exact local calculations, not proof certification','status':'passed','count':len(checks),'checks':checks}
output=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(output)
print(output,end='')
