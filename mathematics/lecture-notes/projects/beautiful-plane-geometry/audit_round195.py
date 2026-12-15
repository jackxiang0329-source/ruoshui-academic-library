from pathlib import Path
from itertools import combinations
from hashlib import sha1
from math import sin,cos,pi,hypot,comb
from collections import Counter
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
counts=Counter()
def ck(k,v):
    assert v,k
    counts[k]+=1
hashes={'crossinglemma':'298a1b2d2b6a38edbe73a6d75bdd46324b4637cb','szemereditrotter':'609b274a387a7174726041879f08559bc4282fe2','convexquadcount':'5a2eb9d364dffff378af1c1a2888982c26b739b9','hullperimeter':'d4f2e886f74422cf6d529b253d58166606875624'}
for name,h in hashes.items():
    b=(root/'figures'/f'{name}.tex').read_bytes()
    ck('hash',sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==h)
def o(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def cross(a,b,c,d): return o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0
def crossing(p): return sum(cross(*a,*b) for a,b in combinations(list(combinations(p,2)),2))
for n in range(4,21):
    x=crossing([(i,i*i) for i in range(n)]); e=comb(n,2)
    ck('283',x==comb(n,4))
    if e>=4*n: ck('283',64*n*n*x>=e**3)
p=[(cos((90+40*i)*pi/180),sin((90+40*i)*pi/180)) for i in range(9)]
ck('283',crossing(p)==126);ck('283',cross(p[0],p[4],p[2],p[6]));ck('283',36**3==9*64*9**2)
for a in range(2,13):
    for b in range(2,13):
        e=[((x,y),(x+1,y)) for x in range(a-1) for y in range(b)]+[((x,y),(x,y+1)) for x in range(a) for y in range(b-1)]
        m=a*b;n=a+b;I=2*m
        ck('284',len(e)==I-n);ck('284',I<=n+max(4*m,(32*m*m*n*(n-1))**(1/3)))
        for u,v in combinations(e,2): ck('284',not cross(*u,*v))
p=[(0,0),(8,0),(0,8),(1,1),(1,2)]
for t in combinations(p,3): ck('285',o(*t)!=0)
ck('285',crossing(p)==1);ck('285',cross(p[0],p[4],p[2],p[3]));ck('285',crossing([(0,0),(30,0),(37,21),(6,28)])==1)
from random import Random
rng=Random(195)
for _ in range(150):
    p=[]
    while len(p)<7:
        q=(rng.randint(-50,50),rng.randint(-50,50))
        if q not in p and all(o(a,b,q)!=0 for a,b in combinations(p,2)): p.append(q)
    inner=0
    for a,b,c in combinations(p,3):
        for d in p:
            s=[o(a,b,d),o(b,c,d),o(c,a,d)]
            inner+=all(x>0 for x in s) or all(x<0 for x in s)
    x=crossing(p);ck('285',x==comb(7,4)-inner);ck('285',5*x>=comb(7,4))
for n in range(3,21):
    for k in range(1,n): ck('286',2*n*sin(pi*k/n)+1e-12>=2*n*sin(pi/n))
p=[(1.85*cos((90+72*i)*pi/180),1.85*sin((90+72*i)*pi/180)) for i in range(5)]
order=[0,2,4,1,3]
def length(q): return sum(hypot(p[i][0]-p[j][0],p[i][1]-p[j][1]) for i,j in zip(q,q[1:]+q[:1]))
ck('286',abs(length(order)/length(list(range(5)))-2*cos(pi/5))<1e-12)
for t in range(360):
    v=[x*cos(t*pi/180)+y*sin(t*pi/180) for x,y in p]
    ck('286',sum(abs(v[i]-v[j]) for i,j in zip(order,order[1:]+order[:1]))+1e-12>=2*(max(v)-min(v)))
print(dict(counts), 'total',sum(counts.values()))
