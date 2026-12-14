import sympy as s
h,c,v,z,t,p,x,u,I=s.symbols('h c v z t p x u I', real=True)
R=s.Rational
P=(c*c-R(1,2))*v+c*v*v+v**3/3
# Expand log first to avoid a singular intermediate expression at h=0.
log_series=s.series(s.log(1+h*v/(1+h*c)),h,0,5).removeO()
E=s.series((1/h**2-R(1,2))*log_series-v/h,h,0,2).removeO()
M1=1-c*I; M2=I-c*M1; M3=2*M1-c*M2
checks=[E-(-c*v-v*v/2+h*P),
 (c*c-R(1,2))*M1+c*M2+M3/3-((1+2*c*c)/6+(c/2-c**3/3)*I),
 s.series((1+4*z/3+2*z*z/3)*(1+z/2)**(-R(5,2)),z,0,3).removeO()-(1+z/12+3*z*z/32),
 s.diff(s.sec(x)**5*s.tan(x)/6+5*s.sec(x)**3*s.tan(x)/24+5*s.sec(x)*s.tan(x)/16+5*s.log(s.sec(x)+s.tan(x))/16,x)-s.sec(x)**7,
 s.series((1-(1+p*v)*s.exp(-p*v))/p**2,p,0,3).removeO()-(v*v/2-p*v**3/3+p*p*v**4/8),
 s.diff((1-(1+p*v)*s.exp(-p*v))/p**2,v)-v*s.exp(-p*v),
 s.series(2-s.sqrt(1-u*u)-1/s.sqrt(1-u*u),u,0,10).removeO()-(-u**4/4-u**6/4-15*u**8/64),
 s.limit(2-s.sqrt(1-1/(1+h)**2)-1/s.sqrt(1-1/(1+h)**2)+1/s.sqrt(2*h),h,0,dir='+')-2,
 s.diff((3*s.asin(x)-x*s.sqrt(1-x*x)*(3+2*x*x))/8,x)-x**4/s.sqrt(1-x*x),
 s.integrate(s.sin(t)**4,(t,0,s.pi/2))-3*s.pi/16]
for i,expr in enumerate(checks,1):
    assert s.simplify(s.trigsimp(expr))==0,(i,expr)
    print('PASS',i)
