"""Uniform path determinant error and dihedral Gaussian negative moments."""
from itertools import product
import mpmath as mp
mp.mp.dps = 50

path = 0
for x,N in product(map(mp.mpf,('0.001','0.1','0.5','1','4','12','50')), (1,2,3,8,16,64,256,1024)):
    v=x/(2*(N+1))
    A=mp.asinh(v)/v
    gap=mp.log(mp.sinh(x))-mp.log(mp.sinh(x*A))+mp.log1p(v*v)/2
    c=x*mp.coth(x)/6+mp.mpf('0.5')
    assert c*v*v/(1+v*v)**mp.mpf('1.5') <= gap <= c*v*v
    assert 0 <= -mp.log(A) <= mp.log1p(v*v/3)/2
    assert mp.log1p(v*v/3)/2 <= v*v/6
    assert (1-A) >= v*v/(6*(1+v*v)**mp.mpf('1.5'))
    path+=4

# Direct radial and angular quadratures, with endpoint-adapted substitutions.
# The angle integral is over one chamber; substitution sin^2(theta)=y
# and power transforms on each half handle negative endpoint exponents.
def beta_quad(a,b):
    left=lambda t: mp.mpf('0.5')**a/a*(1-mp.mpf('0.5')*t**(1/a))**(b-1)
    right=lambda t: mp.mpf('0.5')**b/b*(1-mp.mpf('0.5')*t**(1/b))**(a-1)
    return mp.quad(left,[0,1])+mp.quad(right,[0,1])

def gamma_quad(a):
    return mp.quad(lambda t: mp.exp(-t**(1/a))/a,[0,1])+mp.quad(lambda u:u**(a-1)*mp.exp(-u),[1,mp.inf])

dihedral=0
for m,r in product((2,3,4,6,9), map(mp.mpf,('-0.85','-0.4','0','0.5','2'))):
    k=r/m
    a=1+m*k; b=k+mp.mpf('0.5')
    radial=gamma_quad(a)
    angle=beta_quad(b,mp.mpf('0.5'))/mp.pi
    Z=2**(2*k)*radial*angle
    target=mp.gamma(1+2*k)*mp.gamma(1+m*k)/mp.gamma(1+k)**2
    assert abs(Z/target-1)<mp.mpf('1e-35'), (m,k,Z,target)
    assert abs(radial/mp.gamma(a)-1)<mp.mpf('1e-35')
    assert abs(angle/(mp.beta(b,mp.mpf('0.5'))/mp.pi)-1)<mp.mpf('1e-35')
    assert abs(gamma_quad(a+1)/radial-a)<mp.mpf('1e-33')
    assert abs(beta_quad(b+1,mp.mpf('0.5'))/beta_quad(b,mp.mpf('0.5'))-b/(b+mp.mpf('0.5')))<mp.mpf('1e-35')
    dihedral+=5

critical=0
for m in (2,3,4,6,9):
    for d in map(mp.mpf,('1e-5','1e-7','1e-9')):
        k=-mp.mpf(1)/m+d
        Z=mp.gamma(1+2*k)*mp.gamma(1+m*k)/mp.gamma(1+k)**2
        limit=1/(4*mp.pi) if m==2 else mp.gamma(1-mp.mpf(2)/m)/(m*mp.gamma(1-mp.mpf(1)/m)**2)
        scaled=Z*d**(2 if m==2 else 1)
        assert abs(scaled/limit-1)<20*d
        critical+=1
print(f'Uniform determinant bounds: {path}; radial/angular quadrature: {dihedral}; critical limits: {critical}; total: {path+dihedral+critical}')
