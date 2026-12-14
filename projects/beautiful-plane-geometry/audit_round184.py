from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from math import sqrt, sin, cos, pi
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'tangentparallelfamily':'8d712203a726137c31db3d38c73a42e4ac5217ac','commontangents':'cf97d4c533d1f1df0bc532f5c29e936caea28d23','ponceletellipses':'4d013f39960364fea0fac644cc4f6dbec7180bcb','bicentriccontact':'4444d109fd7fa98443079ac0d2e744ba27b4dfa1'}
counts={}; residual=0.; section='hash'; tol=1e-9
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,float(e)); counts[section]=counts.get(section,0)+1
def exact(a,b):
    assert a==b,(section,a,b); counts[section]=counts.get(section,0)+1
def ok(v): exact(bool(v),True)
def dot(a,b):return (a.conjugate()*b).real
def cross(a,b):return (a.conjugate()*b).imag
def sq(p):return sum(x*x for x in p)
def sub(p,q):return tuple(x-y for x,y in zip(p,q))
def dp(p,q):return sum(x*y for x,y in zip(p,q))
def cp(p,q):return p[0]*q[1]-p[1]*q[0]
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();exact(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),h)
section='239'
for k in [F(1,2),F(1),F(2)]:
    for a in [F(1,2),F(1),F(3)]:
        for b in [F(1,3),F(1),F(2)]:
            alpha=k*k/(2*a);beta=k*k/(2*b);m=(alpha-beta)/2;s=(alpha+beta)/2
            exact(s*s-m*m,alpha*beta)
            for sign in [-1,1]:
                chain=[]
                for i in range(5):
                    t=sign*(2*s+2*i*s);D=t*t-alpha*beta;ok(D>0);C=(k*k*m/D,k*k*t/D);r=k*k*s/D
                    exact(sq(sub(C,(a,0))),(a+r)**2);exact(sq(sub(C,(-b,0))),(b+r)**2);ok(sq(C)>r*r)
                    den=sq(C)-r*r;exact(tuple(k*k*x/den for x in C),(m,t));exact(k*k*r/den,s)
                    for j,(Q,q) in enumerate(chain):
                        dist=sq(sub(C,Q));exact(dist==(r+q)**2,j==i-1);ok(dist>=(r+q)**2)
                    chain.append((C,r))
            # Exact boundary: |t|^2=alpha*beta makes the inverse denominator zero.
            exact(s*s-m*m-alpha*beta,0)
for t in [F(1),F(2),F(3)]:
    r=F(1,2)/(t*t-F(1,4));y=t/(t*t-F(1,4));exact(y*y+1,(1+r)**2)
section='240'
for r in [.5,.7,1,1.2,2,3]:
    for s in [.5,.7,1,1.2,2,3]:
        for d in sorted(set([.1,.5,1,2,4,8,abs(r-s),r+s])-{0}):
            for e in [1,-1]:
                q=r-e*s;n=q/d;v=1-n*n;N=0 if v<-tol else 1 if abs(v)<=tol else 2
                want=0 if d<abs(q)-tol else 1 if abs(d-abs(q))<=tol else 2;exact(N,want)
                for ny in ([] if N==0 else [0] if N==1 else [-sqrt(v),sqrt(v)]):
                    z=complex(n,ny);U=r*z;V=d+e*s*z;ck(abs(z),1);ck(abs(U),r);ck(abs(V-d),s);ck(dot(z,V),r);ck(dot(V-U,z));ck(abs(V-U)**2,d*d-q*q)
                    if N==1:ck(U,V)
                    elif q:ck(dot(z,complex(r*d/q)),r)
                    else:ck(n)
section='241'
# In the unit circle, a supporting normal gives the ordered chord endpoints.
# The next chord to -P has the perpendicular normal; test exact support identity.
for a2 in [.04,.16,.36,.5,.64,.84,.96]:
    for angle in [0,.3,1.1]:
        u=complex(cos(angle),sin(angle));b2=1-a2
        def support(n):return a2*dot(n,u)**2+b2*cross(u,n)**2
        for i in range(72):
            n=complex(cos(i*pi/36),sin(i*pi/36));v=1j*n;h=sqrt(support(n));L=sqrt(1-h*h);P=h*n-L*v;R=h*n+L*v
            ck(abs(P),1);ck(abs(R),1);ck(dot(n,P)**2,support(n));ck(dot(v,R)**2,support(v));ck(dot(n,-P)**2,support(-n));ck(dot(v,-R)**2,support(-v));ok(cross(P,R)>0);ok(cross(R,-P)>0);ok(abs(P-R)>0 and abs(P+R)>0)
# Verify density derivative identity for shifted, rotated ellipses (not asserting closure).
for a,b in [(.25,.4),(.4,.65),(.7,.35)]:
    for I in [0j,.1+.05j,-.15+.1j]:
        for angle in [0,.5]:
            u=complex(cos(angle),sin(angle))
            def A(z):return u*complex(a*a*dot(z,u),b*b*cross(u,z))
            def T(z):return sqrt((dot(z-I,u)/a)**2+(cross(u,z-I)/b)**2-1)
            for i in range(36):
                n=complex(cos(i*pi/18),sin(i*pi/18));v=1j*n;h0=sqrt(dot(n,A(n)));h=dot(n,I)+h0;Y=I+A(n)/h0;L=sqrt(1-h*h);P=h*n-L*v;Q=h*n+L*v;s1=dot(P-Y,v);s2=dot(Q-Y,v)
                ok(s1<0<s2);ck(dot(n,Y),h);ck(abs(P),1);ck(abs(Q),1);ck(abs(s1)/L/T(P),s2/L/T(Q))
exact(F(16,25)+F(9,25),1);exact(F(16,25)**2/F(16,25)+F(9,25)**2/F(9,25),1)
section='242'
# Arbitrary convex circumscribed quadrilaterals via four supporting normals.
for a in [.45,.8,1.2,1.6]:
    for b in [1.8,2.2,2.7]:
        for c in [3.7,4.3,4.8,5.2]:
            angles=[0,a+b/3,b,c]
            if not all(0<y-x<pi for x,y in zip(angles,angles[1:]+[2*pi])):continue
            T=[complex(cos(t),sin(t)) for t in angles]
            V=[(T[i-1]+T[i])/(1+dot(T[i-1],T[i])) for i in range(4)]
            E,Ft,G,H=T;A,B,C,D=V
            K=E+cross(Ft-E,H-Ft)/cross(G-E,H-Ft)*(G-E)
            for i in range(4):ck(dot(T[i],V[i]),1);ck(dot(T[i],V[(i+1)%4]),1)
            ck(cross(K-A,C-A));ck(cross(K-B,D-B))
            # Compare cosine-zero criteria without assuming cyclicity.
            alpha=pi-(angles[1]-angles[0]);gamma=pi-(angles[3]-angles[2]);ck(abs(dot(G-E,H-Ft))/(abs(G-E)*abs(H-Ft)),abs(cos(pi-(alpha+gamma)/2)))
A=(F(1),F(-2));B=(F(1),F(3,2));C=(F(-11,13),F(19,26));D=(F(-17,15),F(-2,5));V=[A,B,C,D]
E=(F(1),F(0));Ft=(F(-5,13),F(12,13));G=(F(-63,65),F(16,65));H=(F(-3,5),F(-4,5));T=[E,Ft,G,H];I=(F(31,48),F(-1,4));K=(F(-31,65),F(12,65))
for i,p in enumerate(T):
    X,Y=V[i],V[(i+1)%4];exact(sq(p),1);exact(dp(p,X),1);exact(dp(p,Y),1);ok(dp(sub(p,X),sub(p,Y))<0)
for p in V:exact(sq(sub(p,I)),F(7345,2304))
for X,Y in [(A,C),(B,D),(E,G),(Ft,H)]:exact(cp(sub(K,X),sub(Y,X)),0)
exact(dp(sub(G,E),sub(H,Ft)),0);exact(dp(sub(C,A),sub(D,B)),F(-5,4))
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
