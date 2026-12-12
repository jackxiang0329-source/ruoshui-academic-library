from fractions import Fraction as F
from itertools import product, combinations
from math import sqrt, hypot
S=[(1,*s) for s in product([1,-1],repeat=3)]; E=[s for s in S if s[1]*s[2]*s[3]==1]; O=[s for s in S if s not in E]
def canonical(s):return tuple(x*s[0] for x in s)
def flip(s,i):return canonical(tuple(-x if j==i else x for j,x in enumerate(s)))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,k):return tuple(x*k for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def solve(a,b,c,d,e,f):
 det=a*d-b*c
 if not det: return None
 return ((e*d-b*f)/det,(a*f-e*c)/det)
def lin(u,v,a,b):return solve(*u,*v,a,b)
def circ(p):
 a,b,c=p[:3]; o=lin(mul(sub(b,a),2),mul(sub(c,a),2),dot(b,b)-dot(a,a),dot(c,c)-dot(a,a)); return o,dot(sub(a,o),sub(a,o))
def power(p,c):o,r2=c; return dot(sub(p,o),sub(p,o))-r2
# rational half-angle tangents, near -49,6,29,50 deg
T=[F(-5,11),F(1,19),F(1,4),F(7,15)]
n=[((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in T]; h=[1/(2*v[0]) for v in n]
V={(i,j):lin(n[i],n[j],h[i],h[j]) for i,j in combinations(range(4),2)}
X={}; C={}; Y={}; D=[]
for s in S:
 for i in range(4):
  j,k,l=[j for j in range(4) if j!=i]
  X[s,i]=lin(sub(mul(n[j],s[j]),mul(n[k],s[k])),sub(mul(n[j],s[j]),mul(n[l],s[l])),s[j]*h[j]-s[k]*h[k],s[j]*h[j]-s[l]*h[l])
 C[s]=circ([X[s,i] for i in range(4)]); assert all(power(X[s,i],C[s])==0 for i in range(4))
for s in E:
 for i in range(4):
  t=flip(s,i); a=X[s,i]; o,r=C[s]; p,q=C[t]; u=sub(p,o); y=sub(mul(add(o,mul(u,dot(sub(a,o),u)/dot(u,u))),2),a); Y[s,i]=y; assert power(y,C[s])==power(y,C[t])==0; assert a!=y
  for j in range(4):
   if j!=i:assert dot(sub(y,X[s,j]),sub(y,X[t,j]))==0
for i in range(4):
 for s,t in combinations(E,2):
  a,b=X[s,i],X[t,i]; o=mul(add(a,b),F(1,2)); D.append((i,s,t,o,dot(sub(a,o),sub(a,o))))
P=set([X[s,i] for s in E for i in range(4)]+list(Y.values())); assert len(P)==32
assert len(set((d[3],d[4]) for d in D))==24
assert all(sum(power(p,(d[3],d[4]))==0 for d in D)==3 for p in P)
assert all(dot(sub(C[s][0],C[t][0]),sub(C[s][0],C[t][0]))==C[s][1]+C[t][1] for s in E for t in O)
assert all(dot(C[s][0],C[s][0])-C[s][1]==dot(C[E[0]][0],C[E[0]][0])-C[E[0]][1] for s in E)
assert all(dot(C[s][0],C[s][0])-C[s][1]==dot(C[O[0]][0],C[O[0]][0])-C[O[0]][1] for s in O)
# exact check all triples: if radical axes coincide, check common intersections using distance to line (not needed for this sample if no coincident axes with real intersections).
triple_points=set(); coincident=0
for a,b,c in combinations(D,3):
 o,r=a[3:]; p,s=b[3:]; q,t=c[3:]; u=mul(sub(p,o),2); v=mul(sub(q,o),2); A=dot(p,p)-s-dot(o,o)+r; B=dot(q,q)-t-dot(o,o)+r
 z=lin(u,v,A,B)
 if z is not None:
  if power(z,(o,r))==0:triple_points.add(z)
 else:
  # concentric unequal circles: no intersection
  if u==(0,0) or v==(0,0):continue
  if u[0]*B==v[0]*A and u[1]*B==v[1]*A:
   coincident+=1
   assert (A-dot(u,o))**2>r*dot(u,u), 'coincident axes with intersections'
assert triple_points == P | set(V.values())
assert all(sum(power(p,(d[3],d[4]))==0 for d in D)==8 for p in V.values())
assert len(P | set(V.values()))==38
print('Exact sample verified:',len(P),'points,',len(D),'diameter circles,',len(triple_points),'triple intersections,',coincident,'coincident nonintersecting radical axes')
print('bounds',[(float(min(x[j] for x in P)),float(max(x[j] for x in P))) for j in range(2)])
print('circle bounds',[(min(float(o[j])-sqrt(float(r)) for o,r in C.values()),max(float(o[j])+sqrt(float(r)) for o,r in C.values())) for j in range(2)])
print('D bounds',[(min(float(o[j])-sqrt(float(r)) for _,_,_,o,r in D),max(float(o[j])+sqrt(float(r)) for _,_,_,o,r in D)) for j in range(2)])

# 48 exact midpoint incidences used by the synthetic proof.
for s in E:
 for i in range(4):
  t=flip(s,i); o=C[s][0]; p=C[t][0]; J=X[s,i]; K=mul(add(o,p),F(1,2)); L=sub(mul(K,2),J)
  for j in range(4):
   if j==i: continue
   H=mul(add(X[s,j],X[t,j]),F(1,2)); tri=circ([V[k,l] for k,l in combinations([q for q in range(4) if q!=j],2)])
   assert power(H,tri)==0 and dot(sub(H,o),sub(H,p))==0 and dot(sub(L,H),sub(H,J))==0
print('All 48 midpoint incidences verified exactly.')
