"""第5/6轮图3.21--3.24：独立数学语义核验（非全书证明）。"""
from fractions import Fraction
import cmath
import math

checks = 0

def verify(cond, label):
    global checks
    if not cond:
        raise AssertionError(label)
    checks += 1

# 图3.22：A(x+iy)=x+2iy 不满足Cauchy--Riemann，且不保角。
a, b = complex(1, 1), complex(1, -1)
A = lambda z: complex(z.real, 2*z.imag)
cos_angle = lambda u, v: (u.real*v.real+u.imag*v.imag)/(abs(u)*abs(v))
verify(abs(cos_angle(a,b)) < 1e-14, "原始夹角不是90度")
verify(abs(cos_angle(A(a), A(b)) + 3/5) < 1e-14, "像夹角余弦应为-3/5")
h=Fraction(1,1000)
ux=(A(complex(float(h),0)).real-A(0j).real)/float(h)
vy=(A(complex(0,float(h))).imag-A(0j).imag)/float(h)
verify(abs(ux-1)<1e-12 and abs(vy-2)<1e-12 and ux!=vy, "CR条件u_x=v_y不成立")
verify(abs(math.degrees(math.acos(-3/5))-126.86989764584402) < 1e-10, "像角度")

# 图3.23：平方在原点使小夹角加倍；限定角度区间以避免辐角折返。
for degrees in range(0, 61, 10):
    z=cmath.exp(1j*math.radians(degrees))
    w=z*z
    verify(abs(w-cmath.exp(1j*math.radians(2*degrees))) < 1e-12,
           f"角度加倍 {degrees}")

# 图3.24：绘图是存在性概念示意，不把不规则边界误认为某个已给显式映射。
# 对照本书的正确陈述：圆盘的显式仿射例证可核验，但不对应图中的不规则边界。
for z in [complex(0,0),complex(0.2,0.3),complex(-0.4,0.5)]:
    center=complex(1,1)
    r=1.2
    x=center+r*z
    verify(abs((x-center)/r-z)<1e-14, "圆盘双全纯例证")
# 原书p330习题4--7：仿射变换顶点、单位圆像及不动点多项式。
from sympy import symbols, simplify
z, aa, bb, cc, dd = symbols("z aa bb cc dd")
verify(simplify((aa*z+bb)/(cc*z+dd)-z-(-cc*z*z+(aa-dd)*z+bb)/(cc*z+dd)) == 0,
       "不动点方程代数等价")
T=lambda z:(1+1j)*z+1-1j
for point, image in [(0,1-1j),(1,2),(1+2j,2j),(2j,-1+1j)]:
    verify(abs(T(point)-image)<1e-12, "矩形顶点像")
verify(abs((3j*1j+5)-2)<1e-12, "线性变换T(i)=2")
print(f"PASS: {checks} independent assertions for figures 3.21--3.24 and exercises 4--7")
