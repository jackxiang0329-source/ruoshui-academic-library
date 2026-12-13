from collections import Counter
from fractions import Fraction as F
import mpmath as m
m.mp.dps=50
C=Counter(); worst=m.mpf(0)
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-40'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def ck(tag,b):
    assert b,tag; C[tag]+=1
def phi(x): return m.matrix([1,x,x*x])
def info(xs,ps): return sum((p*phi(x)*phi(x).T for x,p in zip(xs,ps)),m.zeros(3))
def tr(A): return sum(A[i,i] for i in range(A.rows))
for t in map(m.mpf,['1.01','1.2','2','4']):
    A=t*t*(t*t+1); B=(t*t-1)**2; s=m.sqrt(A)/(m.sqrt(A)+m.sqrt(B))
    G=info([-1,0,1],[s/2,1-s,s/2]); v=phi(t); u=phi(-t)
    eq('two-sided optimum',(v.T*G**-1*v)[0],(m.sqrt(A)+m.sqrt(B))**2)
    eq('symmetry',(u.T*G**-1*u)[0],(v.T*G**-1*v)[0])
    W=(v*v.T+u*u.T)/2
    for z in map(m.mpf,['.2','.5','.8']):
        H=info([-1,-z,0,z,1],[m.mpf('.2')]*5)
        D=H-G; U=G**-1; V=H**-1
        eq('trace gap',tr(W*V)-tr(W*U),-tr(W*U*D*U)+tr(W*U*D*V*D*U))
        ck('two-sided lower bound',max((v.T*V*v)[0],(u.T*V*u)[0])>=(m.sqrt(A)+m.sqrt(B))**2)
        for h in map(m.mpf,['.01','.1','.3']):
            J=G+h*D; L=G**-1; R=J**-1
            E=G**-1*D*h; r=m.norm(G**-1/1,2)*m.norm(h*D,2)
            # Frobenius norm is an upper bound on the spectral norm.
            if r<1:
                ck('inverse perturbation',m.norm(R-L,2)<=m.norm(L,2)*r/(1-r))
            eq('inverse quadratic remainder',m.norm(R-L+L*(h*D)*L-L*(h*D)*R*(h*D)*L,2),0)
for j in range(-20,21):
    x=F(j,20); ck('E certificate',(1-2*x*x)**2<=1)
for k in range(1,20):
    s=m.mpf(k)/20; G=info([-1,0,1],[s/2,1-s,s/2]); ev=m.eigsy(G,eigvals_only=True)
    ck('E spectral bound',ev[0]<=m.mpf(1)/5+m.mpf('1e-47'))
G=info([-1,0,1],[m.mpf(1)/5,m.mpf(3)/5,m.mpf(1)/5]);eq('E optimum',m.eigsy(G,eigvals_only=True)[0],m.mpf(1)/5)
print(dict(C));print('total',sum(C.values()),'max normalized residual',m.nstr(worst,15))
