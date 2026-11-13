#!/usr/bin/env python3
"""Verify the 100-figure inventory and recompute representative numerical examples."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import exp, isclose, log, sqrt
from pathlib import Path
import re

project = Path(__file__).resolve().parents[1]
main = (project / "main.tex").read_text(encoding="utf-8")
names = re.findall(r"(?m)^\\AtlasFigure\{([^{}]+)\}", main)
assert [int(name[:3]) for name in names] == list(range(1,101))
assert sorted(p.stem for p in (project / "figures").glob("*.tex")) == names
assert re.findall(r"(?m)^\| (\d{3}) \|", (project / "quality-check.md").read_text(encoding="utf-8")) == [
    f"{i:03d}" for i in range(1,101)]
drawings = {}
for i, name in enumerate(names,1):
    src = (project / "figures" / (name+".tex")).read_text(encoding="utf-8")
    assert src.count(r"\begin{tikzpicture}") == src.count(r"\end{tikzpicture}") == 1
    assert r"\includegraphics" not in src and main.count("{" + name + "}") == 2
    drawings[i] = src

def check_curve(fig, index, xr, yr, expected, width=4.48, height=1.79):
    paths = re.findall(r"plot coordinates \{(.*?)\};", drawings[fig], re.S)
    coords = re.findall(r"\(([-\d.]+),([-\d.]+)\)", paths[index])
    assert len(coords)>1
    for u,v in coords:
        x = xr[0]+float(u)*(xr[1]-xr[0])/width
        y = yr[0]+float(v)*(yr[1]-yr[0])/height
        assert isclose(y, expected(x), rel_tol=4e-5, abs_tol=2e-4), (fig,index,x,y,expected(x))

def bar_labels(fig):
    return [float(x) for x in re.findall(r"\\node\[above,inner sep=1pt\] at \([-\d.,]+\) \{\\\(([-\d.]+)\\\)\}", drawings[fig])]

# Linear optimization and the dual bounds.
corners={(0,0),(4,0),(4,2),(2,4),(0,4)}
assert max(3*x+2*y for x,y in corners)==16
assert [(x,y) for x,y in corners if 3*x+2*y==16]==[(4,2)]
assert {p for p in corners if sum(p)==6}=={(4,2),(2,4)}
u,v,w=1,0,2
assert u+w>=3 and v+w>=2 and 4*u+4*v+6*w==16
check_curve(11,0,(0,10),(0,22),lambda b: min(3*b,2*b+4,20))
check_curve(13,0,(0,4),(0,22),lambda c: 2*c+8,width=4,height=22)
check_curve(13,1,(0,4),(0,22),lambda c: 4*c+4,width=4,height=22)
integer=[(x,y) for x,y in product(range(5),repeat=2) if 2*(x+y)<=7]
assert len(integer)==10 and max(3*x+2*y for x,y in integer)==9
assert max(3*x+2*y for x,y in [(0,0),(3,0),(3,F(1,2)),(0,F(7,2))])==10
assert all(max(0,x+y-1)==min(x,y)==x*y for x,y in product(range(2),repeat=2))

# Independently enumerate transportation, assignment and combinatorial cases.
c=((2,4,5),(3,1,3))
best=[]
for row in product(range(3),range(4),range(3)):
    if sum(row)==4:
        other=tuple(d-x for d,x in zip((2,3,2),row))
        best.append(sum(a*b for costs,values in zip(c,(row,other)) for a,b in zip(costs,values)))
assert min(best)==17
assert [[c[i][j]-(0,-2)[i]-(2,3,5)[j] for j in range(3)] for i in range(2)]==[[0,1,0],[3,0,0]]
check_curve(25,0,(0,2),(16.6,19.4),lambda t:17+t)
cost=((4,1,6),(2,5,3),(6,4,2))
vals=[sum(cost[i][j] for i,j in enumerate(p)) for p in permutations(range(3))]
assert min(vals)==5 and bar_labels(28)==vals
check_curve(30,0,(0,5),(7,17),lambda z:abs(z)+3*abs(z-2)+2*abs(z-5))
items=((2,3),(3,4),(4,5))
subsets=[tuple(items[i] for i in subset) for n in range(4) for subset in combinations(range(3),n)]
values=[max(sum(v for _,v in s) for s in subsets if sum(w for w,_ in s)<=c) for c in range(7)]
assert bar_labels(31)==values==[0,0,3,4,5,7,8]
tasks=((0,2,3),(1,3,6),(2,4,4),(3,5,5))
allowed=[sum(tasks[i][2] for i in idx) for k in range(5) for idx in combinations(range(4),k)
         if all(tasks[i][1]<=tasks[j][0] for i,j in zip(idx,idx[1:]))]
assert max(allowed)==11
objectives=((1,5),(2,3),(4,2),(3,4),(5,4))
assert [p for p in objectives if not any(q!=p and q[0]<=p[0] and q[1]<=p[1] for q in objectives)]==list(objectives[:3])
check_curve(40,3,(0,1),(.8,5.2),lambda w:min(w*x+(1-w)*y for x,y in objectives))

# Exhaustively verify shortest route, minimum spanning tree, and an integral flow.
arcs={("S","A"):2,("S","B"):5,("A","B"):1,("A","T"):5,("B","T"):2}
def paths(v):
    if v=="T":
        return [0]
    return [w+l for (a,b),w in arcs.items() if a==v for l in paths(b)]
assert sorted(paths("S"))==[5,7,7]
tree_edges=[("A","B",1),("A","D",2),("B","D",3),("B","C",4),("D","C",5)]
def connected(edges):
    reached={"A"}
    for _ in range(3):
        for u,v,_ in edges:
            if u in reached or v in reached:
                reached.update((u,v))
    return len(reached)==4
assert min(sum(w for _,_,w in edges) for edges in combinations(tree_edges,3) if connected(edges))==7
flows=[(a+b,(a,b,c,d,e)) for a,b,c,d,e in product(range(4),range(3),range(2),range(3),range(4))
       if a==c+d and b+c==e]
assert max(v for v,_ in flows)==5 and (5,(3,2,1,2,3)) in flows
check_curve(50,2,(0,4),(2.7,7.5),lambda k:max(7-k,4))
check_curve(51,0,(-1.2,1.2),(-.08,1.38),lambda x:x*x)
check_curve(52,1,(-1,1.8),(-1.8,3.4),lambda x:2*x-1)
check_curve(53,0,(0,3),(0,4.3),lambda x:(x-2)**2)
check_curve(55,0,(-1.5,1.5),(-.06,1.8),lambda x:(x*x-1)**2)
for i,k in enumerate((.6,-.6,-1)):
    check_curve(56,i,(0,6),(-1.12,1.12),lambda n,k=k:k**round(n))
check_curve(57,0,(0,3),(-4.4,2.5),lambda x:2*x-4)
check_curve(59,1,(0,10),(.9,2.1),lambda p:(p+2)/(p+1))

# Inventory, queuing, regression and dynamics.
q=sqrt(600)
assert isclose(1200/q,2*q)
check_curve(61,2,(8,50),(0,160),lambda q:1200/q+2*q)
p=(F(1,10),F(3,10),F(4,10),F(2,10))
loss=[sum(prob*(3*max(d-q,0)+2*max(q-d,0)) for d,prob in enumerate(p,1)) for q in range(5)]
assert bar_labels(65)==list(map(float,loss)) and loss.index(min(loss))==3
check_curve(67,0,(0,.92),(0,13),lambda r:1/(1-r))
assert F(3,5)/(1-F(3,5))==F(3,5-3)==F(3,2)
p_stay=F(3,5)
assert F(4,5)*p_stay+F(3,10)*(1-p_stay)==p_stay
xy=((0,1),(1,2),(2,2),(3,4))
mx,my=F(sum(x for x,_ in xy),4),F(sum(y for _,y in xy),4)
b=sum((x-mx)*(y-my) for x,y in xy)/sum((x-mx)**2 for x,y in xy)
a=my-b*mx
assert a==b==F(9,10)
check_curve(72,0,(0,3.2),(0,4.45),lambda x:a+b*x)
errors=[y-a-b*x for x,y in xy]
assert sum(errors)==sum(x*e for (x,_),e in zip(xy,errors))==0
check_curve(77,0,(0,12),(.35,2.12),lambda lam:8/(4+lam))
check_curve(83,1,(0,10),(0,110),lambda t:100*exp(.7*t)/(exp(.7*t)+9))
check_curve(84,0,(0,100),(0,20),lambda n:17.5-.007*(n-50)**2)
for i,k in enumerate((1,-1)):
    check_curve(86,i,(0,7),(0,13),lambda t,k=k:6+k*6*exp(-.6*t))
transient=[F(1)]
for _ in range(7):
    transient.append(F(4,5)*transient[-1]+F(3,10)*(1-transient[-1]))
check_curve(87,0,(0,7),(.55,1.05),lambda t:transient[round(t)])
obs=[2,2,8,2,2,2,2]
check_curve(88,1,(1,7),(0,9),lambda t:sum(obs[round(t)-3:round(t)])/3)
check_curve(90,0,(4,100),(0,1.1),lambda n:sqrt(4/n))

# Recompute the audit cases without assuming the proposed answer.
assert min(a+b for a,b in product(range(8),repeat=2) if a>=2 and b>=1 and a+b>=3)==3
options=[(sum(c for keep,(c,_) in zip(sel,((3,6),(2,5),(4,8))) if keep),
          sum(v for keep,(_,v) in zip(sel,((3,6),(2,5),(4,8))) if keep))
         for sel in product((0,1),repeat=3)]
assert [max(v for c,v in options if c<=cap) for cap in (5,6)]==[11,13]
assert F(3,10)*(1-F(1,2))+F(7,10)*F(1,2)==F(1,2)
assert next(x for x in range(8) if x>=4 and x>=7)==7
assert [next(x for x in range(8) if sum(prob for d,prob in ((4,.85),(7,.15)) if d<=x)>=level)
        for level in (.8,.9)]==[4,7]
now=0
waits=[]
for arrival,duration in ((0,3),(1,2),(4,1)):
    now=max(now,arrival)
    waits.append(now-arrival)
    now+=duration
assert waits==[0,2,1] and now==6
assert 12+2*4==5*4==20

print("PASS: 100 editable TikZ figures, 100 review entries, and independently recomputed examples.")
