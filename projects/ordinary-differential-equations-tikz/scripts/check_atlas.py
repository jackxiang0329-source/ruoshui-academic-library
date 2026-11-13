#!/usr/bin/env python3
"""Check the figure inventory and verify plotted coordinates and solution identities."""
from fractions import Fraction as F
from math import exp, isclose, log, sqrt
from pathlib import Path
import re

project=Path(__file__).resolve().parents[1]
main=(project/"main.tex").read_text(encoding="utf-8")
names=re.findall(r"^\\AtlasFigure\{([^{}]+)\}",main,re.M)
assert [int(name[:3]) for name in names]==list(range(1,101))
assert [p.stem for p in sorted((project/"figures").glob("*.tex"))]==names
drawings={}
for n,name in enumerate(names,1):
    tex=(project/"figures"/f"{name}.tex").read_text(encoding="utf-8")
    assert tex.count(r"\begin{tikzpicture}")==tex.count(r"\end{tikzpicture}")==1
    assert r"\includegraphics" not in tex
    assert main.count("{"+name+"}")==2
    drawings[n]=tex

def plots(n):
    return [
        [(float(x),float(y)) for x,y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)",block)]
        for block in re.findall(r"plot coordinates \{(.*?)\};",drawings[n],re.S)
    ]

def verify_plot(n,index,xlim,ylim,f,width=5.42,height=2.4,tol=5e-5):
    series=plots(n)[index]
    assert len(series)>1
    for px,py in series:
        x=xlim[0]+(xlim[1]-xlim[0])*px/width
        target=height*(f(x)-ylim[0])/(ylim[1]-ylim[0])
        assert abs(py-target)<tol,(n,index,x,py,target)

field=plots(1)[:54]
assert len(field)==54
for (a,b),(c,d) in field:
    mid=-1.2+2.4*(a+c)/(2*5.42)
    slope=((d-b)*1.71/2.75)/((c-a)*2.4/5.42)
    assert abs(slope-mid)<2e-4
for j,c in enumerate((0,.6)):
    verify_plot(1,54+j,(-1.2,1.2),(-.25,1.46),lambda t:t*t/2+c,height=2.75)
for j,c in enumerate((.5,1,1.5)):
    verify_plot(2,j,(-.65,.90),(0,4),lambda t:c*exp(t))
    assert all(c*exp(t)>0 for t in (-1,0,1))
for j,a in enumerate((0,.5,1)):
    verify_plot(3,j,(0,1.75),(0,3.25),lambda t:max(t-a,0)**2,height=2.62)
    for dt in (-.25,0,.25,.75):
        y=max(dt,0)**2
        assert 2*max(dt,0)==2*sqrt(abs(y))
verify_plot(3,3,(0,1.75),(0,3.25),lambda t:0,height=2.62)
for j in (0,1):
    verify_plot(4,j,(-2,2),(-2.40,.86),lambda t:log(abs(t)),tol=7e-5)
for j,c in enumerate((1,-1,0)):
    verify_plot(5,j,(-1.15,1.15),(-2.1,2.1),lambda t:c*exp(t*t/2))
for y,sign in ((F(-1),-1),(F(1,2),1),(F(2),-1)):
    assert sign*y*(1-y)>0
assert all(y*(1-y)==0 for y in (0,1))
for j,y0 in enumerate((.2,.6,1.45),1):
    def solution(t):
        return exp(t)*y0/(1+y0*(exp(t)-1))
    verify_plot(7,j,(0,5),(0,1.58),solution,height=2.7)
    assert isclose(solution(0),y0)
    if j==1:
        assert isclose(solution(log(4)),.5)
        for t,sgn in ((1,1),(2,-1)):
            y=solution(t)
            assert sgn*(1-2*y)*y*(1-y)>0
verify_plot(8,0,(-.3,1.12),(0,7.65),lambda t:1/(1-t),tol=1e-4)
assert [1/(1-F(1)+F(1,k)) for k in (1,10,100,1000)]==[1,10,100,1000]
for t in (F(-3,5),0,F(3,5)):
    for y in (-sqrt(1-t*t),sqrt(1-t*t)):
        assert isclose(t*t+y*y,1) and isclose(2*t+2*y*(-t/y),0,abs_tol=1e-14)
verify_plot(10,0,(0,2),(0,2.17),lambda t:(1+3*exp(-2*t))/2)
for t in (0,.5,2):
    assert isclose(-3*exp(-2*t)+2*(1+3*exp(-2*t))/2,1)
for j,c in enumerate((0,1,2)):
    verify_plot(11,j,(0,3),(-1.15,2.27),lambda t:t-1+c/exp(t))
assert isclose((2/exp(1))-(1/exp(1)),exp(-1))
verify_plot(12,3,(0,4),(0,1.14),lambda t:max(0,1-exp(1-t)))
for t in (.8,1,1.2,3):
    y=max(0,1-exp(1-t))
    assert y>=0
    if t!=1:
        assert isclose(y+(exp(1-t) if t>1 else 0),int(t>1))
verify_plot(13,0,(0,4),(0,3.22),lambda t:1+2/exp(t))
verify_plot(13,1,(0,4),(0,3.22),lambda t:exp(t)/(2+exp(t)))
assert F(1,3)+F(2,3)==1
for j,c in enumerate((-1,0,1)):
    verify_plot(14,j,(.2,1.9),(-1.18,3.33),lambda t:t*log(t)+t*c)
for level,series in zip((.25,1,2),plots(15)):
    for px,py in series:
        t,y=(-1.83+3.66*p/3.62 for p in (px,py))
        assert abs(t*t+t*y+y*y-level)<5e-5
assert -(2+0)/(1+0)==-2
for j,c in enumerate((-1,0,1)):
    verify_plot(16,j,(-.5,2),(-1.82,1.82),lambda t:c/exp(t))
verify_plot(17,0,(0,2.5),(0,2.18),lambda t:2/exp(2*t))
verify_plot(17,1,(0,2.5),(0,2.18),lambda t:1-1/exp(2*t))
t=log(3)/2
assert isclose(2/exp(2*t),2/3) and isclose(1-1/exp(2*t),2/3)

# 018–023: exact initial data, Wronskians and characteristic roots.
from math import atan2, cos, pi, sin

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

assert det((1,0),(0,1))==1
assert det((1,1),(1,-1))==-2
for t in (0,.4,1.8):
    p,q=exp(-t)*cos(t),exp(-t)*sin(t)
    assert isclose(det((p,-p-q),(q,p-q)),exp(-2*t))
for idx,fun in enumerate((cos,sin,lambda t:cos(t)+sin(t))):
    verify_plot(18,idx,(0,2*pi),(-1.58,1.58),fun)
verify_plot(20,0,(0,4),(-.22,1.12),lambda t:exp(-2*t))
assert all(r*r+3*r+2==0 for r in (-1,-2))
assert 2-1==1 and -2+2==0
verify_plot(21,2,(0,3),(-1.15,2.13),lambda t:(2-exp(-t))*exp(-t))
for idx,eps in enumerate((.5,.2)):
    from math import expm1
    verify_plot(22,idx,(0,4),(0,.55),lambda t:exp(-t)*expm1(eps*t)/eps)
verify_plot(22,2,(0,4),(0,.55),lambda t:t*exp(-t))
r=-.5+2j
assert abs(r*r+r+17/4)<1e-14
verify_plot(23,2,(0,7),(-1.10,1.10),lambda t:exp(-t/2)*cos(2*t))
for k in range(5):
    assert isclose(abs(cos(2*k*pi/2)),1)

# 024–029: damped and forced solutions.
beta=sqrt(15)/4
for idx,fn in enumerate((
    lambda t:exp(-t/4)*(cos(beta*t)+sin(beta*t)/(4*beta)),
    lambda t:(1+t)*exp(-t),
    lambda t:(4*exp(-t/2)-exp(-2*t))/3,
)):
    assert fn(0)==1
    verify_plot(24,idx,(0,9),(-.56,1.10),fn)
assert F(1,4)**2+F(15,16)==1
assert all(r*r+F(5,2)*r+1==0 for r in (F(-1,2),F(-2)))
for k in range(21):
    t=k*pi/20
    y,v=cos(2*t),-2*sin(2*t)
    assert isclose((v*v+4*y*y)/2,2)
g=.32
w=sqrt(1-g*g)
def damped_state(t):
    e=exp(-g*t)
    return e*(cos(w*t)+g*sin(w*t)/w),-e*sin(w*t)/w
def E(t):
    y,v=damped_state(t)
    return (y*y+v*v)/2
verify_plot(26,0,(0,8),(0,.55),E)
verify_plot(26,1,(0,8),(0,.55),lambda t:2*g*damped_state(t)[1]**2)
for t in (.3,1,3,5):
    difference=(E(t+1e-5)-E(t-1e-5))/2e-5
    assert abs(difference+2*g*damped_state(t)[1]**2)<1e-9

# Apply the constant-coefficient operator to complex exponential terms.
assert (1/(1+2j)).real==.2 and (1/(1+2j)).imag==-.4
lam=-1+1j
assert lam*lam+2*lam+2==0
assert F(1,5)-F(1,5)==0 and F(2,5)-F(2,5)==0
verify_plot(27,2,(0,9),(-.54,.54),
            lambda t:(cos(t)+2*sin(t))/5-exp(-t)*(cos(t)+3*sin(t))/5)
verify_plot(28,2,(0,4*pi),(-6.58,6.58),lambda t:t*sin(t)/2,tol=8e-5)
for t in (.5,3,8):
    y=t*sin(t)/2
    ydd=cos(t)-t*sin(t)/2
    assert isclose(y+ydd,cos(t),abs_tol=1e-14)
verify_plot(29,2,(0,20*pi),(-4.95,4.95),
            lambda t:(cos(1.2*t)-cos(t))/(1-1.2**2),tol=9e-5)
assert abs(sin(.1*10*pi))<1e-14

# 030–034: complex frequency response, impulse kernel and a third-order basis.
def H(omega):
    return 1/complex(1-omega**2,.4*omega)

def amp(w):
    return abs(H(w))
peak=sqrt(.92)
assert amp(peak)>amp(1)
assert isclose(amp(1),2.5)
assert isclose(-atan2(H(1).imag,H(1).real),pi/2)
verify_plot(30,0,(0,2.20),(0,2.84),amp)
verify_plot(31,0,(0,3),(0,3.39),lambda w:-atan2(H(w).imag,H(w).real))
verify_plot(32,0,(0,2.25),(0,1.38),lambda w:.2*w*w*abs(H(w))**2)
assert isclose(.2*amp(1)**2,1.25)
for w in (.2,.5,.95,1.05,2):
    assert .2*w*w*amp(w)**2<1.25
assert isclose(cos(0)-cos(pi),2)
for t in (0,.25,2,pi):
    assert isclose((1-cos(t))+cos(t),1)
for idx in range(3):
    from math import factorial
    verify_plot(34,idx,(0,5),(0,1.12),lambda t:t**idx*exp(-t)/factorial(idx))
assert det((1,-1),(0,1))==1


# 035–040: components, matrix exponentials and semigroup.
from math import cosh, sinh, hypot


def matvec(matrix, vector):
    return tuple(sum(a*x for a,x in zip(row,vector)) for row in matrix)


def matmul(left,right):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*right)) for row in left)


def xy_at(px,py,xlim,ylim,width,height):
    return (xlim[0]+(xlim[1]-xlim[0])*px/width,
            ylim[0]+(ylim[1]-ylim[0])*py/height)


verify_plot(35,0,(0,2*pi),(-1.15,1.15),cos)
verify_plot(35,1,(0,2*pi),(-1.15,1.15),lambda t:cos(t+pi/2))
A=((-2,1),(1,-2))
for rate,mode in ((-1,(1,1)),(-3,(1,-1))):
    assert matvec(A,mode)==tuple(rate*x for x in mode)
assert tuple(x+y for x,y in zip((1,1),(1,-1)))==(2,0)
for j,sign in enumerate((1,-1)):
    verify_plot(36,j,(0,3),(0,2.14),lambda t:exp(-t)*(1+sign*exp(-2*t)))
N=((0,1),(0,0))
assert matmul(N,N)==((0,0),(0,0))
verify_plot(37,0,(0,4),(0,1.10),lambda t:t/exp(t))
verify_plot(37,1,(0,4),(0,1.10),lambda t:1/exp(t))
for k,(px,py) in enumerate(plots(38)[0]):
    x,y=xy_at(px,py,(-1.18,1.18),(-1.18,1.18),3.8,3.8)
    t=2*pi*k/180
    assert abs(hypot(x,y)-exp(-t/5))<9e-6
    assert abs(x*complex(cos(t),-sin(t))+y*complex(sin(t),cos(t))-exp(-t/5))<9e-6
S=((1,1),(0,1))
D=((-1,0),(0,-2))
assert matmul(matmul(S,D),((1,-1),(0,1)))==((-1,-1),(0,-2))
for px,py in plots(40)[0]:
    x,y=xy_at(px,py,(0,1.12),(0,1.14),3.7,3.77)
    assert abs(y-x*x)<9e-6
for rate in (-1,-2):
    assert isclose(exp(rate/2)**2,exp(rate))

# 041–046: column solutions, determinants, and state-transition composition.
for idx,series in enumerate(plots(41)):
    for px,py in series:
        x,y=xy_at(px,py,(0,2.06),(0,2.06),3.7,3.7)
        assert abs(x*x-y*y-(-1)**idx)<3e-5
assert matmul(((2,0),(0,3)),((F(1,2),0),(0,F(1,3))))==((1,0),(0,1))
for t,series in zip((0,.5,1),plots(43)):
    corners=[xy_at(px,py,(0,1.14),(0,1.14),3.7,3.7) for px,py in series]
    assert corners[0]==corners[-1]==(0,0)
    assert abs(det(corners[1],corners[3])-exp(-3*t))<1e-5

def transition(t,s):
    return ((exp((t*t-s*s)/2),0),(0,exp(s-t)))

for t,s,r in ((1.5,1.,1.25),(.5,0.,.25),(0.,1.,.7)):
    assert transition(t,t)==((1,0),(0,1))
    composed=matmul(transition(t,r),transition(r,s))
    for a,b in zip(composed,transition(t,s)):
        assert all(isclose(x,y) for x,y in zip(a,b))
assert isclose(transition(.5,0)[0][0],exp(1/8))
assert isclose(transition(1.5,1)[0][0],exp(5/8))
for j,s in enumerate((0,1)):
    verify_plot(44,j,(0,1.64),(0,4.0),lambda t:transition(t,s)[0][0])
B=((1,1),(0,1))
C=((1,0),(1,1))
for idx,(first,second) in enumerate(((B,C),(C,B))):
    initial=(1,1)
    states=[initial,matvec(first,initial),matvec(matmul(second,first),initial)]
    assert states[-1]==((2,3),(3,2))[idx]
    for (px,py),point in zip(plots(45)[idx],states):
        x,y=xy_at(px,py,(0,3.26),(0,3.26),3.72,3.72)
        assert abs(x-point[0])<5e-6 and abs(y-point[1])<5e-6
for j,s in enumerate((0,.5,1)):
    verify_plot(46,j,(0,1.36),(0,6.6),lambda t:exp(t*t)/exp(s*s))

# 047–051: forced response, transient amplification, and monodromy.
assert tuple(a+b for a,b in zip(matvec(((-1,0),(0,-2)),(1,1)),(1,2)))==(0,0)
for j in (1,2):
    verify_plot(47,j,(0,4),(0,1.15),lambda t:1-1/exp(j*t))
    verify_plot(48,j-1,(0,2),(0,1.12),lambda s:exp(j*s)/exp(2*j))
    m=1024
    area=sum(exp(j*(2*(k+.5)/m-2))*2/m for k in range(m))
    assert abs(area-(1-exp(-2*j))/j)<1e-6
    def pulse(t):
        if t<=1:
            return (1-exp(-j*t))/j
        return (exp(j)-1)*exp(-j*t)/j
    verify_plot(49,j,(0,4),(0,1.10),pulse)
    assert isclose(pulse(1),(exp(j)-1)*exp(-j)/j)
    for t in (.35,1.5,3):
        derivative=(pulse(t+1e-5)-pulse(t-1e-5))/2e-5
        assert abs(derivative+j*pulse(t)-int(t<1))<1e-9
verify_plot(50,0,(0,5),(0,1.69),lambda t:hypot(4*t,1)*exp(-t))
verify_plot(50,1,(0,5),(0,1.69),lambda t:4*t*exp(-t))
assert hypot(4,1)*exp(-1)>1 and hypot(120,1)*exp(-30)<1e-10
verify_plot(51,0,(0,3),(0,4.8),lambda t:exp(sin(2*pi*t)/(2*pi))/exp(t))
verify_plot(51,1,(0,3),(0,4.8),lambda t:exp(t/2))
for k in range(4):
    assert isclose(exp(-k+sin(2*pi*k)/(2*pi)),exp(-1)**k)
    assert isclose(exp(k/2),exp(.5)**k)


# 052–057: invariant orbit equations and orientation in the rendered coordinates.
def phase_coordinates(n,span,width):
    scale=width/span
    return [[(x/scale,y/scale) for x,y in series] for series in plots(n)]


def phase_arrows(n,span,width):
    scale=width/span
    pattern=r"\\draw\[[^\n]+Stealth\[length=1.65mm\]\}\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\)"
    return [tuple(float(x)/scale for x in values) for values in re.findall(pattern,drawings[n])]


def check_arrows(n,span,width,field,count=None):
    arrows=phase_arrows(n,span,width)
    assert arrows
    if count is not None:
        assert len(arrows)==count
    for x,y,u,v in arrows:
        fx,fy=field((x+u)/2,(y+v)/2)
        assert fx*(u-x)+fy*(v-y)>0,(n,x,y,u,v)


for n,sgn in ((52,-1),(53,1)):
    for j,series in enumerate(phase_coordinates(n,2.8,4.05)):
        c=(-.78,.78)[j%2]
        assert all(abs(y-c*x*x)<2e-5 for x,y in series)
    check_arrows(n,2.8,4.05,lambda x,y:(sgn*x,2*sgn*y),8)
for j,series in enumerate(phase_coordinates(54,2.8,4.05)):
    c=(-.43,.43)[j%2]
    assert all(abs(x*y-c)<2e-5 for x,y in series)
check_arrows(54,2.8,4.05,lambda x,y:(-x,y),8)
for r,series in zip((.55,1.1),phase_coordinates(55,2.8,4.12)):
    assert all(abs(hypot(x,y)-r)<1e-5 for x,y in series)
check_arrows(55,2.8,4.12,lambda x,y:(-y,x),3)
for k,(x,y) in enumerate(phase_coordinates(56,2.8,4.12)[0]):
    t=5*pi*k/300
    assert abs(hypot(x,y)-1.18*exp(-.17*t))<1e-5
    assert abs(x*sin(t)-y*cos(t))<1e-5
check_arrows(56,2.8,4.12,lambda x,y:(-.17*x-y,x-.17*y),3)
for trace,determinant,kind in ((-3,2,"node"),(3,2,"node"),(-2,4,"focus"),(2,4,"focus"),(0,1,"center"),(0,-1,"saddle")):
    disc=trace*trace-4*determinant
    assert (disc>0 and determinant>0)==(kind=="node")
    assert (determinant<0)==(kind=="saddle")
    assert (disc<0 and trace==0)==(kind=="center")

# 058–063: nullclines, spectra, invariant sets and inward normal components.
for x,y in phase_coordinates(58,2.74,5.0)[1]:
    assert abs(x-x**3-y)<2e-5
for x in (-1,0,1):
    assert (0,x-x**3)==(0,0)
check_arrows(58,2.74,5.0,lambda x,y:(y,x-x**3-y),4)
for a,roots in ((1,((-1+sqrt(5))/2,(-1-sqrt(5))/2)),
                (-2,((-1+1j*sqrt(7))/2,(-1-1j*sqrt(7))/2)),
                (-1,((-1+1j*sqrt(3))/2,(-1-1j*sqrt(3))/2))):
    assert all(abs(z*z+z-a)<1e-14 for z in roots)
assert all(abs(y-x*x)<2e-5 for x,y in phase_coordinates(60,2.48,4.10)[0])
for x0 in (-.2,.2):
    assert abs(x0/sqrt(1+2*x0*x0))<abs(x0)
    assert abs(x0/sqrt(1-2*x0*x0))>abs(x0)
for c,series in zip((0,.35,-.35),phase_coordinates(62,1.39,3.43)):
    assert all(abs(y-x*x-c*x**3)<2e-5 for x,y in series)
check_arrows(62,1.39,3.43,lambda x,y:(-x,-3*y+x*x),3)
for x,y,nx,ny in ((0,1,-1,0),(2,1,1,0),(1,0,0,-1),(1,2,0,1)):
    assert (1-x)*nx+(1-y)*ny==-1

# 064–068: Lyapunov descent, homoclinic energy, and attraction.
trajectory=phase_coordinates(64,2.8,4.08)[-1]
energy=[(x*x+y*y)/2 for x,y in trajectory]
assert abs(energy[0]-.5)<1e-5
assert all(b<=a+1e-5 for a,b in zip(energy,energy[1:]))
check_arrows(64,2.8,4.08,lambda x,y:(y,-x-.38*y),3)
check_arrows(65,2.8,4.10,lambda x,y:(0,-x),4)
for x in (-1,-.3,.3,1):
    assert -x!=0


def H(x,y):
    return y*y/2-x*x/2+x**4/4


for E,n,span,width in ((0,66,3.14,5.03),(-.2,68,3.16,5.04),(-.08,68,3.16,5.04),(0,68,3.16,5.04)):
    group=phase_coordinates(n,span,width)
    offset={-.2:0,-.08:4,0:8}[E] if n==68 else 0
    for series in group[offset:offset+4]:
        assert all(abs(H(x,y)-E)<2e-5 for x,y in series)
        if E<0:
            assert all(x*series[0][0]>0 for x,y in series)
check_arrows(66,3.14,5.03,lambda x,y:(y,x-x**3),2)
for series in phase_coordinates(67,2.86,4.97):
    x0,y0=series[0]
    for i,(x,y) in enumerate(series):
        t=4*i/90
        z=1+(1/(x0*x0)-1)*exp(-2*t)
        assert abs(x*x*z-1)<4e-5
        assert abs(y-y0*exp(-t))<1e-5
    assert x0*series[-1][0]>0 and abs(abs(series[-1][0])-1)<.002
check_arrows(67,2.86,4.97,lambda x,y:(x-x**3,-y),2)


# 069–076: radial exact solutions, return map and trapping.
T=2*pi
q=exp(-.32*T)
def radial(t,r0,coefficient):
    u0=1/(r0*r0)
    return sqrt(1/(1+(u0-1)*exp(-coefficient*t)))

for n,span,width,end,coeff,initials in (
    (69,3.16,4.60,4*pi,.32,(.42,1.46)),
    (71,2.86,4.50,2,-.32,(.84,1.12)),
    (72,3.24,4.75,T,.32,(1.48,)),
):
    curves=phase_coordinates(n,span,width)
    assert all(abs(hypot(x,y)-1)<1e-5 for x,y in curves[0])
    for series,r0 in zip(curves[1:],initials):
        for j,(x,y) in enumerate(series):
            t=end*j/(len(series)-1)
            r=radial(t,r0,coeff)
            assert abs(x-r*cos(t))<1e-5 and abs(y-r*sin(t))<1e-5
verify_plot(70,1,(0,13),(.29,1.53),lambda t:radial(t,.42,.32))
verify_plot(70,2,(0,13),(.29,1.53),lambda t:radial(t,1.46,.32))
assert radial(2,.84,-.32)<.84 and radial(2,1.12,-.32)>1.12
assert log(1/(1-1/(1.12**2)))/.32>2

P=lambda r:radial(T,r,.32)
assert P(1)==1 and isclose((P(1+1e-5)-P(1-1e-5))/2e-5,q,abs_tol=1e-10)
verify_plot(73,1,(.42,1.52),(.42,1.57),P,width=4.2,height=3.18)
r=1.48
for k,(px,py) in enumerate(plots(74)[1]):
    assert abs(px-5.42*k/5)<1e-5
    assert abs(py-2.4*(log(r-1,10)+5.25)/5.29)<1e-5
    r=P(r)
assert .16*.65*(1-.65**2)>0>.16*1.35*(1-1.35**2)
for r,series in zip((.65,1.35,1),phase_coordinates(75,2.98,4.55)):
    assert all(abs(hypot(x,y)-r)<1e-5 for x,y in series)
for (x0,y0),series in zip(((.88,1.15),(-.81,1.15),(.85,-1.12),(-.82,-1.12)),
                          phase_coordinates(76,2.8,4.55)):
    for k,(x,y) in enumerate(series):
        t=4*k/110
        assert abs(y-y0*exp(-2*t))<1e-5
        assert abs(x-exp(-t)*(x0+y0**3*(1-exp(-5*t))/5))<1e-5

# 077–078: invariant level curves and independent fixed-step RK4.
for x0,series in zip((1.30,1.72),phase_coordinates(77,2.06,3.84)):
    h0=x0+1-log(x0)
    for x,y in series:
        assert x>0 and y>0 and abs(x+y-log(x)-log(y)-h0)<1e-5
    assert hypot(series[0][0]-series[-1][0],series[0][1]-series[-1][1])<1e-5

def vdp(x,y):
    return y,(1-x*x)*y-x

def rk4(x,y,h):
    a,b=vdp(x,y)
    c,d=vdp(x+h*a/2,y+h*b/2)
    e,f=vdp(x+h*c/2,y+h*d/2)
    g,i=vdp(x+h*e,y+h*f)
    return x+h*(a+2*c+2*e+g)/6,y+h*(b+2*d+2*f+i)/6

def fixed_flow(x,y,interval,n):
    h=interval/n
    for _ in range(n):
        x,y=rk4(x,y,h)
    return x,y

def period_check():
    h=.005
    x,y=2.,0.
    crossings=[]
    for j in range(16000):
        u,v=rk4(x,y,h)
        if j*h>50 and y>0>=v and x>0:
            crossings.append((j*h+h*y/(y-v),x+(u-x)*y/(y-v)))
        x,y=u,v
    assert len(crossings)>=4
    period=crossings[-1][0]-crossings[-2][0]
    assert abs(period-6.6633)<.0002
    assert abs(crossings[-1][1]-crossings[-2][1])<1e-5
    return period,crossings[-1][1]

period,turning_x=period_check()
for duration,start,series in zip((12.,8.,period),(.47,2.42,turning_x),phase_coordinates(78,5.6,3.68)):
    x,y=start,0.
    for j,(a,b) in enumerate(series):
        assert hypot(a-x,b-y)<.00015,(j,a,b,x,y)
        x,y=fixed_flow(x,y,duration/(len(series)-1),5)
    if duration==period:
        assert hypot(series[0][0]-series[-1][0],series[0][1]-series[-1][1])<1e-5

# 079–084: equilibrium branches, branch derivatives, and Hopf multipliers.
for fig_no,indices,eqn,derivative,signs in (
    (79,(0,1),lambda u,x:u-x*x,lambda u,x:-2*x,(-1,1)),
    (80,range(4),lambda u,x:x*(u-x),lambda u,x:u-2*x,(-1,-1,1,1)),
    (81,range(4),lambda u,x:x*(u-x*x),lambda u,x:u-3*x*x,(-1,-1,-1,1)),
):
    for j,sign in zip(indices,signs):
        series=plots(fig_no)[j]
        for px,py in series:
            u=-1+2*px/4.55
            x=-1.15+2.3*py/2.8
            assert abs(eqn(u,x))<2e-5
        px=(series[0][0]+series[-1][0])/2 if len(series)==2 else series[len(series)//2][0]
        py=(series[0][1]+series[-1][1])/2 if len(series)==2 else series[len(series)//2][1]
        assert sign*derivative(-1+2*px/4.55,-1.15+2.3*py/2.8)>0
for fig_no,j,s in ((82,1,-1),(83,1,1)):
    for px,py in plots(fig_no)[j]:
        mu=-1+2*px/4.7
        r=1.18*py/2.75
        assert abs(mu+s*r*r)<2e-5
        assert abs((mu+3*s*r*r)+2*mu)<6e-5
    mu=.2 if s<0 else -.2
    assert (exp(-4*pi*mu)<1)==(s<0)
for series in plots(84):
    for px,py in series:
        mu=-.4+.8*px/4.64
        logged=-2.34+4.68*py/2.72
        assert abs(logged+4*pi*mu/log(10))<2e-5

# 085–090: exact shooting formula, resonance compatibility, and the spectrum.
from math import log10

unit = (0, 1)
for j, a in enumerate((.24, .50, .78)):
    verify_plot(85, j, unit, (-.28, .34), lambda x: x*(a-x/2))
    assert isclose(plots(85)[j][-1][1]*.62/2.4-.28, a-.5, abs_tol=2e-6)
for j, f in enumerate((lambda a:a-.5, lambda a:.15)):
    verify_plot(86, j, unit, (-.55, .55), f)
assert F(65,100)-F(1,2)==F(15,100)
for j, c in enumerate((-.70, .45, .95)):
    verify_plot(87, j, unit, (-.78, 1.02), lambda x:c*sin(pi*x))
    assert abs(plots(87)[j][-1][1]*1.80/2.4-.78)<4e-6
for j, c in enumerate((.72, .25, -.33)):
    def resonant(x):
        return x*cos(pi*x)/(2*pi)+c*sin(pi*x)
    verify_plot(88, j, unit, (-.49, .88), resonant)
    assert isclose(resonant(1), -1/(2*pi), abs_tol=1e-15)
    for x in (.16,.34,.52,.73):
        h=1e-4
        second=(resonant(x-h)-2*resonant(x)+resonant(x+h))/h**2
        assert abs(-second-pi*pi*resonant(x)-sin(pi*x))<4e-7

def trapezoid(f, start=0.0, end=1.0, steps=1000):
    step=(end-start)/steps
    return step*((f(start)+f(end))/2+sum(f(start+i*step) for i in range(1,steps)))

for n in (1,2,3):
    verify_plot(89,n-1,unit,(-1.08,1.08),lambda x:sin(n*pi*x))
    assert all(abs(sin(n*pi*(k/n)))<2e-15 for k in range(n+1))
    for m in (1,2,3):
        assert abs(trapezoid(lambda x:sin(m*pi*x)*sin(n*pi*x))-(.5 if n==m else 0))<1e-14

def quotient(theta):
    a,b=cos(theta),sin(theta)
    mass=trapezoid(lambda x:(a*sin(pi*x)+b*sin(2*pi*x))**2)
    energy=trapezoid(lambda x:(a*cos(pi*x)+2*b*cos(2*pi*x))**2)
    assert abs(mass-.5)<1e-14
    return energy/mass
verify_plot(90,0,(0,pi/2),(.8,4.25),quotient)

# 091–095: kernel slices, distributional jump, quadrature, and mean-zero normalization.
def dirichlet(x,s):
    return x*(1-s) if x<=s else s*(1-x)

for j,s in enumerate((.25,.5,.75)):
    verify_plot(91,j,unit,(0,.29),lambda x:dirichlet(x,s))
    assert len(plots(91)[j])==3
    a,b,c=plots(91)[j]
    assert abs((b[0]-a[0])/5.42-s)<2e-6
    def slope(a,b):
        return (b[1]-a[1])*.29/2.4*5.42/(b[0]-a[0])
    assert abs(slope(b,c)-slope(a,b)+1)<3e-6
for j,expected in enumerate((.6,-.4)):
    verify_plot(92,j,unit,(-.59,.78),lambda x:expected)
assert F(-2,5)-F(3,5)==-1

for j,forcing in enumerate((lambda s:1,lambda s:2*s)):
    def integrate_kernel(x):
        integrand=lambda s:dirichlet(x,s)*forcing(s)
        return trapezoid(integrand,0,x)+trapezoid(integrand,x,1)
    verify_plot(93,j,unit,(0,.153),integrate_kernel)
for j,level in enumerate((.06,.12,.18),1):
    points=plots(94)[j]
    assert points[0]==points[-1]
    for x,y in points:
        x,y=x/3.65,y/3.65
        assert abs(dirichlet(x,y)-level)<3e-6
    a,b,c=points[0],points[len(points)//2],points[len(points)//4]
    assert abs(a[0]-a[1])<2e-5 and abs(b[0]-b[1])<2e-5
    assert abs(c[0]-c[1])>.1
    assert all(abs(dirichlet(y/3.65,x/3.65)-level)<3e-6 for x,y in points)

def neumann(x,s):
    value_at_source=s*s-s+1/3
    if x<=s:
        return value_at_source+(x*x-s*s)/2
    return value_at_source+(x*x-s*s)/2-(x-s)

for j,s in enumerate((.2,.58)):
    verify_plot(95,j,unit,(-.15,.21),lambda x:neumann(x,s))
    area=trapezoid(lambda x:neumann(x,s),0,s)+trapezoid(lambda x:neumann(x,s),s,1)
    assert abs(area)<1e-7
    for x in (0,.1,.5,.9,1):
        assert abs(neumann(x,s)-neumann(s,x))<2e-16
    h=1e-5
    assert abs((neumann(h,s)-neumann(0,s))/h-h/2)<1e-10
    assert abs((neumann(1,s)-neumann(1-h,s))/h+h/2)<1e-10
    jump=(neumann(s+h,s)+neumann(s-h,s)-2*neumann(s,s))/h
    assert abs(jump+1-h)<1e-9

# 096–100: compare against integrating factors, zero locations, and quadrature.
for j,side in enumerate((-1,1)):
    verify_plot(96,j,(0,1.2),(-2.45,2.45),lambda t:side*(exp(t)-1))
    for k in range(25):
        t=k/20
        assert side*(side*exp(t)-side*(exp(t)-1)-.5*cos(t))>=.5
def true_comparison(t):
    return .5*exp(t)*trapezoid(lambda s:exp(-s)*cos(s),0,t)
verify_plot(96,2,(0,1.2),(-2.45,2.45),true_comparison)

for j,sgn in enumerate((1,-1)):
    def error_integral(t):
        return log10(exp(sgn*t)*(.08+.02*trapezoid(lambda s:exp(-sgn*s),0,t)))
    verify_plot(97,j,(0,2),(-1.67,0),error_integral)
assert all(a>=b for (_,a),(_,b) in zip(*plots(97)))

for j,n in enumerate((1,2)):
    verify_plot(98,j,(0,2),(-1.12,1.12),lambda x:sin(n*pi*x))
for k in (0,1):
    midpoint=k+.5
    assert abs(sin(2*pi*midpoint))<1e-14 and abs(sin(pi*midpoint))>.99

def logarithmic_derivative(x):
    h=1e-6
    return (log(sin(pi*(x+h)))-log(sin(pi*(x-h))))/(2*h)
verify_plot(99,0,unit,(-14,14),logarithmic_derivative)
assert all(a>b for (_,a),(_,b) in zip(plots(99)[0],plots(99)[0][1:]))
assert abs(logarithmic_derivative(.5))<1e-8

def energy_increment(a):
    h=lambda x:a*sin(pi*x)
    dh=lambda x:a*pi*cos(pi*x)
    return trapezoid(lambda x:((.5-x+dh(x))**2-(.5-x)**2)/2-h(x),steps=2000)
verify_plot(100,0,(-.5,.5),(0,.67),energy_increment)
assert abs(energy_increment(0))<1e-14
assert all(energy_increment(a)>0 for a in (-.5,-.25,.25,.5))

print(f"PASS: {len(names)} editable TikZ drawings and mathematical checks.")
