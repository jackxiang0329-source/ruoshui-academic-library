import mpmath as m
from math import comb
m.mp.dps=32
errs={k:[] for k in ['gap','mixed','joint','ratio']}
def check(k,x,y):
    e=abs(x-y); errs[k].append(e); assert e<m.mpf('1e-27'),(k,x,y,e)
def ordered3(fun):
    return 12*m.quad(lambda x:m.quad(lambda y:fun(x,y,1-x-y),[x,(1-x)/2]),[0,m.mpf(1)/3])
for i in range(3):
    for j in range(i,3):
        def f(x,y,z):
            t=(3*x,2*(y-x),z-y)
            return t[i]*t[j]
        check('gap',ordered3(f),m.mpf(1+(i==j))/12)
        s=lambda k:sum(m.mpf(1)/(3-l) for l in range(k+1))
        v=sum(m.mpf(1)/(3-l)**2 for l in range(i+1))
        check('mixed',ordered3(lambda x,y,z:(x,y,z)[i]*(x,y,z)[j]),(s(i)*s(j)+v)/12)
def joint(n,u,v):
    return sum((-1)**j*comb(n,j)*max(m.mpf(0),1-n*u-j*(v-u))**(n-1) for j in range(n+1))
for u,v in [('.05','.55'),('.1','.45'),('.2','.5'),('0','.4'),('.3','.7')]:
    u,v=map(m.mpf,(u,v)); lo=max(u,1-2*v,0); hi=m.mpf(1)/3
    if lo>=hi: val=0
    else:
        cuts=sorted(set([lo,hi]+[x for x in [(1-v)/2] if lo<x<hi]))
        val=12*m.quad(lambda x:max(0,(1-x)/2-max(x,1-x-v)),cuts)
    check('joint',val,joint(3,u,v))
for n in [2,3,5,9]:
    for R in map(m.mpf,['1.2','2','10']):
        val=m.quad(lambda t:n*m.exp(-n*t)*(-m.expm1(-(R-1)*t))**(n-1),[0,1,m.inf])
        target=m.fprod(j*(R-1)/(n+j*(R-1)) for j in range(1,n))
        check('ratio',val,target)
for k,v in errs.items(): print(k,len(v),m.nstr(max(v),12))
