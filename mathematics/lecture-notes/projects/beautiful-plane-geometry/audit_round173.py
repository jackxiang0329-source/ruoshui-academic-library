from pathlib import Path
from math import dist, sqrt, isclose
from hashlib import sha1
import sys
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected = {'medianperimeter':'dbe59a5e28191c72a33c173cc2e2b8feb37dc1a3','orthicperimeter':'b55ab9588d2e11bec22bb82e3b253b7674e2f7d5','orthicarea':'a0158d72d93eb6235bb753c065068cd148f0ec52'}
count=0
max_error=0.0
def check(a,b):
    global count,max_error
    err=abs(a-b)/max(1,abs(a),abs(b))
    assert err<=1e-9,(a,b,err)
    max_error=max(max_error,err)
    count+=1
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mid(a,b): return tuple((x+y)/2 for x,y in zip(a,b))
def area(a,b,c):
    u,v=sub(b,a),sub(c,a)
    return (u[0]*v[1]-u[1]*v[0])/2
def foot(p,a,b):
    v=sub(b,a); t=dot(sub(p,a),v)/dot(v,v)
    return tuple(x+t*y for x,y in zip(a,v))
for name,h in expected.items():
    raw=(root/(name+'.tex')).read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==h,name
    count+=1
for e in [.65,.1,.01,.001,.0001]:
    for u in [0,.1,.5,1,1.5]:
        A,B,C=(u,e),(0,0),(3,0)
        per=dist(A,B)+dist(B,C)+dist(C,A)
        m=sum(dist(p,mid(q,r)) for p,q,r in [(A,B,C),(B,C,A),(C,A,B)])
        assert .75<m/per<1
        count+=1
        if e==.0001 and u in [0,1.5]:
            assert abs(m/per-(1 if u==0 else .75))<.0001
            count+=1
for A,B,C in [((.5,2.4),(-2,0),(2,0)),((1,3),(0,0),(4,0))]+[((u,h),(0,0),(4,0)) for u in [-3,-1,0,.5,1,2,3,4,5,7] for h in [.25,1,2,3,8]]:
    D,E,F=foot(A,B,C),foot(B,C,A),foot(C,A,B)
    a,b,c=dist(B,C),dist(C,A),dist(A,B)
    ca,cb,cc=(b*b+c*c-a*a)/(2*b*c),(c*c+a*a-b*b)/(2*c*a),(a*a+b*b-c*c)/(2*a*b)
    for p,f,q,r in [(A,D,B,C),(B,E,C,A),(C,F,A,B)]: check(dot(sub(p,f),sub(r,q)),0)
    for x,y,z in [(E,F,a*abs(ca)),(F,D,b*abs(cb)),(D,E,c*abs(cc))]: check(dist(x,y),z)
    check(area(D,E,F)/area(A,B,C),2*ca*cb*cc)
    R=a*b*c/(4*abs(area(A,B,C)))
    check(a*ca+b*cb+c*cc,2*abs(area(A,B,C))/R)
    check(sum(dist(mid(B,C),p) for p in [E,F]),a)
print({'assertions':count,'max_normalized_residual':max_error,'tolerance':1e-9})
