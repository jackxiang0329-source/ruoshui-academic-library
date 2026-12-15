"""第50轮：六直线链及其反演圆链的精确有理数构型复验。"""
from fractions import Fraction as F
from itertools import combinations as comb

I=tuple(range(1,7))
n=0
def ck(x):
    global n
    assert x
    n+=1
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,s): return tuple(x*s for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def solve(a,b,x,y):
    d=cross(a,b)
    ck(d!=0)
    return ((x*b[1]-y*a[1])/d,(a[0]*y-b[0]*x)/d)
def circle(a,b,c):
    u=solve(mul(sub(b,a),2),mul(sub(c,a),2),norm(b)-norm(a),norm(c)-norm(a))
    return u,norm(sub(u,a))
def on(p,c): return norm(sub(p,c[0]))==c[1]
def other(a,b,q):
    v=sub(b,a)
    ck(norm(v)!=0)
    return sub(mul(add(a,mul(v,dot(sub(q,a),v)/norm(v))),2),q)
def inv(p):
    ck(norm(p)!=0)
    return mul(p,1/norm(p))
def ic(c):
    u,r2=c
    k=norm(u)-r2
    ck(k!=0)
    return mul(u,1/k),r2/k**2

cs={i:(F(x,5),F(y,5)) for i,(x,y) in enumerate([(4,-2),(5,5),(-4,-5),(6,0),(-3,6),(-6,-1)],1)}
p={s:solve(mul(cs[s[0]],2),mul(cs[s[1]],2),F(1),F(1)) for s in comb(I,2)}
for s,z in p.items():
    for i in s: ck(2*dot(cs[i],z)==1)
C={s:circle(*(p[t] for t in comb(s,2))) for s in comb(I,3)}
for s,c in C.items():
    for t in comb(s,2): ck(on(p[t],c))
for s in comb(I,4):
    a,b=s[:3],s[:2]+s[3:]
    p[s]=other(C[a][0],C[b][0],p[s[:2]])
    for t in comb(s,3): ck(on(p[s],C[t]))
for s in comb(I,5):
    ts=list(comb(s,4))
    C[s]=circle(*(p[t] for t in ts[:3]))
    ck(len(set(p[t] for t in ts))==5)
    for t in ts: ck(on(p[t],C[s]))
p[I]=other(C[I[:5]][0],C[I[:4]+I[5:]][0],p[I[:4]])
for t in comb(I,5):
    ck(on(p[I],C[t]))
    ck(p[I]!=p[t[:4]])
ci={s:ic(c) for s,c in C.items() if len(s)==5}
pi={s:inv(z) for s,z in p.items() if len(s)>=4}
for s,c in ci.items():
    for t in comb(s,4): ck(on(pi[t],c))
    ck(on(pi[I],c))
for s in comb(I,2):
    z=inv(p[s])
    for i in s: ck(on(z,(cs[i],norm(cs[i]))))
# 216 局部图的直线裁切窗口。
for i,(a,b) in cs.items():
    if i>5: continue
    box=(F(-4,5),F(19,10),F(-6,5),F(13,10))
    hits=[]
    for x in box[:2]:
        if b:
            y=(F(1,2)-a*x)/b
            if box[2]<=y<=box[3]: hits.append((x,y))
    for y in box[2:]:
        if a:
            x=(F(1,2)-b*y)/a
            if box[0]<=x<=box[1]: hits.append((x,y))
    ck(len(set(hits))==2)
# 036 的六条单位圆切线与三条主对角线。
ts=[F(0),F(1,2),F(2),F(-3),F(-1),F(-1,3)]
T=[((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in ts]
V=[solve(T[i],T[(i+1)%6],F(1),F(1)) for i in range(6)]
for i,v in enumerate(V):
    ck(dot(v,T[i])==1)
    ck(dot(v,T[(i+1)%6])==1)
    ck(norm(T[i])==1)
a,b=V[0],V[3]
c,d=V[1],V[4]
v=sub(b,a)
w=sub(d,c)
P=add(a,mul(v,cross(sub(c,a),w)/cross(v,w)))
for i in range(3): ck(cross(sub(P,V[i]),sub(V[i+3],V[i]))==0)
# 计数与本轮实际计算一致；生成五线图反演四阶点时还有5次非零断言。
for s in comb(I[:5],4): inv(p[s])
assert n==395,n
print(f"第50轮精确有理数断言：{n}项通过；不是一般定理证明或全书终审。")
