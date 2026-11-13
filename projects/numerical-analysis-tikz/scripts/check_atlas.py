#!/usr/bin/env python3
"""Check the TikZ figure inventory, worked examples and selected plot coordinates."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import exp, expm1, isclose, log, log10, sqrt
from pathlib import Path
import re

project = Path(__file__).resolve().parents[1]
main = (project / "main.tex").read_text(encoding="utf-8")
names = re.findall(r"^\\AtlasFigure\{([^{}]+)\}", main, re.MULTILINE)
assert [int(name[:3]) for name in names] == list(range(1,101))
assert sorted(file.stem for file in (project / "figures").glob("*.tex")) == names
drawings = {}
for n,name in enumerate(names,1):
    tex = (project / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert tex.count(r"\begin{tikzpicture}") == tex.count(r"\end{tikzpicture}") == 1
    assert r"\includegraphics" not in tex
    assert main.count("{" + name + "}") == 2
    drawings[n] = tex


def plots(n):
    return [
        [(float(x),float(y)) for x,y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)",block)]
        for block in re.findall(r"plot coordinates \{(.*?)\};",drawings[n],re.S)
    ]


def near(a,b):
    assert isclose(a,b,rel_tol=0,abs_tol=2e-5), (a,b)


# 001–005: grid, ties, relative error, cancellation and conditioning.
grid = [F(m,4)*2**e for e in (0,1) for m in range(4,8)]
assert all(y-x==F(1,4) for x,y in zip(grid[:4],grid[1:5]))
assert all(y-x==F(1,2) for x,y in zip(grid[4:],grid[5:]))
for p,q,target in ((4,5,F(1)),(5,6,F(3,2))):
    x = F(p+q,8)
    assert abs(x-F(p,4))==abs(x-F(q,4))
    assert target == F(p if p%2==0 else q,4)
for x,y in ((.45,2.16519),(4.83,.13741)):
    assert f"({x:g},{y:g})" in drawings[3].replace("(.", "(0.").replace(",.", ",0.")
    s = -3+(x-1.39)/.90
    near(y,1.73+(1.25/3)*(-3-s))
with localcontext() as ctx:
    ctx.prec = 4
    one = Decimal(1)
    x = Decimal("0.0004")
    rounded_root = (one+x).sqrt()
    assert rounded_root-one == 0
    assert x/(rounded_root+one) == Decimal("0.0002000")
with localcontext() as ctx:
    ctx.prec = 35
    true = (Decimal("1.0004").sqrt()-1)
    assert abs(true-Decimal("0.00019998")) < Decimal("1e-11")
for x in (F(1,2),F(1),F(2)):
    f = 1/x
    derivative = -1/(x*x)
    assert abs(x*derivative/f) == 1
    delta = F(1,100)
    assert ((1/(x*(1+delta)))-f)/f == -delta/(1+delta)

# 006–009: orders, difference geometry, balance and extrapolation.
for h in (F(1,2),F(1,4),F(1,8)):
    for p in (1,2):
        assert (h/2)**p/h**p==F(1,2)**p
f, forward, centered = plots(7)
for x,y in f:
    near(y,exp(x/2.75))
for x,y in forward:
    near(y,1+2*expm1(.5)*x/2.75)
for x,y in centered:
    near(y,(exp(.5)+exp(-.5))/2+(exp(.5)-exp(-.5))*x/2.75)
for style,series in enumerate(plots(8)):
    for x,y in series:
        s=x/1.23-6
        v=(s,-8-s,log10(10**s+10**(-8-s)))[style]
        near(y,.43*(v+6.4))
assert sqrt(1e-8)==1e-4
with localcontext() as ctx:
    ctx.prec = 35
    def D(h):
        return (h.exp()-1)/h
    for j,series in enumerate(plots(9)):
        for i,(x,y) in enumerate(series,1):
            h=Decimal(2)**-i
            d=D(h)
            r=2*D(h/2)-d
            near(x,i*.99)
            near(y,.57*(log10(float(abs((d,r)[j]-1)))+4.4))
    h=Decimal("0.0001")
    assert abs((2*D(h/2)-D(h)-1)/(h*h)+Decimal(1)/12) < Decimal("0.00001")

# 010–014: exact rational root updates and plotted bisection errors.
def polynomial(x):
    return x*x-2

a,b=F(1),F(2)
observed, bound=plots(11)
for n,((x,y),(xx,yy)) in enumerate(zip(observed,bound)):
    assert polynomial(a)<0<polynomial(b)
    m=(a+b)/2
    error=abs(float(m)-sqrt(2))
    assert error<=float((b-a)/2)==2**(-n-1)
    near(x,.85*n)
    near(xx,x)
    near(y,.20*(log(error,2)+14))
    near(yy,.20*(13-n))
    if polynomial(m)>0:
        b=m
    else:
        a=m
a,b=F(1),F(2)
c=b-polynomial(b)*(b-a)/(polynomial(b)-polynomial(a))
assert c==F(4,3) and polynomial(c)==-F(2,9)
x0=F(2)
x1=x0-polynomial(x0)/(2*x0)
assert x1==F(3,2)
x2=x1-polynomial(x1)*(x1-x0)/(polynomial(x1)-polynomial(x0))
assert x2==F(10,7) and polynomial(x2)==F(2,49)
for n,offset,yscale in ((12,1,.82),(13,1.2,.78),(14,1.2,.78)):
    for x,y in plots(n)[0]:
        near(y,yscale*polynomial(x/(5 if n==12 else 5.4)+offset))

# 015–017: corrected multiplicity and fixed-point behavior.
for n,(x,y) in enumerate(plots(15)[0]):
    near(x,1.18*n)
    near(y,1.49*(2/3)**n)
    q=F(1)+F(2,3)**n
    v=(q-1)**3
    derivative=3*(q-1)**2
    assert q-v/derivative==1+F(2,3)**(n+1)
    assert q-3*v/derivative==1
for s in (F(1,2),F(13,10)):
    points=[F(35,100)*s**n for n in range(5)]
    assert all(a*s==b for a,b in zip(points,points[1:]))
    assert (points[-1]<points[0])==(s<1)
for sign,series in zip((1,-1,None),plots(17)):
    for n,(x,y) in enumerate(series):
        near(x,n*.86)
        near(y,1.34*(sign*.6**n if sign is not None else (-.6)**n))

# 018–022: polynomial data, cardinality, differences, and barycentric weights.
from math import cos, pi, prod


def cardinal(nodes, j, x):
    return prod((x-t)/(nodes[j]-t) for i,t in enumerate(nodes) if i!=j)


def interp(nodes, values, x):
    return sum(v*cardinal(nodes,j,x) for j,v in enumerate(values))


def verify_plot(n, idx, xlim, ylim, func, height=2.4, width=5.42, tolerance=3e-5):
    for px,py in plots(n)[idx]:
        x=xlim[0]+px/width*(xlim[1]-xlim[0])
        y=height*(func(x)-ylim[0])/(ylim[1]-ylim[0])
        assert abs(y-py)<tolerance, (n,idx,x,y,py)


nodes=(F(0),F(1),F(2))
data=(F(1),F(2),F(5))
for i,x in enumerate(nodes):
    assert 1+x*x==data[i]==1+x*x+x*(x-1)*(x-2)
    assert [cardinal(nodes,j,x) for j in range(3)]==[int(i==j) for j in range(3)]
for x in (F(-1,2),F(1,2),F(3,2),F(3)):
    assert sum(cardinal(nodes,j,x) for j in range(3))==1
    assert interp(nodes,data,x)==1+x+x*(x-1)
verify_plot(18,0,(0,2),(0,5.6),lambda x:1+x*x)
verify_plot(18,1,(0,2),(0,5.6),lambda x:1+x*x+x*(x-1)*(x-2))
for j in range(3):
    verify_plot(19,j,(0,2),(-.24,1.16),lambda x:cardinal(nodes,j,x))
verify_plot(20,0,(0,2),(0,5.55),lambda x:1+x+x*(x-1))
verify_plot(20,1,(0,2),(0,5.55),lambda x:1+x)
z=(0,1,3)
d=[F(b*b-a*a,b-a) for a,b in zip(z,z[1:])]
assert d==[1,4] and (d[1]-d[0])/(z[-1]-z[0])==1
w=[1/prod(x-t for t in nodes if t!=x) for x in nodes]
x=F(1,2)
den=sum(a/(x-t) for a,t in zip(w,nodes))
num=sum(a*v/(x-t) for a,v,t in zip(w,data,nodes))
assert 2*den==F(16,3) and 2*num==F(20,3) and num/den==F(5,4)
verify_plot(22,0,(0,2),(0,5.6),lambda x:interp(nodes,data,x))

# 023–027: remainder signs, Runge error, node spacing, and sharpness of amplification.
verify_plot(23,2,(-1,1),(-1.14,1.14),lambda x:x*(x-1)*(x+1))
for x in (F(-1),F(0),F(1)):
    assert x*x*x==x
assert (-.5)**3+.5>0>(.5)**3-.5
uniform=tuple(-1+j/5 for j in range(11))
cheb=tuple(sorted(cos((2*j+1)*pi/22) for j in range(11)))
runge=lambda x:1/(1+25*x*x)
assert cheb[-1]<1 and cheb[1]-cheb[0]<cheb[6]-cheb[5]
for x in uniform:
    assert interp(uniform,tuple(map(runge,uniform)),x)==runge(x)
for x in cheb:
    assert interp(cheb,tuple(map(runge,cheb)),x)==runge(x)
verify_plot(24,1,(-1,1),(-.48,2.1),lambda x:interp(uniform,tuple(map(runge,uniform)),x), tolerance=2e-4)
for idx,group in enumerate((uniform,cheb)):
    values=tuple(map(runge,group))
    error=lambda x:abs(runge(x)-interp(group,values,x))
    sample_error=max((error(-1+j/2000), -1+j/2000) for j in range(4001))
    low,high=((1.915,1.925),(.1085,.1095))[idx]
    assert low<sample_error[0]<high, (idx,sample_error)
    if idx==0:
        assert abs(sample_error[1])>.9
    verify_plot(26,idx,(-1,1),(0,2.04),error,tolerance=3e-4)
    for x in (-.94,.18,.87):
        l=[cardinal(group,j,x) for j in range(11)]
        perturb=[1 if ell>=0 else -1 for ell in l]
        assert isclose(interp(group,perturb,x),sum(map(abs,l)),abs_tol=1e-13)
    verify_plot(27,idx,(-1,1),(0,5.30),
                lambda x:log(sum(abs(cardinal(group,j,x)) for j in range(11)),2),tolerance=3e-4)

# 028–034: local support, exact spline coefficients, and boundary matching.
def triangle(x):
    return max(1-abs(x-2),0)


assert [triangle(x) for x in (0,1,1.5,2,2.5,3,4)]==[0,0,.5,1,.5,0,0]
for idx in (0,1):
    original=plots(28)[2]
    changed=plots(28)[3]
    assert original[idx*2]==changed[idx*2]
near((changed[1][1]-original[1][1])*1.57/2.4,.63)
verify_plot(29,0,(0,1),(0,1.11),lambda x:x*x)
verify_plot(29,1,(0,1),(0,1.11),lambda x:x)
for a,h in ((F(0),F(1)),(F(3,2),F(2,3))):
    for s in (0,h/2,h):
        x=a+s
        line=a*a+((a+h)**2-a*a)/h*(x-a)
        assert line-x*x==(x-a)*(a+h-x)
p=lambda x:x+x*x-x**3
dp=lambda x:1+2*x-3*x*x
assert (p(0),p(1),dp(0),dp(1))==(0,1,1,0)
verify_plot(30,0,(0,1),(0,1.15),p)
fold=lambda x:min(x,2-x)
verify_plot(31,0,(0,2),(0,1.14),lambda x:(3*fold(x)-fold(x)**3)/2)
verify_plot(31,1,(0,2),(0,1.14),lambda x:3*fold(x)**2-2*fold(x)**3)
verify_plot(32,0,(0,2),(-3.37,.32),lambda x:-3*fold(x))


def hermite_value(t,y0,y1,d0,d1):
    return ((2*t**3-3*t*t+1)*y0+(-2*t**3+3*t*t)*y1
            +(t**3-2*t*t+t)*d0+(t**3-t*t)*d1)


def plateau(x,slopes):
    y=(0,1,1,2)
    j=min(2,max(0,int(x)))
    return hermite_value(x-j,y[j],y[j+1],slopes[j],slopes[j+1])


natural=(F(4,3),F(1,3),F(1,3),F(4,3))
pchip=(F(3,2),0,0,F(3,2))
assert plateau(F(5,4),natural)>1>plateau(F(7,4),natural)
assert plateau(F(5,4),pchip)==plateau(F(7,4),pchip)==1
verify_plot(33,1,(0,3),(-.09,2.14),lambda x:plateau(x,natural),height=2.6)
verify_plot(33,2,(0,3),(-.09,2.14),lambda x:plateau(x,pchip),height=2.6)
verify_plot(33,4,(1,2),(.955,1.045),lambda x:plateau(x,natural),height=2.6,width=3.68,tolerance=1e-4)
verify_plot(33,5,(1,2),(.955,1.045),lambda x:plateau(x,pchip),height=2.6,width=3.68)
h=pi/2
d=(1.5,0,-1.5,0,1.5)
y=(0,1,0,-1,0)
for j in range(4):
    assert d[(j-1)%4]+4*d[j]+d[j+1]==3*(y[(j+1)%4]-y[(j-1)%4])
def period(x):
    k=(x/h)%4
    j=min(3,int(k))
    return hermite_value(k-j,y[j],y[j+1],d[j],d[j+1])
for j in range(3):
    verify_plot(34,j,(-.60,2*pi+.60),(-1.15,1.15),period)
assert isclose(d[0]/h,3/pi)
assert 6*(y[1]-y[0])-4*d[0]-2*d[1]==0
assert 6*(y[3]-y[4])+2*d[3]+4*d[4]==0


# 035–040: exact normal equations, weighted means, and polynomial moments.
sample_x=tuple(map(F,(0,1,2,3)))
sample_y=tuple(map(F,(1,2,2,4)))
mean_x=sum(sample_x)/4
mean_y=sum(sample_y)/4
sxx=sum((x-mean_x)**2 for x in sample_x)
a=sum((x-mean_x)*(y-mean_y) for x,y in zip(sample_x,sample_y))/sxx
b=mean_y-a*mean_x
assert a==b==F(9,10)
residual=[y-b-a*x for x,y in zip(sample_x,sample_y)]
assert residual==[F(1,10),F(1,5),-F(7,10),F(2,5)]
assert sum(residual)==sum(x*r for x,r in zip(sample_x,residual))==0
assert sum(r*r for r in residual)==F(7,10) and sxx==5
verify_plot(35,0,(0,3),(0,4.35),lambda x:float(b)+float(a)*x)
for i,(x,y) in enumerate(zip(sample_x,sample_y),1):
    low,high=plots(35)[i]
    near(low[0],5.42*float(x)/3)
    near(high[0],low[0])
    near(low[1],2.4*float(b+a*x)/4.35)
    near(high[1],2.4*float(y)/4.35)
for level,series in zip((.2,.6,1.2),plots(36)):
    for px,py in series:
        aa=.33+1.14*px/5.42
        bb=-.07+1.94*py/2.65
        objective=sum((float(y)-bb-aa*float(x))**2 for x,y in zip(sample_x,sample_y))
        assert abs(objective-.70-level)<5e-5
for weights,target in (((1,1,1),3),((1,1,4),F(9,2))):
    assert F(sum(w*y for w,y in zip(weights,(1,2,6))),sum(weights))==target
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
line=(2,1)
rhs=(1,3)
coef=F(dot(line,rhs),dot(line,line))
r=tuple(x-coef*y for x,y in zip(rhs,line))
assert coef==1 and r==(-1,2) and dot(r,line)==0
moment=lambda m:F(2,m+1) if m%2==0 else F(0)
assert moment(3)-F(3,5)*moment(1)==moment(4)-F(3,5)*moment(2)==0
verify_plot(39,2,(-1,1),(-1.12,1.12),lambda x:x**3-.6*x)
p1=moment(2)
p2=(9*moment(4)-6*moment(2)+moment(0))/4
assert p1==F(2,3) and p2==F(2,5) and p1+p2==F(16,15)

# 041–046: rational moments, composite rules, and independent error curves.
assert F(1,4)<F(1,3)<F(1,2)
weights=(F(1,4),F(1,2),F(1,2),F(1,2),F(1,4))
assert sum(weights)==2
for j,(px,py) in enumerate(plots(42)[1]):
    x=F(j,2)
    near(px,5.42*float(x)/2)
    near(py,2.4*float(1/(1+x*x))/1.12)
for x in (F(0),F(1,2),F(1)):
    assert x**3==(3*x*x-x)/2
assert sum(w*x**3 for w,x in zip((F(1,6),F(2,3),F(1,6)),(F(0),F(1,2),F(1))))==F(1,4)
verify_plot(43,1,(0,1),(-.13,1.12),lambda x:(3*x*x-x)/2)
with localcontext() as ctx:
    ctx.prec=43
    truth=Decimal(1).exp()-1
    for rule,series in enumerate(plots(44)):
        errors=[]
        for k,(px,py) in enumerate(series,1):
            n=2**k
            h=Decimal(1)/n
            t=h*((1+Decimal(1).exp())/2+sum((i*h).exp() for i in range(1,n)))
            m=h*sum(((Decimal(i)+Decimal(".5"))*h).exp() for i in range(n))
            sf=h/6*sum((i*h).exp()+4*((Decimal(i)+Decimal(".5"))*h).exp()+((i+1)*h).exp() for i in range(n))
            e=abs((t,m,sf)[rule]-truth)
            errors.append(e)
            near(px,5.42*(k-1)/5)
            near(py,2.90*(log(float(e),2)+38)/35)
        assert abs(float(errors[-2]/errors[-1])-(16 if rule==2 else 4))<.02
assert (4*F(3,8)-F(1,2))/3==F(1,3)
rules_exact=[]
for idx,series in enumerate(plots(46)):
    matches=[]
    for m,(px,py) in enumerate(series):
        f=lambda x:x**m if m else F(1)
        integral=F(1,m+1)
        q=(f(F(1,2)),(f(F(0))+f(F(1)))/2,(f(F(0))+4*f(F(1,2))+f(F(1)))/6)[idx]
        matches.append(q==integral)
        near(px,5.42*m/5)
        near(py,2.4*(float(q-integral)+.18)/.54)
    rules_exact.append(matches.index(False)-1)
assert rules_exact==[1,1,3]

# 047–051: Gaussian moments and adaptive panel reconstruction.
from math import atan

z=1/sqrt(3)
for m in range(4):
    assert isclose((-z)**m+z**m,float(moment(m)),abs_tol=1e-14)
assert not isclose(2*z**4,float(moment(4)))
for m in range(4):
    estimate=2*((4-2*z)**m+(4+2*z)**m)
    integral=F(6**(m+1)-2**(m+1),m+1)
    assert isclose(estimate,float(integral),rel_tol=1e-13)


def s_panel(f,a,b):
    return (b-a)*(f(a)+4*f((a+b)/2)+f(b))/6


def refinement():
    f=lambda x:1/(1+400*(x-F(17,25))**2)
    stack=[(F(0),F(1),F(1,10**5))]
    endpoints=[]
    corrected=F(0)
    tolerance=F(0)
    estimated=F(0)
    while stack:
        a,b,budget=stack.pop()
        m=(a+b)/2
        coarse=s_panel(f,a,b)
        fine=s_panel(f,a,m)+s_panel(f,m,b)
        if abs(fine-coarse)<=15*budget:
            endpoints.append(a)
            tolerance+=budget
            estimated+=abs(fine-coarse)/15
            corrected+=fine+(fine-coarse)/15
        else:
            stack.extend(((m,b,budget/2),(a,m,budget/2)))
    return endpoints+[F(1)],corrected,tolerance,estimated


endpoints,value,budget,estimated=refinement()
assert budget==F(1,10**5) and estimated<=budget
truth=(atan(20*(1-.68))-atan(-20*.68))/20
assert abs(float(value)-truth)<1e-5  # Actual error for this example.
marks=re.findall(r"\\draw\[cxAlt\] \(([\d.]+),-1\.06\)",drawings[49])
assert len(marks)==len(endpoints)
for px,x in zip(marks,endpoints):
    near(float(px),5.42*float(x))
verify_plot(49,0,(0,1),(0,1.10),lambda x:1/(1+400*(x-.68)**2))
f=lambda x:x**4
coarse=s_panel(f,F(0),F(1))
fine=s_panel(f,F(0),F(1,2))+s_panel(f,F(1,2),F(1))
assert coarse==F(5,24) and fine==F(77,384)
assert (coarse-fine)/15==fine-F(1,5)==F(1,1920)
assert F(1,2)+2*F(1,4)==1


# 052–057: solve examples and factors using exact and rounded arithmetic.
for idx,(rhs,y) in enumerate(((F(1),0),(F(21,20),1)),1):
    x=1-y
    assert x+y==1 and x+F(21,20)*y==rhs
    verify_plot(52,idx,(-.18,1.18),(-.21,1.23),
                lambda x:(float(rhs)-x)/1.05,height=3.10,width=4.45)
assert tuple(u-2*v for u,v in zip((4,3,7),(2,1,3)))==(0,1,1)

with localcontext() as ctx:
    ctx.prec=3
    def elimination(row1,row2):
        a,b,c=map(Decimal,row1)
        d,e,f=map(Decimal,row2)
        m=d/a
        y=(f-m*c)/(e-m*b)
        x=(c-b*y)/a
        return x,y
    small=("0.0001","1","1")
    big=("1","1","2")
    assert elimination(small,big)==(0,1)
    assert elimination(big,small)==(1,1)

def mul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)

L=((1,0),(2,1))
U=((2,1),(0,1))
assert mul(L,U)==((2,1),(4,3))
assert mul(L,((3,),(1,)))==((3,),(7,))
assert mul(U,((1,),(1,)))==((3,),(1,))
C=((2,0),(1,sqrt(2)))
for actual,expected in zip(mul(C,tuple(zip(*C))),((4,2),(2,3))):
    assert all(isclose(a,b) for a,b in zip(actual,expected))
a1,a2=(3,1),(1,2)
proj_coef=F(dot(a1,a2),dot(a1,a1))
p=tuple(proj_coef*a for a in a1)
u=tuple(a-b for a,b in zip(a2,p))
assert p==(F(3,2),F(1,2)) and u==(-F(1,2),F(3,2))
assert dot(u,a1)==0

# 058–061: sparse Schur complement, residual and backward error.
leaf=range(4)
schur=tuple(tuple((5 if i==j else 0)-F(1,5) for j in leaf) for i in leaf)
assert sum(schur[i][j]==-F(1,5) for i in leaf for j in leaf if i<j)==6
assert sum(abs(i-j)<=1 for i in range(7) for j in range(7))==19
b=(1,0)
approx=(1,1)
Ax=(approx[0],F(1,1000)*approx[1])
db=tuple(a-b0 for a,b0 in zip(Ax,b))
assert db==(0,F(1,1000))
r=tuple(-v for v in db)
assert r==(0,-F(1,1000)) and 1000*sqrt(dot(r,r))==1

# 062–068: exact iteration formulas, SOR spectrum and quadratic geometry.
def update(x,y,kind):
    nx=(5-y)/4
    return nx,(4-(x if kind==0 else nx))/3

assert update(F(0),F(0),0)==(F(5,4),F(4,3))
assert update(F(0),F(0),1)==(F(5,4),F(11,12))
B=((0,-F(1,4)),(-F(1,3),0))
assert mul(B,B)==((F(1,12),0),(0,F(1,12)))
from math import log10
def rho_sor(w):
    tr=2*(1-w)+w*w/12
    det=(1-w)**2
    disc=tr*tr-4*det
    return abs(1-w) if disc<0 else (abs(tr)+sqrt(disc))/2
wstar=2/(1+sqrt(F(11,12)))
assert isclose(rho_sor(1),1/12)
assert all(rho_sor(j/100)>=wstar-1-1e-12 for j in range(201))
for px,py in plots(64)[0]:
    w=2*px/5.42
    target=rho_sor(w)
    if abs(w-wstar)<4e-6:
        target=wstar-1
    near(py,2.4*target/1.08)
for level,series in zip((.5,1,2),plots(65)):
    for px,py in series:
        x=-1.22+2.44*px/3.65
        y=-1.58+3.16*py/3.65
        near(2*x*x+x*y+y*y,level)
for kind,series in enumerate(plots(66)):
    x=y=F(0)
    for k,(px,py) in enumerate(series):
        e=sqrt((x-1)**2+(y-1)**2)
        near(px,5.42*k/8)
        near(py,2.8*(log10(e)+9.36)/9.71)
        x,y=update(x,y,kind)
A=((4,1),(1,2))
b=(1,2)
d0=(F(5,16),F(5,8))
d1=(-d0[0],1-d0[1])
assert F(dot(b,b),dot(b,tuple(dot(row,b) for row in A)))==F(5,16)
assert dot(d0,tuple(dot(row,d1) for row in A))==0
assert tuple(dot(row,(0,1)) for row in A)==b
for series,coef in zip(plots(68),((4,2,25),(1,.2,1))):
    a,b,c=coef
    for px,py in series:
        x=-1.22+2.44*px/3.16
        y=-1.22+2.44*py/3.16
        assert abs(a*x*x+b*x*y+c*y*y-1)<7e-5
condition=(29+sqrt(445))/(29-sqrt(445))
assert round(condition,2)==6.34


# 069–074: exact power iterates, shifted eigenvalues and orthogonal similarity.
for k,series in enumerate(plots(69)[1:]):
    assert len(series)==2 and series[0]==(0,0)
    qx,qy=series[1]
    near(qx,3.38*3**k/(1.14*sqrt(9**k+1)))
    near(qy,3.26/(1.10*sqrt(9**k+1)))
verify_plot(70,0,(0,.9),(0,1.70),lambda t:1-cos(2*t))
verify_plot(70,1,(0,.9),(0,1.70),lambda t:2*t*t)
for j,series in enumerate(plots(71)):
    for k,(px,py) in enumerate(series):
        near(px,5.42*k/6)
        value=F(1,3**k) if j==0 else F(2,9**k+1)
        near(py,2.4*(log10(value)+6)/6.45)
shift=F(7,2)
assert tuple(1/(v-shift) for v in (1,4,7))==(-F(2,5),2,F(2,7))
# Unnormalized first column of A^k and a perpendicular column.
for k,(px,py) in enumerate(plots(73)[0]):
    a,b=3**k+1,3**k-1
    value=F(a*a-b*b,a*a+b*b)
    near(px,5.42*k/6)
    near(py,2.4*float(value)/1.08)
    C=((a,-b),(b,a))
    similarity=mul(tuple(zip(*C)),mul(((2,1),(1,2)),C))
    assert F(similarity[1][0],a*a+b*b)==value
assert sum(i<=j+1 for i in range(5) for j in range(5))==19
assert drawings[74].count(r"\fill[cxTeal!24]")==25+19

# 075–078: characteristic polynomials and norm bounds.
root=sqrt(.24)
for z in (1+root*1j,1-root*1j):
    assert abs((1-z)**2+.24)<1e-14
    assert abs(1-z)<.6
assert .4<root and 1+.6<3
for j in (0,1):
    def symmetric_eig(t):
        return (1 if j==0 else 3)+(-1 if j==0 else 1)*(sqrt(1+t*t)-1)
    verify_plot(76,j+4,(0,1),(-.08,4.08),symmetric_eig)
    for t in (.125,.5,1):
        z=symmetric_eig(t)
        assert abs((1-z)*(3-z)-t*t)<1e-14 and abs(z-(1,3)[j])<=t
for px,py in plots(77)[0]:
    eps=px/5.42
    displacement=1.12*py/2.4
    near(displacement*displacement,eps)
verify_plot(77,1,(0,1),(0,1.12),lambda t:t)
condition=sqrt((1+3/sqrt(13))/(1-3/sqrt(13)))
assert isclose(condition,(sqrt(13)+3)/2)
for t in (.05,.12,.3):
    for z in (2-sqrt(1+3*t),2+sqrt(1+3*t)):
        assert abs((1-z)*(3-z)-3*t)<1e-14
        distance=min(abs(z-1),abs(z-3))
        assert isclose(distance,sqrt(1+3*t)-1)
        assert distance<condition*t
verify_plot(78,0,(0,.3),(0,1.08),lambda t:sqrt(1+3*t)-1)
verify_plot(78,1,(0,.3),(0,1.08),lambda t:condition*t)

# 079–084: SVD geometry, tail norms, threshold ranks and noise amplification.
U=((F(4,5),-F(3,5)),(F(3,5),F(4,5)))
assert mul(tuple(zip(*U)),U)==((1,0),(0,1))
A=mul(U,((2,0),(0,F(7,10))))
assert mul(tuple(zip(*A)),A)==((4,0),(0,F(49,100)))
for j,series in enumerate(plots(79)[:2]):
    for px,py in series:
        x=-2.17+4.34*px/4.47
        y=-1.69+3.38*py/3.48124
        if j==0:
            expected=x*x+y*y
        else:
            expected=((.8*x+.6*y)/2)**2+((-.6*x+.8*y)/.7)**2
        assert abs(expected-1)<5e-5
verify_plot(80,0,(0,pi),(.49,2.12),lambda t:sqrt(4-3.51*(1-cos(t)**2)))
assert F(2,1)/F(7,10)==F(20,7)
assert F(1,100)/F(1,10)==F(1,10)
for j,series in enumerate(plots(82)):
    s=(F(5),F(2),F(1),F(1,5))
    for r,(px,py) in enumerate(series):
        near(px,5.42*r/4)
        v=sqrt(sum(t*t for t in s[r:])) if j==0 else (s[r] if r<len(s) else 0)
        near(py,2.4*float(v)/5.88)
values=(10,3,1,.09,.01,.001)
assert sum(s>.1 for s in values)==3
assert sum(s>.005 for s in values)==5
for j,(px,py) in enumerate(plots(83)[0]):
    near(px,5.42*j/5)
    near(py,2.4*(log10(values[j])+3.4)/4.7)
verify_plot(84,0,(0,.02),(0,2.13),lambda t:100*t)
verify_plot(84,1,(0,.02),(0,2.13),lambda t:0)
for noise in (F(1,1000),F(1,100),F(1,50)):
    assert F(1,100)*(100*noise)==noise
    assert F(1,100)<F(1,20)<1


# 085–092: slope field, step formulas, terminal errors, and multistep roots.
for line in plots(85)[:24]:
    (x0,y0),(x1,y1)=line
    expected=.32+2.59*(y0+y1)/4.8
    actual=((y1-y0)*2.59/2.4)/((x1-x0)/5.42)
    assert abs(expected-actual)<.002, (expected,actual)
for k,(px,py) in enumerate(plots(86)[1]):
    value=F(5,4)**k
    near(px,5.42*k/4)
    near(py,2.4*(float(value)-.86)/2.04)
    assert (F(5,4)*value-value)/F(1,4)==value
verify_plot(87,1,(0,1),(.86,2.90),lambda t:1+1.5*t)
k1=F(1)
k2=1+k1/2
k3=1+k2/2
k4=1+k3
assert (k1,k2,k3,k4)==(1,F(3,2),F(7,4),F(11,4))
assert 1+(k1+2*k2+2*k3+k4)/6==F(65,24)
from math import factorial
with localcontext() as ctx:
    ctx.prec=48
    for order,series in zip((1,2,4),plots(89)):
        errors=[]
        for k,(px,py) in enumerate(series,1):
            n=2**k
            step=F(1,n)
            update=sum(step**j/factorial(j) for j in range(order+1))
            ratio=Decimal(update.numerator)/Decimal(update.denominator)
            err=abs(ratio**n-Decimal(1).exp())
            errors.append(err)
            near(px,5.42*(k-1)/5)
            near(py,2.4*(log(float(err),2)+30)/30.3)
        assert abs(float(errors[-2]/errors[-1])/2**order-1)<.04
step=F(1,5)
for j,series in enumerate(plots(90)):
    for k,(px,py) in enumerate(series,j):
        d=exp(float((k-1)*step))*(exp(float(step))-1-float(step))
        e=exp(float(k*step))-float((1+step)**k)
        near(px,5.42*float(k*step))
        near(py,2.4*(e if j==0 else d)/.26)
        if k:
            previous=exp(float((k-1)*step))-float((1+step)**(k-1))
            assert isclose(e,float(1+step)*previous+d,abs_tol=1e-14)
assert (F(2)+F(3))/2==(3*F(2)-1)/2
for k,(px,py) in enumerate(plots(92)[0]):
    near(px,5.42*k/8)
    near(py,2.4*(1-(-1)**k)/(2*1.18))

# 093–097: amplification factors, RK4 contour, and damping.
def R(z):
    return 1+z*(1+z*(F(1,2)+z*(F(1,6)+z*F(1,24))))

for z in (-1.5+.3j, .4+.2j, 1+1j, -4j):
    assert (abs(1+z)<=1)==(abs(z+1)<=1)
    assert (abs(1/(1-z))<=1)==(abs(z-1)>=1)
boundary=re.search(r"plot coordinates \{(.*?)\}\s*-- cycle",drawings[94],re.S)
assert boundary is not None
coords=[(float(x),float(y)) for x,y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)",boundary[1])]
assert len(coords)>400
for px,py in coords:
    z=(px+1j*py)/1.16
    assert abs(abs(R(z))-1)<8e-5
assert abs(abs(R(-2.7853))-1)<1e-5
assert isclose(abs(R(2j*sqrt(2))),1,abs_tol=1e-14)
for i,series in enumerate(plots(95)[:2]):
    for k,(px,py) in enumerate(series):
        near(px,5.42*k/5)
        v=(-2)**k if i==0 else 4**-k
        near(py,2.4*(v+35)/56)
verify_plot(96,0,(0,20),(0,1.08),lambda s:1/(1+s))
verify_plot(96,1,(0,20),(0,1.08),lambda s:abs((2-s)/(2+s)))
verify_plot(97,0,(0,.8),(0,.34),lambda h:exp(h)-1-h-h*h/4)
verify_plot(97,1,(0,.8),(0,.34),lambda h:h*h/4)

# 098–100: separated time scales, adaptive step trace, and discrete invariant.
verify_plot(98,0,(0,.24),(-11,2.9),lambda t:-100*t/log(10))
verify_plot(98,1,(0,.24),(-11,2.9),lambda t:-t/log(10))
for k,(px,py) in enumerate(plots(98)[2]):
    near(px,5.42*k/8)
    near(py,2.4*(log10(2**k)+11)/13.9)
t,h=0.,.12
good,bad=[],[]
while t<1-1e-14:
    h=min(h,1-t)
    difference=(3*h/2)**2*exp(3*t)
    (good if difference<=1e-4 else bad).append((t,log10(h)))
    if difference<=1e-4:
        t+=h
    h*=min(2,max(.2,.006/sqrt(difference)*1.5))
assert isclose(t,1) and len(bad)>0 and len(good)>100
for drawn,expected in zip(plots(99),(good,bad)):
    assert len(drawn)==len(expected)
    for (px,py),(t,v) in zip(drawn,expected):
        near(px,5.42*t)
        near(py,2.4*(v+4.2)/3.5)
h=F(3,20)
for method,series in enumerate(plots(100)[1:]):
    q,p=F(1),F(0)
    for k,(px,py) in enumerate(series):
        near(px,3.67*(float(q)+1.59)/3.18)
        near(py,3.67*(float(p)+1.59)/3.18)
        if method==0:
            assert q*q+p*p==(1+h*h)**k
            q,p=q+h*p,p-h*q
        else:
            assert q*q+p*p-h*q*p==1
            p-=h*q
            q+=h*p

print(f"PASS: {len(names)} ordered editable TikZ drawings and mathematical checks.")
