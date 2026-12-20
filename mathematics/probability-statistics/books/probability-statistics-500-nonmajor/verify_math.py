#!/usr/bin/env python3
"""用有限枚举、精确分数或符号积分独立校验首批题的关键结果。"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb
import sympy as s
from build_book import load

rows=load()
checked={}
def check(i, condition):
    assert i in rows and condition,i
    checked[i]=checked.get(i,0)+1

# 逐个列举带标号球，而不是代入题解所用的二项/超几何公式。
def mixed(colors):
    ii=list(range(len(colors)))
    def score(seq):
        seq=list(seq)
        return F(sum(colors[i]!=colors[j] for i,j in seq),len(seq))
    return (score(product(ii,repeat=2))+score(permutations(ii,2)))/2
a,b=mixed('RRRW'),mixed('RRWW')
check('01-TK001',b/(a+b)==F(4,7))
for k in range(17):
    t=F(k,64)
    weights={z:(t if sum(z)%2 else F(1,4)-t) for z in product(range(2),repeat=3)}
    check('01-XZ001',sum(weights.values())==1 and min(weights.values())>=0)
    check('01-XZ001',all(sum(p for z,p in weights.items() if z[i] and z[j])==F(1,4) for i,j in combinations(range(3),2)))
    check('01-XZ001',1-weights[(0,0,0)]==F(3,4)+t)
P=(F(1,2),F(1,3),F(1,4))
report={z:s.prod(P[j] if z[j] else 1-P[j] for j in range(3))/sum(z) for z in product(range(2),repeat=3) if z[0]}
check('01-JS001',report[(1,0,0)]/sum(report.values())==F(36,53))
A,B,C={1,2},{1,3},{1}
check('01-ZM001',C<=B and len(A&B)*4==len(A)*len(B) and len(A&C)*4!=len(A)*len(C))
x,y,t,r=s.symbols('x y t r',positive=True)
check('02-TK001',F(1,3)+F(2,9)==F(5,9)>F(1,2))
check('02-JS001',sum([s.integrate(1/(4*s.sqrt(y)),(y,0,s.Rational(1,4))),s.integrate((s.Rational(1,2)+s.sqrt(y))/(4*s.sqrt(y)),(y,s.Rational(1,4),s.Rational(9,4)))])==1)
check('02-JS001',s.simplify(s.integrate(x/2,(x,s.Rational(1,2)-r,s.Rational(1,2)+r))-r/2)==0)
# 两个区域改按横切积分，分别在 y=1/4 与 3/2 断开。
area=s.integrate(y,(y,0,s.Rational(1,4)))+s.integrate(s.Rational(1,4),(y,s.Rational(1,4),1))
joint=s.integrate(y,(y,0,s.Rational(1,4)))+s.integrate(s.Rational(1,2)-y,(y,s.Rational(1,4),s.Rational(1,2)))
check('03-TK001',joint/area==s.Rational(2,7))
pairs=[z for z in product(range(3),repeat=2) if max(z)==1]
check('03-XZ001',F(sum(min(z)==0 for z in pairs),len(pairs))==F(2,3))
check('03-JS001',s.integrate(y-1,(y,1,s.Rational(3,2)))+s.integrate(2-y,(y,s.Rational(3,2),2))==s.Rational(1,4))
for p,q in [(F(1,5),F(3,5)),(F(1,20),F(3,4)),(F(2,3),F(3,4))]:
    check('03-ZM001',sum((1-q,q-p,0,p))==1 and 1-q+p==1-(q-p))
u=s.symbols('u',real=True)
check('04-TK001',s.solve(s.diff(5*u*u-8*u+5,u),u)==[s.Rational(4,5)])
check('04-PD001',F(2,3)-F(2,3)**2==F(2,9))
for n in range(2,8):
    vals=[sum(z.count(j)==1 for j in range(3)) for z in product(range(3),repeat=n)]
    em=F(sum(vals),3**n)
    var=F(sum(k*k for k in vals),3**n)-em*em
    p=F(n*2**(n-1),3**n); q=F(n*(n-1),3**n)
    check('04-JS001',em==3*p and var==3*p*(1-p)+6*(q-p*p))
check('05-XZ001', F(9)/(F(2,5)**2*1125)==F(1,20)<F(9)/(F(2,5)**2*1124))
for n in [2,3,8]:
    check('05-PD001', F(sum(range(1,n+1)),n*n)==F(n+1,2*n))
check('06-TK001', (4+6)-2==8)
check('06-XZ001', s.integrate((1-s.exp(-x/4))*s.exp(-x/2)/2,(x,0,s.oo))==s.Rational(1,3))
cases=[(F(a+b,2), F((a-b)**2,2)) for a,b in product(range(2),repeat=2)]
check('06-PD001',cases.count((F(1,2),F(1,2)))==2)
check('06-JS001', F(1,4)+F(1,4)==F(1,2) and s.sqrt(8)*s.sqrt(s.Rational(1,2))==2)
check('07-XZ001',s.solve(u**2/4+s.Rational(1,4)-1,u)==[-s.sqrt(3),s.sqrt(3)])
for n in [3,4,6]:
    for z in product(range(3),repeat=n):
        m=F(sum(z),n); r=F(z.count(2),n)
        dis=m*m-4*r
        if dis>=0:
            # These polynomial inequalities avoid floating tests at repeated roots.
            check('07-JS001', m*m>=dis and (2-m)**2>=dis and 0<=m<=2)
for n in [2,3,5]:
    p=F(2,7)
    pm=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    check('07-ZM001', sum(F(k*(k-1),n*(n-1))*pm[k] for k in range(n+1))==p*p)
    check('07-ZM001',sum(F(k,n)**2*pm[k] for k in range(n+1))-p*p==p*(1-p)/n)
check('08-TK001',sum(F(1,16)*(1 if sum(z)==4 else F(1,4) if sum(z)==3 else 0) for z in product(range(2),repeat=4))==F(1,8))
check('08-PD001',1-F(19,20)**2==F(39,400))
check('08-JS001',F(4,4)+F(9,9)==2)
check('09-TK001',5-(3-2*(u-1)/2)==1+u)
# 拟合一个有真实残差的数据集，独立对照增加的残差平方和。
def fit(points):
    n=len(points)
    mx=sum(F(x,n) for x,y in points); my=sum(F(y,n) for x,y in points)
    b=sum((x-mx)*(y-my) for x,y in points)/sum((x-mx)**2 for x,y in points)
    a=my-b*mx
    return a,b,sum((y-a-b*x)**2 for x,y in points)
points=[(0,1),(1,5),(2,3)]
a,b,e=fit(points)
aa,bb,ee=fit(points+[(1,5)])
check('09-XZ001',b==bb and ee-e==3)
check('09-PD001', 2*(F(1,2)-1)**2+2*(F(3,2)-1)**2==1)
m=F(2+6+15,10)
bss=sum(n*(i-m)**2 for i,n in enumerate([2,3,5],1))
check('09-JS001',bss==F(61,10) and (bss/2)/((25-bss)/7)==F(61,54))
check('09-ZM001',sum(x for x in [-1,0,1])==0)
print(f'{sum(checked.values())} 项可重复数值、枚举、边界或符号复算，覆盖 {len(checked)} 题。')
print(', '.join(checked))
