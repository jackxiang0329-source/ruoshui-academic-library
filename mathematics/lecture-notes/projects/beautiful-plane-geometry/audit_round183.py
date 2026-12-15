from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from math import sqrt, sin, cos, pi
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'externallineparabola':'f62106321d252cedb34a5b5db5a9480e607f369f','internallineparabola':'5c2c69d1b68f3b318c35cd7cb24118b7d85ab8f7','twocircleshyperbola':'4d56544ff0ae3ba696b917a04a9a1201a61c0e65','conicdirectrix':'4fc3baf138849e5c4c6afcd85a53e037bae57f80'}
counts={}; residual=0.; section='hash'; tol=1e-9
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,float(e)); counts[section]=counts.get(section,0)+1
def exact(a,b):
    assert a==b,(section,a,b); counts[section]=counts.get(section,0)+1
def ok(v): exact(bool(v),True)
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();exact(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),h)
section='235'
for r in [F(1,2),F(1),F(3),F(5)]:
    for j in [r*f for f in [F(-2),F(-1),F(-1,2),F(0),F(1,2),F(1),F(2)]]:
        for h in [F(-2),F(0),F(3,2)]:
            for u in [F(i,2) for i in range(-16,17)]:
                x=h+u
                if j==-r:
                    exact(u*u==0,x==h)
                    if u==0:
                        for y in [r/2,r,2*r]:exact(u*u+(y-j)**2,(y+r)**2)
                    continue
                y=(u*u+j*j-r*r)/(2*(j+r))
                if j>r:ok(y>0)
                elif j==r:exact(y>0,u!=0)
                elif j>-r:exact(y>0,u*u>r*r-j*j)
                else:ok(y<0)
                if y>0:exact(u*u+(y-j)**2,(y+r)**2)
P=(F(2),F(7,6)); T=(F(12,13),F(21,13));exact(P[0]**2+(P[1]-2)**2,(P[1]+1)**2);exact(T[0]**2+(T[1]-2)**2,1);exact((T[0]-P[0])**2+(T[1]-P[1])**2,P[1]**2)
section='236'
for R in [F(1,2),F(1),F(3),F(5)]:
    for j in [R*f for f in [F(-2),F(-1),F(-1,2),F(0),F(1,3),F(1,2),F(1),F(2)]]:
        for u in [R*F(i,8) for i in range(-16,17)]:
            if j==R:
                if u==0:
                    for y in [R/4,R/2,3*R/4]:exact(u*u+(y-j)**2,(R-y)**2)
                else:ok(u*u>0)
                continue
            y=(R*R-j*j-u*u)/(2*(R-j))
            if abs(j)<R:
                exact(y>0,u*u<R*R-j*j);ok(y<R)
                if y>0:exact(u*u+(y-j)**2,(R-y)**2)
            else:ok(not 0<y<R)
        if abs(j)<R:
            y=(R+j)/2;ok(0<y<R);exact((y-j)**2,(R-y)**2)
exact(F(2)**2+(F(1)-1)**2,(3-1)**2)
section='237'
for d in [.5,1,2,4,8]:
    for a in [.5,1,2,4]:
        for b in [.5,1,2,4]:
            for r in [.25,.5,1,2,4]:
                L=a+r;M=b+r;delta=a-b
                x=(d*d+L*L-M*M)/(2*d);y2=L*L-x*x
                n=0 if y2<-tol else 1 if abs(y2)<=tol else 2
                want=0 if d<abs(delta) or d>L+M else 1 if d==abs(delta) or d==L+M else 2
                exact(n,want)
                if n:
                    for y in [sqrt(max(0,y2))] if n==1 else [sqrt(y2),-sqrt(y2)]:
                        A=abs(complex(x,y));B=abs(complex(x-d,y));ck(A,L);ck(B,M);ck(A-B,delta);ok(A>a)
                        if delta==0:ck(x,d/2)
                        elif abs(delta)<d:ck((x-d/2)**2/(delta*delta/4)-y*y/((d*d-delta*delta)/4),1)
                        elif delta==d:ok(x>d);ck(y)
                        else:ok(x<0);ck(y)
x=7/8;y=sqrt(495)/8;ck(abs(complex(x+2,y)),4);ck(abs(complex(x-2,y)),3);ck(x*x/.25-y*y/3.75,1)
section='238'
for a in [1,2,4]:
    for ratio in [.25,.5,.8,1.2,2]:
        c=a*ratio;b=sqrt(abs(a*a-c*c));e=c/a
        for t in range(24):
            if e<1:pts=[(a*cos(t*pi/12),b*sin(t*pi/12))]
            else:
                y=b*(t-12)/4;pts=[(s*a*sqrt(1+y*y/(b*b)),y) for s in [-1,1]]
            for x,y in pts:
                for s in [-1,1]:ck(abs(complex(x-s*c,y)),e*abs(x-s*a*a/c));ok(abs(x-s*a*a/c)>0)
for p in [.25,1,3]:
    for i in range(-20,21):
        y=i/4;x=y*y/(4*p);ck(abs(complex(x-p,y)),x+p)
for e in [.25,.5,1,1.2,2,4]:
    for d in [.5,1,3]:
        for i in range(48):
            t=2*pi*i/48;ct=cos(t);st=sin(t)
            if 1-e*ct>1e-10:
                r=e*d/(1-e*ct);x=d+r*ct;y=r*st;ok(x>0);ck(abs(complex(x-d,y)),e*abs(x))
            if 1+e*ct<-1e-10:
                r=-e*d/(1+e*ct);x=d+r*ct;y=r*st;ok(x<0);ck(abs(complex(x-d,y)),e*abs(x))
exact(F(1,4)+F(9,4)/3,1);exact(F(3,2),F(1,2)*3)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
