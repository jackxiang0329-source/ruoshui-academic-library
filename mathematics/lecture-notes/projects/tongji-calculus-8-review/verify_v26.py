import sympy as s
M=s.Matrix
x,y,z,t=s.symbols('x y z t', real=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
A,B,C=M([1,0,0]),M([2,1,1]),M([3,2,2])
check('collinear triple cross product',(B-A).cross(C-A).norm(),0)
for name,n in [('first',M([1,-1,0])),('second',M([0,1,-1]))]:
    check(name+' normal perpendicular',n.dot(B-A),0)
    check(name+' plane contains C',n.dot(C-A),0)
P=M([1,2,3]);v=M([1,1,0])
check('line projection parameter',P.dot(v)/v.dot(v),s.Rational(3,2))
check('segment endpoint squared distance',(P-v).dot(P-v),10)
check('segment squared-distance derivative',s.diff((P-t*v).dot(P-t*v),t),4*t-6)
check('degenerate surface factorization',x*x-y*y,(x-y)*(x+y))
for sign in (1,-1):
    check('bisector squared distances '+str(sign),((x+y)**2/2-x*x).subs(y,(sign*s.sqrt(2)-1)*x),0)
check('bisector normal orthogonality',M([1-s.sqrt(2),1,0]).dot(M([1+s.sqrt(2),1,0])),0)
X,Y,Z=t,1-t*t,s.sqrt(1-t*t)
check('projected curve cylinder',X*X+Z*Z,1)
check('projected curve parabola',Y,Z*Z)
check('parallel planes distance',s.Abs(9-3)/M([2,-1,2]).norm(),2)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
