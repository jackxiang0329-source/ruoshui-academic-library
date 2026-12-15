from collections import Counter
from fractions import Fraction as F
import mpmath as m
m.mp.dps=50
C=Counter(); worst=m.mpf(0)
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-40'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def ck(tag,ok):
    assert ok,tag; C[tag]+=1
def norm(A): return m.norm(A,2)
for j in range(1,7):
    A=m.matrix([[2+j,1],[1,2]]); B=m.matrix([[3,-1],[-1,1+j]])
    for t in map(m.mpf,['.1','.5','.9']):
        M=t*A+(1-t)*B; U=M**-1
        G=t*A**-1+(1-t)*B**-1-U
        D=A-M; E=B-M
        R=U*(t*D*A**-1*D+(1-t)*E*B**-1*E)*U
        eq('inverse Jensen gap',norm(G-R),0)
        ck('Jensen positivity',m.eigsy(G,eigvals_only=True)[0]>=-m.mpf('1e-45'))
for a in [F(1,3),F(2),F(7)]:
    for e in [F(1,100),F(1,10),F(1)]:
        ck('singular ridge range',0<=1/a-1/(a+e)<=e/a**2)
        ck('singular ridge null',e*(1/(a+e)+1/e)==1+e/(a+e))
for x in map(m.mpf,['.01','.1','.5','1','1.3','2','5','10']):
    L=max(1,x); f=x-1-m.log(x)
    ck('log spectral gap',f+m.mpf('1e-45')>=(x-1)**2/(2*L**2))
    eq('log gap integral',f,(x-1)**2*m.quad(lambda t:(1-t)/(1+t*(x-1))**2,[0,1]))
# Ridge A-optimal design in the two-dimensional linear model: endpoints optimal.
for e in map(m.mpf,['.001','.1','1']):
    for s in map(m.mpf,['.1','.5','.9','1']):
        for u in [m.mpf(0),s/2]:
            M=m.matrix([[1,u],[u,s]]); I=m.eye(2); U=(M+e*I)**-1
            f=U[0,0]+U[1,1]; opt=2/(1+e)
            ck('ridge optimal bound',f>=opt-m.mpf('1e-45'))
            ck('ridge gap controls matrix',f-opt+m.mpf('1e-45')>=norm(M-I)**2/(2+e)**3)
print(dict(C));print('total',sum(C.values()),'max normalized residual',m.nstr(worst,15))
