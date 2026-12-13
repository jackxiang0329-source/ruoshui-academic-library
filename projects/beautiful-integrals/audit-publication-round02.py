from fractions import Fraction as Q
from math import comb, factorial
from collections import Counter
C=Counter()
def ck(tag,ok):
    assert ok,tag
    C[tag]+=1
# Exact finite sums for selected opening entries.
for m in range(13):
    for n in range(13):
        ck('I01 Beta',sum(Q((-1)**k*comb(n,k),m+k+1) for k in range(n+1))==Q(factorial(m)*factorial(n),factorial(m+n+1)))
for n in range(1,31):
    ck('I03 convolution',sum(comb(2*k,k)*comb(2*(n-k),n-k) for k in range(n+1))==4**n)
    H=lambda j:sum(Q(1,i) for i in range(1,j+1))
    ck('I13 harmonic',sum(Q((-1)**(k-1)*comb(n,k),k) for k in range(1,n+1))==H(n))
    ck('I15 second harmonic',sum(Q((-1)**(k-1)*comb(n,k),k)*H(k) for k in range(1,n+1))==sum(Q(1,k*k) for k in range(1,n+1)))
    ck('I20 Wallis',sum(Q((-1)**k*comb(n,k),2*k+1) for k in range(n+1))==Q(4**n,(2*n+1)*comb(2*n,n)))
# Exact integration of a step CDF gap d and piecewise linear call difference D.
def check_gap(x,p,q):
    d=[sum(p[:j+1])-sum(q[:j+1]) for j in range(len(x)-1)]
    D=[sum((a-b)*max(Q(0),z-t) for z,a,b in zip(x,p,q)) for t in x]
    w=sum((b-a)*abs(z) for a,b,z in zip(x,x[1:],d))
    e=sum((b-a)*z*z for a,b,z in zip(x,x[1:],d))
    osc=max(D)-min(D)
    ck('I998 integration by parts',e==-sum(t*(a-b) for t,a,b in zip(D,p,q)))
    ck('I998 oscillation bound',w*w<=e<=osc)
    return w,osc
for n in range(2,17):
    x=[Q(j,n) for j in range(n+1)]
    p=[Q(j+1,sum(range(1,n+2))) for j in range(n+1)]
    q=p[::-1]
    check_gap(x,p,q)
    for k in range(n+1):
        q=[Q(int(j==k)) for j in range(n+1)]
        check_gap(x,p,q)
for n in range(2,41,2):
    x=[Q(j,n) for j in range(n+1)]
    jumps=[Q(1,n)]+[Q(2*(-1)**j,n) for j in range(1,n)]+[Q(1,n)]
    p=[max(Q(0),z) for z in jumps]; q=[max(Q(0),-z) for z in jumps]
    ck('I998 sharp example mass',sum(p)==sum(q)==1)
    w,osc=check_gap(x,p,q)
    ck('I998 sharp example equality',w==Q(1,n) and osc==Q(1,n*n))
# I997: arbitrary starting point finite difference, plus adversarial noise sign.
for k in range(1,7):
    for x in [Q(0),Q(1,3),Q(1)]:
        for t in [Q(0),Q(2,3)]:
            h=Q(1,5); eps=Q(1,1000)
            a=sum(Q((-1)**j*comb(k,j))/(1+(t+j*h)*x) for j in range(k+1))
            den=Q(1)
            for j in range(k+1): den*=1+(t+j*h)*x
            ck('I997 shifted difference',a==factorial(k)*h**k*x**k/den)
            noise=sum((-1)**j*comb(k,j)*((-1)**j*eps) for j in range(k+1))/(factorial(k)*h**k)
            ck('I997 noise bound sharp',noise==2**k*eps/(factorial(k)*h**k))
print(dict(C)); print('TOTAL',sum(C.values()))
