import sympy as s
x,y,h,l,r,d,u=s.symbols('x y h l r d u', positive=True)
checks=0
def eq(a,b):
    global checks
    assert s.simplify(a-b)==0,(a,b)
    checks+=1
F=s.integrate((h-y)*s.exp(-l*y),(y,0,h))
eq(F,(l*h-1+s.exp(-l*h))/l**2)
ratio=s.simplify(F.subs(h,2*h)/F)
eq(s.limit(ratio,l,0,dir='+'),4)
eq(s.limit(ratio,l,s.oo),2)
for w in [s.Integer(1),2-y,3-2*y+y**2]:
    G=s.integrate((h-y)*w,(y,0,h))
    eq(G.subs(h,2*h)-2*G,s.integrate(y*w,(y,0,h))+s.integrate((2*h-y)*w,(y,h,2*h)))
    eq(G.subs(h,2*h),4*s.integrate((h-y)*w.subs(y,2*y),(y,0,h)))
mu=24*y*(s.Rational(1,2)-y)
eq(s.integrate(mu,(y,0,s.Rational(1,2))),s.Rational(1,2))
eq(s.integrate(y*mu,(y,0,s.Rational(1,2))),s.Rational(1,8))
left=(1+u/d)/(2*d); right=(1-u/d)/(2*d)
eq(s.integrate(left,(u,-d,0))+s.integrate(right,(u,0,d)),s.Rational(1,2))
eq(s.integrate((r+u)*left,(u,-d,0))+s.integrate((r+u)*right,(u,0,d)),r/2)
for center in [s.Rational(3,5),s.Rational(3,4),s.Rational(9,10)]:
    for width in [s.Rational(1,50),s.Rational(1,100)]:
        z=s.Rational(1,2)
        mass=s.integrate(left.subs(d,width),(u,-width,0))+s.integrate(right.subs(d,width),(u,0,width))
        eq(s.integrate(y*mu,(y,0,z))+z*mass,s.Rational(3,8))
        eq(s.integrate(y*mu,(y,0,z))+center*mass,s.Rational(1,8)+center/2)
print(f'PD085/PD087: {checks} exact identities and limits passed')
