"""第五、六章有限回归，不代替一般数学证明。"""
from math import sin,cos,pi,comb,hypot
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def sq(a): return a[0]**2+a[1]**2
def dist(a,b): return hypot(*sub(a,b))
checks=0
def ck(a,b):
    global checks
    assert abs(a-b)<=1e-8*(1+abs(a)+abs(b)),(a,b)
    checks+=1
for n in range(3,13):
    for j in range(1,21):
        p=(j/19-.5,sin(j))
        v=[(cos(2*pi*i/n),sin(2*pi*i/n)) for i in range(n)]
        for k in range(1,n):
            ck(sum(sq(sub(p,b))**k for b in v),n*sum(comb(k,l)**2*sq(p)**(k-l) for l in range(k+1)))
        t=[2*pi*(i+.19*sin(i*j))/n for i in range(n)]
        w=[(cos(x),sin(x)) for x in t]
        total=sum(cos((y-x)/2) for x,y in zip(t,t[1:]+[t[0]+2*pi]))-(n-2)
        for root in range(n):
            a=w[root]
            rr=0
            for i in range(1,n-1):
                b,c=w[(root+i)%n],w[(root+i+1)%n]
                rr+=abs(cross(sub(b,a),sub(c,a)))/(dist(a,b)+dist(b,c)+dist(c,a))
            ck(rr,total)
for j in range(1,121):
    A,B,C=(.031*j-.8,1.2+.07*(j%11)),(0,0),(4,0)
    O=(2,(sq(A)-4*A[0])/(2*A[1]))
    N=((A[0]+4-O[0])/2,(A[1]-O[1])/2)
    a,b,c=dist(B,C),dist(C,A),dist(A,B)
    area=abs(cross(sub(B,A),sub(C,A)))/2
    R=dist(A,O)
    for k in (-1,0,1,2):
        w=[-v if i==k else v for i,v in enumerate((a,b,c))]
        den=sum(w)
        I=tuple(sum(v*p[i] for v,p in zip(w,(A,B,C)))/den for i in (0,1))
        rr=2*area/den
        ck(dist(I,N),R/2-rr if k<0 else R/2+rr)
print(f"第五、六章有限回归：{checks}次通过")
