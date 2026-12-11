"""有限整数回归，不代替一般证明。"""
from itertools import product
def det(l,m,n):
    return l[0]*(m[1]*n[2]-m[2]*n[1])-l[1]*(m[0]*n[2]-m[2]*n[0])+l[2]*(m[0]*n[1]-m[1]*n[0])
count=0
for x,y,z in product(range(1,13),repeat=3):
    p=x+y+z
    a,b,c=y+z,x+z,x+y
    S=[a*x*(p+y)*(p+z),b*y*(p+x)*(p+z),c*z*(p+x)*(p+y)]
    O=[a*a*(b*b+c*c-a*a),b*b*(a*a+c*c-b*b),c*c*(a*a+b*b-c*c)]
    assert det([1,1,1],O,S)==0
    assert det([-a*a,b*(b+c),c*(b+c)],[a,b+2*p,c+2*p],S)==0
    count+=2
print(f"希夫勒共点有限整数回归：{count}次通过")
