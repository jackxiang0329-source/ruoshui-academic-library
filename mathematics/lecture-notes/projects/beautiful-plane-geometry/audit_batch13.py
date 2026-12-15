from math import asin,pi,sqrt
n=0
for a in range(3,16):
    for b in range(3,16):
        for w in range(1,a-1):
            for k in range(1,b-1):
                I=(a-1)*(b-1)-(w+1)*(k+1)
                B=2*(a+b+w+k)
                assert 2*(a*b-w*k)==2*I+B
                n+=1
for R in range(2,16):
    for d in range(R):
        r=1/sqrt(1/(R-d)**2+1/(R+d)**2)
        assert abs(asin(r/(R-d))+asin(r/(R+d))-pi/2)<1e-12
        n+=1
print(f"第十三批有限回归：{n}次通过；不替代证明。")
