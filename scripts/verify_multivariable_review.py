#!/usr/bin/env python3
"""Exact local calculations for the 2026-11-18 review; not proof certification."""
import json
from pathlib import Path
import sys
import sympy as s

results = []


def check(name, expression):
    residual = s.simplify(expression)
    assert residual == 0, (name, residual)
    results.append({'check': name, 'residual': str(residual), 'status': 'passed'})


x, y, z = s.symbols('x y z', nonzero=True, real=True)
u, v = s.symbols('u v', real=True)
Z = s.Function('Z')(u, v)


def operator(expr, coordinate, first, second):
    return s.diff(expr, coordinate) + first*s.diff(expr, u) + second*s.diff(expr, v)


# Arbitrary C2 function Z: compare full transformed operators, including first-order terms.
Dx = lambda e: operator(e, x, 1, -1/x**2)
Dy = lambda e: operator(e, y, 1, -1/y**2)
uv = (x+y)*(1/x+1/y)
check('Pei 6.2.14 full PDE transform',
      x**2*Dx(Dx(Z))-(x**2+y**2)*Dx(Dy(Z))+y**2*Dy(Dy(Z))
      -uv*(uv-4)*s.diff(Z,u,v)-2*(1/x+1/y)*s.diff(Z,v))

yp = s.symbols('yp', positive=True)
Dx2 = lambda e: operator(e, x, 1, 1)
Dy2 = lambda e: operator(e, yp, -1/s.sqrt(yp), 1/s.sqrt(yp))
check('Pei 6.2.15 full PDE transform', Dx2(Dx2(Z))-yp*Dy2(Dy2(Z))-Dy2(Z)/2-4*s.diff(Z,u,v))

a = s.symbols('a', nonzero=True, real=True)
Dy3 = lambda e: operator(e,y,a,-a)
check('Pei 6.2.16 wave operator', a**2*Dx2(Dx2(Z))-Dy3(Dy3(Z))-4*a**2*s.diff(Z,u,v))

Dx4 = lambda e: operator(e,x,-y/x**2,y)
Dy4 = lambda e: operator(e,y,1/x,x)
check('Pei 6.2.19 Euler operator transform',
      x**2*Dx4(Dx4(Z))+2*x*y*Dx4(Dy4(Z))+y**2*Dy4(Dy4(Z))
      -4*(x*y)**2*s.diff(Z,v,2)-2*x*y*s.diff(Z,v))
check('Pei 6.2.19 removed linear term', x**2*s.diff(x+y,x,2)+2*x*y*s.diff(x+y,x,y)+y**2*s.diff(x+y,y,2))

t = s.symbols('t',real=True)
f,g,h = [s.Function(name)(t) for name in ('f','g','h')]
check('Pei 6.2.11 Wronskian identity', s.wronskian([f,g,h],t)-f**3*s.wronskian([1,g/f,h/f],t))

F = s.Function('F')(x,y)
check('Pei 6.2.18 logarithmic mixed derivative', s.diff(s.log(F),x,y)-(F*s.diff(F,x,y)-s.diff(F,x)*s.diff(F,y))/F**2)

G=3*x+2*y**2+z**3-6*x*y*z
point={x:1,y:1,z:1}
check('Pei 6.2.4 point on implicit surface',G.subs(point))
check('Pei 6.2.4 z_x at P',(-s.diff(G,x)/s.diff(G,z)).subs(point)+1)
check('Pei 6.2.4 y_x at P',(-s.diff(G,x)/s.diff(G,y)).subs(point)+s.Rational(3,2))

H=y**2+z+s.sin(y*z)-1
check('Pei 6.2.8 dependent-column derivative',(-s.diff(H,y)/s.diff(H,z)).subs({y:1,z:0})+1)

expr=x*y*z*s.exp(x+y+z)
for p,q,r in ((0,0,0),(1,0,0),(0,2,0),(2,1,3)):
    check(f'Pei 6.2.3 derivative orders {p},{q},{r}',s.diff(expr,x,p,y,q,z,r)-(x+p)*(y+q)*(z+r)*s.exp(x+y+z))

q=s.symbols('q', positive=True)
check('Essence 777 first iterated limit',s.limit(s.limit(x*x/(x*x+y*y),y,0),x,0)-1)
check('Essence 777 second iterated limit',s.limit(s.limit(x*x/(x*x+y*y),x,0),y,0))
check('Essence 787 curved path',s.limit((x*(-x+x*x)/(x-x+x*x))*(s.sqrt(1+x-x+x*x)+1),x,0)+2)

output={'scope':'18 exact local calculations; no global proof or OCR certification',
        'checks':results,'count':len(results),'status':'passed'}
assert len(results)==18
text=json.dumps(output,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:
    Path(sys.argv[1]).write_text(text,encoding='utf-8')
print(text,end='')
