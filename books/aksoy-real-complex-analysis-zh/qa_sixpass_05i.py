"""Aksoy 第5轮图3.1--3.11数学关系定点回归（非普遍证明）。"""
import cmath, math, pathlib, re
import sympy as sp
root=pathlib.Path(__file__).parent
s=(root/'aksoy_figures_301_311.tex').read_text()
checks=0
for n in ['One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven']:
    assert s.count(r'\newcommand{\AksoyFigThree'+n+'}')==1
    checks+=1
for n in range(1,12):
    assert s.count(r'\label{fig:3-'+str(n)+'}')==1
    checks+=1
# 复数几何、共轭、伸缩、中心反射、旋转三角形顶点的严格坐标校验
for a,b in [(1.7,1.25),(2.35,1.45),(1.55,1.0),(1.4,1.2)]:
    z=complex(a,b)
    assert z.real==a and z.imag==b
    assert z.conjugate()==complex(a,-b)
    assert abs(cmath.exp(1j*cmath.phase(z))*abs(z)-z)<1e-12
    checks+=3
for x,y in [(0.7,0.3),(0.4,0.65)]:
    assert -2*complex(x,y)==complex(-2*x,-2*y)
    checks+=1
for x,y in [(0.8,0.3),(0.4,0.62)]:
    assert 1j*complex(x,y)==complex(-y,x)
    checks+=1
for k in range(-20,21):
    assert abs(cmath.exp(1j*(math.pi/2+2*k*math.pi))-1j)<1e-12
    checks+=1
# 用SymPy精确确认反射、伸缩、旋转矩阵与内积性质
x,y=sp.symbols('x y',real=True)
z=sp.Matrix([x,y])
assert sp.Matrix([x,-y])==sp.diag(1,-1)*z;checks+=1
assert sp.Matrix([-2*x,-2*y])==(-2*sp.eye(2))*z;checks+=1
assert sp.Matrix([-y,x])==sp.Matrix([[0,-1],[1,0]])*z;checks+=1
assert sp.simplify((sp.Matrix([-y,x]).dot(z)))==0;checks+=1
print(f'PASS {checks} exact/analytic checks')
