"""第52轮：两个精确构型在 Q(sqrt(3)) 上的回归核验，无第三方依赖。"""
from fractions import Fraction as F
from itertools import combinations

class Q:
    def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
    @staticmethod
    def of(x): return x if isinstance(x,Q) else Q(x)
    def __add__(self,x):
        x=Q.of(x); return Q(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self): return Q(-self.a,-self.b)
    def __sub__(self,x): return self+-Q.of(x)
    def __rsub__(self,x): return Q.of(x)+-self
    def __mul__(self,x):
        x=Q.of(x); return Q(self.a*x.a+3*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=Q.of(x); d=x.a*x.a-3*x.b*x.b
        return self*Q(x.a/d,-x.b/d)
    def __eq__(self,x):
        x=Q.of(x); return (self.a,self.b)==(x.a,x.b)

n=0
def ck(t):
    global n
    assert t
    n+=1
def p(x,y): return Q.of(x),Q.of(y)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,t): return tuple(x*t for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def dist(a,b): return norm(sub(a,b))
def foot(x,a,b):
    d=sub(b,a); return add(a,mul(d,dot(sub(x,a),d)/norm(d)))
def bary(v,w): return tuple(sum(w[j]*v[j][i] for j in range(3))/sum(w) for i in range(2))

# 116、196、197、199：同一非等腰钝角三角形。
A,B,C=p(0,1),p(-1,0),p(3,0)
O,K=p(1,-1),p(F(-1,7),F(4,7))
P=p(Q(-19,16)/37,Q(40,-22)/37); S=p(Q(-19,-16)/37,Q(40,22)/37)
v=[A,B,C]; w=[dist(B,C),dist(C,A),dist(A,B)]
ck(K==bary(v,w))
for a in v: ck(dist(a,O)==5)
for x in [P,S]:
    z=[w[i]*dist(x,v[i]) for i in range(3)]
    ck(z[0]==z[1]==z[2])
    ck(cross(sub(x,O),sub(K,O))==0)
ck(mul(sub(P,O),Q(5)/dist(P,O))==sub(S,O))
ck(dist(P,O)*dist(S,O)==25)
for i,j,U,r2 in [(0,1,p(F(5,3),F(8,3)),F(80,9)),(1,2,p(-2,0),F(5)),(2,0,p(F(-3,7),F(8,7)),F(80,49))]:
    ck(U==mul(sub(mul(v[i],w[i]),mul(v[j],w[j])),Q(1)/(w[i]-w[j])))
    ck(r2==w[i]*w[j]*dist(v[i],v[j])/((w[i]-w[j])*(w[i]-w[j])))
    for x in [P,S]: ck(dist(x,U)==r2)
    ck(dist(U,O)==Q.of(r2)+5)
    ck(cross(sub(U,v[i]),sub(v[j],v[i]))==0)
# 198：沿用3-4-5直角三角形，非退化等边垂足三角形。
A,B,C=p(0,3),p(0,0),p(4,0); v=[A,B,C]
P=p(Q(-414,384)/193,Q(-48,162)/193)
w=[dist(B,C),dist(C,A),dist(A,B)]
z=[w[i]*dist(P,v[i]) for i in range(3)];ck(z[0]==z[1]==z[2])
f=[]
for i in range(3):
    a,b=v[(i+1)%3],v[(i+2)%3]; x=foot(P,a,b);f.append(x)
    ck(dot(sub(P,x),sub(b,a))==0)
    ck(cross(sub(x,a),sub(b,a))==0)
l=[dist(a,b) for a,b in combinations(f,2)];ck(l[0]==l[1]==l[2]);ck(l[0]!=0)
# 202：双费马点来自统一内外作等边三角形；再核验割线和圆幂。
O,N,T,L=p(2,F(3,2)),p(1,F(3,4)),p(F(2,3),F(1,2)),p(F(191,224),F(167,84))
F1=p(Q(162,-16)/193,Q(384,-138)/193);F2=p(Q(162,16)/193,Q(384,138)/193)
for sign,X in [(-1,F1),(1,F2)]:
    for i in range(3):
        a,b=v[(i+1)%3],v[(i+2)%3];d=sub(b,a)
        e=add(mul(add(a,b),F(1,2)),mul((-d[1],d[0]),Q(0,F(sign,2))))
        ck(dist(e,a)==dist(e,b)==dist(a,b))
        ck(cross(sub(X,v[i]),sub(e,v[i]))==0)
for a in v: ck(dist(a,O)==F(25,4))
ck(N==mul(O,F(1,2)))  # 直角顶点B为垂心。
ck(T==sub(mul(bary(v,[Q(1)]*3),2),O))
for x in [N,F1,F2]: ck(dist(x,L)==dist(O,L))
ck(cross(sub(O,T),sub(N,T))==0)
ck(cross(sub(F1,T),sub(F2,T))==0)
ck(dot(sub(F1,T),sub(F2,T))==dot(sub(O,T),sub(N,T)))
# 211：四组有向重心权重和内外角平分线。
I,Ia,Ib,Ic=p(1,1),p(3,-3),p(6,6),p(-2,2)
for X,w,r2 in [(I,[4,5,3],1),(Ia,[-4,5,3],9),(Ib,[4,-5,3],36),(Ic,[4,5,-3],4)]:
    w=list(map(Q.of,w));ck(X==bary(v,w));ck([t*t for t in w]==[dist(B,C),dist(C,A),dist(A,B)])
    for a,b in [(A,B),(B,C),(C,A)]: ck(dist(X,foot(X,a,b))==r2)
for a,U,V,W in [(A,Ia,Ib,Ic),(B,Ib,Ia,Ic),(C,Ic,Ia,Ib)]:
    ck(cross(sub(I,a),sub(U,a))==0)
    ck(cross(sub(V,a),sub(W,a))==0)
    ck(dot(sub(U,a),sub(V,a))==0)
print(f'第52轮：{n}项精确断言通过；不替代一般定理证明或整书验收。')
