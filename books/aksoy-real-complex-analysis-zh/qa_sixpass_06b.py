"""第6/6轮p335--336习题1、2、7定点数学核验；非普遍证明或整书验收。"""
import cmath
import math
import mpmath as mp
import sympy as sp

checks = 0

def verify(flag, description):
    global checks
    assert flag, description
    checks += 1

v=[1+1j,-1+1j,-1-1j,1-1j,1+1j]
for k in range(4):
    verify(abs(v[k]-v[(k+1)])-2<1e-12,f'square side {k}')
    verify(abs((v[k+1]-v[k])/(v[(k+2)%4]-v[k+1])+1j)<1e-12,f'square turn {k}')
# Exercise 1(b): continuity, orientation and circle equations.
def b1(t):return 1-cmath.exp(-1j*t)
def b2(t):return -1+cmath.exp(1j*(t-2*math.pi))
verify(abs(b1(2*math.pi)-b2(2*math.pi))<1e-12,'tangency continuity')
for j in range(121):
    t=2*math.pi*j/120
    verify(abs(abs(b1(t)-1)-1)<1e-12,'first circle')
    verify(abs(abs(b2(t)+1)-1)<1e-12,'second circle')
# Exercise 1(c): semicircle and diameter, including continuity.
def c1(t):return 3*cmath.exp(1j*math.pi*(t-0.5))
def c2(t):return 3j*(3-2*t)
verify(abs(c1(1)-c2(1))<1e-12,'semicircle-diameter join')
verify(abs(c1(0)-c2(2))<1e-12,'semicircle closed')
for j in range(101):
    t=j/100
    z=c1(t)
    verify(abs(abs(z)-3)<1e-12 and z.real>=-1e-12,'semicircle right')
    z=c2(1+t)
    verify(abs(z.real)<1e-12 and abs(z.imag)<=3+1e-12,'diameter')
# Exercise 2(a),(b),(c).
for j in range(101):
    t=math.pi*j/100
    z=1+1j*cmath.exp(1j*t)
    verify(abs(abs(z-1)-1)<1e-12 and z.real<=1+1e-12,'left semicircle')
for j in range(101):
    t=-math.pi+3*math.pi*j/100
    verify(abs(abs(cmath.exp(1j*t))-1)<1e-12,'full circle')
for z0 in [0,1,2-3j,-0.2+0.7j]:
    verts=[z0,1j*z0,-z0,-1j*z0,z0]
    for k in range(4):
        verify(abs(abs(verts[k+1]-verts[k])-math.sqrt(2)*abs(z0))<1e-12,'square side general')
# Exercise 7: exact symbolic endpoints and derivative, independent high precision quadrature.
z=sp.symbols('z'); I=sp.I; a=1+I
w=(z-a)/(z+a)
verify(sp.simplify(w.subs(z,6*I)-(17+6*I)/25)==0,'upper endpoint')
verify(sp.simplify(w.subs(z,-6*I)-(17-6*I)/13)==0,'lower endpoint')
verify(sp.simplify(sp.diff(sp.log(w)/(2*a),z)-1/(z*z-2*I))==0,'antiderivative')
mp.mp.dps=70
ang=mp.atan(mp.mpf(6)/17)
closed=(1-1j)/4*(mp.log(mp.mpf(13)/25)+2j*ang)
arc=mp.quad(lambda t: 6j*mp.exp(1j*t)/(36*mp.exp(2j*t)-2j),[-mp.pi/2,0,mp.pi/2])
verify(abs(arc-closed)<mp.mpf('1e-65'),'independent numerical integral')
verify(abs(arc.conjugate()+arc) > mp.mpf('1e-4'),'nontrivial complex value')
print(f'PASS: {checks} independent deterministic assertions; exercise 7 = {mp.nstr(arc,30)}')
