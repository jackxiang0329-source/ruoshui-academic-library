"""Check the coordinates actually present in four current TikZ main figures.
Decimal, braced rational and polar source coordinates: absolute tolerance 2e-8 for squared distances,
inner products and component comparisons. Rational checks for 159/266;
159 perimeter inequality uses floating-point square roots.
Not a general theorem proof or a visual/whole-book audit.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import re
from math import sqrt, cos, sin, radians

ROOT = Path(__file__).resolve().parent / 'figures'
TOL = 2e-8
counts = {'136': 0, '159': 0, '210': 0, '266': 0}

def check(i, condition):
    assert condition, (i, counts[i])
    counts[i] += 1

def near(i, a, b=0):
    check(i, abs(a-b) <= TOL)

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def foot(p,a,b):
    v=sub(b,a)
    return add(a,scale(dot(sub(p,a),v)/norm(v),v))
def intersection(a,b,c,d):
    u,v=sub(b,a),sub(d,c)
    return add(a,scale(cross(sub(c,a),v)/cross(u,v),u))
NUM = r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)'
COMP = rf'(?:\{{{NUM}\s*/\s*{NUM}\}}|{NUM})'

def rational(token):
    token = token.strip('{}')
    if '/' in token:
        a, b = token.split('/')
        return F(a.strip()) / F(b.strip())
    return F(token)

def coords(name):
    s=(ROOT/(name+'.tex')).read_text(encoding='utf-8')
    r={}
    def put(k,p):
        if k in r: assert r[k]==p, ('panel coordinates differ',name,k)
        r[k]=p
    for k,x,y in re.findall(rf'\\coordinate\s*\((\w+)\)\s*at\s*\(({COMP}),\s*({COMP})\)',s):
        put(k,(rational(x),rational(y)))
    for k,a,radius in re.findall(rf'\\coordinate\s*\((\w+)\)\s*at\s*\(({NUM}):({NUM})\)',s):
        t=radians(float(a)); radius=float(radius)
        put(k,(radius*cos(t),radius*sin(t)))
    return r

def point_near(i,a,b):
    for x,y in zip(a,b): near(i,x,y)

# 136: six intersections, four circles, four reflections and four orthocenters.
i='136'; c=coords('quadorthocenters'); p=c['P12']; m=c['M']
lines=[(p,c['P13']),(p,c['P23']),(c['P13'],c['P23']),(c['P14'],c['P24'])]
for a,b in combinations(range(4),2):
    point_near(i,intersection(*lines[a],*lines[b]),c[f'P{a+1}{b+1}'])
for j,(a,b) in enumerate(lines,1):
    point_near(i,sub(scale(2,foot(m,a,b)),m),c[f'Q{j}'])
for a,b in combinations(range(1,5),2):
    check(i,norm(sub(c[f'Q{a}'],c[f'Q{b}']))>0)
q0,q1=c['Q1'],c['Q2']
for j in (3,4): near(i,cross(sub(q1,q0),sub(c[f'Q{j}'],q0)))
for j,idx in enumerate(combinations(range(1,5),3),1):
    a,b,d=(c[f'P{x}{y}'] for x,y in combinations(idx,2)); h=c[f'H{j}']
    for v,w,t in ((a,b,d),(b,d,a),(d,a,b)):
        near(i,dot(sub(h,v),sub(w,t)))
    # concyclicity determinant, taking M as origin
    u,v,w=(sub(x,m) for x in (a,b,d))
    near(i,norm(u)*cross(v,w)-norm(v)*cross(u,w)+norm(w)*cross(u,v))
    near(i,cross(sub(q1,q0),sub(h,q0)))
check(i,c['H1']==c['H2'] and len({c[f'H{j}'] for j in range(1,5)})==3)

# 159: actual x,p and rectangle corners from the TikZ polygon.
i='159'; c=coords('perimetermonotonic'); x,p=c['x'],c['p']
s=(ROOT/'perimetermonotonic.tex').read_text(encoding='utf-8')
match=re.search(r'\\draw\[key\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\)',s)
a,b,d,e=map(F,match.groups()); K=[(a,b),(d,b),(d,e),(a,e)]; L=[K[0],K[1],x,K[2],K[3]]
check(i,p[0]==d and b<p[1]<e and x[1]==p[1] and x[0]>d)
for y in K: check(i,dot(sub(x,p),sub(y,p))<=0)
check(i,all(cross(sub(L[(j+1)%5],L[j]),sub(L[(j+2)%5],L[(j+1)%5]))>0 for j in range(5)))
check(i,max(z[0] for z in L)-min(z[0] for z in L)-(d-a)==x[0]-p[0])
D2=max(norm(sub(v,w)) for v,w in combinations(L,2)); delta=x[0]-p[0]
def perimeter(V): return sum(sqrt(norm(sub(v,w))) for v,w in zip(V,V[1:]+V[:1]))
check(i,perimeter(L)-perimeter(K)>=2*(sqrt(D2)-sqrt(D2-delta*delta)))

# 210: actual P,Q, circle and six projections, preserving named correspondence.
i='210'; c=coords('pedalinverse'); O,P,A,B,C=(c[k] for k in ('O','P','A','B','C'))
# Current two-panel TikZ uses polar vertices and dynamic inversion/projections.
# Parse the explicit inversion parameters and verify the source construction;
# independently evaluate the specified projections instead of inventing stored coordinates.
if 'Q' not in c:
    s=(ROOT/'pedalinverse.tex').read_text(encoding='utf-8')
    m=re.search(rf'\\coordinate \(Q\) at \(\$\(O\)!\{{({NUM})/\(({NUM})\^2\+({NUM})\^2\)\}}!\(P\)\$\);',s)
    check(i,m is not None)
    power,x,y=map(F,m.groups()); check(i,O==(0,0)); check(i,(x,y)==P); check(i,power==4)
    check(i,r'\ifnum\panel=0 \coordinate (U) at (P); \else \coordinate (U) at (Q); \fi' in s)
    c['Q']=add(O,scale(power/(x*x+y*y),sub(P,O)))
    for name,a,b in (('D','B','C'),('E','C','A'),('F','A','B')):
        check(i,rf'\coordinate ({name}) at ($({a})!(U)!({b})$);' in s)
        c[name]=foot(P,c[a],c[b]); c[name+'p']=foot(c['Q'],c[a],c[b])
Q=c['Q']
for a in (A,B,C): near(i,norm(sub(a,O)),4)
point_near(i,Q,add(O,scale(4/norm(sub(P,O)),sub(P,O))))
for name,a,b in (('D',B,C),('E',C,A),('F',A,B)):
    point_near(i,c[name],foot(P,a,b)); point_near(i,c[name+'p'],foot(Q,a,b))
for a,b in combinations(('D','E','F'),2):
    near(i,norm(sub(c[a+'p'],c[b+'p'])),4*norm(sub(c[a],c[b]))/norm(sub(P,O)))
area=lambda a,b,d: cross(sub(b,a),sub(d,a))
check(i,area(c['D'],c['E'],c['F'])*area(c['Dp'],c['Ep'],c['Fp'])<0)

# 266: compute named intersections, then verify the exact directed construction.
i='266'; c=coords('vanaubelcevian'); A,B,C,P=(c[k] for k in ('A','B','C','P'))
D=intersection(A,P,B,C); E=intersection(B,P,C,A); G=intersection(C,P,A,B)
for name,value in (('D',D),('E',E),('F',G)):
    if name in c: check(i,c[name]==value)
def parameter(x,a,b): return dot(sub(x,a),sub(b,a))/norm(sub(b,a))
for x,a,b in ((D,B,C),(E,C,A),(G,A,B),(P,A,D)):
    check(i,0<parameter(x,a,b)<1)
for a,b,x in ((A,D,P),(B,E,P),(C,G,P)):
    check(i,cross(sub(x,a),sub(b,a))==0)
t=parameter(P,A,D); u=parameter(E,A,C); v=parameter(G,A,B)
check(i,t/(1-t)==u/(1-u)+v/(1-v))
check(i,abs(area(A,B,P))+abs(area(A,C,P))==abs(area(B,C,P))*t/(1-t))
print('round140 coordinate checks:',counts,'total=',sum(counts.values()))
