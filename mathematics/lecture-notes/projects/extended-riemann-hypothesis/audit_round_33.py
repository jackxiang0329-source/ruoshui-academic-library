"""Finite regression for section 18; not a proof of the spectral depth axioms or ERH."""
from fractions import Fraction as Q
from itertools import product
from math import comb, sqrt, pi, sin
from pathlib import Path
import re, sys
counts={}
def check(name, ok):
    assert ok,name
    counts[name]=counts.get(name,0)+1
# The exact horizontal contribution and the inverse error for fixed degree.
for i,s,ax,ay,delta in product(range(2,15),[Q(1,100),Q(1),Q(7,2)],range(-6,0),range(1,7),[Q(-1,10000),Q(0),Q(1,10000)]):
    sx=s/i+delta; sy=s-sx; r=ax*sx+ay*sy
    check('horizontal fraction', (ay-r/s)/(ay-ax)==sx/s and sy/(i-1)==s/i-delta/(i-1))
# Leading coefficient and lower coefficient convolution: two top degrees can only meet at degree i.
for i,a,b in product(range(2,30),range(2),range(29)):
    if b<=i-1:
        check('coefficient orders', (a+b<i)==(a<1 or b<i-1))
# PL chord formula and Jensen gap. Explicit rational quadratic; no evaluation of the general depth rule.
for q,B,a,step,x in product([2,3,5,7,11],[20,50,100],range(1,4),[Q(1,4),Q(1,10)],range(-2,13)):
    if a+step>q: continue
    eta=Q(1,B**2); b=Q(a)+step; t=Q(a)+step*x/10
    f=lambda u:(1-3*q*eta)*u+eta*u*u
    ell=lambda u:(1-3*q*eta+eta*(a+b))*u-eta*a*b
    check('chord factorization',f(t)-ell(t)==eta*(t-a)*(t-b))
    if 0<=x<=10:
        check('chord interpolation',ell(t)==(1-Q(x,10))*f(a)+Q(x,10)*f(b) and ell(t)>=f(t) and (1-3*q*eta)*t<=ell(t)<=t)
for i,tx,ty in product(range(2,21),[Q(x,3) for x in range(1,10)],[Q(x,4) for x in range(1,13)]):
    t=(tx+(i-1)*ty)/i
    check('weighted convexity',tx*tx+(i-1)*ty*ty-i*t*t==Q(i-1,i)*(tx-ty)**2)
# Separation and tilt exponent budgets, for sufficiently large B with q fixed.
for q,B in product([2,3,5,7,11,17,23],[10,20,50,100,1000]):
    eta=Q(1,B**2); zeta=Q(1,B**40); w=Q(1,B**15); mesh=Q(1,B**50); sigma=Q(1,B**45)
    check('parameter slack',eta*(w-mesh)**2>zeta and 4*q*B*sigma<zeta and w/2<Q(1,B**12) and w+3*q*Q(1,B**11)<Q(1,2*B**3))
# Shallow excess and ideal-style multiplication: finite affine lower bounds add exactly.
for i,j,s,r,S,R in product(range(1,4),range(1,4),range(-2,3),range(-2,3),range(-2,3),range(-2,3)):
    ell=lambda d,x,y:Q(7,4)*x-Q(d,7)-Q(1,101)*(10*x+y)
    check('affine degree addition',ell(i,s,r)+ell(j,S,R)==ell(i+j,s+S,r+R))
for z,a,b in product([Q(1,3),Q(1,5),Q(1,7)],[Q(i,30) for i in range(15)],[Q(i,30) for i in range(15)]):
    check('shallow factor excess', not(a+b<z) or (a<z and b<z))
# Controller one-hot identities for arbitrary entries in F_p.
for p,n in [(2,3),(3,3),(5,2)]:
    for x,y,j in product(product(range(p),repeat=n),product(range(p),repeat=n),range(n)):
        e=[int(k==j) for k in range(n)]
        check('controller idempotents',sum(e)==1 and (sum(a*b for a,b in zip(e,x))*sum(a*b for a,b in zip(e,y))-sum(e[k]*x[k]*y[k] for k in range(n)))%p==0)
# Frobenius on formal polynomials: intermediate binomial coefficients vanish mod p;
# const + X and its complement are not separately fixed as formal polynomials.
for p,h in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1)]:
    k=p**h
    for a in range(p):
        for j in range(k+1):
            val=(int(j==k)+comb(k,j)*a**(k-j)*(-1)**j)%p
            check('formal Frobenius',val==(a if j==0 else 0))
# Common D0 cancellation: exact rational secants of a model with independent endpoint errors.
for B,D0,Dplus,lo,hi in product([10,20,50],[Q(1,3),Q(2,7)],[Q(4,5),Q(7,8)],[-1,0,1],[-1,0,1]):
    c=Q(1,B**60); sig=Q(1,B**45); err=Q(1,B**120)
    E1=c*D0+lo*err; E2=c*D0+c*sig*Dplus+hi*err
    check('secant cancellation',(E2-E1)/(c*sig)==Dplus+(hi-lo)*Q(1,B**15) and (E2-E1)/(c*sig)>=Dplus-2*Q(1,B**15))
# PL support cutoff, including both boundaries of the retained region.
for B,q,k in product([10,20,50],[2,3,5],[1,2,5]):
    eta=Q(1,B**2); c=Q(1,B**60); T=B**120
    for t,rho in product([1+eta,1+2*eta,Q(1+q,2),q-2*eta,q-eta],[1+2*c,1+2*c+eta,2,T-eta,T]):
        s=k*t; r=s*rho; psi=t # extremal admissible upper envelope
        phi=min(k*psi,*[q/eta*max(0,u) for u in [s-k*(1+eta),k*(q-eta)-s,r-(1+2*c)*s,T*s-r]])
        check('profile clipping',0<=phi<=s and (not(1+2*eta<=t<=q-2*eta and 1+2*c+eta<=rho<=T-eta) or phi==s))
# Exact joint clipping identity; no independence inferred from it.
for l,s,f in product([Q(i,7) for i in range(1,9)],[Q(i,8) for i in range(9)],[Q(i,5) for i in range(10)]):
    check('joint clipping',l*s-max(0,l*s-f)==min(l*s,f))
# Numerical check of angular mass (independent midpoint integration).
for n in [128,256,512,1024,2048,4096]:
    from math import cos
    a,b=pi/4,pi/2
    val=sum(cos(a+(i+.5)*(b-a)/n) for i in range(n))*(b-a)/(2*n)
    check('angular mass',abs(val-(1-1/sqrt(2))/2)<1e-6)
main=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
a=main.index(r'\paperchapter{滤波幂所保留的增量}'); b=main.index(r'\paperchapter{',a+20); ch=main[a:b]
assert len(re.findall(r'\\subsection\{',ch))==3
assert len(re.findall(r'\\unit\{18\.',ch))==10
assert len(re.findall(r'\\stmt\{',ch))==4
assert re.findall(r'\\tag\{(18\.\d+)\}',ch)==[f'18.{i}' for i in range(1,17)]
assert len(re.findall(r'\\textbf\{例[4-8]（',ch))==5
assert ch.count(r'\begin{tabular}')==1
for n,cnt in counts.items(): print(n,cnt)
print('TOTAL',sum(counts.values()),'STRUCTURE PASS')
