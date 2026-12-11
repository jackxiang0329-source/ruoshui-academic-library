"""第一轮合稿后审校回归；有限数值不代替数学证明。"""
from math import sqrt
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,t): return tuple(x*t for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sq(a): return dot(a,a)
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def rot(a): return (-a[1],a[0])
def norm(a): return sqrt(sq(a))
def foot(p,x,y):
    v=sub(y,x)
    return add(x,mul(v,dot(sub(p,x),v)/sq(v)))
checks=0
for i in range(1,161):
    A,B,C=(.025*i-1,1.5+.13*(i%9)),(0,0),(4.2,0)
    area=abs(cross(sub(B,A),sub(C,A)))/2
    S=sq(sub(A,B))+sq(sub(B,C))+sq(sub(C,A))
    for sign in (1,-1):
        def center(p,q):
            return sub(mul(add(p,q),.5),mul(rot(sub(q,p)),sign/(2*sqrt(3))))
        X,Y,Z=center(A,B),center(B,C),center(C,A)
        expected=S/6+sign*2*area/sqrt(3)
        for p,q in ((X,Y),(Y,Z),(Z,X)):
            assert abs(sq(sub(p,q))-expected)<1e-8*(1+2*abs(expected))
            checks+=1
        assert norm(sub(mul(add(add(X,Y),Z),1/3),mul(add(add(A,B),C),1/3)))<1e-10
        checks+=1
    a,b,c=norm(sub(B,C)),norm(sub(C,A)),norm(sub(A,B))
    I=mul(add(add(mul(A,a),mul(B,b)),mul(C,c)),1/(a+b+c))
    D,E,F=foot(I,B,C),foot(I,C,A),foot(I,A,B)
    for t in (0,.2,.5,.8,1):
        dt,et,ft=[add(mul(I,1-t),mul(p,t)) for p in (D,E,F)]
        v,w=sub(dt,A),sub(et,B)
        X=add(A,mul(v,cross(sub(B,A),w)/cross(v,w)))
        assert abs(cross(sub(X,C),sub(ft,C)))<1e-8
        checks+=1
print(f"第一轮审校有限回归：{checks}次通过")
