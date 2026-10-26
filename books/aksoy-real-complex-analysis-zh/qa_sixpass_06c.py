"""Aksoy pass 06c: deterministic contour-invariance checks for printed pp.339-343.
Finite quadrature is supplementary evidence, not a proof of homotopy invariance.
"""
import mpmath as mp
mp.mp.dps=55
TAU=2*mp.pi

def contour(f,center,radius,orientation=1):
    def integrand(t):
        z=center+radius*mp.exp(1j*orientation*t)
        return f(z)*1j*orientation*radius*mp.exp(1j*orientation*t)
    return mp.quad(integrand,[0,mp.pi/2,mp.pi,3*mp.pi/2,TAU])

def close(actual,expected):
    assert abs(actual-expected)<mp.mpf('1e-45'),(actual,expected)

checks=0
for rad in (mp.mpf('.60'),mp.mpf('1'),mp.mpf('1.50')):
    close(contour(lambda z:1/z,0,rad),2*mp.pi*1j);checks+=1
    close(contour(lambda z:1/z,0,rad,-1),-2*mp.pi*1j);checks+=1
f=lambda z:1/(2*z-1)-1/(2*z+1)
for rad in (mp.mpf('.90'),mp.mpf('1.00')):
    close(contour(f,0,rad),0);checks+=1
close(contour(f,mp.mpf('.5'),mp.mpf('.25')),mp.pi*1j);checks+=1
close(contour(f,mp.mpf('-.5'),mp.mpf('.25')),-mp.pi*1j);checks+=1
close(contour(f,mp.mpf('.5'),mp.mpf('.25'))+contour(f,mp.mpf('-.5'),mp.mpf('.25')),0);checks+=1
print(f'PASS: {checks} independent contour numerical assertions (55-digit precision)')
