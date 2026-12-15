from itertools import product
n=0
for x,y,z in product(range(1,13), repeat=3):
    S,T=x+y+z,x*y+y*z+z*x
    p,k=(x*z,x*y,y*z),(x,y,z)
    assert p[0]*p[1]*z+p[0]*p[2]*y+p[1]*p[2]*x==x*y*z*T
    assert (p[0]*k[1]+p[1]*k[0])*z+(p[0]*k[2]+p[2]*k[0])*y+(p[1]*k[2]+p[2]*k[1])*x==2*x*y*z*S
    n+=2
for a,b,c,d in product(range(1,9),repeat=4):
    assert 4*(a*b+c*d)**2-(a*a+b*b-c*c-d*d)**2==((c+d)**2-(a-b)**2)*((a+b)**2-(c-d)**2)
    n+=1
print(f"第四批有限整数回归：{n}次比较通过；不代替数学证明。")
