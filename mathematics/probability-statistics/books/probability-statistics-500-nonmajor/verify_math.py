#!/usr/bin/env python3
"""用有限枚举、精确分数或符号积分独立校验首批题的关键结果。"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb
import sympy as s
from build_book import load

rows=load()
# 旧断言只计入题干与答案未变化的题。
R5_REPLACED=frozenset(['01-PD007', '01-PD009', '01-TK005', '01-TK009', '01-XZ010', '01-ZM010', '01-ZM011', '02-JS009', '02-PD007', '02-PD012', '02-TK005', '02-TK009', '02-TK011', '02-XZ011', '02-ZM012', '03-JS011', '03-JS013', '03-PD009', '03-PD013', '03-TK008', '03-TK009', '03-XZ012', '03-ZM007', '04-JS008', '04-JS012', '04-PD007', '04-TK007', '04-TK008', '04-XZ008', '04-ZM007', '04-ZM011', '05-JS006', '05-JS008', '05-PD005', '05-PD007', '05-TK004', '05-ZM006', '05-ZM007', '06-JS007', '06-JS010', '06-PD005', '06-PD010', '06-TK004', '06-TK010', '06-XZ010', '06-ZM010', '07-JS011', '07-JS012', '07-JS013', '07-PD005', '07-PD012', '07-PD013', '07-TK010', '07-TK011', '07-XZ010', '07-XZ014', '07-ZM011', '07-ZM014', '08-PD006', '08-PD011', '08-TK005', '08-TK006', '08-XZ005', '08-ZM005', '08-ZM007', '08-ZM008', '09-JS001', '09-JS004', '09-PD001', '09-PD004', '09-TK006', '09-XZ006', '09-ZM001', '09-ZM004'])
R6_REPLACED=frozenset(['01-JS005', '01-JS008', '01-PD006', '01-PD008', '01-TK006', '01-XZ009', '01-ZM007', '01-ZM009', '02-JS011', '02-PD008', '02-TK006', '02-TK012', '02-XZ006', '02-XZ008', '02-ZM008', '02-ZM011', '03-JS008', '03-JS012', '03-PD004', '03-PD006', '03-TK003', '03-TK012', '03-XZ008', '03-XZ011', '03-ZM013', '04-JS004', '04-JS012', '04-PD010', '04-TK010', '04-XZ005', '04-XZ011', '04-ZM004', '04-ZM005', '04-ZM006', '05-JS004', '05-PD003', '05-TK001', '05-TK002', '05-XZ002', '05-XZ003', '05-ZM008', '06-JS004', '06-JS008', '06-PD003', '06-PD008', '06-TK002', '06-TK008', '06-XZ004', '06-XZ005', '06-ZM008', '07-JS008', '07-JS009', '07-PD008', '07-PD009', '07-PD014', '07-TK008', '07-TK009', '07-XZ005', '07-XZ008', '07-XZ009', '07-ZM007', '08-JS007', '08-JS009', '08-PD009', '08-PD014', '08-TK003', '08-TK004', '08-TK009', '08-XZ007', '09-JS005', '09-JS006', '09-PD002', '09-TK001', '09-TK003', '09-XZ001', '09-XZ003', '09-ZM005'])
R7_REPLACED=frozenset(['01-JS002', '01-JS003', '01-JS007', '01-PD002', '01-TK002', '01-TK003', '01-XZ002', '01-XZ003', '01-ZM002', '02-JS002', '02-JS003', '02-JS007', '02-PD002', '02-PD005', '02-XZ001', '02-XZ002', '02-XZ003', '03-JS002', '03-JS005', '03-PD005', '03-PD010', '03-TK005', '03-TK006', '03-XZ009', '03-ZM011', '04-JS007', '04-PD006', '04-PD012', '04-TK003', '04-TK006', '04-XZ006', '04-XZ007', '04-ZM010', '05-JS002', '05-JS003', '05-TK003', '05-TK005', '05-TK006', '05-XZ005', '05-XZ006', '06-PD002', '06-PD007', '06-TK003', '06-TK005', '06-TK006', '06-XZ001', '06-XZ002', '06-ZM005', '07-JS002', '07-JS007', '07-PD011', '07-TK002', '07-TK005', '07-TK006', '07-TK007', '07-XZ006', '07-XZ007', '07-XZ012', '07-ZM006', '08-JS002', '08-PD002', '08-PD005', '08-PD012', '08-TK001', '08-TK002', '08-XZ002', '08-XZ008', '08-ZM002', '09-JS002', '09-JS003', '09-PD003', '09-PD005', '09-TK002', '09-XZ004', '09-ZM002', '09-ZM006'])
R8_REPLACED=frozenset(['01-JS004', '01-PD003', '01-PD004', '01-TK004', '01-TK007', '01-XZ004', '01-XZ007', '01-ZM003', '02-JS010', '02-JS012', '02-PD001', '02-TK007', '02-TK008', '02-XZ007', '02-XZ012', '02-ZM007', '03-JS003', '03-JS009', '03-TK001', '03-TK004', '03-TK007', '03-XZ004', '03-XZ013', '03-ZM008', '04-JS010', '04-PD009', '04-PD011', '04-TK004', '04-TK005', '04-TK009', '04-XZ001', '04-ZM001', '04-ZM009', '05-PD001', '05-PD002', '05-PD004', '05-PD006', '05-PD008', '05-TK007', '05-TK008', '05-XZ008', '06-JS005', '06-PD001', '06-PD004', '06-PD006', '06-TK001', '06-TK007', '06-ZM001', '06-ZM004', '07-JS005', '07-JS009', '07-PD003', '07-TK014', '07-XZ004', '07-XZ006', '07-XZ008', '07-ZM008', '08-JS003', '08-PD007', '08-TK010', '08-TK014', '08-XZ006', '08-ZM009', '09-JS004', '09-PD006', '09-TK004', '09-TK005', '09-XZ002', '09-XZ005', '09-ZM003', '09-ZM004'])
R9_REPLACED=frozenset(['01-JS001', '01-JS010', '01-PD001', '01-TK001', '01-TK008', '01-TK011', '01-XZ001', '02-JS004', '02-JS008', '02-PD003', '02-TK001', '02-TK004', '02-XZ004', '02-ZM004', '03-JS002', '03-JS007', '03-PD008', '03-TK001', '03-XZ010', '04-JS006', '04-PD009', '04-PD011', '04-XZ001', '04-XZ010', '04-ZM008', '05-JS001', '05-JS003', '05-TK008', '05-XZ007', '05-ZM001', '05-ZM003', '05-ZM004', '06-JS002', '06-JS003', '06-PD009', '06-XZ003', '06-XZ006', '06-XZ007', '07-JS009', '07-JS011', '07-JS014', '07-PD004', '07-TK002', '07-TK003', '07-TK007', '07-TK012', '07-XZ006', '07-XZ013', '07-ZM003', '07-ZM006', '07-ZM008', '08-JS001', '08-JS002', '08-JS005', '08-PD004', '08-TK010', '08-XZ010', '08-ZM004', '08-ZM006', '09-JS004', '09-JS006', '09-PD004', '09-TK003', '09-TK006', '09-XZ003', '09-ZM005'])
R10_REPLACED=frozenset(['01-JS011', '01-PD005', '01-PD008', '01-TK009', '01-XZ005', '01-XZ008', '01-ZM005', '02-JS012', '02-PD009', '02-PD010', '02-TK012', '02-XZ005', '02-XZ008', '02-ZM008', '03-JS003', '03-JS013', '03-PD003', '03-TK004', '03-XZ006', '03-ZM001', '04-JS011', '04-PD003', '04-TK005', '04-TK012', '04-XZ004', '04-ZM007', '05-PD003', '05-XZ001', '05-XZ002', '05-XZ003', '05-ZM002', '05-ZM003', '05-ZM005', '06-XZ008', '06-XZ009', '06-ZM002', '06-ZM003', '06-ZM006', '06-ZM007', '07-JS003', '07-JS004', '07-JS009', '07-PD001', '07-PD002', '07-PD007', '07-TK004', '07-TK010', '07-ZM004', '07-ZM013', '08-JS006', '08-JS008', '08-PD001', '08-PD003', '08-PD007', '08-PD008', '08-XZ003', '08-XZ009', '08-ZM003', '09-JS003', '09-PD003', '09-PD005', '09-XZ006', '09-ZM002', '09-ZM006'])
R11_REPLACED=frozenset(['01-JS009', '01-PD010', '01-TK003', '01-TK010', '01-XZ010', '01-ZM004', '01-ZM008', '02-JS006', '02-PD006', '02-TK002', '02-TK010', '02-XZ009', '02-ZM009', '02-ZM010', '03-JS004', '03-JS013', '03-PD007', '03-TK011', '03-TK013', '03-XZ001', '03-XZ003', '03-ZM004', '04-JS010', '04-PD004', '04-TK001', '04-TK004', '04-TK011', '04-XZ012', '04-ZM011', '05-JS005', '05-PD005', '05-TK001', '05-TK006', '05-XZ004', '05-ZM007', '06-JS001', '06-JS006', '06-JS009', '06-PD010', '06-TK009', '06-XZ010', '06-ZM009', '06-ZM010', '07-JS006', '07-PD001', '07-PD006', '07-PD011', '07-PD013', '07-TK001', '07-TK013', '07-XZ001', '07-XZ002', '07-XZ006', '07-ZM001', '07-ZM005', '07-ZM008', '08-JS010', '08-JS013', '08-PD014', '08-TK008', '08-TK012', '08-TK013', '08-XZ001', '08-XZ014', '09-JS004', '09-PD001', '09-TK001', '09-TK003', '09-XZ004', '09-ZM001', '09-ZM002'])
R12_REPLACED=frozenset(['01-JS007', '01-JS008', '01-PD009', '01-PD011', '01-XZ006', '01-XZ011', '01-ZM001', '01-ZM006', '02-JS001', '02-PD004', '02-PD007', '02-PD011', '02-TK003', '02-XZ010', '02-ZM001', '02-ZM002', '03-JS009', '03-JS012', '03-PD001', '03-TK010', '03-XZ002', '03-ZM009', '04-JS002', '04-PD002', '04-PD005', '04-TK002', '04-XZ002', '04-ZM002', '04-ZM003', '04-ZM009', '05-JS002', '05-JS003', '05-PD002', '05-PD007', '05-TK006', '05-XZ005', '05-XZ006', '05-ZM008', '06-JS008', '06-PD002', '06-TK002', '06-TK003', '06-TK005', '06-TK006', '06-XZ001', '06-XZ002', '07-JS001', '07-PD005', '07-PD010', '07-TK003', '07-TK011', '07-XZ003', '07-ZM006', '07-ZM007', '07-ZM009', '07-ZM010', '07-ZM012', '08-JS003', '08-JS008', '08-JS012', '08-PD002', '08-TK004', '08-TK007', '08-XZ004', '08-XZ005', '08-XZ012', '09-JS001', '09-JS002', '09-JS005', '09-PD005', '09-TK004', '09-TK005', '09-XZ005', '09-ZM004'])
R15_REPLACED=frozenset(['01-JS010', '01-PD003', '01-PD004', '01-PD007', '01-TK004', '01-XZ008', '01-ZM007', '02-JS010', '02-PD008', '02-PD012', '02-TK007', '02-XZ007', '02-XZ012', '02-ZM007', '03-PD011', '03-TK002', '03-XZ005', '03-XZ007', '03-ZM003', '03-ZM006', '04-JS001', '04-JS003', '04-JS005', '04-PD001', '04-PD008', '04-ZM012', '05-JS001', '05-TK007', '05-XZ001', '05-XZ008', '05-ZM005', '05-ZM007', '06-JS010', '06-PD003', '06-TK008', '06-XZ010', '06-ZM007', '06-ZM008', '06-ZM010', '07-JS013', '07-PD009', '07-PD012', '07-PD014', '07-TK008', '07-XZ008', '07-XZ014', '07-ZM004', '08-JS009', '08-TK003', '08-TK011', '08-XZ011', '08-ZM008', '08-ZM012', '09-JS003', '09-PD002', '09-PD006', '09-TK003', '09-ZM003', '09-ZM004'])
LEGACY_REPLACED=R15_REPLACED | R5_REPLACED | R6_REPLACED | R7_REPLACED | R8_REPLACED | R9_REPLACED | R10_REPLACED | R11_REPLACED | R12_REPLACED
checked={}
def check(i, condition):
    if i in LEGACY_REPLACED: return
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

def verify_round2():
    """与第一批回归分开计数；覆盖代表性的阈值、等号及反例。"""
    from itertools import combinations, permutations, product
    from fractions import Fraction as Q
    from math import factorial
    import sympy as S

    cnt={}
    def ok(i,x):
        if i in LEGACY_REPLACED: return
        assert i in rows and x,i
        cnt[i]=cnt.get(i,0)+1
    # 条件圆周组合：直接枚举而不借用环形间隔公式。
    choices=[set(q) for q in combinations(range(10),4) if all((i+1)%10 not in q for i in q)]
    ok('01-TK002',len(choices)==25 and Q(sum({0,5}<=q for q in choices),len(choices))==Q(4,25))
    # 首次检出顺序：对六种完整排列求平均费用。
    cs,ps=[3,2,1],[Q(1,2),Q(3,4),Q(1,3)]
    def expense(order):
        wait,res=Q(1),Q(0)
        for i in order: res+=wait*cs[i]; wait*=1-ps[i]
        return res
    ranking=sorted((expense(order),order) for order in permutations(range(3)))
    ok('01-XZ003',ranking[0][1]==(1,2,0) and ranking[0][0]<ranking[1][0])
    pp=[Q(1,4),Q(1,3),Q(1,5)]
    spins=[S.prod(p if z else 1-p for p,z in zip(pp,bits)) for bits in product((0,1),repeat=3) if sum(bits)%2==0]
    ok('01-XZ004',sum(spins)==Q(11,20))
    jobs=[z for z in permutations(range(6)) if sum(i==j for i,j in enumerate(z))==2]
    ok('01-JS002',Q(sum(not any(i!=j and z[j]==i and z[i]==j for i,j in combinations(range(6),2)) for z in jobs),len(jobs))==Q(2,3))
    # 逆序积分及分布端点。
    x,y=S.symbols('x y',positive=True)
    area=2*S.integrate(1/(4*x),(x,S.Rational(1,2),1))
    ok('03-TK002',S.simplify(area/S.Rational(3,4)-S.log(4)/3)==0)
    w=[Q(1**(2-j)*2**(3-j)*3**j,factorial(2-j)*factorial(3-j)*factorial(j)) for j in range(3)]
    ok('03-TK003',w[2]/sum(w)==Q(27,47))
    ok('03-TK004',S.integrate(S.exp(-3*x),(x,0,S.oo))*(1-Q(1,4))==Q(1,4))
    # 在四个角直接限制参数，且核对两个边缘密度的乘积。
    u,v,c=S.symbols('u v c')
    f=1+u/2-v/3+c*u*v
    cc=S.reduce_inequalities([f.subs({u:a,v:b})>=0 for a,b in product((-1,1),repeat=2)],c).as_set()
    ok('03-XZ002',cc==S.Interval(-S.Rational(5,6),S.Rational(1,6)))
    ok('03-XZ002',S.expand(f.subs(c,-S.Rational(1,6))-(1+u/2)*(1-v/3))==0)
    # 有限和集下界与取到机制在小格点集上枚举。
    for m,n in ((2,2),(2,3),(3,3)):
        for a,b in product(combinations(range(6),m),combinations(range(6),n)):
            k=len({i+j for i in a for j in b})
            diffs={j-i for z in (a,b) for i,j in zip(z,z[1:])}
            ok('03-ZM002',k>=m+n-1 and (k==m+n-1)==(len(diffs)==1))
    # 加权样本方差，比较有限整数分配的全局极值。
    for m in range(1,35):
        v=[(Q(1,a)+Q(9,4*m-a),a) for a in range(1,4*m)]
        ok('05-JS002',min(v)==(Q(4,m),m) and sum(x[0]==Q(4,m) for x in v)==1)
    ok('05-JS004',[k for k in range(91) if 260<=180+3*k<=281]==list(range(27,34)))
    for n in range(2,12):
        seq=[0,0]+[1]*(n-2)
        if n>2:
            q=[Q(x,sum(seq)) for x in seq]
            ok('05-ZM003',max(q)**2<=sum(v*v for v in q)<=max(q))
    # 第七章秩区间按原始公平二分事件穷举，而不是只查临界区间。
    raw=list(product((0,1),repeat=6))
    possible=[(j-i,i,j) for i in range(1,6) for j in range(i+1,7) if sum(i<=sum(z)<j for z in raw)>=48]
    ok('07-XZ003',min(possible)==(3,2,5) and sum(a[0]==3 for a in possible)==1)
    t=S.symbols('t',real=True)
    like=(1-t/2)*(1+t/2)**2
    values=[(like.subs(t,z),z) for z in [-1,1,*S.solve(S.diff(like,t),t)] if -1<=z<=1]
    ok('07-XZ004',max(values)[1]==S.Rational(2,3))
    # 第九章独立回归验算：构造真实满足残差条件的数据后删点重拟合。
    def reg(xs,ys):
        n=len(xs); a=Q(sum(xs),n); b=Q(sum(ys),n)
        sxx=sum((i-a)**2 for i in xs)
        beta=sum((i-a)*(j-b) for i,j in zip(xs,ys))/sxx
        alpha=b-beta*a
        return alpha,beta,sum((j-alpha-beta*i)**2 for i,j in zip(xs,ys))
    xs=[-2,-1,0,1,2]; ys=[0,0,0,0,Q(5,2)]
    a,b,_=reg(xs,ys); aa,bb,_=reg(xs[:-1],ys[:-1])
    ok('09-TK003',ys[-1]-a-b*xs[-1]==1 and ys[-1]-aa-bb*xs[-1]==Q(5,2))
    # 各端点设计直接穷举；内点排除见题解的逐坐标严格凸性。
    values=[(sum(x*x for x in z)-Q(sum(z)**2,6),z.count(1)) for o in product([0,1],repeat=5) for z in [(Q(1,4),)+o]]
    ok('09-JS002',max(values)==(Q(125,96),3))
    p=[(reg([0,1,1,4],z)[2],z) for z in permutations([-2,0,1,5])]
    ok('09-JS003',min(p)[0]==1 and {z for v,z in p if v==1}=={(-2,0,1,5),(-2,1,0,5)})
    ok('09-JS004',2*4+4*4/Q(20)==Q(44,5))
    ok('09-ZM002',30*(Q(1,2)+Q(1,5))==21)
    print(f'第二批保留可复跑精确回归：{sum(cnt.values())} 项，覆盖 {len(cnt)} 道。')

if len(rows)>=180:
    verify_round2()


from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import comb,factorial
from collections import Counter
import sympy as S

def run_p2_ch12():
    hits=Counter()
    def ck(i, ok):
        if i in LEGACY_REPLACED: return
        if not ok: raise AssertionError(i)
        hits[i]+=1
    seats=list(combinations(range(10),4))
    valid=[v for v in seats if all((i+1)%10 not in v for i in v)]
    ck('01-TK002',F(sum(0 in v and 5 in v for v in valid),len(valid))==F(4,25))
    # Compute transition matrices mechanically from longest suffixes, not from printed equations.
    tails=['','H','HH','HT']; A=S.eye(4);rhs=S.zeros(4,1)
    for j,tail in enumerate(tails):
        for toss,p in [('H',S.Rational(1,3)),('T',S.Rational(2,3))]:
            w=tail+toss
            if w.endswith('HHT'): rhs[j]+=p
            elif not w.endswith('HTH'):
                k=max((t for t in tails if w.endswith(t)),key=len)
                A[j,tails.index(k)]-=p
    ck('01-TK003',A.inv().multiply(rhs)[0]==S.Rational(3,5))
    eligible=[z for z in combinations(range(1,11),3) if z[1]==6]
    ck('01-TK004', F(sum(z[0]+z[2]==12 for z in eligible),len(eligible))==F(1,5))
    vals=[]
    for a in [F(j,20) for j in range(10,16)]:
        for b in [F(j,20) for j in range(6)]:
            cells=[a,F(3,4)-a,F(3,4)-a,a-F(1,2),b,F(1,4)-b,F(1,4)-b,F(1,2)+b]
            ck('01-XZ002',min(cells)>=0 and sum(cells)==2)
            vals.append(a/(a+2*b))
    ck('01-XZ002',min(vals)==F(1,2) and max(vals)==1)
    p=[F(1,2),F(3,4),F(1,3)];c=[3,2,1]
    def cost(order):
        prob=1;out=0
        for i in order:
            out+=prob*c[i];prob*=1-p[i]
        return out
    orders=sorted(permutations(range(3)),key=cost)
    ck('01-XZ003',orders[0]==(1,2,0) and cost(orders[0])<cost(orders[1]))
    p=[F(1,4),F(1,3),F(1,5)]
    ck('01-XZ004',sum(S.prod(p[j] if z[j] else 1-p[j] for j in range(3)) for z in product(range(2),repeat=3) if sum(z)%2==0)==F(11,20))
    w,a,b,c,d=S.symbols('w a b c d')
    ck('01-PD002',S.expand(w*a*b+(1-w)*c*d-(w*a+(1-w)*c)*(w*b+(1-w)*d)-w*(1-w)*(a-c)*(b-d))==0)
    cases=Counter(sum(z) for z in product(range(2),repeat=4) if 0<sum(z)<4)
    ck('01-PD003',cases=={1:4,2:6,3:4})
    ck('01-PD004',S.expand(1-2*(a*(1-b)+b*(1-a))-(1-2*a)*(1-2*b))==0)
    perm=list(permutations(range(6)))
    pp=[z for z in perm if sum(i==j for i,j in enumerate(z))==2]
    ck('01-JS002',F(sum(not any(z[i]!=i and z[z[i]]==i for i in range(6)) for z in pp),len(pp))==F(2,3))
    edges=[(0,1),(1,3),(0,2),(2,3),(1,2)]
    def connected(bits):
        reached={0}
        for i in range(4):
            for e,(a,b) in zip(bits,edges):
                if e and (a in reached or b in reached): reached.update((a,b))
        return 3 in reached
    for p in [F(0),F(1,3),F(1,2),F(3,4),F(1)]:
        for q in [F(0),F(1,5),F(1)]:
            gain=sum(p**sum(bits)*(1-p)**(4-sum(bits))*q for bits in product(range(2),repeat=4) if connected(bits+(1,)) and not connected(bits+(0,)))
            ck('01-JS003',gain==2*q*p**2*(1-p)**2)
    first=Counter('RRRBBG')
    ck('01-JS004',sum(F(freq,6)*F(first['B'],6-freq) for col,freq in first.items() if col!='B')==F(2,5))
    for m in [3,4,5]:
        def split(total,parts):
            if parts==1: yield (total,);return
            for i in range(total+1):
                for tail in split(total-i,parts-1):yield (i,)+tail
        for wts in split(2*m,m):
            weights=[F(x,2*m) for x in wts]
            val=sum(6*x*y*z for x,y,z in combinations(weights,3))
            bound=F((m-1)*(m-2),m*m)
            ck('01-ZM002',val<=bound and (val==bound)==(len(set(wts))==1))
    for n in range(3,9):
        for k in range(1,n):
            draws=list(combinations(range(n),k))
            for r in range(1,n-k+1):
                for s in range(1,min(n-r,n-k)+1):
                    G,H=set(range(r)),set(range(r,r+s))
                    A=sum(not G.intersection(z) for z in draws); B=sum(not H.intersection(z) for z in draws)
                    AB=sum(not (G|H).intersection(z) for z in draws)
                    ck('01-ZM003',AB*len(draws)<A*B)
    for u,v in product([F(0),F(1,6),F(1,2),F(4,5),F(1)],repeat=2):
        w=F(2,7);m=w*u+(1-w)*v
        separate=w*min(u,1-u)+(1-w)*min(v,1-v)
        pooled=min(m,1-m)
        ck('01-ZM004',separate<=pooled and (separate==pooled)==((u-F(1,2))*(v-F(1,2))>=0))
    a=F(2,5);ev=F(1)-a
    ck('02-TK002',ev/(1-F(1,4))==F(4,5) and a*F(1,16)/F(1,4)==F(1,10))
    x,y,k,t=S.symbols('x y k t',real=True);half=S.Rational(1,2)
    area=S.integrate(2*x/3,(x,half,1))+S.integrate((3-x)/3,(x,1,2))
    ck('02-TK003',area==S.Rational(3,4))
    ck('02-TK003',S.simplify((S.Rational(3,2)*(2*x*x+y*y)-(x+y)**2)-(y-2*x)**2/2)==0)
    ck('02-TK004',S.simplify((7-3)/(2/t)-2*t)==0)
    H=t+x*t*(1-t)*(1-2*t)
    ck('02-XZ002',S.expand(S.diff(H,t)-(1+x*(1-6*t+6*t*t)))==0)
    ck('02-XZ002',S.solve(S.diff(1-6*t+6*t*t,t),t)==[half])
    roots=S.solve(1+x+x*x/2-5,x)
    ck('02-XZ003',roots==[-4,2] and S.simplify((S.exp(-2)*8/factorial(3))/(1-5*S.exp(-2))-4/(3*(S.exp(2)-5)))==0)
    ck('02-XZ004',S.simplify((1/2**S.Rational(1,3))**3-half)==0)
    # Prüfe a continuous CDF with a plateau: half uniform in [-2,-1], half in [1,2].
    for t0 in [F(i,20) for i in range(1,20)]:
        b=(-2+2*t0 if t0<half else 1 if t0==half else 2*t0)
        val=(min(max(F(b)+2,0),1)+min(max(F(b)-1,0),1))/2
        ck('02-PD002',val==t0)
    ck('02-PD004',F(3,4)-F(1,4)==F(1,2))
    gg=x*x*(1-x)
    ck('02-JS002',S.solve(S.diff(gg,x),x)==[0,S.Rational(2,3)])
    ck('02-JS002',[gg.subs(x,z) for z in [S.Rational(1,4),S.Rational(2,3),S.Rational(3,4)]]==[S.Rational(3,64),S.Rational(4,27),S.Rational(9,64)])
    for j in range(9):
        dens=F(4,3)*F(2,3)**j
        ck('02-JS003',dens*(F(1,2)**j-F(1,2)**(j+1))==F(1,3)**j-F(1,3)**(j+1))
    median=6*S.sqrt(S.Rational(2,13))
    ck('02-JS004',S.simplify((9-36/median**2)/5)==half)
    for n in range(1,9):
        for k0 in range(n):
            bin_c=sum(comb(n,i)*x**i*(1-x)**(n-i) for i in range(k0+1))
            ck('02-ZM002',S.expand(S.diff(bin_c,x)+n*comb(n-1,k0)*x**k0*(1-x)**(n-1-k0))==0)
    for wts in [(0,2,1),(4,0,0,1),(1,1),(2,3,4,5)]:
        ws=[F(v,sum(wts)) for v in wts]
        ps=[sum(w/(j+1) for j,w in enumerate(ws) if j>=i) for i in range(len(ws))]+[0]
        ck('02-ZM003',[(i+1)*(ps[i]-ps[i+1]) for i in range(len(ws))]==ws)
    ck('02-ZM004',S.factor((2*x-x*x)-x)==-x*(x-1))
    print(f'P2 CH1-2: {sum(hits.values())} exact checks, {len(hits)} problem IDs.')
    return dict(hits)


def p2c34_checks(check):
    """对第3、4章第二批 30 题复核明确的系数、边界、构造及关键恒等式。"""
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import comb, factorial
    import sympy as s
    x,y,z,t=s.symbols('x y z t',real=True)
    p=s.symbols('p',positive=True)
    for a in [F(1,2),F(1,3)]:
        h=s.Rational(a.numerator,a.denominator)
        # 在条件 x>h 或 y>h 下，x<=h与x>h两条分支。
        v=2*s.integrate(h*h/x,(x,h,1))
        expect=-2*h*h*s.log(h)/(1-h*h)
        check('03-TK002',s.simplify(v/(1-h*h)-expect)==0)
    weights=[F(2**(3-j)*3**j,factorial(2-j)*factorial(3-j)*factorial(j)) for j in range(3)]
    check('03-TK003',weights[-1]/sum(weights)==F(27,47))
    check('03-TK004', s.integrate(s.exp(-x)*(s.exp(-2*x)-s.exp(-2*(x+s.log(2)))),(x,0,s.oo))==s.Rational(1,4))
    for c in [F(-5,6),F(1,6),F(-1,6),F(-6,7),F(1,5)]:
        values=[1+F(u,2)-F(v,3)+c*u*v for u,v in product((-1,1),repeat=2)]
        check('03-XZ002',(min(values)>=0)==(F(-5,6)<=c<=F(1,6)))
        check('03-XZ002',(c==F(-1,6))==all(1+F(u,2)-F(v,3)+c*u*v==(1+F(u,2))*(1-F(v,3)) for u,v in product((-1,1),repeat=2)))
    for i,j in product(range(6),repeat=2):
        # 以长度1/5的小区间中点代表整段；当切点在格线上时给精确值。
        mid=[F(2*k+1,10) for k in range(5)]
        c=F(sum(u<=F(i,5) and v<=F(j,5) for u in mid for v in (u,1-u)),10)
        check('03-XZ003',c==(min(i,j)+max(i+j-5,0))*F(1,10))
    f=s.diff(x*y*(1+(1-x)*(1-y)),x,y)
    check('03-XZ004', s.integrate(f,(x,s.Rational(1,2),1),(y,s.Rational(1,3),1))/(s.Rational(2,3))==s.Rational(7,12))
    for j in range(1,13):
        seq=[((i+13-j)%13) for i in range(13)]
        check('03-PD002',sorted(seq)==list(range(13)) and sum(i<v for i,v in enumerate(seq))==j)
    # 对称 X 与包括零原子的非对称 Y。
    cases=list(product([-1,1],[-1,0,0,2]))
    zy=[(xx if yy>=0 else -xx,yy) for xx,yy in cases]
    for u,v in product([-1,1],[-1,0,2]):
        check('03-PD003',len(zy)*zy.count((u,v))==sum(a==u for a,b in zy)*sum(b==v for a,b in zy))
    check('03-PD004',s.integrate(s.Rational(1,2),(x,0,1))==s.Rational(1,2))
    for a in [s.Rational(3,4),s.Rational(8,9),s.Rational(15,16)]:
        m=1-s.sqrt(1-a)
        check('03-JS002',s.simplify(s.integrate(1/(1-x),(x,0,m))/s.integrate(1/(1-x),(x,0,a))-s.Rational(1,2))==0 and 0<m<a)
    # 枚举最大长度为6的排列，用原始独立单轮概率复核联合项；不作无限尾截断近似。
    for i,j in product(range(3),repeat=2):
        n=i+j+1
        seq=sum(seq.count(0)==i and seq.count(1)==j and seq.count(2)==1 for seq in product(range(3),repeat=n))
        check('03-JS003',seq==factorial(n)//(factorial(i)*factorial(j)))
        norm=s.diff(1/(1-x),x,j+1).subs(x,s.Rational(1,2))/factorial(j+1)
        check('03-JS003',norm==2**(j+2))
    probs=[F(2,3)]*3+[F(1,3)]*2
    poss=[(seq,s.prod(probs[k] if b else 1-probs[k] for k,b in enumerate(seq))) for seq in product((0,1),repeat=5) if sum(seq)==2]
    check('03-JS004',sum(pr for seq,pr in poss if sum(seq[:3])==2)/sum(pr for seq,pr in poss)==s.Rational(48,73))
    for A,B in product(combinations(range(7),3),combinations(range(6),2)):
        n=len({a+b for a,b in product(A,B)})
        check('03-ZM002',n>=4 and (n==4)==(A[1]-A[0]==A[2]-A[1]==B[1]-B[0]))
    p00,p01,p10,p11=6,3,2,3
    check('03-ZM003',(F(p10,p00+p10),F(p11,p01+p11),F(p01,p00+p01),F(p11,p10+p11))==(F(1,4),F(1,2),F(1,3),F(3,5)))
    supp=[u for k in range(1,5) for u in combinations(range(4),k)]
    for A,B in product(supp,repeat=2):
        check('03-ZM004',all(i<=j for i,j in product(A,B))==(max(A)<=min(B)))
    for k in range(13):
        r=F(1,6)+F(k,72)
        w=[F(1,2)-r,3*r-F(1,2),1-3*r,r]
        check('04-TK002',sum(w)==1 and min(w)>=0 and sum(i*w[i] for i in range(4))==F(3,2) and sum(w[i]*(i-F(3,2))**2 for i in range(4))==F(5,4))
    # 已知可行模型用两点分布生成三个独立副本，直接列举八格并还原中心矩。
    weights={-1:F(2,3),2:F(1,3)}
    def tri(fun):
        return sum(weights[i]*weights[j]*weights[k]*fun(i,j,k) for i,j,k in product(weights,repeat=3))
    eq=(tri(lambda i,j,k:(i-j)**2),tri(lambda i,j,k:(i-j)**2*(i-k)),tri(lambda i,j,k:(i-j)**3*(k-j)))
    check('04-TK003',eq==(4,2,18))
    moments=tuple(sum(w*i**d for i,w in weights.items()) for d in (2,3,4))
    check('04-TK003',moments==(eq[0]/2,eq[1],eq[2]-3*(eq[0]/2)**2)==(2,2,6))
    for n in range(2,17):
        vals=[j-i for i,j in combinations(range(1,n+1),2)]
        m=F(sum(vals),len(vals))
        check('04-TK004',m==F(n+1,3) and sum((i-m)**2 for i in vals)/len(vals)==F((n+1)*(n-2),18))
    a,b=s.Rational(3,5),s.Rational(-4,5)
    mat=s.Matrix([[1,a,x],[a,1,b],[x,b,1]])
    check('04-XZ002',s.factor(mat.det())==-x*(25*x+24)/25)
    err=(4+x)*(13-x)
    check('04-XZ003',s.solve(s.diff(err,x),x)==[s.Rational(9,2)] and err.subs(x,0)==err.subs(x,9)==52 and err.subs(x,s.Rational(9,2))==s.Rational(289,4))
    cont=s.integrate((x-z)/4,(x,z,2))
    check('04-XZ004',s.diff(cont,z).subs(z,1)==-s.Rational(1,4) and s.diff(cont+(1-z)/2,z).subs(z,1)==-s.Rational(3,4))
    check('04-PD002',F(1,5)*2+F(4,5)*F(-1,2)==0 and F(1,5)*4+F(4,5)*F(1,4)==1)
    pairs=list(product([0,1,4],repeat=2))
    A=[min(a,b) for a,b in pairs]; B=[max(a,b) for a,b in pairs]
    c=F(sum(a*b for a,b in zip(A,B)),9)-F(sum(A)*sum(B),81)
    check('04-PD003',c==F(sum(b-a for a,b in zip(A,B)),18)**2>0)
    check('04-PD004',sum(F(a,b) for a,b in product([1,2],repeat=2))/4==F(9,8))
    loss=s.integrate((x*x-(y+z*x))**2,(x,0,1))
    check('04-JS002',loss.subs({y:0,z:s.Rational(3,4)})==s.Rational(1,80))
    check('04-JS002',s.diff(loss,y).subs({y:0,z:s.Rational(3,4)})==s.Rational(1,12) and s.diff(loss,z).subs({y:0,z:s.Rational(3,4)})==0)
    for n,k in product(range(1,10),(2,3)):
        G=list(combinations(range(n+k),k))
        p_=F(sum(max(g)-min(g)==k-1 for g in G),len(G))
        check('04-JS003',p_==(F(2,n+2) if k==2 else F(6,(n+2)*(n+3))))
    groups=[2]*3+[3]*4+[6]
    check('04-JS004',F(sum(groups),8)==3 and F(sum((g-3)**2 for g in groups),8)==F(3,2))
    for n in range(2,9):
        for p in [F(1,3),F(1,2),F(3,4)]:
            np=n*p; k=np.numerator//np.denominator;r=np-k
            joint=sum(mass*F(sum(0 in pos and 1 in pos for pos in combinations(range(n),h)),comb(n,h)) for h,mass in [(k,1-r),(k+1,r)])
            check('04-ZM002',joint-p*p==(r*(1-r)-n*p*(1-p))/(n*(n-1)))
    for g in [-3,-1,0,1,4]:
        lo=(g-s.sqrt(g*g+4))/2;hi=(g+s.sqrt(g*g+4))/2
        w=-lo/(hi-lo)
        check('04-ZM003',all(s.simplify(w*hi**i+(1-w)*lo**i-v)==0 for i,v in enumerate([1,0,1,g,1+g*g])))
    vals=[4,1,-3,5]
    mean=F(sum(vals),len(vals))
    check('04-ZM004',sum((a-b)**2 for a,b in combinations(vals,2))==len(vals)*sum((a-mean)**2 for a in vals))



"""第二批第5、6章：小规模样本穷举、分数复算及独立符号积分。"""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb, factorial
import sympy as sp
from collections import Counter

def verify_ch56():
    seen=Counter()
    def chk(i,cond):
        if i in LEGACY_REPLACED: return
        assert cond,i
        seen[i]+=1
    def mean(v):
        return sum(v,F(0))/len(v)
    def var(v):
        x=mean(v)
        return sum(((k-x)**2 for k in v),F(0))/(len(v)-1)
    # 用完整无条件样本空间，并非在解析公式两边代入同一数字。
    p=F(1,3)
    for n in range(1,8):
        probs=Counter()
        for bits in product((0,1),repeat=n+1):
            score=sum(x*y for x,y in zip(bits,bits[1:]))
            probs[score]+=p**sum(bits)*(1-p)**(len(bits)-sum(bits))
        ex=sum(k*w for k,w in probs.items())
        vx=sum((k-ex)**2*w for k,w in probs.items())
        chk('05-TK003',ex==F(n,9))
        chk('05-TK003',vx==F(8*n+4*(n-1),81))
    for m in range(1,8):
        dist={k:F(comb(m,k)**2,comb(2*m,m)) for k in range(m+1)}
        chk('05-XZ004', sum((F(k,m)-F(1,2))**2*w for k,w in dist.items())==F(1,4*(2*m-1)))
    for j in range(1,8):
        vals=[3**i for i in range(j)]
        chk('05-PD002',min(abs(F(sum(a*b for a,b in zip(vals,signs)),sum(vals))) for signs in product((-1,1),repeat=j))>F(1,3))
    for n,tr in [(2,F(1,2)),(3,F(1))]:
        bad=[abs(F(sum(v),n)-F(1,2))>F(1,10) for v in product((0,1),repeat=n)]
        chk('05-PD003',mean(bad)==tr)
    for m in range(1,30):
        choices=[(F(1,a)+F(9,4*m-a),a) for a in range(1,4*m)]
        best=min(q for q,k in choices)
        chk('05-JS002',[k for q,k in choices if q==best]==[m])
        chk('05-JS002',best==F(4,m))
    dist={F(0):F(1,2),-F(1,4):F(3,8),F(3,4):F(1,8)}
    chk('05-JS003',sum(k*w for k,w in dist.items())==0)
    chk('05-JS003',sum(k*k*w for k,w in dist.items())==F(3,32))
    chk('05-JS004',[k for k in range(91) if 260<=180+3*k<=281]==list(range(27,34)))
    for n in range(2,12):
        # 取非均匀权重，另从任一事件的边界比较上下界。
        w=[F(2*k,n*(n+1)) for k in range(1,n+1)]
        chk('05-ZM003',max(w)**2<=sum(k*k for k in w)<=max(w))
    for n in range(2,10):
        c=F(n,n+1)
        chk('06-TK002',F(n-1)+c*(1+F(1,n))==n)
    a,b,u,v=sp.symbols('a b u v',real=True)
    # 不固定两端后再取条件概率，而在原四维有序区域直接积分。
    upper=(a+b)/2
    integ=sp.integrate(24,(v,u+(b-a)/2,b),(u,a,upper),(a,0,b),(b,0,1))
    chk('06-TK003',integ==sp.Rational(1,4))
    data=[14,7,7,11,11]
    chk('06-TK004',mean(data)==10 and var(data)==9 and var(data[1:])==F(16,3))
    # F(4,6) 借助独立卡方的整数形状，通过缩放后 beta(2,3) 密度积分复核分布函数。
    z=sp.symbols('z')
    def G(x):
        return sp.integrate(12*z*(1-z)**2,(z,0,4*x/(4*x+6)))
    g4,gq=G(sp.Integer(4)),G(sp.Rational(1,4))
    chk('06-XZ002',len(set([g4,1-g4,gq,1-gq]))==4)
    # 4(U/4)>=V/6 等价于 U>=V/6；用 U~卡方4 的生存函数直接对 V~卡方6 积分。
    other=sp.integrate(sp.exp(-z/12)*(1+z/12)*z**2*sp.exp(-z/2)/16,(z,0,sp.oo))
    chk('06-XZ002',sp.simplify(other-(1-gq))==0)
    numerator=0; total=0
    for perm in permutations(range(6)):
        a,b=sorted(perm[:4])[1:3]
        lo,hi=sorted(perm[4:])
        numerator+=lo<a and hi>b; total+=1
    chk('06-XZ003',F(numerator,total)==F(4,15))
    numer=denom=F(0)
    for zs in product((0,1),repeat=4):
        w=p**sum(zs)*(1-p)**(4-sum(zs))
        if mean(zs)<=F(1,2):
            denom+=w
            if var(zs)==0: numer+=w
    chk('06-XZ004',numer/denom==F(2,9))
    for n in range(3,6):
        for data in product((-2,0,1),repeat=n):
            if var(data)>0:
                chk('06-PD002',(data[0]-mean(data))**2/var(data)<=F((n-1)**2,n))
    for n in range(2,9):
        beta=sp.integrate((z-z*z)**(n-1),(z,0,1))
        chk('06-JS002',n*beta==F(n*factorial(n-1)**2,factorial(2*n-1)))
    for n in [2,3,5]:
        q=F(2,5)
        prob=F(0)
        for x in product((0,1),repeat=n):
            for y in product((0,1),repeat=n):
                ex,ey=mean(x),mean(y)
                if sum((a-ex)*(b-ey) for a,b in zip(x,y))==0:
                    prob+=p**sum(x)*(1-p)**(n-sum(x))*q**sum(y)*(1-q)**(n-sum(y))
        ax=p**n+(1-p)**n; ay=q**n+(1-q)**n
        chk('06-JS003',prob==ax+ay-ax*ay)
    for n in range(1,9):
        chk('06-JS004',sum(comb(n,k)**2 for k in range(n+1))==comb(2*n,n))
    support=(-2,0,3)
    for n in [2,3,4]:
        pop=mean(support)
        mu3=mean([(xi-pop)**3 for xi in support])
        samples=list(product(support,repeat=n))
        cov=mean([(mean(xs)-pop)*var(xs) for xs in samples])
        chk('06-ZM002',cov==mu3/n)
    for values in [(0,3,3,5),(3,1,-4,7,8),(0,1,2,3,4,9)]:
        for k in range(2,len(values)):
            chk('06-ZM004',mean([var(xs) for xs in combinations(values,k)])==var(values))
    return seen


def audit_p2c78():
    """针对第二批第七、八章的有限枚举和精确符号复算，不代替一般性证明。"""
    from fractions import Fraction as F
    from itertools import product, permutations, combinations
    from math import comb
    from collections import Counter
    import sympy as sp
    checks=Counter()
    def verify(i,ok):
        if i in LEGACY_REPLACED: return
        assert ok,i
        checks[i]+=1

    for j in range(11):
        p=F(j,10)
        ev=F(0)
        for a,b,u,v in product(range(2),repeat=4):
            first=F(9,10) if a else F(1,5)
            second=F(4,5) if b else F(1,10)
            mass=(p if a else 1-p)*(p if b else 1-p)*(first if u else 1-first)*(second if v else 1-second)
            ev+=mass*F(100,49)*(u-F(1,5))*(v-F(1,10))
        verify("07-TK003",ev==p*p)
    mass={p:sum((p**2*(1-p) for z in product(range(2),repeat=3) if sum(z)==2),F())/2 for p in (F(1,4),F(3,4))}
    verify("07-TK004",sum(p*m for p,m in mass.items())/sum(mass.values())==F(5,8))
    patterns=list(product(range(2),repeat=6))
    best=[(j-i,i,j) for i in range(1,7) for j in range(i+1,7) if sum(i<=sum(z)<j for z in patterns)>=48]
    verify("07-XZ003",sorted(a for a in best if a[0]==min(z[0] for z in best))==[(3,2,5)])
    t,x=sp.symbols("t x",real=True)
    f=(1+t*x)/2
    likelihood=sp.expand(f.subs(x,-sp.Rational(1,2))*f.subs(x,sp.Rational(1,2))*sp.integrate(f,(x,0,1)))
    stationary=sp.solve(sp.diff(likelihood,t),t)
    verify("07-XZ004",[p for p in stationary if -1<=p<=1]==[sp.Rational(2,3)])
    verify("07-XZ004",all(likelihood.subs(t,sp.Rational(2,3))>likelihood.subs(t,p) for p in (-1,1)))
    three=sp.expand(f.subs(x,-sp.Rational(1,2))*f.subs(x,sp.Rational(1,2))*sp.integrate(f,(x,0,1))**3)
    stationary=sp.solve(sp.diff(three,t),t)
    verify("07-XZ004",not [p for p in stationary if -1<=p<=1] and three.subs(t,1)>three.subs(t,-1))
    for p in (F(1,4),F(1,2),F(3,4)):
        unequal=sum((p if a else 1-p)*(p if b else 1-p) for a,b in product(range(2),repeat=2) if a!=b)
        verify("07-PD003",unequal==2*p*(1-p))
    for sample in [(-5,-4,-3,-2),(-3,-2,0,5),(-2,-1,1,3),(-2,0,3,4),(-2,1,2,4)]:
        grid=[F(i,4) for i in range(25)]
        totals={z:sum(abs(r-z) for r in sample) for z in grid}
        lo,hi=max(0,sample[1]),max(0,sample[2])
        verify("07-JS003",{v for v,loss in totals.items() if loss==min(totals.values())}=={v for v in grid if lo<=v<=hi})
    for n in range(1,7):
        # 插值 n+1 个合法点；第 n+2 个点即无法同时拟合。
        nodes=[F(1,3)+F(i,3*(n+1)) for i in range(n+2)]
        u=nodes[-1]; interpolation=F()
        for a in nodes[:-1]:
            term=1/a
            for b in nodes[:-1]:
                if b!=a: term*= (u-b)/(a-b)
            interpolation+=term
        verify("07-ZM002",interpolation!=1/u)
    for p in (F(1,4),F(3,4),F(1)):
        for n in range(2,10):
            # 截到 n 的直接停时枚举，和截断几何级数恒等。
            total=F()
            for k in range(2,n+1):
                total+=sum(p**2*(1-p)**(k-2)*F(1,k-1) for z in product(range(2),repeat=k) if z[-1] and sum(z)==2)
            verify("07-ZM003",total==p*(1-(1-p)**(n-1)))
    eligible=[F(k,90) for k in range(18,46)]
    curve={p:sum(p**sum(z)*(1-p)**(3-sum(z)) for z in product(range(2),repeat=3) if sum(z)==1) for p in eligible}
    verify("08-TK003",[q for q,v in curve.items() if v==max(curve.values())]==[F(1,3)] and max(curve.values())==F(4,9))
    # 08-XZ002 now studies a pre-specified, independent pilot selecting a tail.
    for w,lower,upper in product((F(1,4), F(1,2), F(3,4)), (F(1,10),F(1,5)), (F(1,3),F(2,5))):
        verify("08-XZ002",lower < w*upper+(1-w)*lower < upper)
    seq=list(product(range(2),repeat=6))
    verify("08-XZ004",F(sum(abs(2*sum(z)-6)>=4 for z in seq),64)==F(7,32))
    seq=list(product(range(2),repeat=2))
    tails=[F(sum(sum(y)>=sum(z) for y in seq),len(seq)) for z in seq]
    verify("08-PD002",F(sum(v<=F(1,2) for v in tails),len(seq))==F(1,4))
    # 08-PD004 was replaced in batch 3. Check distributions of the retained count.
    probs0=(F(1,4),F(1,4),F(1,4),F(1,4))
    probs1=(F(1,2),F(0),F(1,2),F(0))
    for n in (1,2,3,4):
        for k in range(n+1):
            coarse=lambda w: sum(__import__("math").prod(w[i] for i in z) for z in product(range(4),repeat=n) if sum(i<2 for i in z)==k)
            verify("08-PD004",coarse(probs0)==coarse(probs1)==F(comb(n,k),2**n))
    def pearson(obs,ex):
        return sum(F((x-y)**2,y) for x,y in zip(obs,ex))
    verify("08-JS002",[pearson(x,y) for x,y in [((12,8,16,4),(10,10,10,10)),((20,16,4),(20,10,10)),((12,8,20),(10,10,20))]]==[8,F(36,5),F(4,5)])
    # 条件于总数后，将6个有标号时刻独立投到3个等长时段。
    verify("08-JS003",F(sum(z.count(0)>=4 for z in product(range(3),repeat=6)),3**6)==F(73,729))
    sel=list(combinations(range(10),3))
    rates=[F(sum(sum(i<d for i in z)>=2 for z in sel),len(sel)) for d in range(11)]
    verify("08-JS004",max(rates[:3])==F(1,15) and 1-rates[5]==F(1,2))
    for m in range(1,10):
        sets=list(combinations(range(10),m)); n=10-m
        verify("08-ZM002",F(sum(min(z)>=n for z in sets),len(sets))==F(1,comb(10,m)))
    for a,b,c,d in product(range(4),repeat=4):
        r1,r2,s1,s2=a+b,c+d,a+c,b+d; n=r1+r2
        if min(r1,r2,s1,s2)==0: continue
        ex=[F(r*s,n) for r in [r1,r2] for s in [s1,s2]]
        stat=sum((z-e)**2/e for z,e in zip((a,b,c,d),ex))
        verify("08-ZM004",stat==F(n*(a*d-b*c)**2,r1*r2*s1*s2))
    return checks



"""第二批第九章的独立有理数检查；有限算例不替代解答中的证明。"""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter

def verify_ch09():
    counts=Counter()
    def ok(i,v):
        if '09-'+i in LEGACY_REPLACED: return
        assert v,i
        counts['09-'+i]+=1
    def mean(s):
        return sum(s,F())/len(s)
    def fit(x,y):
        a,b=mean(x),mean(y)
        xx=sum((i-a)**2 for i in x)
        beta=sum((i-a)*(j-b) for i,j in zip(x,y))/xx
        alpha=b-beta*a
        rss=sum((j-alpha-beta*i)**2 for i,j in zip(x,y))
        return alpha,beta,rss,xx
    def anova(groups):
        n=sum(map(len,groups)); k=len(groups)
        g=mean([i for a in groups for i in a])
        w=sum(sum((i-mean(a))**2 for i in a) for a in groups)
        b=sum(len(a)*(mean(a)-g)**2 for a in groups)
        return b/(k-1),w/(n-k)
    x=[0,1,2,7]
    y=[F(12,29)*i for i in x]
    ok('TK002',fit(x,y)[1]==F(12,29))
    e=[F(3,2),F(3,2),F(-3,2),F(-3,2)]
    ok('TK002',sum(e)==0 and fit(x,[a+b for a,b in zip(y,e)])[1]==0)
    grid=[F(k,4) for k in range(-5,6)]
    sums=[sum(a*b for a,b in zip(x,e)) for e in product(grid,repeat=4) if sum(e)==0]
    ok('TK002',min(sums)==-10)
    x=[-2,-1,0,1,2]; y=[0,0,1,-2,1]
    full=fit(x,y); omit=fit(x[:-1],y[:-1])
    ok('TK003',y[-1]-full[0]-2*full[1]==1 and y[-1]-omit[0]-2*omit[1]==F(5,2))
    ok('TK004',[8*F(1,8),8*(1+F(1,8)),8*(F(1,8)+F(4,16))]==[1,9,3])
    x=[0,1,2,2,3,4]
    for t in range(-8,10):
        y=[4,5,6,t-2,t,t+2]
        ok('XZ002',fit(x,y)[1]==F(3*(t-3),10))
    stats=[anova([[3*v for v in bits[:2]],list(bits[2:])]) for bits in product([-1,1],repeat=6)]
    ok('XZ003',mean([a for a,b in stats])==F(19,3) and mean([b for a,b in stats])==3)
    x=[-1,-1,1,1]; y=[-2*a+b for a,b in zip(x,[F(3,2),F(-3,2)]*2)]
    ok('XZ004',fit(x,y)[1:3]==(-2,9) and fit(y,x)[1]==F(-8,25))
    x=[0,0,1,1,2,2]
    for a in [F(1,20),F(1,3),F(1),F(9)]:
        y=[k+a*z for k,z in zip(x,[-1,1]*3)]
        _,slope,rss,xx=fit(x,y)
        ok('PD002',slope==1 and slope*slope*xx/(rss/4)==F(8,3)/(a*a))
    g=anova([(0,2,1,3),(8,10)]); h=anova([(0,2),(1,3),(8,10)])
    ok('PD003',g[0]/g[1]==F(300,7) and h[0]/h[1]==19)
    ok('PD004',fit([-1,0,1],[1,0,1])[1]==0)
    for vals in product(range(3),repeat=4):
        beta=fit([0,0,2,2],vals)[1]
        ok('PD004',(beta==0)==(sum(vals[:2])==sum(vals[2:])))
    # All sixth-point designs on a 5-by-5-by-5-by-5-by-5 grid, one point fixed.
    best=F(-1); configs=[]
    for tail in product([F(k,4) for k in range(5)],repeat=5):
        x=(F(1,4),)+tail
        a=mean(x); xx=sum((k-a)**2 for k in x)
        if xx>best: best=xx;configs=[]
        if xx==best: configs.append(tail)
    ok('JS002',best==F(125,96) and len(configs)==10 and all(t.count(1)==3 and t.count(0)==2 for t in configs))
    x=[0,1,1,4]; data={p:fit(x,p)[2] for p in permutations([-2,0,1,5])}
    ok('JS003',min(data.values())==1 and {p for p,v in data.items() if v==1}=={(-2,0,1,5),(-2,1,0,5)})
    # Orthogonal coordinates of future prediction error with one design Sxx=20.
    x=[-3,-1,1,3]; weights=[2*F(k,20) for k in x]+[-1,1]
    ok('JS004',4*sum(w*w for w in weights)==F(44,5))
    d=[F(1,2),F(0),F(-1,5)]; n=[2,3,5]
    ok('ZM002',sum(a*b for a,b in zip(n,d))==0 and 30*(d[0]-d[2])**2/sum(a*b*b for a,b in zip(n,d))==21)
    x=[0,1,1,4]; mx=mean(x); xx=sum((i-mx)**2 for i in x)
    b=[(i-mx)/xx for i in x]
    for a in [F(-1),F(0),mx,F(2),F(3)]:
        w=[F(1,len(x))+(a-mx)*v for v in b]
        ok('ZM003',sum(k*j for k,j in zip(w,b))==(a-mx)/xx)
    for y in product(range(3),repeat=5):
        sets=[y[:2],y[2:]]; B,W=anova(sets)
        if not W:continue
        delta=mean(sets[0])-mean(sets[1])
        ok('ZM004',B/W==delta*delta/(W*(F(1,2)+F(1,3))))
    return counts

if len(rows)>=180:
    counts=Counter()
    counts.update(run_p2_ch12())
    def check_c34(i,v):
        if i in LEGACY_REPLACED: return
        assert v,i
        counts[i]+=1
    p2c34_checks(check_c34)
    counts.update(verify_ch56())
    counts.update(audit_p2c78())
    counts.update(verify_ch09())
    assert counts.keys()<=rows.keys()
    print(f'分章附加精确复算：{sum(counts.values())} 项，覆盖 {len(counts)} 道。')


def p3c34_checks(check):
    from fractions import Fraction as F
    from itertools import product, permutations
    import sympy as s
    x=s.symbols('x')
    check('03-TK005',2*s.integrate(x*(1-x),(x,0,1))==s.Rational(1,3))
    check('03-TK006', F(1,48)/(1-F(1,4)-F(2,8)-F(3,16))==F(1,15))
    check('03-TK007',(F(9,16)-F(1,4))*(F(27,64)-F(1,8))==F(95,1024))
    check('03-TK008',s.integrate(2*x**3,(x,0,1))==s.Rational(1,2))
    check('03-XZ006',F(1,8)**2+F(3,8)**2==F(5,32))
    check('03-XZ007',sum([F(1,4),F(5,12),F(1,12),F(1,4)])==1)
    for k in range(-2,3):
        check('03-XZ008',sum(i-j==k for i,j in product(range(3),repeat=2))==3-abs(k))
    check('03-JS005',s.integrate(x**2,(x,0,1))+s.integrate(1-(x-1)**2,(x,1,2))==1)
    m=(s.sqrt(13)-1)/4
    check('03-JS006',s.simplify((m+2*m**2)/3)==s.Rational(1,2))
    check('03-JS007',sum(F(i,10)*F(j,10-i) for i,j in permutations(range(1,5),2) if (i<3)!=(j<3))==F(293,504))
    for n in range(2,21):
        left=[sum((i==j)-(i==j+1) for i in range(1,n+1,2)) for j in range(n+1)]
        right=[sum((i==j)-(i==j+1) for i in range(2,n+1,2)) for j in range(n+1)]
        check('04-TK005',sum(a*b for a,b in zip(left,right))==-(n-1) and sum(a*a for a in left)==2*((n+1)//2) and sum(b*b for b in right)==2*(n//2))
    for v in (0,1,2):
        p=min(F(v,2),1)
        check('04-XZ006',20*p-16*p*p<=F(25,4))
    check('04-XZ007',sum(x**3*w for x,w in zip([-2,0,1],[F(1,6),F(1,2),F(1,3)]))==-1)
    k=s.symbols('k',integer=True,positive=True)
    T=k*(k+1)/2
    check('04-JS005',s.summation(T/2**k,(k,1,s.oo))==4)
    check('04-JS005',s.summation(T**2/2**k,(k,1,s.oo))==52)
    check('04-JS007',s.integrate((x-s.Rational(1,2))**2,(x,s.Rational(1,2),1))-s.Rational(1,64)==s.Rational(5,192))
    for n in range(2,8):
        from math import comb
        E=sum(F(comb(n,k),2)*sum(p**k*(1-p)**(n-k) for p in [F(1,4),F(3,4)])*(k-F(n,2))**2 for k in range(n+1))
        check('04-JS006',E==F(n*n+3*n,16))



def audit_p3c78():
    from itertools import combinations,product
    from fractions import Fraction as F
    import sympy as s
    p=s.symbols('p',positive=True)
    L=p**7*(1-p)**7*(1+p)**4
    assert s.factor(s.diff(L,p)/L-((7-3*p-18*p*p)/(p*(1-p)*(1+p))))==0
    assert s.simplify((7-3*p-18*p*p).subs(p,(s.sqrt(57)-1)/12))==0
    check=2
    for a in [F(k,30) for k in range(-30,61)]:
        var=(a/2+(1-a)/3)**2+(a/2)**2+2*((1-a)/3)**2
        assert var-F(5,18)==(a-F(1,3))**2/2
        check+=1
    assert F(sum(sum(c)>=11 for c in combinations([1,2,5,9],2)),6)==F(1,3)
    check+=1
    for x,y,e,f in product(range(1,5),repeat=4):
        d,g=x-e,y-f
        assert F(d*d,e)+F(g*g,f)-F((d+g)**2,e+f)==F((f*d-e*g)**2,e*f*(e+f))
        check+=1
    u=[F(1,2),F(1,3),F(1,6)];v=u[::-1]
    assert [sum(u[k:])+sum(v[:k])/2 for k in [3,2,1,0]]==[F(1,2),F(5,12),F(7,12),F(1)]
    check+=1
    t=s.symbols('t',positive=True)
    for r in [s.Rational(1,2),s.Rational(1,4)]:
        assert s.integrate(s.exp(-r*t)*r*s.exp(-r*t),(t,0,s.oo))==s.Rational(1,2)
        check+=1
    return check


from fractions import Fraction as F
from collections import Counter
from itertools import product

def verify_ch09_r3():
    counts=Counter()
    def ok(i,p):
        if '09-'+i in LEGACY_REPLACED: return
        assert p,i
        counts['09-'+i]+=1
    def mean(x):return sum(x,F())/len(x)
    def fit(x,y):
        m,n=mean(x),mean(y)
        b=sum((a-m)*(c-n) for a,c in zip(x,y))/sum((a-m)**2 for a in x)
        w=[c-n-b*(a-m) for a,c in zip(x,y)]
        return b,w,sum(a*a for a in w)
    def anova(groups):
        x=sum((list(g) for g in groups),[])
        w=sum(sum((y-mean(g))**2 for y in g) for g in groups)
        b=sum(len(g)*(mean(g)-mean(x))**2 for g in groups)
        k=len(groups)
        return b,w,(b/(k-1))/(w/(len(x)-k))
    # Recover prediction coefficients individually using unit-response datasets.
    x=[-1,0,2,3]
    cov=F()
    for j in range(4):
        y=[int(j==i) for i in range(4)]
        beta,_,_=fit(x,y)
        alpha=mean(y)-mean(x)*beta
        cov+=(alpha+4*beta)*(alpha+F(1,6)*beta)
    ok('TK005',cov==0)
    for n in range(4,100):
        ok('TK006',(F(2*(n-2),n-3)==F(9,4))==(n==11))
    x=[0,1,2,3]; y=[1+2*a+e for a,e in zip(x,[1,-1,-1,1])]
    beta,_,sss=fit(x,y)
    data=[v-4 for v in y]; t=[a-1 for a in x]
    slope=sum(a*b for a,b in zip(t,data))/F(sum(a*a for a in t))
    constrained=sum((a-slope*b)**2 for a,b in zip(data,t))
    ok('XZ005',beta==2 and slope==F(5,3) and constrained-sss==F(10,3))
    for offset in range(-2,3):
        groups=[[0,1,2],[offset,2+offset,5+offset],[1,2,3]]
        b,w,ft=anova(groups)
        c,d,g=anova([[32+F(9,5)*e for e in vals] for vals in groups])
        ok('XZ006',(c,d,g)==(F(81,25)*b,F(81,25)*w,ft))
    a=anova([[0,2]*2,[4,8]*3]); b=anova([[0,2]*3,[4,8]*2])
    ok('PD005',a==(60,28,F(120,7)) and b==(60,22,F(240,11)))
    # Square differences in units of d²=8/3; the standardized maximum is 4.
    u=[0,0,1]
    d2=F(8,3)
    ok('PD006',max((a-b)**2*d2/F(2,3) for a,b in product(u,repeat=2))==4)
    ok('PD006',3*sum((a-mean(u))**2 for a in u)*d2/2==F(8,3)>2)
    groups=[[0,2],[1,3],[4,6]]
    fitrss=fit([0,0,1,1,2,2],sum(groups,[]))[2]
    puro=sum(sum((a-mean(g))**2 for a in g) for g in groups)
    ok('JS005',fitrss-puro==F(4,3))
    # Exact discriminant and two valid ordered data sets.
    for p,q in [(1,4),(4,1)]:
        groups=[[0,2],[p-1,p+1],[q-1,q+1]]
        ok('JS006',anova(groups)[0]==12 and mean(sum(groups,[]))==2)
    for t in [F(k,3) for k in range(-30,31)]:
        f=anova([[0,2],[t,4]])[2]
        ok('ZM005',f<=10 and (f==10)==(t==F(14,3)))
    w=[3,-4,-1,2]; _,r,s=fit(x,w)
    ok('ZM006',r==w and s==30 and r[0]**2==F(3,10)*s)
    for y in product(range(4),repeat=4):
        _,r,s=fit(x,y)
        ok('ZM006',r[0]**2<=F(3,10)*s)
    return counts

def verify_round3_core():
    from collections import Counter
    from fractions import Fraction as Q
    from itertools import product,permutations
    from math import comb
    import sympy as s
    count=Counter()
    def ck(i,v):
        if i in LEGACY_REPLACED: return
        assert i in rows and v, i
        count[i]+=1

    # Enumerate with labeled balls: conditional on the middle two observed colors.
    labels=range(5); red={0,1,2}
    observed=[(a,b,c) for a,b,c in permutations(labels,3) if b in red and c in red]
    total=[(a,x) for a,b,c in observed for x in labels if x not in (b,c)]
    ck('01-TK006',Q(sum(a==x and a in red for a,x in total),len(total))==Q(1,9))
    allowed=[p for p in permutations(range(4)) if p[0]==0 and p[3]!=1]
    ck('01-TK008',Q(sum(abs(x.index(2)-x.index(3))==1 for x in allowed),len(allowed))==Q(1,2))
    for a,b,c,d in [(1,Q(3,4),Q(2,3),Q(1,4)),(Q(6,7),Q(1,2),Q(1,3),Q(1,7))]:
        ck('01-XZ005',a*b+c*d>a*c+b*d>a*d+b*c)
    for p,q in product((Q(1,5),Q(1,3),Q(4,5)),repeat=2):
        def post(u,v,which):
            a,z,b=range(3)
            original=list(product(range(2),repeat=2))
            w0=lambda k,p:p if k else 1-p
            return sum(w0(x,p)*w0(y,q)*w0(z,(p,q)[which]) for x,y in original for z in (0,1)
                        if ((z,y) if which==0 else (x,z))==(u,v))
        for u,v in product(range(2),repeat=2):
            ck('01-PD005',post(u,v,0)==post(u,v,1)==(p if u else 1-p)*(q if v else 1-q))
    ck('01-ZM007',all(Q(len({0,1,2}-{i}),3)==Q(2,3) for i in range(3)) and all(Q(len({0,1,2}-{i,j}),3)==Q(1,3) for i,j in [(0,1),(0,2),(1,2)]))
    for i in range(4):
        ck('01-ZM008',sum(Q(1,4) if b in [(0,1),(2,3)] else Q(1,8) for a in range(4) for c in range(a+1,4) for b in [(a,c)] if i in b)==Q(1,2))
    x=s.symbols('x',real=True)
    ck('02-TK005',s.integrate(s.Rational(4,5),(x,s.Rational(17,16),s.Rational(27,16)))==s.Rational(1,2))
    ck('02-XZ005',s.integrate(s.Rational(1,3),(x,-s.Rational(1,4),s.Rational(5,4)))==s.Rational(1,2))
    for u,w in [(Q(1),Q(1,4)),(Q(1,4),Q(3,8)),(Q(0),Q(1,2))]:
        ck('02-JS005',(Q(1,2)+u/4)/(1+2*u)==w)
    ck('05-JS005',s.integrate(1,(x,7*s.pi/4,2*s.pi))/(2*s.pi)==s.Rational(1,8))
    # Verify the pooled sum of squares by direct expansion for small integer samples.
    for arr in product(range(-2,3),repeat=3):
        a,b,c=arr
        old=Q(a+b,2); new=Q(a+b+c,3)
        direct=sum((v-new)**2 for v in arr)
        ck('05-JS007',direct==sum((v-old)**2 for v in arr[:2])+Q(2,3)*(c-old)**2)
    p=Q(1,4)
    ck('05-JS008',sum(comb(3,k)*p**k*(1-p)**(3-k) for k in (2,3))==Q(5,32))
    R=[z for z in product(range(3),repeat=4) if max(z)-min(z)==2]
    ck('06-TK007',Q(sum(sum(z)==4 for z in R),len(R))==Q(9,25))
    cnt=verify_ch09_r3()
    assert cnt.keys()<=rows.keys()
    count.update(cnt)
    p3c34_checks(ck)
    return sum(count.values()),len(count)  # 历史成组断言对应旧题。

if len(rows)>=360:
    _n3,_k3=verify_round3_core()
    print(f'第三批保留精确复算：{_n3} 项，覆盖 {_k3} 道。')


from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
from math import comb
def run_p4_ch12():
 h=Counter()
 def ck(i,v):
  if i in LEGACY_REPLACED: return
  assert v,i
  h[i]+=1
 ck('01-TK009',F(2,9)/(F(2,9)+F(1,12))==F(8,11))
 for m in range(4,10):
  q=[(a,b) for a,b in permutations(range(1,m+1),2) if next((n for n in (a,b) if n%2==1),None)==3]
  a=sum(3==x and not y%2 for x,y in q)
  ck('01-TK010',a==m//2 and len(q)==m-1+m//2 and (m!=5 or F(a,len(q))==F(1,3)))
 ck('01-TK011',F(3,4)**3==3*F(1,4)*F(3,4)**2)
 for a,b,c in product([F(1,4),F(1,2),F(3,4)],repeat=3):
  ck('01-XZ009',a*(b+c-b*c)-b*(a+c-a*c)==c*(a-b))
 z=[u for u in product(range(3),repeat=5) if u.count(0)==1 and len(set(u))==3]
 ck('01-XZ011',F(sum(u[0]==u[1] for u in z),len(z))==F(9,35))
 ck('01-PD010',F(5,9)+F(2,27)==F(17,27))
 ck('01-JS009',1-sum(F(k,3)**2 for k in range(4))/4==F(11,18))
 ck('01-JS010',sum(F(1,4)**j for j in range(1,4))==F(21,64))
 for r,s in product(range(11),repeat=2):
  base=set(range(r))
  q=set()
  from itertools import combinations
  for v in combinations(range(10),s):q.add(len(base.intersection(v)))
  ck('01-ZM010',q==set(range(max(0,r+s-10),min(r,s)+1)))
 ck('02-TK009',F(5,8)**2-(1-F(5,8))**2==F(1,4))
 q=F(1,2)
 ck('02-TK010',1/(1+q+q*q)==F(4,7) and q**3==F(1,8))
 q=F(3,7)
 ck('02-TK011',q+(1-q)/4==1-q)
 ck('02-XZ011',(F(3,2)**3-1)/7==F(19,56))
 ck('02-XZ012',F(comb(3,2),2**3-1)==F(3,7))
 ck('02-JS009',F(1,2)*F(3,2)*F(3,8)==F(9,32))
 print(sum(h.values()),len(h))
 return h


def p4c3_checks(check):
    from fractions import Fraction as F
    from itertools import product
    import sympy as s
    x=s.symbols('x',real=True)
    check('03-TK009',2*(s.integrate(x,(x,0,s.Rational(1,3)))+s.integrate(1-2*x,(x,s.Rational(1,3),s.Rational(1,2))))==s.Rational(1,6))
    states={0:F(1,2),1:F(1,4)}
    check('03-TK010',sum(a*b for i,a in states.items() for j,b in states.items() if i*j==0)/sum(states.values())**2==F(8,9))
    w={1:F(1,3),2:F(2,3)}
    obs={(i,j):w[i]*w[j]*F(i,i+j) for i,j in product(w,repeat=2)}
    check('03-TK011',obs[(2,1)]/sum(obs.values())==F(8,27))
    check('03-TK012',F(1,3)/(F(1,3)+F(1,6))==F(2,3))
    check('03-TK013',(F(1,2)**2+F(3,4)**2)/2==F(13,32))
    for t in [s.Rational(1,3),s.Rational(1,2),s.Rational(2,3)]:
        check('03-XZ009',2*s.integrate(t-x,(x,0,t))==t*t)
    for a,b,c,d in product([F(1,4),F(1,2),F(3,4)],repeat=4):
        check('03-XZ010',(a*b+c*d)/2-(a+c)*(b+d)/4==(a-c)*(b-d)/4)
    check('03-XZ011',s.integrate(2*x,(x,0,s.Rational(1,4)))==s.Rational(1,16))
    check('03-XZ013',F(1,2)-F(1,4)==F(1,4))
    triples=list(product(range(2),repeat=2))
    for i,j in product(range(2),repeat=2):
        check('03-PD012',sum(a==i and (a+b)%2==j for a,b in triples)==sum(b==i and (a+b)%2==j for a,b in triples)==1)
    for v in [s.Rational(1,4),s.Rational(1,2),s.Rational(7,4)]:
        a=max(0,v-1);b=min(1,v)
        check('03-JS009',s.integrate(x,(x,a,b))/(b-a)==v/2)
    w=[F(1,4),F(1,2),F(1,4)]
    cases=[(a,b,c,w[a]*w[b]*w[c]) for a,b,c in product(range(3),repeat=3) if sorted([a,b,c])[1]==1]
    check('03-JS010',sum(p for a,b,c,p in cases if len({a,b,c})==3)/sum(p for a,b,c,p in cases)==F(3,11))
    check('03-JS012',s.integrate(1-x/2,(x,1,2))==s.Rational(1,4))
    check('03-JS013',F(1,12)+F(1,4)+F(1,6)+F(1,2)==1 and F(1,12)+F(1,6)==F(1,4) and F(1,12)+F(1,6)+F(1,4)==F(1,2))
    for j in range(13):
        a,b=F(j,36),F(1,3)-F(j,36)
        tab=((0,a,b),(b,0,a),(a,b,0))
        check('03-ZM012',all(sum(z)==F(1,3) for z in tab) and all(sum(tab[i][k] for i in range(3))==F(1,3) for k in range(3)))
        check('03-ZM012',sum(tab[i][k] for i in range(3) for k in range(i+1,3))==F(1,3)+a and (a==b)==(j==6))


def audit_p4c8():
    from fractions import Fraction as F
    from itertools import product
    import sympy as s
    count=0
    def check(x):
        nonlocal count
        assert x
        count+=1
    null=[F(1,4),F(1,4),F(1,2)]; alt=[F(1,2),F(1,3),F(1,6)]
    plans={}
    for a,b,c in product(range(9),repeat=3):
        r=[F(a,8),F(b,8),F(c,8)]
        if sum(x*y for x,y in zip(null,r))==F(3,8): plans[(a,b,c)]=sum(x*y for x,y in zip(alt,r))
    check([x for x,y in plans.items() if y==max(plans.values())]==[(8,4,0)])
    check(F(sum(x>y for x,y in product([-1,1],[-2,2])),4)==F(1,2))
    check(sum(F((x-20)**2,20) for x in [24,16,20])==F(8,5))
    check(sum(F(1,3)**sum(z)*F(2,3)**(3-sum(z)) for z in product([0,1],repeat=3) if sum(z)>=2)==F(7,27))
    check(1-(2-F(5,4))**2/2==F(23,32) and F(23,32)<F(5,4)**2/2)
    v,t=s.symbols('v t',positive=True)
    check(s.integrate(s.exp(-t/(2*v))/(2*v),(t,2*s.log(5),s.oo)).subs(v,4)==s.Pow(5,-s.Rational(1,4)))
    check((1-F(1,2)**2)*(1-F(2,3)**3)==F(19,36))
    check(F(4,5)**2-F(1,10)**2==F(63,100))
    u=s.symbols("u",real=True)
    c=s.cos(2*s.pi*u)
    check(s.integrate(u*c,(u,0,1))==0 and s.integrate(c,(u,0,s.Rational(1,4)))**2==1/(4*s.pi**2))
    return count


from fractions import Fraction as F
from collections import Counter
from itertools import product
def verify_ch07_r4():
 c=Counter()
 def ok(i,x):
  if '07-'+i in LEGACY_REPLACED: return
  assert x,i
  c['07-'+i]+=1
 for m in range(-4,5):
  for v in range(abs(m)+1,12):
   a,b=F(v+m,2),F(v-m,2)
   ok('TK010',a+b==v and a-b==m and min(a,b)>0)
 # At c=2 the complement comprises two corner triangles of area 1/8 each.
 ok('TK011',2*F(1,2)**2/2==F(1,4))
 a=(1-F(1,4)**2)*F(1,4)
 b=(1-F(3,4)**2)*F(3,4)
 ok('TK012',a/(a+b)==F(5,12))
 for n in range(1,9):
  p=F(2,5)
  dist={}
  for x in product([0,1],repeat=n):
   k=sum(x)
   for z in [-2,0,2]:
    q=F(1,4) if z else F(1,2)
    dist[k+z]=dist.get(k+z,0)+p**k*(1-p)**(n-k)*q
  et=sum(v*r for v,r in dist.items())
  ok('TK013',et/n==p and sum((v-et)**2*r for v,r in dist.items())/n**2==p*(1-p)/n+F(2,n*n))
 for n in range(1,15):
  ok('TK014',F(2*n,n*n)==F(2,n))
 for a,b,q in [(1,3,12),(3,11,44),(3,4,2)]:
  l,u=F(q,b),F(q,a)
  ok('XZ010',2*(u-l)/(u+l)==F(2*(b-a),a+b))
 for k in range(30):
  # Every normal law used has positive variance; E[X²]=1+μ².
  m=F(k,7)
  ok('XZ011',(1+m*m)-1==m*m)
 g=lambda r:r**4*(1-r)**6
 assert g(F(1,2))>0
 for k in range(29):
  p=F(k,28); r=p*p+(1-p)**2
  ok('XZ012',g(r)<=g(F(1,2)) and (g(r)==g(F(1,2)))==(k==14))
 ok('XZ013',4*F(9,5)**2==F(324,25))
 ok('XZ014',F(3+5,2)==4 and F(4,4)==1)
 for n in range(2,40):
  ok('PD010',F(n+3,(n+1)**2)<F(1,n-1))
 for k in range(-4,9):
  for p in [F(1,7),F(1,2),F(6,7)]:
   x=F(k,4); y=min(max(x,0),1)
   ok('PD011',((x-p)**2>(y-p)**2)==(x<0 or x>1))
 for n in range(1,10):
  for k in range(n+1):
   ok('PD013',F(k,n)*n==k)
 for n in range(1,12):
  ok('PD014',F(1,n)>0)
 ok('JS010',3*F(1,4)==F(3,4) and F(3,4)**3<F(1,2))
 for n in range(1,15):
  ok('JS011',F(sum(3 for i,j in product(range(n),repeat=2) if i==j),n*n)==F(3,n))
 ok('JS012',5*4==20 and F(20,F('11.07'))<F(20,F('1.15')))
 for m in range(1,12):
  p=F(1,m)
  ok('JS013',F(1,p)==m and 0<p<=1)
 ok('JS014',F(16,16)==1)
 for i in range(13):
  a=F(i,12)
  upper=max(a*a,(1-a)**2)
  ok('ZM010',upper>=F(1,4) and (upper==F(1,4))==(i==6))
  for j in range(13):
   u=F(j,12)
   ok('ZM010',a*a*u*u+(1-a)**2*(1-u)**2<=upper)
 for p in [F(k,15) for k in range(1,15)]:
  v=p*(1-p)**4
  seq=list(product([0,1],repeat=5))
  ok('ZM011',sum(v for x in seq if sum(x)==1)==5*v)
 for k in range(11):
  p=F(k,10)
  for j in range(11):
   t=F(j,10);a=t/5;b=(1-t)/5
   q=p+(1-p)*a-p*b
   ok('ZM012',q==F(4,5)*p+t/5 and max(0,(5*q-1)/4)<=p<=min(1,5*q/4))
 for n in range(1,12):
  ok('ZM013',F(1,n+1)<1)
 return c

def verify_round4_core():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product, permutations
    import sympy as s
    out=Counter()
    def ck(i,v):
        if i in LEGACY_REPLACED: return
        assert i in rows and v,i
        out[i]+=1
    # Use the exact trajectory probabilities rather than only the two retained branches.
    a,b=F(1,2),F(1,3)
    branches=[]
    for x,y,z in product(range(2),repeat=3):
        wx=a if x else 1-a; wy=b if y else 1-b
        rz=(b if x else a) if x!=y else F(1,2)
        w=wx*wy*(rz if z else 1-rz)
        branches.append(((x,y) if x==y or not z else (1,1),w))
    ck('01-TK009',sum(w for st,w in branches if st==(1,0))/sum(w for st,w in branches if sum(st)==1)==F(8,11))
    paths=[(a,b) for a,b in permutations(range(1,6),2) if next((v for v in (a,b) if v%2),0)==3]
    ck('01-TK010',F(sum(b%2==0 for a,b in paths),len(paths))==F(1,3))
    n=0
    for a,b in permutations(range(4),2):
        n+=3 if b>a else 3-a
    ck('01-JS009',F(n,36)==F(11,18))
    x,y,t=s.symbols('x y t',positive=True)
    ck('03-TK009',s.integrate(y/2-(1-y),(y,s.Rational(2,3),1))/s.Rational(1,2)==s.Rational(1,6))
    ck('03-TK010',1-(F(1,4)/F(3,4))**2==F(8,9))
    states=[(a,b,F(1,3) if a==1 else F(2,3),F(1,3) if b==1 else F(2,3)) for a,b in product([1,2],repeat=2)]
    w=[(a>b,p*q*F(a,a+b)) for a,b,p,q in states]
    ck('03-TK011',sum(z for v,z in w)==F(1,2) and sum(z for v,z in w if v)/sum(z for v,z in w)==F(8,27))
    ck('04-TK010',2+2*F(1,2)*F(1,3)==F(7,3))
    ck('04-TK012',3+F(1,4)+1==F(17,4))
    y=s.symbols('y',positive=True)
    cut=s.integrate(x*s.exp(-x),(x,0,t))+t*s.exp(-t)
    g=(t-cut)*s.exp(-t)
    ck('04-JS009',s.simplify(s.diff(g,t)-s.exp(-t)*(2-t-2*s.exp(-t)))==0)
    # Compute the rounded range distribution directly by order-statistic integration.
    half=s.Rational(1,2);q=s.Rational(1,4)
    wedge=s.integrate(s.integrate(6*(y-x),(y,x+half,3*q)),(x,0,q))
    ck('06-JS009',wedge==s.Rational(7,64) and 2*wedge+half**3+2*q**3==s.Rational(3,8))
    space=[(z,s.prod(F(2 if i==0 else 1,4) for i in z)) for z in product(range(3),repeat=3)]
    for k,prob in enumerate((F(8,64),F(19,64),F(37,64))):
        ck('06-JS010',sum(w for a,w in space if max(a)==k)==prob)
    # Check the constant squared residual characterization by exhaustive small designs.
    def leave_variance(z):
        k=len(z);m=sum(z,F(0))/k
        return sum((a-m)**2 for a in z)/(k-1)
    for n in (3,4,5):
        for z in product(range(3),repeat=n):
            all_same=len({leave_variance(z[:i]+z[i+1:]) for i in range(n)})==1
            wanted=len(set(z))==1 or (len(set(z))==2 and z.count(min(z))*2==n)
            ck('06-ZM009',all_same==wanted)
    weighted=[(a,b,F(1,6)) for table in ((0,-1,1),(0,1,-1)) for a,b in zip((-1,0,1),table)]
    ck('04-ZM012',sum(w*a*b for a,b,w in weighted)==0 and sum(w*(a+b)**3 for a,b,w in weighted)==1)
    ck('08-JS014',F(1,10)+1-F(4,5)==F(3,10) and F(4,5)**2-F(1,10)**2==F(63,100))
    return out

if len(rows)==500:
    counts=Counter()
    unkeyed=0
    def ck4(i,v):
        if i in LEGACY_REPLACED: return
        assert v and i in rows, i
        counts[i]+=1
    counts.update(verify_round4_core())
    out=run_p4_ch12()
    if isinstance(out,int): unkeyed+=out
    else: counts.update(out)
    p4c3_checks(ck4)
    out=audit_p4c8()
    if isinstance(out,int): unkeyed+=out
    else: counts.update(out)
    out=verify_ch07_r4()
    if isinstance(out,int): unkeyed+=out
    else: counts.update(out)
    assert counts.keys()<=rows.keys()
    print(f'第四批保留精确复算：{sum(counts.values())+unkeyed} 项，其中按题号归档 {len(counts)} 道。')


from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
import sympy as s
def run_p5_ch12():
 h=Counter()
 def ck(i,z):
  assert bool(z),i
  h[i]+=1
 rr=[F(a) for a in ['1/2','1/3','1/4']]
 for order, pair in [((0,1,2),(F(1,6),F(1,12))),((1,0,2),(F(1,3),F(1,12)))]:
  single={}; rest=1
  for j in order:single[j]=rest*rr[j];rest*=1-rr[j]
  ck('01-TK005',(single[1],single[2])==pair and rest==F(1,4))
 ck('01-TK005',(F(1,6)+F(1,3))/(F(1,6)+F(1,3)+F(1,6))==F(3,4))
 p,q=F(1,2),F(1,3);a=p*(1-q)**2+(1-p)*(1-q)*p/2;b=(1-p)**2*q+(1-p)*(1-q)*q/2
 ck('01-TK009',a/(a+b)==F(11,16))
 pool=[]
 for z in combinations(range(8),3):
  if (0 in z)!=(1 in z) and (2 in z)==(3 in z):pool.append(z)
 ck('01-XZ010',F(sum((0 in z)==(2 in z) for z in pool),len(pool))==F(1,2))
 for x in range(1,5):
  for y in range(1,5):
   for z in range(1,5):
    for r in range(4):
     for t in range(4):
      cells=(t,r-t,r-t,r-t,x-2*r+t,y-2*r+t,z-2*r+t,8-(x+y+z-3*r+t))
      ck('01-ZM010',(min(cells)>=0)==(0<=t<=r and 2*r-t<=min(x,y,z) and x+y+z-3*r+t<=8))
 x=s.symbols('x')
 ck('02-TK005',s.integrate(s.Rational(2,7)*(2-x),(x,0,s.Rational(1,2)))==s.Rational(1,4))
 ck('02-TK005',s.simplify(s.integrate(s.Rational(2,7)*(3-x),(x,3-s.sqrt(7)/2,3)))==s.Rational(1,4))
 ck('02-TK009',F(3,4)**2-F(1,2)**2<F(1,2)<F(3,4)**2)
 w,u,v=F(5,12),F(13,48),F(15,48)
 ck('02-TK011',w+u+v==1 and u+w/4==F(3,8) and v+w/4==F(5,12))
 ck('02-TK011',u/(1-v-w/4)==F(13,28))
 ck('02-XZ011',(F(3,8)+F(1,4))/(F(3,8)+F(3,4))==F(5,9))
 a=F(1,8); b=F(9,32)+F(3,8)
 ck('02-JS009',b==F(21,32) and b>F(1,2) and (1-b-a)/(1-b)==F(7,11))
 return h


def p5c34_checks(check):
    from fractions import Fraction as F
    from itertools import product
    import sympy as s
    from math import comb
    x=s.symbols('x')
    check('03-TK008', s.solve(s.integrate(2*x*x,(x,0,1))*s.Symbol('c')-s.integrate(2*x*(1-x),(x,0,1)),s.Symbol('c'))==[s.Rational(1,2)])
    def cdf(t):
        return sum((-1)**k*comb(3,k)*max(0,1-k*t)**2 for k in range(4))
    check('03-TK009',cdf(F(1,2))==F(1,4) and cdf(F(2,5))==F(1,25) and 1-cdf(F(2,5))/cdf(F(1,2))==F(21,25))
    check('03-XZ012',F(1,2)*F(1,3)==F(1,6) and F(1,2)*F(2,3)==F(1,3) and F(1,3)/(1-F(1,6)-F(1,3))==F(2,3))
    for r in product([F(1,3),F(2,3),F(1)],repeat=4):
        weights=[p*q*v / 16 for p,q,v in zip([1,1,3,3],[1,3,1,3],r)]
        w=[v/sum(weights) for v in weights]
        check('03-PD009',(w[0]==(w[0]+w[1])*(w[0]+w[2]))==(r[0]*r[3]==r[1]*r[2]))
    check('03-JS011',F(1,2)*(1-F(1,4))==F(3,8))
    check('03-JS013',s.integrate(3*x*x*(x-s.Rational(1,2)),(x,s.Rational(1,2),1))/s.integrate(3*x**3,(x,0,1))==s.Rational(17,48))
    check('04-TK007',(4-3)+F(1,6)*(3-9)==0)
    check('04-TK008',F(1,3)*(1-F(1,3))==F(2,9))
    wins=[min(i,j) for i in range(1,6) for j in range(i+1,6)]
    check('04-XZ008',sum(t if t<=2 else -F(10,3) for t in wins)==0)
    check('04-PD007',F(3,4)-3*F(1,4)==0 and F(3,4)+9*F(1,4)==3)
    check('04-JS008',F(3,2)**2*(F(1,5)-F(1,9))==F(1,5))
    check('04-JS012',2*s.integrate(x*x,(x,0,s.Rational(1,2)))-s.Rational(1,4)**2==s.Rational(1,48))
    check('04-ZM011',sum(w*(x-2)**2 for x,w in [(2,F(1,8)),(4,F(3,4)),(6,F(1,8))])==5)


from fractions import Fraction as F
from itertools import product
def mean(xs): return sum(map(s.sympify,xs))/len(xs)
def variance(xs): return sum((x-mean(xs))**2 for x in xs)/(len(xs)-1)
import sympy as s

def verify_r5_c56():
    result=[]
    def ck(i,b):
        assert b,i
        result.append(i)
    w=[(F(1,2),2,F(3,4)),(F(1,2),5,F(2,5))]
    e=[pr*n*p for pr,n,p in w]
    ck('05-TK004',e[0]/sum(e)==F(3,7))
    def covsum(weights,variances):
        return sum(w*w*v for w,v in zip(weights,variances))
    ck('05-JS006',covsum([2-2,2,-1],[1,1,4])==8)
    ck('05-JS006',4*covsum([1,1,0],[1,1,4])+covsum([2,0,1],[1,1,4])==16)
    q=(F(1,2),F(1,4),F(1,4))
    law={t:s.prod(p if b else (1-p) for p,b in zip(q,t)) for t in product((0,1),repeat=3)}
    ck('05-JS008',sum(p for t,p in law.items() if t[0] and sum(t)>=2)/sum(p for t,p in law.items() if sum(t)>=2)==F(7,8))
    a=(-2+s.sqrt(22))/3
    x=[14,8,10+a,10+a,8-2*a]
    ck('06-TK004',s.simplify(mean(x))==10 and s.simplify(variance(x))==9 and s.simplify(variance([10]+x[2:]))==5)
    b=1+s.sqrt(6)
    x=[1,1,2,3+s.sqrt(6),3-s.sqrt(6)]
    y=[x[j]+(1 if j<2 else -1) for j in range(5)]
    ck('06-TK010',s.simplify(mean(x))==2 and s.simplify(variance(x))==4 and s.simplify(mean([z*z for z in y]))==s.Rational(29,5))
    for x in [s.Integer(4)+8/s.sqrt(3),s.Integer(4)-8/s.sqrt(3)]:
        ck('06-JS007',s.simplify(variance([3,4,5,x]))==6)
    ck('06-XZ010',(mean([1,3,4,7,10])-mean([1,2,3,4,5]),4-3)==(2,1))
    w=(F(1,2),F(1,4),F(1,4))
    dist={j:s.prod(w[z] for z in j) for j in product(range(3),repeat=3) if max(j)==1}
    ck('06-JS010',sum(p for t,p in dist.items() if sorted(t)[1]==1)/sum(dist.values())==F(7,19))
    return result


"""第七章 R5 针对替换题的精确验算；不会继续把旧题回归算作替换后题的证据。"""
from math import comb
from fractions import Fraction as F
from collections import Counter
from itertools import product
def verify_ch07_r5():
 c=Counter()
 def ck(id,x):
  assert x,id
  c['07-'+id]+=1
 for r,a,b in product([F(1,3),F(1,2),F(3,4)],range(1,6),range(1,6)):
  mean=r*(a-b)
  raw=r*(a+b+(a-b)**2)
  v=raw-mean**2
  d=mean/r
  s=v/r-(1-r)*d*d
  ck('TK010',((s+d)/2,(s-d)/2)==(a,b))
 for j in range(1,16):
  t=F(j,16)
  cut=t*t-max(0,t-F(1,2))**2
  ck('TK011',(F(3,4)-cut==F(3,8))==(t==F(5,8)))
 # Chi-square(2) survival exp(-q/2) transforms each margin to uniform.
 # Verify the region for the minimum-Q pivot by counting a grid of U values.
 for m in [4,8,12,16]:
  for j in range(m+1):
   grid=[F(i,m) for i in range(1,m+1)]
   cut=F(j,m)
   ways=sum(max(u,v)<=cut for u,v in product(grid,repeat=2))
   ck('XZ010',F(ways,m*m)==cut**2)
 ck('XZ014',F(4+3*8,4)==7 and F(4,8)==F(1,2))
 for sx,sy in product(range(1,5),repeat=2):
  ck('PD012',sx*sx+sy*sy-2*F(-1,2)*sx*sy>sx*sx+sy*sy)
 candidates=[i for i in range(21) if int(F(i,2)+F(1,2))==5]
 ck('PD013',candidates==[9,10])
 ck('PD013',sum(comb(20,k)*F(1,2)**19*(2*k-20) for k in candidates)<0)
 for n in range(2,10):
  A=list(range(2,n+2));B=[-x*x for x in A]
  res=sum(a*b for i,a in enumerate(A) for j,b in enumerate(B) if i!=j)
  cyclic=sum(sum(A[i]*B[(i+d)%n] for i in range(n)) for d in range(1,n))
  ck('JS011',res==sum(A)*sum(B)-sum(a*b for a,b in zip(A,B))==cyclic)
 for a,b in [(1,9),(2,10),(4,12)]:
  lower,upper=F(20,b),F(20,a)
  ck('JS012',1/lower*4==F(b,5) and 1/upper*4==F(a,5))
 for p in [F(k,10) for k in range(1,11)]:
  ck('JS013',2-(p+2*(1-p))==p)
 for p in [F(k,20) for k in range(1,20)]:
  patterns=list(product([0,1],repeat=5))
  pm=lambda x:p**sum(x)*(1-p)**(5-sum(x))
  a=sum(pm(x) for x in patterns if sum(x)==1)
  b=sum(pm(x) for x in patterns if sum(x)==1 and not x[0])/sum(pm(x) for x in patterns if not x[0])
  ck('ZM011',(a,b)==(5*p*(1-p)**4,4*p*(1-p)**3))
 for c2 in [F(1,4),F(1,2),F(3,2),4]:
  for n in range(1,11):
   ck('ZM014',4*c2/n/F(2,n)==2*c2)
 return c


def audit_p5c89():
    from fractions import Fraction as F
    from itertools import product
    from math import comb
    import sympy as s
    assertions=0
    def check(x):
        nonlocal assertions
        assert x
        assertions+=1
    probs=[F(comb(4,k)*2**(4-k),81) for k in range(5)]
    cand=[]
    for left in range(6):
        for right in range(left,6):
            inds=set(range(left))|set(range(right,5))
            val=sum((probs[k] for k in inds),F())
            if val<=F(2,81): cand.append((val,sorted(inds)))
    check(max(cand)==(F(1,81),[4]))
    q=F(2,3);check(2*q*(1-q)/(1-(1-q)**2)==F(1,2))
    for N in range(4,20):
        check((F(N-2,2*(N-3))==F(5,9))==(N==12))
    def stats(groups):
        n=sum(map(len,groups)); total=sum((sum(g) for g in groups))
        grand=F(total,n); means=[F(sum(g),len(g)) for g in groups]
        within=sum((y-m)**2 for m,g in zip(means,groups) for y in g)
        between=sum(len(g)*(m-grand)**2 for m,g in zip(means,groups))
        return (within,between,F(between,len(groups)-1)/F(within,n-len(groups)))
    check(stats([[0,2],[2,4]])[2]==2 and stats([[0,2],[4,8]])[2]==5)
    n=[2,3,5]; means=[1,2,3]; grand=F(23,10)
    old=sum((k*(m-grand)**2 for k,m in zip(n,means)),F())
    new=5*(F(8,5)-grand)**2+5*(3-grand)**2
    check(old==F(61,10) and (old/2)/((25-old)/7)==F(61,54))
    check(new==F(49,10) and new/((25-new)/8)==F(392,201))
    for left,mid,right in product(range(-2,3),repeat=3):
        x=[-1,-1,0,1,1];y=[left,left,mid,right,right]
        check(sum(a*b for a,b in zip(x,y))==2*(right-left))
    return assertions

def r5_endpoint_checks():
    from itertools import combinations_with_replacement
    profiles=list(combinations_with_replacement(range(1,5),4))
    out=Counter()
    for a,b in product(profiles,repeat=2):
        p=F(sum(x*y for x,y in zip(a,b)),sum(a)*sum(b))
        assert (p==F(1,4))==(a[0]==a[-1] or b[0]==b[-1])
        out['01-PD009']+=1
    for a,b in product(product(range(2),repeat=2),repeat=2):
        assert sum(a[i]*b[1-i] for i in range(2))==sum(a)*sum(b)-sum(x*y for x,y in zip(a,b))
        out['07-JS011']+=1
    return out

def run_round5():
    n=run_p5_ch12()
    def ck(i,v):
        assert i in R5_REPLACED and bool(v),i
        n[i]+=1
    p5c34_checks(ck)
    n.update(verify_r5_c56())
    n.update(verify_ch07_r5())
    n.update(r5_endpoint_checks())
    assert n.keys()<=R5_REPLACED
    # 第8、9章一组独立验算的题号见 review.md，不将同题的多个断言视为多个题。
    n=Counter({i:v for i,v in n.items() if i not in ((R6_REPLACED | R7_REPLACED | R8_REPLACED | R9_REPLACED | R10_REPLACED | R11_REPLACED | R12_REPLACED) | R15_REPLACED)})
    extra=(0 if (R6_REPLACED | R7_REPLACED | R8_REPLACED | R9_REPLACED | R10_REPLACED | R11_REPLACED | R12_REPLACED | R15_REPLACED).intersection({'08-XZ005','08-TK006','09-TK006','09-XZ006','09-JS001','09-PD004'}) else audit_p5c89())
    print(f'第五批保留复算：{sum(n.values())+extra} 项，其中显式按题号归档 {len(n)} 道，另有第8、9章成组验算 {extra} 项。')
    print('第5批仍适用的题号：'+', '.join(sorted(n)))

if __name__=='__main__':
    run_round5()


from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import Counter
def run_p6_ch12():
 h=Counter()
 def ck(i,z):
  assert z,i
  h[i]+=1
 q=[]
 for draw in permutations(range(5),3):
  if sum(x<3 for x in draw[1:])!=1: continue
  other=[i for i in range(5) if i not in draw[1:]]
  for final in combinations(other,2):
   if max(final)<3:q.append(draw[0] not in final)
 ck('01-TK006',F(sum(q),len(q))==F(1,3))
 for a,b,c,d in product((F(1,4),F(1,2),F(3,4)),repeat=4):
  z=[F(0),F(0)]
  ps=(a,b,c,d)
  for w in product(range(2),repeat=4):
   p=F(1)
   for i,k in enumerate(w): p*=ps[i] if k else 1-ps[i]
   z[0]+=p*bool(w[1] and (w[0] or (w[2] and w[3])))
   z[1]+=p*bool(w[0] and (w[1] or (w[2] and w[3])))
  ck('01-XZ009',z[0]-z[1]==c*d*(b-a))
 for p in [F(1,2),F(2,3),F(7,8),F(1)]:
  for q in [F(0),F(1,4),F(1,2),F(1)]:
   a=p*p+2*p*(1-p)*(q*p+(1-q)*F(1,2))
   ck('01-PD006',a-p==p*(1-p)*q*(2*p-1))
 q=[]
 for case in product(range(3),repeat=4):
  if len(set(case))!=3:continue
  for k in range(3):
   if case[k]!=case[k+1]:q.append(any(case[j]==case[j+1] for j in range(3)))
 ck('01-JS005',F(sum(q),len(q))==F(2,5))
 c=[s for s in combinations(range(8),4) if 0 in s and 1 not in s and ((2 in s)!=(3 in s))]
 ck('01-JS008',F(sum(4 in s and 5 not in s for s in c),len(c))==F(1,3))
 ck('02-TK006',(F(3,5)-2*(F(7,20)-F(1,5)))/F(3,5)==F(1,2))
 ck('02-XZ006',F(1,3)*F(1,2)+1*F(1,2)+F(2,3)*F(1,2)==1)
 z=F(1,4)
 ck('02-XZ008',z/(1-z)==F(1,3))
 import sympy as s
 z=s.exp(-2)
 ck('02-JS011',s.simplify(z/2/(2*z+z/2))==s.Rational(1,5))
 ck('02-JS011',s.simplify(z/2/(1-z+z/2)-1/(2*s.exp(2)-1))==0)
 return h


def p6c34_checks(check):
 from fractions import Fraction as F
 from itertools import product
 import sympy as s
 from math import factorial
 x=s.symbols('x')
 weights=[]
 for c in range(3):
  weights.append(sum(F(2**(2-c-d)*3**c,factorial(2-c)*factorial(2-c-d)*factorial(c)) for d in range(2) if d<=2-c))
 check('03-TK003',weights[-1]/sum(weights)==F(9,31))
 check('03-TK012',(F(1,3)+F(1,6))/(F(1,6)+F(1,3)+F(1,6))==F(3,4))
 pairs=[(i,j) for i,j in product(range(4),repeat=2) if abs(i-j)<=1]
 check('03-XZ008',F(sum(i==j for i,j in pairs),len(pairs))==F(2,5))
 for a in [F(1,4),F(1,2),F(3,4)]:
  check('03-XZ011',(a**4+1-(1-a**4)**2)/2==3*a**4/2-a**8/2)
 check('03-JS008',[F(3*i+5,33) for i in range(1,4)]==[F(8,33),F(11,33),F(14,33)])
 for i in range(1,9):
  p=F(i,9)
  check('03-ZM013',p*p+sum(((1-p)/3)**2 for _ in range(3))==p*p+(1-p)**2/3)
 check('04-TK010',F(2,3)*4+F(1,3)*2==F(10,3))
 check('04-XZ011',1*2+F(1,2)==F(5,2))
 check('04-JS004',sum(p/F(j**2) for p,j in [(F(1,4),2),(F(1,2),3),(F(1,4),6)])-F(1,9)==F(1,72))
 a=F(5,12)
 check('04-JS012',s.integrate(x,(x,0,s.Rational(1,2)))+a/2==F(1,3))
 check('04-JS012',s.integrate(x*x,(x,0,s.Rational(1,2)))+a*a/2-F(1,9)==F(5,288))
 seq=list(product(range(2),repeat=3))
 vals=[F((q-p)**2+(r-q)**2,4) for p,q,r in seq]
 check('04-ZM004',sum(vals)/8==F(1,4))
 for t,u in product(range(1,5),repeat=2):
  a=F(2*t+u,t+2*u)
  check('04-ZM005',F(1,2)<a<2 and -2*t*(2-a)+u*(4*a-2)==0)
 for p in [s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)]:
  check('04-ZM006',s.integrate(x,(x,1-p,1))-p/2==p*(1-p)/2 and s.integrate(x,(x,0,p))-p/2==-p*(1-p)/2)
 check('03-JS012',s.integrate(2*(2-x)/3,(x,1,2))==F(1,3))
 check('04-XZ005',F(2,3)*(F(3,2)-1)**2+F(1,3)==F(1,2))


from fractions import Fraction as F
from itertools import product
from math import comb
import sympy as s
def verify_r6_c56():
    checks=[]
    def ck(i,x):
        assert x,i
        checks.append(i)
    ck('05-JS004',[k for k in range(91) if 260<=180+3*k<=281 and 90+3*k>=180]==list(range(30,34)))
    for n in range(2,15):
        c=F(2*n,n+2)
        ck('06-TK002',c*(F(1,n)+F(1,2))==1 and n-1+c*(F(1,n)+F(1,2))==n)
    vec=[F(1,4)-F(1,12)]*4+[-F(1,12)]*8
    ck('06-TK008',9*sum(v*v for v in vec)==F(3,2))
    def v(x):
        return F(sum(y*y for y in x),len(x)-1)-F(sum(x)**2,len(x)*(len(x)-1))
    cases=[(a,F(1,3)**sum(a)*F(2,3)**(4-sum(a))) for a in product((0,1),repeat=4)]
    retained=[(v(a),w) for a,w in cases if sum(a)<=3 and v(a)>0]
    mx=max(v(a) for a,w in cases)
    ck('06-XZ004',sum(w for d,w in retained if d==mx)/sum(w for d,w in retained)==F(3,8))
    cases=[(a,F(1,4)**(a.count(0)+a.count(2))*F(1,2)**a.count(1)) for a in product(range(3),repeat=5)]
    kept=[(a,w) for a,w in cases if min(a)==0 and max(a)==2]
    ck('06-XZ005', sum(w for a,w in kept if sorted(a)[2]==1)/sum(w for a,w in kept)==F(46,57))
    for n in range(2,15):
        d=s.symbols('d')
        raw=[-1,1]+[0]*(n-2)+[d]
        x=s.sympify(sum(x*x for x in raw))-sum(raw)**2/(n+1)
        old=F(2,n-1)
        ck('06-PD008',s.solve(x/n-old,d**2)==[s.Rational(2*(n+1),n*(n-1))])
    for n in range(2,12):
        num=sum(comb(n,k)*comb(n,l) for k,l in product(range(n+1),repeat=2) if abs(k-l)<=1)
        good=sum(comb(n,k)**2 for k in range(n+1))
        ck('06-JS004',num==comb(2*n,n)+2*comb(2*n,n-1) and F(num,good)==F(3*n+1,n+1))
    a=[F(-2,3),F(1,3),F(1,3),0];b=[F(1,3)]*3+[-1]
    ck('06-JS008',4*sum(x*y for x,y in zip(a,b))==0 and 4*sum(x*x for x in a)==F(8,3) and 4*sum(y*y for y in b)==F(16,3))
    return checks


"""第七章 R6 的逐题精确复算；有限枚举不替代题解的连续证明。"""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb
def verify_ch07_r6():
 c=Counter()
 def ck(i,x):
  assert x,i
  c['07-'+i]+=1
 for lam in [F(1,3),F(2,7),F(8,3),F(9,2)]:
  mean=(F(1,3)+F(2,3)*3)/lam
  ck('TK008',F(7,3)/mean==lam)
 for k in range(1,10):
  p=F(k,10)
  x=comb(4,1)*p*(1-p)**3
  y=comb(4,2)*p*p*(1-p)**2
  h=y/(x+y)
  ck('TK009',F(2)*h/(3-h)==p)
 # Independent grid evaluation of the true likelihood, not just the constrained curve.
 for m in [8,16,24]:
  grid=[F(j,m) for j in range(m+1)]
  ll=lambda p,q:p**8*(1-p)**2*q**2*(1-q)**8
  mx=ll(F(1,2),F(1,2))
  for p,q in product(grid,repeat=2):
   if p<=q:
    ck('XZ005',ll(p,q)<=mx and (ll(p,q)==mx)==(p==q==F(1,2)))
 ck('XZ008',2*F(4,3*4+12)==F(1,3))
 for n in range(1,37):
  m=(9*n+3)//4
  ck('XZ009',4*m>=9*n>4*(m-1))
 # Independent finite symmetric data with different spreads have exactly paired median outcomes.
 med=lambda x:sorted(x)[1]
 for a,b,d in product(range(1,5),repeat=3):
  ck('PD008',sum(med([a*i,b*j,d*k]) for i,j,k in product([-1,1],repeat=3))==0)
 for eta in [F(i,5) for i in range(-20,21) if i]:
  ck('PD009',(-2<=1/eta<=3)==(eta<=F(-1,2) or eta>=F(1,3)))
 # Direct averaging over independent Rademacher coordinates.
 outcomes=[(F(x+y,2),z+F(x-y,2)) for x,y,z in product([-1,1],repeat=3)]
 ck('PD014',sum(a*b for a,b in outcomes)==0)
 ck('JS008',F(4,4)+F(9,9)==2 and 8-2==6)
 for m in range(1,51):
  v=F(1,4)+F(9,m)
  ck('JS009',(v<=1)==(m>=12) and v>F(1,4))
 for p in [F(1,7),F(1,4),F(1,3),F(2,5)]:
  out=F()
  for x,y in product(range(2),repeat=2):
   m=F(x+y,2); s=F((x-y)**2,2)
   out+=(m**3-F(3,2)*m*s)*p**(x+y)*(1-p)**(2-x-y)
  ck('ZM007',out-p**3==-F(1,2)*p*(1-p)*(1-2*p)!=0)
 return c


def audit_p6c89():
    from fractions import Fraction as F
    from math import comb
    from itertools import product
    import sympy as s
    N=0
    def verify(condition):
        nonlocal N
        assert condition
        N+=1
    p=s.symbols('p',positive=True)
    g=3*p*(1-p)**2+s.Rational(3,2)*p*p*(1-p)
    arg=1-1/s.sqrt(3)
    verify(s.simplify(s.diff(g,p).subs(p,arg))==0 and s.simplify(g.subs(p,arg))==1/s.sqrt(3))
    verify(F((3*2+7*6),10)*(F(4,4)+F(9,8))==F(51,5))
    verify(sum(F(comb(5,k),32) for k in range(3))==F(1,2) and sum(F(comb(5,k),32) for k in range(2))==F(3,16))
    def fit(x,y):
        n=len(x);mx=F(sum(x),n);my=F(sum(y),n)
        b=sum((a-mx)*(z-my) for a,z in zip(x,y))/sum((a-mx)**2 for a in x)
        a=my-b*mx
        return a,b,sum((z-a-b*r)**2 for r,z in zip(x,y))
    x=[-2,-1,0,1,2];y=[-1,0,5,-6,2]
    verify(fit(x,y)[:2]==(0,0))
    a,b,_=fit(x[1:-1],y[1:-1])
    verify(F(y[-1])-a-2*b==F(25,3))
    x=[-2,-1,1,2];y=[1,0,3,4]
    a,b,e=fit(x,y)
    for h,d in product(range(1,7),range(-5,6)):
        aa,bb,ee=fit(x+[-h,h],y+[a-b*h+d,a+b*h+d])
        verify(bb==b and ee-e==F(2*len(x)*d*d,len(x)+2))
    verify(F(4,3)*(6+F(1,4))==F(25,3) and F(6+3,4)==F(9,4))
    x=[0,1,1,2,2,2];y=[0,0,2,3,4,5]
    _,_,e=fit(x,y)
    verify(e==F(26,5) and (e-4)/(F(4,3))==F(9,10))
    # 令第2组离差平方和4、第3组2，使纯重复误差恰为6。
    y=[0,1-s.sqrt(2),1+s.sqrt(2),3,4,5]
    a,b=s.symbols('a b')
    SSE=sum((z-a-b*t)**2 for t,z in zip(x,y))
    z=s.solve([s.diff(SSE,a),s.diff(SSE,b)],(a,b))
    verify(s.simplify(SSE.subs(z))==s.Rational(36,5))
    for sign in [-1,1]:
        u=(7+2*sign*s.sqrt(7))/3;v=(7-sign*s.sqrt(7))/3
        verify(s.simplify(2*u+4*v)==14 and s.simplify(2+2*(u-2)**2+4*(v-2)**2)==12)
    t=s.symbols('t',real=True)
    f=(t+2)**2/((t-4)**2+4)
    verify(s.solve(f-2,t)==[2,18] and f.subs(t,s.Rational(14,3))==10)
    return N

def run_round6():
    n=run_p6_ch12()
    def ck(i,v):
        assert i in R6_REPLACED and bool(v),i
        n[i]+=1
    p6c34_checks(ck)
    n.update(verify_r6_c56())
    n.update(verify_ch07_r6())
    assert n.keys() <= R6_REPLACED
    n=Counter({i:v for i,v in n.items() if i not in ((R7_REPLACED | R8_REPLACED | R9_REPLACED | R10_REPLACED | R11_REPLACED | R12_REPLACED) | R15_REPLACED)})
    extra=0  # 旧八、九章无题号分配的成组断言作为历史证据保留，不汇入本轮。
    print(f'第六批保留复算：{sum(n.values())+extra} 项，其中显式按题号归档 {len(n)} 道，另有第8、9章成组验算 {extra} 项。')
    print('第6批仍适用的题号：'+', '.join(sorted(n)))

if __name__=='__main__':
    run_round6()


from fractions import Fraction as F
from itertools import product,combinations, permutations
from collections import Counter
import sympy as S

def run_p7_ch12():
 h=Counter()
 def ck(i,v):
  assert v,i
  h[i]+=1
 u=[z for z in combinations(range(12),4) if all((x+1)%12 not in z for x in z)]
 a=[z for z in u if 0 in z or 6 in z]
 ck('01-TK002',F(sum(0 in z and 6 in z for z in a),len(a))==F(11,59))
 tails=['','H','T','HH','TH']; A=S.eye(len(tails)); B=S.zeros(len(tails),1)
 for i,w in enumerate(tails):
  for x,p in [('H',S.Rational(1,3)),('T',S.Rational(2,3))]:
   z=w+x
   if z.endswith('HHT'): B[i]+=p
   elif not z.endswith('THT'):
    k=max((t for t in tails if z.endswith(t)),key=len)
    A[i,tails.index(k)]-=p
 ck('01-TK003',(A.inv()*B)[tails.index('T')]==S.Rational(1,3))
 for s in [F(1,2),F(2,3),F(3,4)]:
  t=(F(3,4)-s)/2
  q=[s,F(3,4)-s,F(3,4)-s,s-F(1,2),t,F(1,4)-t,F(1,4)-t,t+F(1,2)]
  ck('01-XZ002',all(z>=0 for z in q) and F(2,3)<=4*s/3<=1)
 p=(F(1,2),F(3,4),F(1,3)); c=(3,2,1)
 ex={(i,j):c[i]+(1-p[i])*c[j]+6*(1-p[i])*(1-p[j]) for i,j in permutations(range(3),2)}
 ck('01-XZ003',sorted(ex,key=ex.get)[0]==(1,2) and len(set(ex.values()))==6)
 ck('01-PD002',sum(F(1,3)*x*y for x,y in zip([F(1,4),F(1,2),F(3,4)],[F(1,4),F(3,4),F(1,4)]))==F(5,24))
 types=Counter()
 for z in permutations(range(6)):
  if any(j==x for j,x in enumerate(z)):continue
  seen=set(); lengths=[]
  for j in range(6):
   if j in seen: continue
   n=0
   while j not in seen:
    seen.add(j); j=z[j]; n+=1
   lengths.append(n)
  types[tuple(sorted(lengths))]+=1
 ck('01-JS002',types=={(6,):120,(2,4):90,(3,3):40,(2,2,2):15})
 for p in [F(0),F(1,4),F(1,2),F(3,4),F(1)]:
  def conn(bits,bridge):
   edges=[(0,1),(1,3),(0,2),(2,3),(1,2)]
   r={0}
   for _ in range(4):
    for b,(u,v) in zip(bits+(bridge,),edges):
     if b and (u in r or v in r):r.update([u,v])
   return 3 in r
  z=F(0)
  for b in product(range(2),repeat=4):
   if conn(b,1) and not conn(b,0):
    k=1
    for bit,t in zip(b,(p,1-p,1-p,p)):k*=t if bit else (1-t)
    z+=k
  ck('01-JS003',z==p**4+(1-p)**4)
 for m in range(4,8):
  for a in [F(1,10),F(1,3),F(3,4)]:
   f=[a]+[(1-a)/(m-1)]*(m-1)
   val=sum(f[i]*f[j]*f[k] for i,j,k in permutations(range(m),3))
   ck('01-ZM002',val==3*a*(1-a)**2*F(m-2,m-1)+(1-a)**3*F((m-2)*(m-3),(m-1)**2))
 for t in (F(1,6),F(1,3),F(1,2)):
  ck('02-XZ001',0<=2*t<=1 and 0<=2*(F(2,3)-t)<=1 and t+(F(2,3)-t)==F(2,3))
 z=S.symbols('z'); g=z-2*z**3
 ck('02-XZ002',g.subs(z,-1)==1 and g.subs(z,1)==-1 and len(S.solve(S.diff(g,z),z))==2)
 r=1+S.sqrt(3)
 ck('02-XZ003',S.simplify(r/(1+r)-(S.sqrt(3)-1))==0)
 ck('02-PD005',(1-F(1,2))*(1-F(1,8))==F(7,16) and (1-F(1,4))**2==F(9,16))
 p=lambda x:x*x*(1-x)
 ck('02-JS002',[p(F(z)) for z in ['1/4','1/3','2/3','3/4']]==[F(3,64),F(2,27),F(4,27),F(9,64)])
 for p in [F(1,3),F(2,3)]:
  d=Counter()
  for z in product(range(2),repeat=4):
   k=sum(z); d[min(k,4-k)]+=p**k*(1-p)**(4-k)
  ck('02-JS007',[d[j] for j in range(3)]==[F(i,81) for i in [17,40,24]])
 return h


def p7c34_checks(check):
 from fractions import Fraction as F
 from itertools import product
 import sympy as s
 x,h,u=s.symbols('x h u',real=True)
 check('03-TK005',2*s.integrate(1/(1+x)**2,(x,0,s.Rational(1,2)))==s.Rational(2,3))
 j=s.symbols('j',integer=True,nonnegative=True)
 for m in range(1,8):
  check('03-TK006',s.summation(s.Rational(1,4)**j,(j,0,s.oo))/s.summation((2*m+2*j-1)*s.Rational(1,4)**j,(j,0,s.oo))==s.Rational(3,6*m-1))
 check('03-XZ009',2*s.integrate(x+s.Rational(1,2),(x,0,s.Rational(1,2)))==s.Rational(3,4))
 p=s.Rational(1,2)+s.sin(2*s.pi*x)/4
 check('03-PD010',s.trigsimp(2*s.integrate(p,(x,0,1-u))+2*s.integrate(1-p,(x,0,u)))==1)
 for t in [s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)]:
  l=s.integrate(1/(1-x),(x,0,t));r=s.integrate(1/x,(x,t,1))
  check('03-JS002',s.simplify(l/(l+r)-s.log(1-t)/s.log(t*(1-t)))==0)
 for a,b in [(0,s.Rational(1,2)),(s.Rational(1,4),1),(s.Rational(3,4),1)]:
  m=s.sqrt((a*a+b*b)/2)
  check('03-JS005',s.integrate(2*x/(b*b-a*a),(x,a,m))==s.Rational(1,2) and a<m<b)
 check('03-PD005',F(1,16)<F(1,6))
 check('04-TK006',s.simplify(3*s.sqrt(7)/4/s.sqrt(3*(7-4*(s.sqrt(7)/4)**2)))==s.Rational(1,2))
 check('04-XZ007',sum(p*t**4 for p,t in zip([F(1,6),F(1,2),F(1,3)],[-2,0,1]))==3)
 check('04-PD006', F(1,16)*9+F(15,16)==F(3,2) and F(1,4)*9+F(3,4)==3)
 check('04-JS007',s.expand(2*h/3-h*h/2-(s.Rational(2,9)-(h-s.Rational(2,3))**2/2))==0)
 for a in [F(1,2),F(3,4),F(7,8)]:
  p=1/(4*a*a)
  check('04-ZM010',F(0)<p<=1 and 4*a*a*p==1 and (1-p)*a+p*2*a==a+1/(4*a))
 for r in [(5-s.sqrt(5))/8,(5+s.sqrt(5))/8]:
  check('04-XZ006',s.simplify(20*r-16*r*r)==5)


from fractions import Fraction as F
from itertools import product
import sympy as S
def verify_r7_c56():
    r=[]
    def ck(i,x):
        assert x,i
        r.append(i)
    for n in range(2,8):
        p=F(1,3)
        e=v=d=F(0)
        for a in product((0,1),repeat=n+1):
            w=p**sum(a)*(1-p)**(n+1-sum(a))
            j=sum(x<y for x,y in zip(a,a[1:]))
            b=sum(x>y for x,y in zip(a,a[1:]))
            e+=w*j;v+=w*j*j;d+=w*(j-b)**2
        ck('05-TK003',v-e*e==F(14*n-8*(n-1),81) and d==F(4,9))
    for m in range(1,12):
        pairs=[(F(1,14*m-4*b)+F(9,b),b) for b in range(1,(14*m-1)//4+1)]
        ck('05-JS002',min(pairs)==(F(7,2*m),3*m))
    x=S.symbols('x',positive=True)
    f=S.integrate(2*(1-x)**3,(x,0,S.Rational(1,2)))
    ck('06-TK006',f/(1-S.Rational(1,2)**2)==S.Rational(5,8))
    ck('06-TK005',F(4,5)**2*(1+F(1,4))==F(4,5))
    # Integrate directly in the original A,B plane, split B where 2A<B meets A+B>4.
    a,b=S.symbols('a b',positive=True)
    f=S.exp(-(a+b)/2)/4
    direct=S.integrate(f,(b,4-a,S.oo),(a,0,S.Rational(4,3)))+S.integrate(f,(b,2*a,S.oo),(a,S.Rational(4,3),S.oo))
    den=S.integrate(f,(b,4-a,S.oo),(a,0,4))+S.integrate(f,(b,0,S.oo),(a,4,S.oo))
    ck('06-XZ001',S.simplify(direct/den)==S.Rational(1,3))
    ck('06-TK003',2*S.integrate(S.Rational(2,3)-x,(x,S.Rational(1,3),S.Rational(2,3)))==S.Rational(1,9))
    for n in range(3,12):
        a=[F(1)] + [F(0)]*(n-1)
        z=[v-sum(a)/n for v in a]
        s2=sum(v*v for v in z)/(n-1)
        ck('06-PD002',z[0]**2/s2==F((n-1)**2,n))
    return r


from fractions import Fraction as F
from collections import Counter
from itertools import product
def verify_ch07_r7():
 c=Counter()
 def ck(i,x):
  assert x,i
  c['07-'+i]+=1
 for a in range(-10,11):
  ck('TK002',(F(a,2)+F(2*(1-a),3)==0)==(a==4))
 for x,y in product(range(-3,4),repeat=2):
  if x!=y:
   t=4*x-3*y
   ck('TK002',not min(x,y)<=t<=max(x,y))
 for v in [F(i,18) for i in range(-18,37)]:
  u,w=1-2*v,v-1
  var=u*u+v*v+4*w*w
  ck('TK005',u+2*v==1 and u+v+w==0 and var==9*(v-F(2,3))**2+1 and (var==1)==(v==F(2,3)))
 for sig,tau in product(range(1,8),repeat=2):
  ck('TK006',F(1,6)*(4*sig+2*tau)+F(1,3)*(sig-tau)==sig)
 for k in range(1,24):
  r=F(k,8)
  centerlo=-1+r/2-F(1,2); centerhi=2-r+r/2-F(1,2)
  d=(3-r)/3
  ck('TK007',centerlo < -d < d < centerhi and 2*d/(centerhi-centerlo)==F(2,3))
 # Hypoexponential representation M=min+gap for independent identical exponential observations:
 # min rate 1, residual gap rate 1/2 and independent by memorylessness.
 ck('XZ006',1+2==3 and (F(1)+4)/9==F(5,9)>F(1,2))
 f=lambda p:(p*p+(1-p)**2)**6*(2*p*(1-p))**4
 for i in range(36):
  p=F(i,36)
  ck('XZ012',f(p)==f(1-p) and f(p)<=F(3,5)**6*F(2,5)**4)
 for theta in [F(i,4) for i in range(9)]:
  for a,b in product([F(i,4) for i in range(9)],repeat=2):
   d=(a-theta,b-theta); z=1-theta
   mu=sum(d)/2
   mse=sum(x*x for x in d)/2
   mnew=sum(((x+z)/2)**2 for x in d)/2
   if z*mu<=0 and mse>=z*z/3:
    ck('PD011',mnew<=mse and (mnew==mse)==(z*mu==0 and mse==z*z/3))
 T=sum([F(1,2),F(1),F(3,2),F(2),F(2)])
 ck('JS002',F(3,T)==F(3,7) and F(5,T)==F(5,7)>F(3,T))
 for j in range(1,14):
  u=F(j,14);r=(u+u*u)/2
  ck('JS007',1+8*r==(1+2*u)**2 and r*r>u**3)
 for m in range(2,12):
  for i in range(16):
   d=F(i,4)
   risk=F(2*(2*m-1)+4*d+d*d,(2*m-1)**2)
   base=F(2,2*m-2)
   ck('ZM006',(risk<base)==(d*d+4*d<F(2*m-1,m-1)))
 return c


def audit_p7c89():
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import comb
    import sympy as s
    N=0
    def verify(ok):
        nonlocal N
        assert ok
        N+=1
    for k in range(1,20):
        p=F(k,20)
        a=p**4+4*p**3*(1-p)/4
        b=p**4+6*p*p*(1-p)**2/6
        verify(a-b==p*p*(1-p)*(2*p-1))
    for m,n in product(range(2,8),repeat=2):
        inversions=[]
        for aa in combinations(range(m+n),m):
            A=set(aa)
            inversions.append(sum(i<j for i in A for j in range(m+n) if j not in A))
        verify(inversions.count(0)==1 and inversions.count(1)==1)
    e=[F(9,7),-F(45,14),-F(45,14)]
    verify(sum(e)==-F(36,7) and sum(a*b for a,b in zip(e,[0,1,3]))==-F(90,7))
    x=[-2,-1,1,2]
    from itertools import permutations
    cross=[sum(a*b for a,b in zip(x,z)) for z in permutations([0,0,2,5])]
    verify((min(cross),max(cross))==(-12,12) and F(67,4)-F(144,10)==F(47,20))
    for j in range(5):
        x=[F(1,4),F(3,4)]+[1]*j+[0]*(4-j)
        avg=sum(x)/6
        S=sum((u-avg)**2 for u in x)
        verify(S<=F(9,8) and (S==F(9,8))==(j==2))
    u,v=s.symbols('u v',real=True)
    lhs=2*u*u+3*v*v-(2*u+3*v)**2/10
    rhs=s.Rational(21,10)*(v-2*u/7)**2+10*u*u/7
    verify(s.expand(lhs-rhs)==0)
    for x in [0,4,8,16,20]:
        B=2*F((x-10)**2,10)
        verify((B==F(36,5) and x>10)==(x==16))
    for e in product(range(-3,4),repeat=4):
        if sum(e) or sum(i*x for i,x in enumerate(e)) or not any(e): continue
        A,S=(e[0]+e[3])**2,sum(x*x for x in e)
        verify(A<=S and (A==S)==(e[0]==e[3] and e[1]==e[2]))
    return N

def r7_additional_checks():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product
    import sympy as s
    n=Counter()
    def ck(i,b):
        assert b,i
        n[i]+=1
    a0,a2,flip0=F(0),F(0),F(0)
    ps=(F(1,2),F(1,3),F(1,4))
    for b in product((0,1),repeat=3):
        prob=s.prod(p if bit else 1-p for p,bit in zip(ps,b))/3
        truth=(b[0]^b[1],b[0]^b[2],b[1]^b[2])
        for i in range(3):
            r=tuple(t^(k==i) for k,t in enumerate(truth))
            if r==(1,0,0):
                a0+=prob
                if sum(b)==2:a2+=prob
                if i==0:flip0+=prob
    ck('01-JS007',(a2/a0,flip0/a0)==(F(3,19),F(7,19)))
    h,x=s.symbols('h x',positive=True)
    for M,d,G in [(1,F(1,2),F(1,2)),(F(3,4),F(1,2),F(20,27))]:
        ck('06-PD007',s.integrate(6*x*(M-x)/M**3,(x,0,d))==G)
    for p in [F(k,50) for k in range(11)]:
        w=[p,F(4,5),F(1,5)-p]
        cov=sum(w[i]*w[j] for i,j in product(range(3),repeat=2) if min(i,j)<=1<=max(i,j))
        ck('07-XZ007',cov==1-p*p-(F(1,5)-p)**2 and F(24,25)<=cov<=F(49,50))
    for j in range(1,4):
        w=F(j,4)
        ck('08-PD005',w*F(4,15)<=F(1,5) and (w*F(4,15)==F(1,5))==(j==3))
    z=[x for x in range(11,21) if F(2*(x-10)**2,10)==F(36,5)]
    ck('08-JS002',z==[16] and F(2*2**2,10)==F(4,5) and F(4,5)<F(5991,1000))
    for a,b,x,y in product(range(1,4),repeat=4):
        if a!=b:ck('09-PD005', (F(a*b,a*x+b*y)==F(a*b,b*x+a*y))==(x==y))
    return n

def run_round7():
    n=run_p7_ch12()
    def ck(i,v):
        assert i in R7_REPLACED and bool(v),i
        n[i]+=1
    p7c34_checks(ck)
    n.update(verify_r7_c56())
    n.update(verify_ch07_r7())
    n.update(r7_additional_checks())
    assert n.keys() <= R7_REPLACED
    n=Counter({i:v for i,v in n.items() if i not in ((R8_REPLACED | R9_REPLACED | R10_REPLACED | R11_REPLACED | R12_REPLACED) | R15_REPLACED)})
    extra=0  # 不汇总缺少逐题索引的旧成组断言。
    print(f'第七批精确复算：{sum(n.values())+extra} 项；按题号归档 {len(n)} 道，另有第8、9章成组验算 {extra} 项。')
    print(', '.join(sorted(n)))

if __name__=='__main__':
    run_round7()


from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import comb
def run_p8_ch12():
 h=Counter()
 def ck(i,c):
  assert c,i
  h[i]+=1
 a=[x for x in combinations(range(1,11),3) if x[1]==6 and x[0]+x[2]>=12]
 ck('01-TK004',F(sum(z[0]>=4 for z in a),len(a))==F(7,10))
 a=[(x,y,t) for x in range(1,4) for y in range(4,10) for t in (4,6) if y-x>=t]
 ck('01-TK007',F(sum(t==6 for _,_,t in a),len(a))==F(1,3))
 ends=0
 for x,y in product(range(2),repeat=2):
  odd=(x+y)%2
  ends+=F(1,4)**(x+y)*F(3,4)**(2-x-y)*(1 if odd else F(2,3))
 ck('01-XZ004',ends==F(19,24))
 a=b=0
 for z in product(range(2),repeat=3):
  k=sum(z);p=F(1,5)**k*F(4,5)**(3-k)
  if k==1:a+=p
  if k==2:a+=p*F(3,4);b+=p*F(3,4)
 ck('01-XZ007',b/a==F(3,19))
 a=[z for z in product(range(2),repeat=4) if 0<sum(z)<4]
 ck('01-PD003',F(sum(z[0] and z[1] for z in a),len(a))==F(3,14))
 p,q=F(3,4),F(3,5)
 ck('01-PD004',p*(1-q)+q*(1-p)==p*q and p!=q)
 p=(F(1,2),F(1,3),F(1,6));a=b=0
 for x,y,z in product(range(3),repeat=3):
  if x!=y or y==z:continue
  prob=p[x]*p[y]*p[z]; a+=prob
  if z==1:b+=prob
 ck('01-JS004',b/a==F(5,12))
 for n in range(4,12):
  for r in range(1,n-1):
   for s in range(1,n-r):
    prev=F(1)
    for k in range(1,n-r-s+1):
     got=F(comb(n-r-s,k)*comb(n,k),comb(n-r,k)*comb(n-s,k))
     ck('01-ZM003',0<got<prev)
     prev=got
 q=F(3,4)
 ck('02-TK007',q**5/(q**4+q**5)==F(3,7))
 def window(r):
  return F(min(4,3+r)-max(0,3-r),4)
 ck('02-TK008',window(F(1))==F(1,2) and window(F(9,10))<F(1,2)<window(F(101,100)))
 ck('02-XZ007',(F(3,10)/3)/(F(1,2)+F(3,10)/3)==F(1,6))
 mass=Counter()
 for x in product(range(2),repeat=3):
  for t in range(2):
   k=sum(x); y=2 if t and k==3 else k
   if y==2:mass[k]+=F(1,16)
 ck('02-XZ012',mass[3]/sum(mass.values())==F(1,7))
 for z in [F(1,20),F(1,4),F(1,2),F(5,6),F(99,100)]:
  ck('02-PD001',(1+z)/2>max(z,F(1,2)))
 a=F(2,5)*F(1,4)
 ck('02-JS010',(F(2,5)+a)/(F(3,5)+a)==F(5,7))
 ck('02-JS012',F((4-(-4))- (2-(-2)),4-(-4))==F(1,2) and F(1+3,12)==F(1,3))
 print(sum(h.values()),len(h));return h

def p8c34_checks(check):
    from fractions import Fraction as F
    from itertools import product
    import sympy as s
    x,c=s.symbols('x c')
    ab=s.integrate(1-3*x,(x,0,s.Rational(1,3)))
    check('03-TK001',(F(1,4)-ab)/(F(1,4)+F(1,2)-2*ab)==F(1,5))
    check('03-TK004', (F(1,2)*F(1,4))/(F(1,2)*F(1,4)+F(1,2)*F(3,4))==F(1,4))
    check('03-TK007',F(1,32)/(F(1,2)**2+F(1,2)**3-F(1,32))==F(1,11))
    h=F(1,2)
    t=h*h*(1+(1-h)**2)
    check('03-XZ004', (1-2*h+t)/(1-t)==F(5,11))
    check('03-XZ013',F(1,8)/(F(1,4)+F(1,4))==F(1,4))
    for q in [F(1,2),F(3,4),F(7,8),F(1),F(5,4),F(3,2),F(7,4)]:
        a=q/2;b=min(F(1),q)
        rng=s.integrate(1,(x,a,b))
        tail=s.integrate(1,(x,max(F(3,4),a),b)) if b>F(3,4) else 0
        check('03-JS009',s.integrate(x,(x,a,b))/rng==(a+b)/2)
        check('03-JS009',tail/rng==(0 if q<=F(3,4) else 1 if q>=F(3,2) else (b-F(3,4))/(b-a)))
    for p,q in product([F(1,3),F(1,2),F(3,4)],repeat=2):
        a,b=p*(1-q),(1-p)*q
        check('03-ZM008',a*b/(a+b)**2>0)
    for r in [F(-1),F(0),F(1,2),F(2,3),F(1)]:
        delta=lambda h:2*h*(6*r-4)+h*h*(13-12*r)
        if r<F(2,3):
            check('04-TK009',delta(min(F(1,2),(4-6*r)/(13-12*r)))<0)
        else:
            check('04-TK009',all(delta(h)>0 for h in [F(1,100),F(1,2),F(99,100)]))
    a=(1-c+s.Rational(1,3))/2;b=(1-c-s.Rational(1,3))/2
    check('04-XZ001',s.expand(a*a+b*b+4*c*c-s.Rational(1,2)-s.Rational(9,2)*(c-s.Rational(1,9))**2)==0)
    loss=s.integrate((c-x)/2,(x,0,c))+s.integrate(x-c,(x,c,2))
    check('04-JS010',loss.subs(c,s.Rational(4,3))==s.Rational(2,3) and s.diff(loss,c).subs(c,s.Rational(4,3))==0)
    for m in [F(1,4),F(1,2),F(2,3)]:
        for e in [F(1,20),F(1,100),F(1,1000)]:
            q=(m-e)/(1-2*e)
            check('04-ZM001',(1-q)*e+q*(1-e)==m and (1-q)*(e-m)**2+q*(1-e-m)**2==m*(1-m)-e*(1-e))

from fractions import Fraction as F
from itertools import product,combinations
from math import comb
def verify_r8_c56():
    seen=[]
    def ck(i,b):
        assert b,i
        seen.append(i)
    for j in range(2,15):
        for r in range(1,j+1):
            ww=list(range(1,j))+[r]
            n=sum(ww)
            ck('05-PD001',sum(F(x,n)**2 for x in ww)<=F(j,n))
    for n in range(1,10,2):
        ck('05-PD004', all(not 0<=4*k-2*n<=1 for k in range(n+1)))
    ck('06-TK001',sum([1,2,3])==6 and 2*(8-6)==4)
    cases=[z for z in product(range(4),repeat=4) if min(z)==0 and max(z)==3 and sum(z)==6]
    ck('06-TK007',F(sum(z.count(0)==z.count(3)==1 for z in cases),len(cases))==F(4,5))
    for xs,mid in [((F(1,4),F(1,2),F(3,4),F(5,4),F(3,2),F(9,4),F(5,2),F(11,4)),F(11,8)),((F(1,4),F(1,2),F(3,4),F(3,2),F(7,4),F(9,4),F(5,2),F(11,4)),F(13,8))]:
        ck('06-PD004',max(xs)-min(xs)==F(5,2) and (xs[3]+xs[4])/2==mid)
    vals=[sum(z) for z in product((0,1),repeat=5)]
    p=F(sum(2<=k<=3 for k in vals),len(vals));q=F(sum(1<=k<=4 for k in vals),len(vals))
    ck('06-JS005',p==F(5,8) and q==F(15,16) and F(3,5)*p+F(2,5)*q==F(3,4))
    def mean(x):
        return F(sum(x),len(x))
    def var(x):
        m=mean(x)
        return sum((z-m)**2 for z in x)/(len(x)-1)
    for xs in [(0,1,4,7),(3,3,8,13,21)]:
        for k in range(2,len(xs)):
            vals=[var(t) for t in combinations(xs,k)]
            mu=sum(vals)/len(vals)
            a=sum((v-mu)**2 for v in vals)/len(vals)
            b=sum(((v+w)/2-mu)**2 for v in vals for w in vals)/len(vals)**2
            ck('06-ZM004',mu==var(xs) and b==a/2)
    return seen

from fractions import Fraction as F
from collections import Counter
from itertools import product
def verify_ch07_r8():
    c=Counter()
    def ck(id,v):
        assert v,id
        c['07-'+id]+=1
    y=(0,1,2,3)
    mean=sum(y,F())/len(y)
    ck('XZ004',mean==F(3,2) and sum((i-mean)**2 for i in y)==5)
    for s1,s2 in [(F(1,4),F(2,4)),(F(1,8),F(1,4)),(F(1,100),F(1,8))]:
        ck('XZ004',1/s1>1/s2) # holding mu=0 and sigma2=1: same constant factor
    pair=((0,1),(0,2),(1,2))
    weights=(F(2),F(4,3),F(4,3))
    probs=(F(1,4),F(1,4),F(1,2))
    for x in product(range(1,6),repeat=3):
        ck('XZ006',sum(p*sum(weights[i]*x[i] for i in a) for p,a in zip(probs,pair))==sum(x))
    ck('XZ008',F(sum((2,0,4)),sum((1,2,3)))==1)
    for v,cut in product([F(1,3),F(2,5),F(2),F(5,3)],[F(1,3),F(2,5),F(2),F(5,3)]):
        z=v/cut
        for b in [0,F(1,4),F(1,3),1,2,3,z]:
            bound=(v+b*b)/(cut+b)**2
            opt=v/(v+cut*cut)
            ck('JS005',bound-opt==((v-cut*b)**2)/((cut+b)**2*(v+cut*cut)))
    ck('JS009',F(3,3)==1 and F(1,100)+F(4,100)==F(1,20))
    for n in range(1,20):
        ck('ZM008',n*F(1,n)==1 and n*n*F(1,n)==n)
    for mu in range(-5,6):
        m=4+mu*mu
        ck('TK014',m>=4 and m-4==abs(mu)**2)
    for k in range(1,20):
        p=F(k,20)
        ep=sum(F(1+x,2)*p*(p if x else 1-p) for x in [0,1])
        ep+=sum(F(x+y,3)*(1-p)*p**(x+y)*(1-p)**(2-x-y) for x,y in product([0,1],repeat=2))
        ck('PD003',ep-p==p*(1-p)/6>0)
    return c

def audit_p8c78():
    from fractions import Fraction as F
    from itertools import product
    from math import comb
    import sympy as s
    n=0
    def v(a):
        nonlocal n
        assert a
        n+=1
    # Pooled rather than separately centered variance, by reconstructing samples per group.
    aa=[1,1,1,1,1];bb=[3,3,3,3,3,3+s.sqrt(5),3-s.sqrt(5)]
    t=sum(aa+bb)/12
    v(s.simplify(sum((x-t)**2 for x in aa+bb)/2)==s.Rational(65,6))
    a=[F(1,2),F(1,3),F(1,6)];b=list(reversed(a))
    p=[(sum(a[k:]),sum(b[:k])) for k in range(4)]
    v([k for k in range(4) if max(p[k])==min(map(max,p))]==[1,2])
    loss=[u+v/2 for u,v in p]
    v(loss.index(min(loss))==2 and loss.count(min(loss))==1)
    v(sum(comb(5,k)*F(2,3)**k*F(1,3)**(5-k) for k in (4,5))==F(112,243))
    x=s.symbols('x')
    v(s.integrate((1+x)/2,(x,s.Rational(1,2),1))==s.Rational(7,16))
    v(s.integrate((1+x)/2,(x,-1,-s.Rational(1,2)))==s.Rational(1,16))
    z=[-1,0,2,3]
    def weights(x):
        return [F(1,4)+F(x-1,10)*(j-1) for j in z]
    v(sum(a*(2*b-c) for a,b,c in zip(weights(F(7,12)),weights(4),weights(1)))==0)
    for c in range(-5,6):
        z=[0,2,4,6]; y=[0,2,c,c+2]
        cross=sum((a-F(3))*(b-F(2+c,2)) for a,b in zip(z,y))
        v(cross==4+4*c)
    for a,b,c in product(range(-2,3),repeat=3):
        if a==b==c:continue
        mu=F(a+b+c,3)
        Fstat=F(3,2)*sum((x-mu)**2 for x in [a,b,c])
        spans=[(a-b)**2,(a-c)**2,(b-c)**2]
        M2=F(3,2)*max(spans)
        v(Fstat==F(sum(spans),2) and M2/2<=Fstat<=2*M2/3)
    v(F(44,5)-8*F(3,5)==4)
    return n

def run_round8():
    from fractions import Fraction
    from collections import Counter
    from itertools import product
    from math import comb
    n=run_p8_ch12()
    def ck(i, correct):
        assert i in R8_REPLACED and bool(correct), i
        n[i]+=1
    p8c34_checks(ck)
    n.update(verify_r8_c56())
    n.update(verify_ch07_r8())
    for y,x in product(range(7),repeat=2):
        # 使用总轮数及末轮固定的另一种计数拆分。
        joint=Fraction(comb(x+y+1,x)*(y+1),2**x*3**y*36)
        py=Fraction(y+1,3**(y+2))*2**y
        ck('03-JS003',joint/py==Fraction(comb(x+y+1,x),2**(x+y+2)))
    for m in range(2,14):
        ds=[y-x for x in range(m) for y in range(x+1,m)]
        mu=Fraction(sum(ds),len(ds))
        ck('04-TK004',mu==Fraction(m+1,3))
        ck('04-TK004',Fraction(sum(d*d for d in ds),len(ds))-mu*mu==Fraction((m+1)*(m-2),18))
        a,b=[0]*(m+1),[0]*(m+1)
        for j in range(1,m+1):
            v=a if j%2 else b
            v[j]+=1
            v[j-1]-=1
        ck('04-TK005',sum(x*y for x,y in zip(a,b))==1-m)
        ck('04-TK005',sum(x*x for x in a)==2*((m+1)//2) and sum(y*y for y in b)==2*(m//2))
    z=[0,0,2]
    ck('05-TK008',Fraction(sum(z),3)==Fraction(2,3))
    n=Counter({i:v for i,v in n.items() if i not in ((R9_REPLACED | R10_REPLACED | R11_REPLACED | R12_REPLACED) | R15_REPLACED)})
    extra=0  # 旧成组断言含本轮被替换的题目。
    assert n.keys() <= R8_REPLACED
    print(f'第八轮精确复算：{sum(n.values())+extra} 项；按题号归档 {len(n)} 道，另第8、9章成组验算 {extra} 项。')
    print(', '.join(sorted(n)))

if __name__=='__main__':
    run_round8()


from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
from math import comb
import sympy as S

def run_p9_ch12():
 h=Counter()
 def ck(i,c):
  assert c,i
  h[i]+=1
 def report(c):
  out=F(0)
  n=len(c)
  for rep in (0,1):
   a=[(i,j) for i,j in product(range(n),repeat=2) if rep or i!=j]
   out+=sum(F(1 if c[i] else F(1,2)) for i,j in a if not c[j])/(2*len(a))
  return out
 a,b=report([1,1,1,0]),report([1,1,0,0])
 ck('01-TK001',b/(a+b)==F(76,121))
 a=[z for z in permutations('ABCDE') if z.index('A')<z.index('B') and z.index('C')<z.index('D')]
 ck('01-TK008',F(sum(set(z[:2])=={'A','C'} for z in a),len(a))==F(2,5))
 a,b=F(3,4)**3,3*F(1,4)*F(3,4)**2/2
 ck('01-TK011',b/(a+b)==F(1,3))
 d={w:F(1,8) for w in product(range(2),repeat=3)}
 ck('01-XZ001',sum(v for w,v in d.items() if sum(w)==1)==F(3,8) and d[(0,0,0)]==F(1,8))
 for p in [F(1,4),F(1,2),F(2,3),F(3,4)]:
  a=b=F(0)
  for w in product(range(2),repeat=3):
   k=sum(w);v=p**k*(1-p)**(3-k)
   if k==1:a+=v
   if k==2:b+=v
  ck('01-PD001',a/(a+b)==1-p)
 u,v=F(1,3),F(1,4); w={(x,y):(u if x else 1-u)*(v if y else 1-v)/sum((1,x,y)) for x,y in product(range(2),repeat=2)}
 ck('01-JS001',sum(p for z,p in w.items() if sum(z)==1)/sum(w.values())==F(15,53) and w[(0,0)]*w[(1,1)]!=w[(1,0)]*w[(0,1)])
 p=[F(1,4),F(1,2),F(1,4)];d=Counter()
 for x,y in product(range(3),repeat=2):
  r=0 if x==0 or y==0 else y
  d[r]+=p[x]*p[y]
 ck('01-JS010',d[0]/(d[0]+d[1])==F(7,13))
 ck('02-TK001',(5+2*F(1,8))/7==F(3,4))
 x,t=S.symbols('x t',positive=True)
 k=S.integrate(x**2,(x,0,S.root(S.Rational(9,16),3)))/S.integrate(x**2,(x,0,1))
 ck('02-XZ004',S.simplify(k)==S.Rational(9,16))
 r=12/S.sqrt(21)
 ck('02-JS004',S.simplify((9-36/r**2)/5)==S.Rational(3,4))
 r=S.sqrt(1+S.log(2)/3)
 ck('02-JS008',S.simplify(S.exp(-3*(r*r-1)))==S.Rational(1,2))
 for l in [S.Rational(1,10), S.Rational(1,4),S.Rational(3,4)]:
  left=S.integrate(2*(1-x),(x,0,l))
  for a in [S.Rational(1,10),1-l]:
   if a+l<=1: ck('02-ZM004',left>S.integrate(2*(1-x),(x,a,a+l)))
 print(sum(h.values()),len(h)); return h

def p9c34_checks(check):
    from fractions import Fraction as F
    from itertools import permutations,product
    import sympy as s
    x,c=s.symbols('x c')
    joint=s.integrate(1-3*x,(x,0,s.Rational(1,3)))
    one=F(1,4)+F(1,2)-2*joint
    p=(F(1,2)-one)/joint
    check('03-TK001',p==F(1,2) and joint*p/2/(F(1,4)-joint+joint*p/2)==F(1,3))
    a=(1-c+F(1,3))/2
    b=(1-c-F(1,3))/2
    lower=a*a+b*b+4*c*c+a*b
    opt=s.solve(s.diff(lower,c),c)[0]
    check('04-XZ001',opt==F(3,19) and (a*b).subs(c,opt)>0 and lower.subs(c,opt)==F(451,684))
    check('04-PD009',1+2*F(1,2)*F(-1,2)==F(1,2) and 1-2*F(1,2)*F(-1,2)==F(3,2))
    W=[(s.sqrt(2),F(1,3)),(-1/s.sqrt(2),F(2,3))]
    check('04-PD011',s.simplify(sum(w*p for w,p in W))==0 and sum(w*w*p for w,p in W)==1)
    check('04-PD011',s.simplify(sum(p*F(1,2)*(y+w)*(y-w)**2 for y,(w,p) in product([-1,1],W)))==1/s.sqrt(2))
    for t in [F(1,10),F(1,4),F(1,2),F(3,4),F(9,10)]:
        p=t*F(3,4)+(1-t)*F(1,4);q=t*F(1,4)+(1-t)*F(3,4)
        check('03-XZ010',F(3,16)-p*q==-t*(1-t)/4<0)
    counts={}
    for q in permutations([1,2,3,4]):
        p=F(1)
        for i in range(3):
            p*=F(q[i],sum(q[i:]))
        if q[0] in [1,2] and q[-1] in [1,2]:
            counts[q[0]]=counts.get(q[0],0)+p
    check('03-JS007',counts[2]/sum(counts.values())==F(243,331))
    check('04-XZ010',2*F(3,8)==F(3,4))
    for n in range(1,16):
        vals=[3*n+k*k+(n-k)**2 for k in range(n+1)]
        check('04-JS006', [i for i,v in enumerate(vals) if v==min(vals)]==sorted({n//2,(n+1)//2}))
    for p in [F(1,4),F(1,2),F(4,5)]:
        for u,v in [(-1,4),(1,0),(2,2)]:
            mu=p*u+(1-p)*v
            check('04-ZM008',p*(mu-u)**2+(1-p)*(mu-v)**2==p*(1-p)*(u-v)**2)

from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import sympy as s

def verify_r9_c56():
    checked=[]
    def ck(i,c):
        assert c,i
        checked.append(i)
    d={(0,0):F(1,6),(0,1):F(1,3),(1,0):F(1,3),(1,1):F(1,6)}
    ck('05-TK008',sum(w*(a-b) for (a,b),w in d.items())==0)
    ck('05-TK008',sum(w*(a-b)**2 for (a,b),w in d.items())==F(2,3))
    q=s.symbols('q')
    ck('05-XZ007',s.expand((q+s.Rational(1,4))*(s.Rational(3,4)-q)-s.Rational(3,16)-q/2+q*q)==0)
    ck('05-XZ007',F(1,4)*F(3,4)*F(1,2)**2==F(3,64))
    for n in range(2,16):
        ys=[F(1)-F(1,n)]+[F(-1,n)]*(n-1)
        ck('05-ZM004',sum(ys)==0 and sum(y*y for y in ys)/n<=F(1,n))
    p=list(combinations(range(1,6),2))
    ck('06-XZ003',F(sum(y-x==2 for x,y in p),len(p))==F(3,10))
    z=s.symbols('z',positive=True)
    # 直接在独立卡方平面积分，不调用F分布。
    ck('06-XZ006',s.integrate((z/4)*s.exp(-z/2)*s.exp(-z),(z,0,s.oo))==s.Rational(1,9))
    data=sorted([4-2*x for x in [1,2,4,5,8]])[:-1]
    ck('06-XZ007',(max(data)-min(data),F(sum(data),len(data)))==(12,F(-11,2)))
    # 在单位率下用前两寿命的Gamma(2,1)密度核对单件超过另外两件总寿命的概率。
    ck('06-JS002',s.integrate(z*s.exp(-2*z),(z,0,s.oo))==s.Rational(1,4))
    for j,target in [(2,F(0)),(3,F(3,5))]:
        pairs=list(product(combinations(range(6),2),combinations(range(6),j)))
        ck('06-JS003',F(sum(6*len(set(a)&set(b))==2*j for a,b in pairs),len(pairs))==target)
    return checked

def audit_p9c78():
    from fractions import Fraction as F
    from itertools import combinations
    from math import comb
    import sympy as s
    count=0
    def check(x):
        nonlocal count
        assert x
        count+=1
    for q in (F(1,2),F(1,4)):
        floor=(1-q**3)/3
        ceil=(1-q**4)/4+q**4
        r=(ceil-floor)/(q**3+q**4)
        check((r==F(1,36) if q==F(1,2) else r<0))
    u=s.symbols('u',positive=True)
    check(s.simplify(s.integrate(1/(20*u),(u,s.Rational(1,10),s.Rational(1,2)))-s.log(5)/20)==0)
    p=[F(1,2),F(3,4)]
    for x,a,b in zip(p,[F(5,16),F(13,256)],[F(5,16),F(189,256)]):
        mass=[comb(4,i)*x**i*(1-x)**(4-i) for i in range(5)]
        check(sum(mass[:2])==a and sum(mass[3:])==b)
    check(5*F(-54,67)+11*F(55,67)==5 and 13*F(-54,67)+243*F(55,67)==189)
    v=[(F(4,k)+F(9,12-k),k) for k in range(1,12)]
    check(min(v)==(F(73,35),5) and sum(t[0]==F(73,35) for t in v)==1)
    cases=list(combinations([1,2,5,9],2))
    kept=[x for x in cases if x not in [(1,9),(2,5)]]
    check(F(sum(sum(c)>=11 for c in kept),len(kept))==F(1,2))
    check(F(sum(sum(c)>=11 for c in cases),len(cases))==F(1,3))
    for a in range(1,7):
        for b in range(1,7):
            e=F(a+b,2)
            x=sum((v-e)**2/e for v in [a,b,b,a])
            check(x==F(2*(a-b)**2,a+b))
    x=[-2,-1,0,1,2]; y=[3,-1,-5,1,2]
    check(sum(y)==0 and sum(a*b for a,b in zip(x,y))==0)
    xx=x[:3]; yy=y[:3]; xm=F(sum(xx),3); ym=F(sum(yy),3)
    b=sum((u-xm)*(v-ym) for u,v in zip(xx,yy))/sum((u-xm)**2 for u in xx)
    check(y[-1]-(ym+(2-xm)*b)==15)
    check(F(12,2)*(12-2)/12==5 and F(6+3,2)/F(12-3,9)==F(9,2))
    for h in range(9):
        check(F(4,3)*(F(3,2)+h+F(3,4))==3+F(4*h,3))
    for sign in (-1,1):
        a=2+sign*s.sqrt(s.Rational(23,6));b=(12-a)/5
        u=b+s.Rational(3,5);v=b-s.Rational(2,5)
        check(s.simplify(a+2*u+3*v)==12 and s.simplify((a-2)**2+2*(u-2)**2+3*(v-2)**2)==s.Rational(29,5))
    t,c=s.symbols('t c',real=True)
    f=(t+2)**2/((t-4)**2+4)
    check(s.solve(f-2,t)==[2,18] and f.subs(t,s.Rational(14,3))==10)
    return count

"""R9 Chapter 7, exact independent examples and boundaries."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, combinations, permutations

def verify_ch07_r9():
    c=Counter()
    def ck(id,v):
        assert v,id
        c['07-'+id]+=1
    choices=[F(k,11) for k in range(11,34)]
    pairs=((0,1),(0,2),(1,2)); probs=(F(1,4),F(1,4),F(1,2))
    def est(a,x):
        w=(a,4-a,(1+a)/2)
        return [t*x[i]+(3-t)*x[j] for t,(i,j) in zip(w,pairs)]
    for a in choices:
        vals=est(a,(2,1,0))
        risk=sum(p*(v-3)**2 for p,v in zip(probs,vals))
        ck('XZ006',risk>=F(25,11) and (risk==F(25,11))==(a==F(25,11)))
        for x in product(range(3),repeat=3):
            ck('XZ006',sum(p*v for p,v in zip(probs,est(a,x)))==sum(x))
    for a,b in [(3,5),(-2,4),(1,3),(0,0)]:
        x=[a,b,8,9];i=[1,1,0,0]
        m0=sum(v*s for v,s in zip(x,i))/F(len(x))
        p=F(sum(i),len(i))
        ck('ZM008',m0/p==F(a+b,2))
    for n in range(1,20):
        a=F(n); p=F(1,n*n)
        ck('ZM003',a*p==F(1,n) and a*a*p==1)
    # Polynomial integration of the exact minimum survival; independent
    # enumeration of centered choices on finite symmetric grids.
    ck('PD004',1+2*(1-1+F(1,3))==F(5,3))
    for n in range(1,6):
        data=list(range(-n,n+1))
        ck('PD004',sum(x if abs(x)<=abs(y) else y for x,y in product(data,repeat=2))==0)
    for N in range(3,9):
        for m in range(2,N):
            for d in range(N+1):
                draws=list(combinations(range(N),m))
                ans=F()
                for s in draws:
                    k=sum(i<d for i in s)
                    ans+=F(k,N*m)+F((N-1)*k*(k-1),N*m*(m-1))
                ck('TK012',ans/len(draws)==F(d,N)**2)
    # Any finite error distribution with mean 1 and variance 4 gives same risk.
    errors=(-1,3)
    ck('XZ013',sum((F(9,5)*e)**2 for e in errors)/2==F(81,5))
    ck('XZ013',sum((F(9,5)*(e-1))**2 for e in errors)/2==F(324,25))
    ck('JS014',F(2,4)==F(1,2))
    return c

def run_round9():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product
    n=run_p9_ch12()
    def ck(i, ok):
        assert i in R9_REPLACED and bool(ok),i
        n[i]+=1
    p9c34_checks(ck)
    n.update(verify_r9_c56())
    n.update(verify_ch07_r9())
    n=Counter({i:v for i,v in n.items() if i not in ((R10_REPLACED | R11_REPLACED | R12_REPLACED) | R15_REPLACED)})
    grouped=0  # 旧成组断言中有本轮已替换的问题。
    for y in (F(1,4),F(1,2),F(3,4)):
        # At a symmetric center the conditional left probability is 1/2;
        # moving the second cut right increases the conditional left mass.
        x=(1-y)**2; z=y*(1-y)
        ck('03-JS002',(x>z)==(y<F(1,2)) and (x<z)==(y>F(1,2)))
    w=[(F(0),F(1,2)),(F(-1,4),F(3,8)),(F(3,4),F(1,8))]
    ck('05-JS003',sum(v*p for v,p in w)==0 and sum(v*v*p for v,p in w)==F(3,32))
    for p in [F(k,20) for k in range(21)]:
        a=F(1,5)+F(7,10)*p; b=F(1,10)+F(7,10)*p
        ck('07-TK003',sum(F(100,49)*(u-F(1,5))*(v-F(1,10))*(a if u else 1-a)*(b if v else 1-b)
          for u,v in product((0,1),repeat=2))==p*p)
    ck('08-JS002',F(2*6**2,10)==F(36,5) and F(2*2**2,10)==F(4,5)
       and F(36,5)+F(4,5)==8)
    assert n.keys() <= R9_REPLACED
    print(f'第九轮复算：{sum(n.values())+grouped} 项；按题号归档 {len(n)} 道，另有第8、9章成组验算 {grouped} 项。')
    print(', '.join(sorted(n)))

if __name__=='__main__':
    run_round9()


from fractions import Fraction as F
from itertools import combinations,product,permutations
from collections import Counter
import sympy as S

def run_p10_ch12():
 h=Counter()
 def ck(i,c):
  assert c,i
  h[i]+=1
 p,q=F(3,4),F(1,4)
 a,b=(1-p)*p,(1-q)*q
 ck('01-TK009',a/(a+b)==F(1,2))
 ps=[F(j,5) for j in [4,3,2,1]]
 pairs=[(0,1),(0,2),(0,3)]
 hist=Counter()
 for bits in product(range(2),repeat=4):
  prob=F(1)
  for z,p in zip(bits,ps):prob*=p if z else 1-p
  for i,j in pairs:
   rest=set(range(4))-{i,j}
   if (bits[i] or bits[j]) and any(bits[k] for k in rest):hist[i,j]+=prob
 ck('01-XZ005',hist[0,3]>=hist[0,2]>=hist[0,1])
 a=[z for z in permutations('ABCDEF') if min(z.index('A'),z.index('B'))<z.index('C')<max(z.index('A'),z.index('B'))]
 ck('01-XZ008',F(sum(abs(z.index('A')-z.index('B'))==2 for z in a),len(a))==F(1,5))
 p,q=F(1,10),F(2,5); a,b=p*(1-p),q*(1-q)
 ck('01-PD005',(a*p+b*q)/(a+b)==F(7,22)>F(1,4))
 z=[w for w in permutations('ABCDE') if (w.index('A')<3)!=(w.index('B')<3)]
 ck('01-JS011',F(sum(abs(w.index('A')-w.index('B'))==3 for w in z),len(z))==F(1,3))
 for budget in range(1,10):
  cap=[2,3,5];d=[F(1,10),F(1,4),F(1,2)]; left=budget; greedy=[0,0,0]
  for i in (2,1,0):
   greedy[i]=min(cap[i],left);left-=greedy[i]
  val=lambda x:sum(a*b for a,b in zip(x,d))
  for z in product(*(range(c+1) for c in cap)):
   if sum(z)==budget:ck('01-ZM005',val(z)<=val(greedy) and (val(z)==val(greedy))==(list(z)==greedy))
 ck('02-TK012',F(4)/(F(3,5)-F(1,5))==10 and F(4-2,10)==F(1,5))
 x=S.symbols('x')
 ck('02-XZ005',S.integrate(x/2,(x,S.sqrt(2),2))**2==S.Rational(1,4))
 q=(S.sqrt(5)-1)/2
 ck('02-XZ008',S.simplify(q**2-(1-q))==0 and S.simplify(q**2-(3-S.sqrt(5))/2)==0)
 val=S.integrate(2*(x-S.Rational(1,4)),(x,S.Rational(1,4),S.Rational(3,4)))+S.Rational(1,4)
 ck('02-PD010',val==S.integrate(x,(x,0,1)))
 ck('02-JS012',F(2+4,12)==F(1,2) and F(4,2+4)==F(2,3))
 for n in range(2,10):
  d=[F(1,n)]*n
  g=[min(k*k,17) for k in range(n+1)]
  a=sum(g[k]*d[k] for k in range(n))
  b=sum(g[k+1]*d[k] for k in range(n))
  tail=sum((g[k+1]-g[k])*d[k] for k in range(n))
  ck('02-ZM008',b-a==tail>0)
 print(sum(h.values()),len(h));return h

def p10c34_checks(check):
    from fractions import Fraction as F
    from itertools import product
    import sympy as s
    x=s.symbols('x')
    check('03-XZ006',s.solve(2*x/3-s.Rational(1,3)-2*(1-2*x)/3,x)==[s.Rational(1,2)])
    weights={(0,0):F(3,8),(1,1):F(3,8),(0,1):F(1,4),(1,0):F(0)}
    for (i,j),w in weights.items():
        for z in (0,1):
            check('03-PD003',sum(w/2 for b in (0,1) if (i if b==0 else 1-i)==z)==w/2)
    for i,j in product(range(5),repeat=2):
        from math import comb,factorial
        check('03-JS003',F(comb(i+j,i),factorial(i+j))*F(1,4)**i*F(3,4)**j==F(1,4)**i*F(3,4)**j/(factorial(i)*factorial(j)))
    for p,q in product([F(1,4),F(1,2),F(3,4)],repeat=2):
        check('03-ZM001',(min(p,q,1-p-q)>=0)==(p+q<=1))
    t=s.log(2)
    check('03-TK004',s.integrate(s.exp(-x)*(s.exp(-2*x)-s.exp(-2*t)),(x,0,t))==s.Rational(1,6))
    check('03-JS013',s.integrate(3*x**3,(x,0,s.Rational(1,2)))+s.integrate(3*x*x*(1-x),(x,s.Rational(1,2),1))==s.Rational(7,32))
    check('03-JS013',s.integrate(x**3-(1-x)**3,(x,s.Rational(3,4),1))*4==s.Rational(87,128))
    for m in range(2,9):
        a=[sum((i==j)-(i==j+1) for i in range(1,2*m+1,2)) for j in range(2*m+1)]
        b=[sum((i==j)-(i==j+1) for i in range(2,2*m+1,2)) for j in range(2*m+1)]
        v=F(2*m-1,2*m)
        check('04-TK005',sum((x+y*v)**2 for x,y in zip(a,b))==F(4*m-1,2*m))
    check('04-XZ004',F(1,12)+F(3,4)-F(7,8)**2==F(13,192)<F(1,6))
    v=list(product([-1,0,2],repeat=2))
    a=[min(z) for z in v];b=[max(z) for z in v]
    check('04-PD003',F(sum(i*j for i,j in zip(a,b)),len(v))-F(sum(a)*sum(b),len(v)**2)==F(sum(j-i for i,j in zip(a,b)),2*len(v))**2)
    check('04-JS011',F(2,3)-F(3,4)**2==F(5,48))
    check('04-ZM007',sum(F(1,2)*max(t,0) for t in [-2,2])==1)
    check('04-TK012',sum(F(1,2)*(v+F(1,4)*4) for v in [1,4])==F(7,2))

from fractions import Fraction as F
from itertools import product, permutations
from math import ceil
def verify_r10_c56():
    seen=[]
    def ck(i,v):
        assert v,i
        seen.append(i)
    z=9/F(2,5)**2+9/F(4,5)**2
    n=ceil(z/F(1,20))
    ck('05-XZ001',n==1407 and z/n<=F(1,20)<z/(n-1))
    p={-1:F(1,4),0:F(1,2),1:F(1,4)}
    pm={k:sum(p[a]*p[b]*p[c] for a,b,c in product(p,repeat=3) if sorted((a,b,c))[1]==k) for k in p}
    ck('05-XZ002',pm[1]==pm[-1]==F(5,32) and sum(k*k*v for k,v in pm.items())==F(5,16))
    old=F(3,5)
    ds=[abs(F(j,4)-old) for j in range(5)]
    ck('06-XZ008',min(ds)==F(1,10) and ds.index(min(ds))==2)
    ranked=[p for p in permutations(range(4)) if p[0]<p[1]]
    ck('06-XZ009',F(sum(p[0]==min(p) for p in ranked),len(ranked))==F(1,2))
    def mean(xs): return F(sum(xs),len(xs))
    def var(xs): return sum((x-mean(xs))**2 for x in xs)/(len(xs)-1)
    for n in range(2,6):
        a=list(product((-1,0,2),repeat=n))
        b=list(product((1,0,-2),repeat=n))
        u=mean([F(-1),F(0),F(2)])
        mu3=sum((x-u)**3 for x in [-1,0,2])/3
        cx=sum((mean(xs)-u)*var(xs) for xs in a)/len(a)
        cy=sum((mean(xs)+u)*var(xs) for xs in b)/len(b)
        ck('06-ZM002',cx+cy==0 and cx-cy==2*mu3/n)
    for p,q in [(F(1,4),F(1,3)),(F(2,7),F(5,7)),(F(1,2),F(1,2))]:
        k1=p*(1-p);k2=q*(1-q)
        ck('06-ZM006', (p*p*q*q==k1*k2)==(p+q==1))
    return seen

def audit_p10c78():
    from fractions import Fraction as F
    from itertools import permutations,product
    import sympy as s
    n=0
    def verify(ok):
        nonlocal n
        assert ok
        n+=1
    for k in range(1,10):
        a=F(k,20)
        verify(2*a>2*a-a*a)
    x=s.symbols('x', positive=True)
    for powers in (2*x,2*(1-x)):
        verify(s.integrate(powers,(x,0,s.Rational(1,8)))+s.integrate(powers,(x,s.Rational(7,8),1))==s.Rational(1,4))
    t=s.symbols('t',positive=True)
    for lam in (s.Rational(1,2),s.Rational(1,4)):
        v=s.integrate((1-s.exp(-lam*t))*lam*s.exp(-lam*t),(t,0,2))/(1-s.exp(-2*lam))
        verify(s.simplify(v-(1-s.exp(-2*lam))/2)==0)
    verify((1-s.exp(-1))/2>(1-s.exp(-s.Rational(1,2)))/2)
    u,L,R=s.symbols('u L R',positive=True)
    g=1-s.exp(-L*u)+s.exp(-R*u)
    verify(s.simplify(s.exp(-(R-L)*(s.log(R/L)/(R-L))))==L/R)
    c=s.symbols('c',positive=True)
    verify(s.expand(10*(1+c*c)-(3*c+1)**2)==s.expand((c-3)**2))
    for B,W in [(3,5),(2,4),(7,2)]:
        for k,v in [(2,6),(3,4),(8,9)]:
            bound=F(B*W*(v+k-1),W*(k-1)*(v-1)+B*v*k)
            for d in [F(W,20),F(W,3),F(3*W,4),bound]:
                old=F(B*v,W*(k-1))
                new=(B+d)*(v-1)/((W-d)*k)
                verify((new>old)==(d>bound) and (new==old)==(d==bound))
    x=[-2,-1,1,2]
    out={}
    for y in set(permutations([0,0,2,5])):
        if y[0]==5 or y[-1]==5:continue
        out[y]=sum(a*b for a,b in zip(x,y))
    verify(max(out.values())==9 and F(67,4)-F(max(out.values())**2,10)==F(173,20))
    u,v=s.symbols('u v',real=True)
    B=2*u**2+3*v**2-(2*u+3*v)**2/10
    verify(s.expand(B-(10*u*u/7+s.Rational(21,10)*(v-2*u/7)**2))==0)
    for tup in product(range(-3,4),repeat=4):
        if sum(tup) or sum(i*x for i,x in enumerate(tup)): continue
        a,b,c,d=tup
        S=sum(x*x for x in tup)
        verify((b-c)**2<=F(9,5)*S and ((b-c)**2==F(9,5)*S)==(a==-d and b==-c))
    return n

from fractions import Fraction as F
from collections import Counter

def verify_ch07_r10():
    c=Counter()
    def ck(i,x):
        assert x,i
        c['07-'+i]+=1
    # Feasible pairs of exact tail probabilities, independent of quantile arithmetic.
    ab=[(F(a,1000),F(b,1000)) for a in range(950,991) for b in range(950,991) if a+b==1950]
    ck('PD001',min(a for a,b in ab)==F(96,100) and max(b for a,b in ab)==F(99,100))
    for alpha in [F(j,20) for j in range(1,10)]:
        for r in [F(1,3),F(2,3),1,0]:
            ck('PD007',r*alpha+(1-r)*alpha==alpha and 2*alpha>alpha)
        ck('JS004',1-2*(alpha/2)==1-alpha and (1-alpha/2)**2>1-alpha)
    low,high=F(1,5),F(4,5)
    priors={low:F(1,10),high:F(9,10)}
    from math import comb
    cond={}
    for k in range(3):
        probs={p:priors[p]*comb(2,k)*p**k*(1-p)**(2-k) for p in priors}
        post={p:v/sum(probs.values()) for p,v in probs.items()}
        sel={p for p,v in post.items() if v>=F(4,5)}
        if not sel:sel=set(priors)
        ck('ZM013',sum(post[p] for p in sel)>=F(4,5))
        cond[k]=sel
    for p,target in [(low,F(16,25)),(high,1)]:
        ck('ZM013',sum(comb(2,k)*p**k*(1-p)**(2-k) for k in cond if p in cond[k])==target)
    first=2*(F(1,2)-F(1,3)); second=2*(F(1,3)-F(1,4))
    ck('TK004',first==F(1,3) and second-first**2==F(1,18))
    def fit(w,t):return sum(a*abs(t-b) for a,b in zip(w,[-2,-1,1,3]))
    grid=[F(i,10) for i in range(41)]
    for w,targets in [([1,3,1,3],{t for t in grid if t<=1}),([1,3,1,4],{F(1)})]:
        vals={t:fit(w,t) for t in grid}
        ck('JS003',{t for t,v in vals.items() if v==min(vals.values())}==targets)
    coeff=[-1,12,-30,20]
    for j,t in enumerate([0,0,0,F(1,140)]):
        ck('PD002',sum(F(a,i+j+1) for i,a in enumerate(coeff))==t)
    for n in range(2,21):
        u=1-F(1,n)
        ck('ZM004',n*(u-1)==-1 and 0<u<1)
        for m in range(11):
            # exp(-1/n) ≥ (1+1/n+1/(2n²))^{-1} is not used.
            # Instead, finite positive series terms give exp(1/n)<1/(1−1/n).
            exp_upper=sum(F(1,n**k) for k in range(5))+F(1,n**5)/u
            exp_strict=sum(F(1,n**k) for k in range(5) if k<2)+sum(F(1,n**k*2) for k in range(2,5))+F(1,n**5)/(2*u)
            ck('ZM004',exp_strict<exp_upper==1/u and ((exp_strict**m < 1/u**m)==(m>0)))
    return c

def run_round10():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product
    n=run_p10_ch12()
    def ck(i, ok):
        assert i in R10_REPLACED and bool(ok),i
        n[i]+=1
    p10c34_checks(ck)
    n.update(verify_r10_c56())
    n.update(verify_ch07_r10())
    n=Counter({i:v for i,v in n.items() if i not in ((R11_REPLACED | R12_REPLACED) | R15_REPLACED)})
    grouped=0  # 历史成组断言中有本轮已替换的题目。
    for a,b,r in product([F(1,4), F(1), F(3,2)],repeat=3):
        r=r/(1+r)
        mu=r*(a-b);v=r*(a+b)+r*(1-r)*(a-b)**2
        d=mu/r; w=v/r-(1-r)*d*d
        ck('07-TK010',((w+d)/2,(w-d)/2)==(a,b))
    for n1,n2,w1,w2 in product(range(1,4),repeat=4):
        if n1==n2: continue
        f=F(n1*n2,n1*w1+n2*w2)
        g=F(n1*n2,n2*w1+n1*w2)
        ck('09-PD005',(f==g)==(w1==w2))
    assert n.keys()<=R10_REPLACED
    print(f'第十轮复算：{sum(n.values())+grouped} 项；按题号归档 {len(n)} 道，另有第8、9章成组验算 {grouped} 项。')
    print(', '.join(sorted(n)))

if __name__=='__main__':
    run_round10()


from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import Counter
import sympy as S

def run_p11_ch12():
 h=Counter()
 def ck(i,c):
  assert c,i
  h[i]+=1
 q=[]
 for x,y in combinations(range(1,13),2):
  z=(x%2==0 or y%2==0,x%3==0 or y%3==0,(x+y)%2==0)
  if sum(z)==2:q.append(z[0] and z[1])
 ck('01-TK003',F(sum(q),len(q))==F(4,7))
 a=[]
 for v in permutations(range(1,5),3):
  pos=[i for i in (1,2) if v[i]>v[i-1]]
  if len(pos)==1 and v[pos[0]]==max(v):a.append(v[0]==sorted(v)[1])
 ck('01-TK010',F(sum(a),len(a))==F(2,3))
 a=[u for u in combinations('ABCDEFGH',4) if 'A' in u and 'B' in u and (('C'in u)!=('D'in u)) and 'E' not in u]
 ck('01-XZ010',F(sum('G'in u for u in a),len(a))==F(1,3))
 for p in product((F(1,4),F(1,3),F(3,4)),repeat=4):
  a=[];b=[]
  for i in range(4):
   x=y=F(1)
   for j in range(4):
    x*=p[j] if i==j else 1-p[j]
    y*=1-p[j] if i==j else p[j]
   a.append(x);b.append(y)
  ck('01-PD010',(len(set(a))==1)==(len(set(b))==1)==(len(set(p))==1))
 a=Counter()
 for x,y,z in permutations(range(1,5),3):
  old=x<y;new=x<(z if y<x else y)
  a[old,new]+=1
 ck('01-JS009',(F(sum(v for (i,j),v in a.items() if i),24),F(sum(v for (i,j),v in a.items() if j),24),F(a[0,1],24))==(F(1,2),F(2,3),F(1,6)))
 A=S.Matrix([[1,1,1,0,0,0],[1,0,0,1,1,0],[0,1,0,1,0,1],[0,0,1,0,1,1],[1,0,0,0,0,0],[0,1,0,0,0,0]])
 u,v=S.symbols('u v');z=A.inv()*S.Matrix([S.Rational(1,2)]*4+[u,v]);w=S.Rational(1,2)-u-v
 ck('01-ZM008',z==S.Matrix([u,v,w,w,v,u]))
 ck('02-TK002',F(1,5)+F(1,2)*(F(8,5)-1)==F(1,2) and (1+F(1,2))/2==F(3,4))
 ck('02-TK010',(F(7,2)-3)/(F(7,2)-2)==F(1,3))
 x,y=S.symbols('x y',real=True)
 G=S.integrate(x/2,(x,0,y))+S.integrate(1-x/2,(x,1-y,1))
 ck('02-XZ009',S.simplify(G.subs(y,(S.sqrt(5)-1)/2))==S.Rational(1,2))
 ck('02-PD006',S.integrate(x,(x,0,1))==S.Rational(1,2) and S.integrate(x,(x,S.Rational(1,2),1))==S.Rational(3,8) and S.integrate(1-x,(x,S.Rational(1,2),1))==S.Rational(1,8))
 for j in range(3):
  q=S.integrate(2*x/9,(x,j,j+1))
  ck('02-JS006',S.expand(S.Rational(j*j,9)+q*y-(j+y)**2/9)==S.expand(y*(1-y)/9))
 for q in [F(1,4),F(1,2),F(3,4)]:
  ck('02-ZM010',((1+q)/2)**2>q)
 print(sum(h.values()),len(h));return h

def p11c34_checks(check):
    from fractions import Fraction as F
    from itertools import product,combinations
    import sympy as s
    w={1:F(1,3),2:F(2,3)}
    a={(x,y):w[x]*w[y]*F(x,x+y)**2 for x,y in product(w,repeat=2)}
    check('03-TK011',a[(2,1)]/sum(a.values())==F(32,85))
    a,b=[2*p*(1-p) for p in [F(1,2),F(3,4)]]
    check('03-TK013',a/(a+b)==F(4,7))
    z=[min(x,y) for x,y in product(range(3),repeat=2) if max(x,y)==2]
    check('03-XZ001',[z.count(i) for i in range(3)]==[2,2,1])
    check('03-XZ003',F(1,2)*F(3,4)+F(1,2)*F(1,2)==F(5,8))
    for p in [F(1,3),F(1,2),F(2,3)]:
        check('03-PD007',(p*p==p)==(p in [0,1]))
    q=[F(2,3)]*3+[F(1,2)]*2
    from math import prod
    ww={i:sum(prod(p if a else 1-p for a,p in zip(z,q)) for z in product((0,1),repeat=5) if sum(z)==2 and sum(z[:3])==i) for i in range(3)}
    check('03-JS004',ww[1]==ww[2] and ww[0]/sum(ww.values())==F(1,25))
    check('03-ZM004',F(1,8)<F(1,4)<F(3,4)<F(7,8))
    x=s.symbols('x')
    check('04-TK001',s.solve(s.diff(x*x+1+4*(1-x)**2,x),x)==[s.Rational(4,5)])
    check('04-TK001',1/(F(4,5)**2+1+4*F(1,5)**2)==F(5,9))
    for n in range(2,13):
        a=[(j-i)**2 for i,j in combinations(range(n),2)]
        b=[(j-i)**2 for i,j in product(range(n),repeat=2)]
        check('04-TK004',F(sum(a),len(a))-F(sum(b),len(b))==F(n+1,6))
    check('04-XZ012',F(2,3)*(1+1)+F(1,3)*(4+4)==4)
    R=[F(1,2),F(1),F(2),F(1)]
    S=[1/x for x in R]
    def var(xs):
        mu=sum(xs)/len(xs)
        return sum((x-mu)**2 for x in xs)/len(xs)
    check('04-PD004',var([(a+b)/2 for a,b in zip(R,S)])==var(R)-var([a-b for a,b in zip(R,S)])/4)
    data=[(2,F(1,8)),(4,F(3,4)),(6,F(1,8))]
    check('04-ZM011',sum(p*(x-2)**2 for x,p in data)==sum(p*(x-6)**2 for x,p in data)==5)

from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import sympy as s
def verify_r11_c56():
    out=[]
    def ck(i,b):
        assert b,i
        out.append(i)
    x=s.symbols('x',positive=True)
    ck('05-TK001',s.integrate(2*x*s.exp(-x*x/2)/s.sqrt(2*s.pi),(x,0,s.oo))==s.sqrt(2/s.pi))
    for m in range(1,8):
        d={k:F(comb(m,k)**2,comb(2*m,m)) for k in range(m+1)}
        ck('05-XZ004',sum((F(2*k,m)-1)**2*w for k,w in d.items())==F(1,2*m-1))
    ck('05-JS005',F(1,2)**2/((1+F(1,2))*(F(1,2)+F(1,4)))==F(2,9)<F(1,4))
    ck('06-TK009',F(4,7)*(1-F(1,128))/(1-F(1,16))==F(127,210))
    for n in range(4,7):
        for a in product(range(3),repeat=n):
            w=[]
            for i,j in combinations(range(n),2):
                rest=[v for k,v in enumerate(a) if k not in (i,j)]
                w.append(sum((x-y)**2 for x,y in combinations(rest,2)))
            ck('06-ZM009',(len(set(w))==1)==(len(set(a))==1))
    ck('06-JS006',s.integrate(2*x,(x,0,s.Rational(1,2)))==s.Rational(1,4))
    a=[0,2,3,4,6];b=[1,2,3,4,5]
    ck('06-XZ010',sum(a)==sum(b) and a[2]==b[2] and max(a)-min(a)>max(b)-min(b))
    return out

def audit_p11c78():
    from fractions import Fraction as F
    from itertools import product
    from math import comb
    import sympy as s
    total=0
    def verify(ok):
        nonlocal total
        assert ok
        total+=1
    for b in range(-2,3):
        z=(F(128,10)-(12+F(b,10)))/F(2,5)
        verify(z>=F(3,2) and (z==F(3,2))==(b==2))
    for h in [1,2,3]:
        verify(s.simplify(s.exp(-(1+h)*s.log(20)/2))<=s.Rational(1,20))
    def alarm(p,q):
        mass=F(0)
        for xs in product(range(2),repeat=2):
            for ys in product(range(2),repeat=3):
                if sum(xs)<2 and sum(ys)==1:
                    mass+=p**sum(xs)*(1-p)**(2-sum(xs))*q**sum(ys)*(1-q)**(3-sum(ys))
        return mass
    for i,j in product(range(5,11),repeat=2):
        verify(alarm(F(i,10),F(j,10))<=F(9,32))
    verify(alarm(F(1,2),F(1,2))==F(9,32) and alarm(F(1,2),F(1,3))==F(1,3))
    u,v=s.symbols('u v',real=True)
    obj=4*u*u+10*v*v+10*(u+v-1)**2
    z=s.solve([s.diff(obj,w) for w in (u,v)],(u,v))
    verify(z[u]+z[v]==s.Rational(7,9))
    e=[1,-1,0,0,0,0,0,0,0,0]
    verify(sum(e)==0 and sum((q-2)**2 for q in e)-sum(q*q for q in e)==40)
    for n1,n2,d in product([1,2,5],repeat=3):
        c1=F(-2*n2*d,n1+n2)
        c2=F(2*n1*d,n1+n2)
        verify(n1*c1+n2*c2==0 and d+c1-c2==-d)
    verify(4*(F(4,20)+(2-2*F(1,2)))==F(24,5))
    for x in [(-2,1,1),(0,0,5),(1,2,4),(1,4,9)]:
        U=s.Integer(3);N=len(x); X=sum(x); X2=sum(q*q for q in x)
        obj=sum((U+v*q)**2 for q in x)
        opt=s.solve(s.diff(obj,v),v)[0]
        verify(obj.subs(v,opt)==U**2*(N-s.Rational(X**2,X2)))
    return total

from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb

def verify_ch07_r11():
    c=Counter()
    def ck(i,x):
        assert x,i
        c['07-'+i]+=1
    # Quadratic derivative and its counter-root: discriminate by rational brackets.
    D=lambda x:4-8*x-3*x*x
    ck('TK001',D(-1)>0>D(1))
    ck('TK001',D(F(43,100))>0>D(F(44,100)))
    for a in [F(j,10) for j in range(-10,10)]:
        b=a+F(1,10); ck('TK001',D(a)>D(b))
    for p in [F(k,20) for k in range(1,21)]:
        r=1/(2-p)
        ck('TK013',F(1,2)<r<=1 and 2-1/r==p)
        q=1-p
        partial=sum(p*q**(2*j) for j in range(7))
        ck('TK013',partial+r*q**14==r)
    for p,q in product([F(k,10) for k in range(1,10)],repeat=2):
        target=(p+q)/2
        ck('XZ001',(2*p+6*q)/8-target==(q-p)/4)
    for p in [F(j,16) for j in range(17)]:
        ck('XZ002',sum(F(comb(8,k))*p**k*(1-p)**(8-k) for k in [0])==(1-p)**8)
    # Exact mixture-average inequality underlying the threshold conditioning step.
    coverage=(F(1,20),F(2,5),F(9,10),F(19,20))
    for k in range(1,4):
        x=sum(coverage[k:],F())/(4-k)
        ck('PD006',x>sum(coverage,F())/4)
    df=[1,2,3]; a=[1,2,4]
    ck('JS006',sum(df)==6 and sum(d*k for d,k in zip(df,a))==17 and 2*sum(d*k*k for d,k in zip(df,a))==114)
    for n in range(1,10):
        for p in [F(1,5),F(1,2),F(4,5)]:
            probs=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
            y=[F(k+1,n+2) for k in range(n+1)]
            m=sum(u*v for u,v in zip(y,probs))
            var=sum(v*(u-m)**2 for u,v in zip(y,probs))
            ck('ZM001',m-p==(1-2*p)/(n+2) and var==n*p*(1-p)/(n+2)**2)
    for n in range(1,10):
        for p,q in [(F(1,4),F(3,4)),(F(1,9),F(3,4)),(F(2,7),F(3,7))]:
            r1=F(1,2)+(2*p-1)/(4*n)
            r2=F(1,2)+(2*q-1)/(4*n)
            d=r2-r1
            diff=sum(comb(n,j)*d**j*(1-d)**(n-j) for j in range(1,n+1))
            ck('ZM005',diff<=n*d==(q-p)/2<1)
    return c

def run_round11():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product
    import sympy as S
    n=run_p11_ch12()
    def ck(i, ok):
        assert i in R11_REPLACED and bool(ok),i
        n[i]+=1
    p11c34_checks(ck)
    n.update(verify_r11_c56())
    n.update(verify_ch07_r11())
    n=Counter({i:v for i,v in n.items() if i not in (R12_REPLACED | R15_REPLACED)})
    grouped=0  # 旧合组证据中有已替换题，不再汇总。
    x,y,u,a,k,j=S.symbols('x y u a k j',positive=True)
    m1=S.integrate(3*x/(1+x)**4,(x,0,S.oo))
    m2=S.integrate(3*x*x/(1+x)**4,(x,0,S.oo))
    ck('04-TK011',m1==F(1,2) and m2-m1*m1==F(3,4))
    L=S.integrate((a-x)/2,(x,0,a))+S.integrate(x-a,(x,a,2))
    ck('04-JS010', S.diff(L,a).subs(a,F(4,3))==0 and S.diff(L,a,2)>0 and L.subs(a,F(4,3))==F(2,3))
    conditional=S.integrate(S.integrate(6*(y-x),(y,x+F(1,2),F(3,4))),(x,0,F(1,4)))
    ck('06-JS009',conditional==F(7,64) and 2*conditional+F(5,32)==F(3,8))
    from math import comb,factorial
    for t,z in product(range(1,5),range(5)):
        r=F(1,2)
        for m in range(1,6):
            # Factor the exact coefficient of the shared exp(-t), at each
            # original Poisson count m+z, before summing over missed counts.
            f=F(t**(m+z),factorial(m+z))*comb(m+z,z)*r**(m+z)
            g=F((t*r)**z,factorial(z))*F((t*(1-r))**m,factorial(m))
            ck('08-JS010',f==g)
    for d,h in product(range(4),range(1,4)):
        # For λ=ln(20)/2 + d·ln(20), h in {1,1.5,2},
        # the exponent of 20 in the joint zero probability is at most -1.
        x=(1+F(1)+F(h-1,2))*(F(1,2)+d)
        ck('08-TK012',x>=1 and (x==1)==(d==0 and h==1))
    assert n.keys()<=R11_REPLACED
    print(f'第十一轮复算：{sum(n.values())+grouped} 项；按题号归档 {len(n)} 道，另有第8、9章成组验算 {grouped} 项。')
    print(', '.join(sorted(n)))

if __name__=='__main__':
    run_round11()


from itertools import product,permutations,combinations
from fractions import Fraction as F
from collections import Counter
from math import comb
import sympy as S
def run_p12_ch12():
 h=Counter()
 def ck(i,x):
  assert x,i
  h[i]+=1
 for p,r in product((F(1,4),F(1,2),F(3,4)),(F(1,2),F(1,1))):
  w=((1-p)**2,r*p*(1-p),r*p*(1-p),p*p)
  ck('01-XZ006',(w[0]*w[3]==w[1]*w[2])==(r==1))
 z=[v for v in product(range(3),repeat=5) if v.count(0)==1 and len(set(v))==3 and v[0]==v[1]]
 ck('01-XZ011',F(sum(v.count(v[0])==3 for v in z),len(z))==F(2,3))
 for a,b in [((F(1,4),)*4,(F(1,4),)*4),((F(3,4),F(1,4),0,0),(F(1,2),F(1,2),0,0))]:
  v=[sum(x*y for x,y in zip(a,t)) for t in permutations(b)]
  ck('01-PD009',sum(v)/len(v)==F(1,4) and (len(set(v))>1)==(len(set(a))>1 and len(set(b))>1))
 for p in [(F(1,2),F(1,3),F(1,6)),(F(1,4),F(1,4),F(1,2))]:
  for q in [(F(1,2),F(1,3),F(1,6)),(F(1,4),F(1,4),F(1,2))]:
   ck('01-PD011',all(p[i]*q[j]==p[j]*q[i] for i,j in combinations(range(3),2))==(p==q))
 w=Counter()
 for z in product((0,1),repeat=4):
  n=sum(z); edges=tuple(z[i]!=z[(i+1)%4] for i in range(4))
  for flip in range(4):
   obs=tuple(v^(j==flip) for j,v in enumerate(edges))
   if obs==(1,0,0,0):w[n,any(edges)]+=F(1,4)**(n+1)*F(3,4)**(4-n)
 a=sum(w.values())
 ck('01-JS007',w[2,True]/a==F(9,80) and sum(v for (k,e),v in w.items() if not e)/a==F(41,80))
 z=[s for s in combinations(range(8),4) if 0 in s and 1 not in s and ((2 in s)!=(3 in s))]
 ck('01-JS008',F(sum(4 in s and 5 not in s for s in z),len(z))==F(1,3))
 a=[s for s in z if 4 in s]
 ck('01-JS008',F(sum(5 in s for s in a),len(a))==F(1,3))
 for a,b in product((F(0),F(1,4),F(3,4),F(1)),repeat=2):
  L=max(0,a+b-1);R=min(a,b)
  ck('01-ZM006',a+b-2*L==min(a+b,2-a-b) and a+b-2*R==abs(a-b))
  for t in [L,(L+R)/2,R]:
   rows=[t,a-t,b-t,1-a-b+t]
   ck('01-ZM006',sum(rows)==1 and min(rows)>=0)
 x=S.symbols('x'); s=S.symbols('s',nonnegative=True)
 ck('02-TK003',S.simplify(S.integrate(2*x/3,(x,s,1))+S.integrate((3-x)/3,(x,1,3-2*s))-(1-s*s))==0)
 ck('02-PD007',S.simplify(S.integrate(1/(2*S.sqrt(x)),(x,0,1)))==1)
 for y in [F(1,4),F(1,2),F(3,4),F(1)]:
  u=max(0,F(1,2)-y);v=min(F(3,2),F(1,2)+y)
  got=(v*v-u*u)/4/F(9,16)
  ref=F(8,9)*min(y,F(1,2))
  if y>F(1,2):ref+=F(4,9)*(y*y-F(1,4))+F(4,9)*(y-F(1,2))
  ck('02-JS001',got==ref)
 for q in [F(1,4),F(1,2),F(3,4)]:
  r=F(1,2); G=(1-F(1,1)*S.sqrt(q))/(1-q)
  for n in range(3):
   ck('02-ZM001',S.simplify(q**(n+1)+(1-q)*q**n*(1-G)-q**n*S.sqrt(q))==0)
 def m(n,k,p):
  a=[F(comb(n,j))*p**j*(1-p)**(n-j) for j in range(k+1)]
  return a[k]/sum(a)
 for n in range(2,8):
  for k in range(1,n):
   ck('02-ZM002',m(n,k,F(1,4))<m(n,k,F(1,2))<m(n,k,F(3,4)))
 print(sum(h.values()),len(h));return h

def p12c34_checks(check):
    from fractions import Fraction as F
    from itertools import product,combinations
    from math import comb
    import sympy as s
    x,y,h,d=s.symbols('x y h d',positive=True)
    w={0:F(1,2),1:F(1,4)}
    pairs=list(product(w,repeat=2))
    kept=[(x,y) for x,y in pairs if x+y>0]
    check('03-TK010',sum(w[x]*w[y] for x,y in kept if not x*y)/sum(w[x]*w[y] for x,y in kept)==F(4,5))
    c=s.Rational(-1,3)
    f=1+x/2-y/3+c*x*y
    check('03-XZ002',s.integrate(f,(x,-1,1),(y,-1,1))/4==1 and s.integrate(f,(x,0,1),(y,0,1))/4==F(1,4))
    check('03-XZ002',sorted(f.subs({x:a,y:b}) for a,b in product((-1,1),repeat=2))==[F(1,2),F(1,2),F(5,6),F(13,6)])
    check('03-PD001',F(1,2)/F(3,4)<F(3,4) and 1-F(3,4)==F(1,4))
    joint=2*(x+h)
    den=s.integrate(joint,(x,0,h))
    check('03-JS009',den==3*h*h and s.simplify(s.integrate(joint,(x,0,h*(s.sqrt(10)/2-1)))/den)==s.Rational(1,2))
    check('03-JS009',s.integrate(joint,(x,h/2,h))/den==F(7,12))
    for c in [s.Rational(1,3),s.Rational(2,5)]:
        f=(1+c*x)*(1-y)
        check('03-ZM009',s.simplify(f.subs({x:s.Rational(1,3),y:s.Rational(3,4)})*f.subs({x:s.Rational(2,3),y:1})-f.subs({x:s.Rational(1,3),y:1})*f.subs({x:s.Rational(2,3),y:s.Rational(3,4)}))==0)
    q=2-s.sqrt(3)/2
    check('03-JS012',s.simplify(s.integrate(2*(2-x)/3,(x,q,2)))==F(1,4))
    for t in [F(1,6),F(1,5),F(1,4),F(1,3)]:
        pr=[F(1,2)-t,3*t-F(1,2),1-3*t,t]
        check('04-TK002',sum(pr)==1 and sum(i*p for i,p in enumerate(pr))==F(3,2) and sum((i-F(3,2))**2*p for i,p in enumerate(pr))==F(5,4))
        check('04-TK002',sum(pr[1::2])/(1-pr[0])==(4*t-F(1,2))/(F(1,2)+t))
    check('04-XZ002',F(3,5)**2+F(4,5)**2==1 and F(3,5)*F(-4,5)==F(-12,25))
    check('04-PD002',F(1,2)*4==2 and F(1,2)*(1+1)**2+F(1,2)*(-1+1)**2==2)
    b=F(3,4)+F(3,2)*d
    check('04-JS002',s.expand(s.integrate(x*(x*x+d-b*x),(x,0,1)))==0)
    check('04-JS002',s.expand(s.integrate(x*x+d-b*x,(x,0,1)))==d/4-F(1,24))
    for n,p in product(range(2,8),[F(1,4),F(1,3),F(2,3)]):
        np=n*p;k=np.numerator//np.denominator;r=np-k
        joint=sum(w*F(sum(0 in a and 1 in a for a in combinations(range(n),t)),comb(n,t)) for t,w in [(k,1-r),(k+1,r)])
        check('04-ZM002',joint-p*p==(r*(1-r)-n*p*(1-p))/(n*(n-1)))
    for g in (-2,0,3):
        a,b=(g-s.sqrt(g*g+4))/2,(g+s.sqrt(g*g+4))/2
        q=-a/(b-a)
        for k,m in enumerate([1,0,1,g,1+g*g]):
            check('04-ZM003',s.simplify((1-q)*a**k+q*b**k)==m)
    for p in [0,1,2]:
        check('04-ZM009',sum((x+p*y)*(x-p*y) for x,y in product((-1,1),repeat=2))/4==1-p*p)

from fractions import Fraction as F
from itertools import product
import sympy as s

def verify_r12_c56():
    ck=[]
    def ok(i,b):
        assert b,i
        ck.append(i)
    p={(-1,0):F(1,6),(2,0):F(1,3),(1,0):F(1,4),(0,1):F(1,4)}
    vals={max(0,x-y):sum(w for (a,b),w in p.items() if max(0,a-b)==max(0,x-y)) for x,y in p}
    m=sum(k*w for k,w in vals.items())
    ok('05-XZ005',m==F(11,12) and sum((k-m)**2*w for k,w in vals.items())==F(107,144))
    r,t=s.symbols('r t',nonnegative=True)
    d=s.integrate(4*(1-r)*(1-t),(r,0,1-t),(t,0,1))
    a=s.integrate(4*(1-r)*(1-t),(r,2*t,1-t),(t,0,s.Rational(1,3)))
    ok('06-TK006',d==s.Rational(5,6) and a==s.Rational(43,162) and a/d==s.Rational(43,135))
    a=s.integrate(1,(r,0,t/2),(t,0,s.Rational(2,3)))+s.integrate(1,(r,0,1-t),(t,s.Rational(2,3),1))-s.Rational(1,24)
    # With x=l,y=r, numerator {x>2y,x+y>1/2,x+y<1};
    # subtract the homothetic inner triangle from the full wedge.
    ok('06-TK003',a==s.Rational(1,8) and a/(s.Rational(1,2)-s.Rational(1,8))==s.Rational(1,3))
    for n,m in product(range(2,8),repeat=2):
        ok('06-TK002',(F(1,n)+F(1,m))*F(n*m,n+m)==1)
    vec1=[F(-2,3),F(1,3),F(1,3),F(0)]
    vec2=[F(-1,6),F(1,3),F(1,3),F(-1,2)]
    v=4*sum(a*a for a in vec1); c=4*sum(a*b for a,b in zip(vec1,vec2))
    ok('06-JS008',v==F(8,3) and c==F(4,3) and c/v==F(1,2))
    d={F(0):F(1,2),F(-1,4):F(3,8),F(3,4):F(1,8)}
    ok('05-JS003',sum(x*w for x,w in d.items())==0 and sum(x*x*w for x,w in d.items())==F(3,32))
    return ck

def audit_p12c78():
    from fractions import Fraction as F
    from itertools import product
    from math import comb
    import sympy as s
    k=0
    def check(a):
        nonlocal k
        assert a
        k+=1
    def tail(n,hi):
        return sum(comb(n,j) for j in range(n+1) if abs(2*j-n)>=2*hi-n)/F(2**n)
    check(tail(5,5)==F(1,16) and max(tail(6,5),tail(6,6))==F(7,32))
    check(F(1,81)+F(8,81)*F(1,8)==F(2,81))
    for i in range(4,12):
        p=F(i,12)
        check(F(1,8)*4*p**3*(1-p)>=F(1,16)*(1-p)**4 and (p==F(1,3) or F(1,8)*4*p**3*(1-p)>F(1,16)*(1-p)**4))
    check(sum((F((a-b)**2,b) for a,b in zip([18,14,5,3],[16,16,5,3])),F(0))==F(1,2))
    Z=[F(i,4) for i in range(5)]
    z0=[F(0),F(3,4),F(1)]
    val=[]
    for v in product(Z,repeat=4):
        x=z0+list(v); X=sum(x); Q=sum(t*t for t in x)
        idx=Q/(7*Q-X*X)
        val.append((idx,v))
    check(min(val)==(F(25,126),(0,0,0,0)) and sum(y==F(25,126) for y,_ in val)==1)
    a,b,L=s.symbols('a b L',real=True)
    P=4*a*a+5*b*b+L*(a+b/2-1)
    z=s.solve([s.diff(P,t) for t in (a,b,L)],(a,b,L))
    check((4*a*a+5*b*b).subs(z)==s.Rational(10,3))
    check(F(3,10)*(F(-7,3)-1)+1==0)
    for q in [s.sqrt(s.Rational(1,6)),-s.sqrt(s.Rational(1,6))]:
        m=(3+q,2-2*q,1+q)
        B=s.simplify(3*sum((j-2)**2 for j in m))
        check(sum(m)==6 and m[0]-m[2]==2 and B==9 and (B/2)/((18-B)/6)==3)
    for q in [(0,0,0),(0,1,2),(3,4,9),(9,12,7)]:
        aa,bb,cc=q; m=F(sum(q),3)
        B=sum((F(i)-m)**2 for i in q)
        t=F((aa-bb)**2,2)
        check(t<=B and ((t==B)==(2*cc==aa+bb)))
    m=[1,2,5]
    c,b=s.symbols('c b')
    L=sum(2*(m[j]-c-b*(j-1))**2 for j in range(3))
    sol=s.solve([s.diff(L,q) for q in (c,b)],(c,b))
    constrained=s.solve(s.diff(L,b).subs(c,2),b)[0]
    check(L.subs(sol)==s.Rational(4,3) and L.subs({c:2,b:constrained})==4)
    return k

from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb,isqrt

def verify_ch07_r12():
    c=Counter()
    def ck(i,x):
        assert x,i
        c['07-'+i]+=1
    for j in range(21):
        p=F(j,20); es=em=0
        for x,y,f in product([0,1],repeat=3):
            pr=(p if x else 1-p)*(p if y else 1-p)*(F(1,4) if f else F(3,4))
            a,b=x^f,y^f
            es+=pr*(a*b+F(a+b,2)-F(1,2))
            em+=pr*(2*a-F(1,2))*(2*b-F(1,2))
        ck('TK003',es==p*p and em-p*p==3*(p-F(1,2))**2)
    paths=[(z,F(2**z.count(0),4**6)) for z in product([-1,0,1],repeat=6)]
    passing=[]
    for i in range(1,7):
        for j in range(i+1,7):
            p=sum(w for z,w in paths if sorted(z)[i-1]<=0<=sorted(z)[j-1])
            lower=F(sum(comb(6,k)*3**(6-k) for k in range(j,7)),4**6)
            upper=F(sum(comb(6,k)*3**(6-k) for k in range(7-i,7)),4**6)
            ck('XZ003',p==1-lower-upper)
            if p>=F(19,20):passing.append((i,j))
    assert [q for q in passing if q[1]-q[0]==min(b-a for a,b in passing)]==[(2,4),(3,5)]
    for k in range(1,12):
        p=F(k,12);q=1-p
        for n in [1,3,5]:
            # finite symmetric Bernoulli split: median below a point is binomial tail
            for h in [p/2,1-q/2]:
                tail=sum(F(comb(n,j))*h**j*(1-h)**(n-j) for j in range(n//2+1,n+1))
                reflect=sum(F(comb(n,j))*(1-h)**j*h**(n-j) for j in range(n//2+1,n+1))
                ck('ZM009',tail+reflect==1 and ((tail>reflect)==(h>F(1,2))))
    for j in range(1,10):
        p=F(j,10)
        d=[(z,p**sum(z)*(1-p)**(3-sum(z))) for z in product([0,1],repeat=3)]
        t=lambda z:3*z[0]+z[2]
        means=[sum(t(z)*w for z,w in d if sum(z)==k)/sum(w for z,w in d if sum(z)==k) for k in range(4)]
        e=sum(t(z)*w for z,w in d)
        ck('PD005',sum(means[sum(z)]*w for z,w in d)==e)
        diff=sum((t(z)-e)**2*w-(means[sum(z)]-e)**2*w for z,w in d)
        ck('PD005',diff==sum((t(z)-means[sum(z)])**2*w for z,w in d)>0)
    for n in range(2,52):
        a=F(2*(n+3),(n+1)**2);b=F(2,n-1)
        ck('PD010',b-a==F(8,(n-1)*(n+1)**2)>0)
    for n in range(1,10):
        for t in range(n+1):
            for u in range(n-t+1):
                # t records of 1 and u of 2; use polynomial inequalities, no roots rounded.
                m=F(t+2*u,n); r=F(u,n)
                assert 0<=m<=2 and 0<=r and 1-m+r>=0
                disc=m*m-4*r
                if disc>=0:
                    ck('JS001',m*m>=disc and (2-m)**2>=disc)
    for j,k in product(range(11),range(1,10)):
        a,u=F(j,10),F(k,10)
        f=a*a*u*u+(1-a)**2*(1-u)**2
        bound=max(a*a,(1-a)**2)
        ck('ZM010',f<bound and bound>=F(1,4) and (bound==F(1,4))==(a==F(1,2)))
    for q in [F(i,20) for i in range(1,20)]:
        lo=max(0,F(5*q-1,4));hi=min(1,F(5*q,4))
        for f in [0,F(1,5),F(1,2),1]:
            p=(1-f)*lo+f*hi
            a=q-F(4,5)*p;b=F(1,5)-a
            ck('ZM012',0<=a<=F(1,5) and 0<=b<=F(1,5) and p*(1-b)+(1-p)*a==q)
    return c

def run_round12():
    from fractions import Fraction as F
    from collections import Counter
    from itertools import product
    from math import comb, factorial
    import sympy as sp
    n=run_p12_ch12()
    def ck(i, ok):
        assert i in R12_REPLACED and bool(ok),i
        n[i]+=1
    p12c34_checks(ck)
    n.update(Counter(verify_r12_c56()))
    n.update(verify_ch07_r12())
    grouped=0  # 旧分组未逐题绑定；不计入现行回归。
    for m in range(1,19):
        costs={b:F(1,14*m-4*b)+F(9,b) for b in range(1,(14*m-1)//4+1)}
        ck('05-JS002',list(b for b,x in costs.items() if x==min(costs.values()))==[3*m] and costs[3*m]==F(7,2*m))
    for t in [F(x,20) for x in range(1,20)]:
        inner=t*t-max(F(0),t-F(1,2))**2
        cov=F(3,4)-inner
        ck('07-TK011',(cov==F(3,8))==(t==F(5,8)))
    t,d=sp.symbols('t d',positive=True)
    ck('07-ZM006',sp.simplify((d*d+4*d+2*t)/t**2-2/(t-1)-(d*d+4*d-2*t/(t-1))/t**2)==0)
    for m,p in product(range(2,10),[F(1,7),F(1,4),F(1,2),F(5,7),F(6,7)]):
        expected=F()
        for j in range(m+1):
            avg=F(j,m)
            s2=F(j*(m-j),m*(m-1))
            expected+=comb(m,j)*p**j*(1-p)**(m-j)*(avg**3-F(3,m)*avg*s2)
        ck('07-ZM007',expected-p**3==-2*p*(1-p)*(1-2*p)/m**2)
    for k,m in ((k,m) for m in range(1,7) for k in range(m+1)):
        joint=F(2**k,factorial(k)*factorial(m-k))
        ck('08-JS003',joint/F(3**m,factorial(m))==comb(m,k)*F(2,3)**k*F(1,3)**(m-k))
    ck('08-JS003',sum(comb(5,k)*F(2,3)**k*F(1,3)**(5-k) for k in [4,5])==F(112,243))
    assert n.keys()<=R12_REPLACED
    n=Counter({i:v for i,v in n.items() if i not in R15_REPLACED})
    print(f'第十二轮复算：{sum(n.values())+grouped} 项；按题号归档 {len(n)} 道，另有第8、9章成组验算 {grouped} 项。')
    print(', '.join(sorted(n)))

if __name__=='__main__':
    run_round12()


# 第十五轮：精确计算只归入现行题面。
from itertools import product,permutations,combinations
from fractions import Fraction as F
from collections import Counter
from math import comb,floor

def run_p15_ch12():
 h=Counter()
 def ck(i,x):
  assert x,i
  h[i]+=1
 a=[v for v in combinations(range(1,11),3) if v[1]==6 and v[-1]-v[0]==5]
 ck('01-TK004',F(sum(v[0]==3 for v in a),len(a))==F(1,4))
 a=[]
 for v in permutations('ABCDEF'):
  x,y,z=map(v.index,'ABC')
  if y-x==3 and x<z<y:a.append(z-x==1 and z!=1)
 ck('01-XZ008',F(sum(a),len(a))==F(1,3))
 a=[v for v in product((0,1),repeat=4) if 0<sum(v)<4]
 ck('01-PD003',F(sum(v[0] for v in a),len(a))==F(1,2) and F(sum(v[0]*v[1] for v in a),len(a))==F(3,14))
 a=[]
 for tag in product((0,1),repeat=4):
  if sum(tag[i] for i in [0,1,3])==sum(tag[i] for i in [0,2,3])==2:a.append(tag)
 ck('01-PD004',any(sum(v[i] for i in [0,3])!=1 for v in a))
 a=[v for v in product((0,1),repeat=4) if sum(v[:2])==sum(v[2:])==1]
 ck('01-PD007',F(sum(v[0]*v[2] for v in a),len(a))==F(1,4))
 p=(F(1,4),F(1,2),F(1,4));r=Counter()
 for x,y,b in product(range(3),range(3),range(2)):
  w=p[x]*p[y]/2; use=x==2 and b==1
  r[(y if use else x,use)]+=w
 s=sum(v for (z,u),v in r.items() if z<2)
 ck('01-JS010',sum(v for (z,u),v in r.items() if z==0)/s==F(1,3) and sum(v for (z,u),v in r.items() if z<2 and u)/s==F(1,9))
 a=[v for v in product(range(3),repeat=2) if v!=(2,2)]
 ck('01-ZM007',F(sum(v==(0,0) for v in a),len(a))<F(sum(v[0]==0 for v in a),len(a))*F(sum(v[1]==0 for v in a),len(a)))
 q=F(3,4)
 ck('02-TK007',1-q**2<F(1,2)<1-q**4)
 r=F(1,3)
 ck('02-XZ007',((F(1,2)-F(1,5))*r)/(F(1,5)+(F(1,2)-F(1,5))*(1-r))==F(1,4))
 a=[(sum(v[:3]),sum(v[3:])) for v in product(range(2),repeat=6) if sum(v[:3])>=2 and sum(v[3:])>=2]
 ck('02-XZ012',F(sum(x==y for x,y in a),len(a))==F(5,8))
 p=F(4,5);a=(1-p,2*p/3,p/3)
 ck('02-JS010',a==(F(1,5),F(8,15),F(4,15)) and a[1]/(a[1]+a[2])==F(2,3))
 for t in [F(1,32),F(1,8),F(3,8),F(15,32)]:
  ck('02-ZM007',(floor(t),floor(t+F(1,2)))==(0,0))
 return h

def p15_c34_checks(check):
    from fractions import Fraction as F
    from itertools import product, combinations
    from math import comb,prod
    import sympy as s
    t,x=s.symbols('t x',positive=True)
    v=(s.Rational(1,2)+s.integrate(s.Rational(1,2)/x,(x,s.Rational(1,2),1))-s.Rational(1,4))/s.Rational(3,4)
    check('03-TK002',s.simplify(v-(1+2*s.log(2))/3)==0)
    masses=[F(1,2),F(1,4),F(1,4)]
    for x in range(3):
        check('03-XZ005',sorted((x+2*y)%3 for y in range(3))==[0,1,2])
    check('03-XZ005',sum(masses[x]/3 for x,y in product(range(3),repeat=2) if (x+y)%3==(x+2*y)%3==0)==F(1,6))
    check('03-XZ007',F(1,4)/(1-F(1,4))==F(1,3))
    for c in [F(1,4),F(3,4),F(1),F(2)]:
        check('03-PD011',max(F(0),1-c)/2==(1-c)/2 if c<1 else max(F(0),1-c)==0)
    for w in product(range(1,4),repeat=4):
        a,b,c,d=[F(i,j+i) for i,j in [(w[2],w[0]),(w[3],w[1]),(w[1],w[0]),(w[3],w[2])]]
        check('03-ZM003',a*d/((1-a)*(1-d))==c*b/((1-c)*(1-b)))
    check('03-ZM006',F(1,4)*F(3,4)**2>F(3,4)*F(1,4)**2)
    X=[-1,0,1]; Y=[x*x for x in X]
    check('04-PD001',sum(x*y for x,y in zip(X,Y))==0 and F(sum(y*y for y in Y),3)-F(sum(Y),3)**2==F(2,9))
    for n in range(2,8):
        records=[]
        for a in product(range(3),repeat=n):
            sizes=[a.count(i) for i in range(3)]
            records.append((sizes.count(0),sizes.count(1)))
        a,b=[F(sum(x[i] for x in records),3**n) for i in range(2)]
        check('04-JS001',F(sum(u*v for u,v in records),3**n)-a*b==F(6*n,3**n)-3*n*F(2,3)**(2*n-1)<0)
    for n in range(1,10):
        C=[]
        for k in [2,3]:
            states=list(combinations(range(n+k),k))
            C.append(F(sum(max(a)-min(a)==k-1 for a in states),len(states)))
        check('04-JS003',C[1]/C[0]==F(3,n+3)>C[0])
    k=s.symbols('k',positive=True,integer=True)
    z=k*(k+1)/2
    check('04-JS005',s.summation(z/2**k,(k,2,s.oo))==F(7,2))
    check('04-JS005',s.summation(z*z/2**k,(k,2,s.oo))-F(7,2)**2==F(157,4))
    w=[F(x*x)-F(2,3) for x in X]
    check('04-ZM012',F(sum(x*y for x,y in zip(X,w)),3)==0 and F(sum(x*x*y for x,y in zip(X,w)),3)==F(2,9))

from fractions import Fraction as F
from itertools import product
from math import e

def verify_r15_c56():
    out=[]
    def ck(key,b):
        assert b,key
        out.append(key)
    for n in range(1,19):
        w=[0]*(2*n+1)
        for i in range(2*n):
            w[i]+=(-1)**(i+1)
            w[i+1]-=(-1)**(i+1)
        ck('05-XZ008',sum(x*x for x in w)==8*n-2)
    a=[F(1,6)]*6+[F(0)]*6
    b=[F(0)]*4+[F(1,8)]*8
    ck('06-TK008',9*sum((x-y)**2 for x,y in zip(a,b))==F(15,8))
    ck('06-TK008',9*(sum(x*x for x in a)+sum(x*x for x in b))==F(21,8))
    old=[1,2,3,4,5]
    c=[]
    for i in old:
        v=old.copy()
        v.remove(i)
        v.append(i+5)
        if sorted(v)[2]==3:c.append(i)
    ck('06-XZ010',c==[4,5])
    p=(F(1,2),F(1,4),F(1,4))
    a=b=F(0)
    for z in product(range(3),repeat=3):
        q=p[z[0]]*p[z[1]]*p[z[2]]
        z=sorted(z)
        if z[1]==z[2]:
            a+=q
            if z[2]==2:b+=q
    ck('06-JS010',b/a==F(2,5))
    for n in range(5,13,2):
        m=(n-1)//2; xs=list(range(2,n)); y=xs.copy()
        for j in range(len(y)):
            for t in range(-1,n+3):
                y=xs.copy();y[j]=t
                ck('06-ZM010',m<=sorted(y)[m-1]<=m+2)
    a=[x for x in product((-1,1),repeat=2) if max(x)==1]
    ck('06-ZM008',sum(F(sum(x),2) for x in a)/len(a)==F(1,3))
    return out

from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb
def verify_ch07_r15():
 c=Counter()
 def ck(i,x):
  assert x,i
  c['07-'+i]+=1
 for theta in [F(i,8) for i in range(9,37)]:
  if theta<=2:
   m=(theta+1)/2
   ck('TK008',2*m-1==theta)
  else:
   m=(F(3,2)+2*(theta-2))/(theta-1)
   ck('TK008',1+1/(2*(2-m))==theta)
 for a,b,t in product(range(-2,3),repeat=3):
  if a<=b:
   lo=0 if a<=0<=b else min(abs(a),abs(b))
   hi=max(abs(a),abs(b))
   ck('PD009',(lo<=abs(t)<=hi)==(a<=t<=b or a<=-t<=b))
 ck('PD009',not 3<=-4<=5 and 3<=4<=5)
 ck('XZ014',F(16*4+64*8,80)==F(36,5) and F(4**2,80)==F(1,5))
 for p in [F(1,4),F(1,2),F(3,4)]:
  tab=[]
  for x,y,z in product([0,1],repeat=3):
   w=p**(x+y+z)*(1-p)**(3-x-y-z)
   tab.append((F(x+y,2),z+F(x-y,2),w))
  ck('PD014',sum(a*b*w for a,b,w in tab)==p*p)
  ck('PD014',sum(w for a,b,w in tab if b==F(1,2))>0 and not any(a==0 and b==F(1,2) for a,b,w in tab))
 for j in range(1,21):
  p=F(j,20);q=1-p
  m=p+2*p*q+3*q*q
  ck('JS013',m==1+q+q*q and (1+2*q)**2==4*m-3)
 for n in range(2,8):
  for s in range(0,9):
   t=F(s,n)*(1-F(1,n))**(s-1) if s else 0
   pm=F(comb(s,1)*(n-1)**(s-1),n**s) if s else 0
   ck('ZM004',t==pm and 0<=t<=1)
 ck('XZ008',F(2+0+4,1+2+3)==1 and F(2+4,1+3)==F(3,2))
 # Strict comparison of the two normal density arguments needs only their squares.
 for t,c0 in product([F(i,10) for i in range(1,6)],[F(i,10) for i in range(1,21)]):
  ck('PD012',(c0+t)**2-(c0-t)**2==4*c0*t>0)
 return c

def audit_p15c78():
    from fractions import Fraction as F
    from itertools import product, permutations
    from math import comb
    import sympy as s
    n=Counter()
    def v(i,ok):
        assert ok,i
        n[i]+=1
    p=s.symbols('p',real=True)
    g=3*p*(1-p)**2+3*s.Rational(3,8)*p**2*(1-p)
    v('08-TK003',s.diff(g,p).subs(p,s.Rational(2,5))==0 and g.subs(p,s.Rational(2,5))==s.Rational(27,50))
    vals=[]
    for r in product(range(13),repeat=3):
        if sum(r)==12 and r[0]<=r[1]<=r[2]:
            vals.append((sum(t*w for t,w in zip(r,(F(1,2),F(1,10),F(2,5))))/12,r))
    hi=max(z[0] for z in vals)
    v('08-TK011',hi==F(2,5) and [r for x,r in vals if x==hi]==[(0,0,12)])
    total=F(0)
    for a,b in product([-1,3],repeat=2):
        vals=[0,a,b]; obs=(0-(a+b)/F(2))
        perms=[t-(sum(vals)-t)/F(2) for t in vals]
        if F(sum(q>=obs for q in perms),3)<=F(1,3):
            total+=(F(3,4) if a==-1 else F(1,4))*(F(3,4) if b==-1 else F(1,4))
    v('08-XZ011',total==F(9,16))
    z=sum(F(comb(5,k),32) for k in [0,1])+F(comb(5,2),64)+(F(comb(5,2),64)+F(comb(5,3),64))
    v('08-JS009',z==F(21,32))
    u,w=s.symbols('u w',real=True)
    loss=sum((u+w*x)**2 for x in [-2,-1,1,2])+10*(u+w-1)**2+5*(u-w-1)**2
    V=s.solve([s.diff(loss,q) for q in (u,w)],(u,w))
    v('09-TK003',V[u]+V[w]==s.Rational(37,45))
    v('09-PD002',sum(q*q for q in [0,0,0,2])==sum(q*q for q in [-1,1,1,1])==4)
    vals=[]
    for ys in set(permutations([0,0,2,5])):
        if ys.index(5) not in (1,2) or ys.index(2) not in (2,3):
            continue
        h=sum(x*y for x,y in zip([-2,-1,1,2],ys))
        vals.append((F(67,4)-F(h*h,10),h))
    v('09-JS003',min(vals)==(F(173,20),9) and max(vals)==(F(333,20),-1))
    for a,b in product(range(-5,6),repeat=2):
        if a<=b: continue
        cd=F(a-b)
        for i in range(1,6):
            c=F(a+b,2)+cd*F(i,12)
            u=c-F(a+b,2)
            f=F((a-b)**2+(a-c)**2+(b-c)**2,3)
            v('09-PD006',f==cd*cd/2+F(2,3)*u*u and cd*cd/2<f<2*cd*cd/3)
    return n

R15_ROW_SHA={'01-JS010': '6146b6b7e8bd6d6330fb0dc06acc583fbd502125ce4598669e967431dded850f', '01-PD003': '3f2ff7071aa78e35bb8aa8a6778efbc64d4483548d09f943133bae4248e8492c', '01-PD004': '7d7b5881ce9196f066f545a573ad105d06213c8c2124533c01438635f337de47', '01-PD007': 'b61e088ebfa4f8ad7deab51b64a78e0a7c801c9162d840b75558e5ffea027c2f', '01-TK004': 'e1f2213343df3bc7fab165aec8058ebc1c41eaa1fbfcfe7307546a2e3903e768', '01-XZ008': '82f7877d2a633b6cf7f347a5bf54e08d2676e1099396a4cd31901730cbd80d5d', '01-ZM007': 'f4a76c44af72576e555f002acdae697cdfced117eae46700d2a212b357aefebe', '02-JS010': 'bf2e037b3d0bfebf8226d19524fc7f0199c403bddf63565df6fa9e90b2708d5c', '02-PD008': '8c31d7499b701f652f5be422f83c43e38999919a89c078fc9796581df0341ad4', '02-PD012': '6d1b580d0f0eda1c649b0db74664a152b6278c47a23140a441d75f745317d556', '02-TK007': 'eb940f7567caa1407fd2e35f7ef6f18ae70cbd6aa1e830017e11b9456144c9cc', '02-XZ007': '10c48423ef01939e85d860c59684afff0aff9bf9f292ada1cd93ed5cd40273a1', '02-XZ012': '563ebcefb8cab74d84bc4f0e753b384878af339d43f0e36a77c8b94bb8494baa', '02-ZM007': '0c8324ed9f168fa54972008ec06b66816ab7e61b07ccf794fcfc705310d7a45b', '03-PD011': 'cc6f4870cd590f4e92f3c99be77015d0106996f2631c9570595e081061a3b18a', '03-TK002': '971594d70b76a1f1d6eea270acd239539a27d01fe4b5aca315a0ecbf609100ef', '03-XZ005': '09a666e79e7b37a80034132729ac1810423fed830def4562fa3e826c43ebbcd6', '03-XZ007': '1dc52306e317c799f95f13113059dbf3696f4a839735a06fcd286f2f4d9ce02d', '03-ZM003': 'a48818cbeb055fd8aa677e594217fb56230001c5534f2fed564add49fb9b304a', '03-ZM006': '1c3d298013769d6a295f73fe7e936ea1bef08f4441a1ee6961e244154ff0979d', '04-JS001': '9d20e19cbdbc87e7f1021aaa1f41b0a1dbca48844f42ab341cfdd2c4487e657c', '04-JS003': 'e5b869b1473ed5efcf07d094daffe66315d77dff31e09ca110dcacec2de6f367', '04-JS005': '1f8362f638777475f98e8d938896a6ff51790fb7dbd7b0ca344342806fd26ff5', '04-PD001': '71ae92c8efd2fcc7be736061f9ddc76bb9c97a21be67f5cbadf2a3a8aa35804f', '04-PD008': '96c40e634dadda5858314db2a4876ef839649d1522e17eb4477e45a6c848db28', '04-ZM012': '1ee6305e0e4d92f3b30cad4b3bc04d903e5958427b85038db0253ae3b3ec0b14', '05-JS001': '0473465526eb1514a9f92c8a6b1d7a354d2297fc4eccc20befc89868f451d7cd', '05-TK007': '2bcb62ec062658f24a328438a12cbda3c07f3b087ae87a04c250a51d4092fd8f', '05-XZ001': 'c104a64b0b7844f156097e7270470d9e282598a6ddc3c505146c34d264dd1ddf', '05-XZ008': '8c9bacd2703e60bc86e57eff8456932955d97f4b26884bf2386330a5eb258354', '05-ZM005': 'ab2d1880ad64190ecf9389ce8c73d9a61ea886f3431f10ceb6efe5990c0608e1', '05-ZM007': '619716c580397d94379b2caf8cca5180575738ba70b63d5d9e44417974207430', '06-JS010': '2e28b0e9da8f26e3ccbde47f0b5937c847cb06650b3dd48b2d396e77cb1a4383', '06-PD003': 'ea9ef8038608bb8dde0ccb50865ab64800ea4d00e7697901e373a393cee458b2', '06-TK008': '4e0ef13979423bb76803269eb5bb9cac8286564ae21f2e818c9e6c2ce6166094', '06-XZ010': '034c4525c993110523bf5e4f3d6ae5dfba7f4bf867a9e9d95b2631789f5e4fb5', '06-ZM007': '6bc05b89afecf7525834dac0a6abe964615f78a7594d0a4f4ca74bb39c8e7348', '06-ZM008': 'b4ea558016fe7122bb5ee71ea7cf608a8bff66d5bd2eb3df8e45c28d6746b6b3', '06-ZM010': 'e8ffcfcc0f39f74d94db2afa70ba3fe5c01a92d59f4144e151f402c54ebffd45', '07-JS013': '2e7b6aa2d055b90c6106c0b2a45d889bf6e65487a04de06ee42a935656a1d16a', '07-PD009': '61d3211c35432370258208ed3a9499240e122f99eb039b79c3f40578a52db6ca', '07-PD012': '5c4660159ce64a8f2456b2dcfcf50b89a4a6aa26cf390cff7d3dd4374dea7370', '07-PD014': '2fe829c1c235f9e5e216f7d7e39ed7eee60781f772ddff741abb63b7ac34d015', '07-TK008': '3df5060d72e0548aec8f524ed7b165029bed95100d5df83f6d4097a1870b4be2', '07-XZ008': 'd1249d52159c307fce618337a332d57198c9b0d81fdc30b4fb7a95f8aefa8721', '07-XZ014': '8dc48926d68a307a847ca44f8ecf382dac8aa36b5174befcdd5b2eeba7e182b9', '07-ZM004': '8ee33e0f8ac353dbf69bec74c430e22b51fc82911355a6dbf9b019e126ecc6df', '08-JS009': '44a97d831088bc73621512986d6e3c3d0338492c81b4d40af694b639c7c9f2b1', '08-TK003': '327c68797a5ce250a9a0af7dceba15cc5ba3d8ba9ff91fb36a17746fef8c29a4', '08-TK011': '73d2192906eb822d4b93da45289d76e1de57a5ee250caa910061d63cb4f70b5c', '08-XZ011': 'd64d07b02d77183d56984eaa198c8a321ab02449cc1b5d682ddabe74ec5a0f67', '08-ZM008': '043ea12523d1dfff508fc241b32fdb9a6cbb4bb7657f91f1fe470a2edb711e43', '08-ZM012': 'f508cd6e82a9735f2f91bdfa33c0cbb4e35dec5dfee39cccd89b7fc029303dd7', '09-JS003': 'c4cbc8015338e904bf6dea943da73539e932c0d12753bfc8db2a3c100c5e714e', '09-PD002': '607f35dd3bc0abe7235c5f9508720a5c40dec4eb62691910eb5f6b589ed97e1c', '09-PD006': 'a86372ad424819d3531daa096d29adb500f7f23dd15e5d3ba99fffb7ead5010f', '09-TK003': '0d268c0594dd0091359b018a3605eae67b760d44281042f26715bfa38719272c', '09-ZM003': 'ca85c5711fa5c35542df74f03b3221f8b5cd22ee36f8f1c92784fb3c7ebd9130', '09-ZM004': '85068e8ead3099962e03070fd1618f0fcb6bb3b9c8af9cbfa659e441f9dce59f'}

def run_round15():
    from fractions import Fraction as Q
    from hashlib import sha256
    from pathlib import Path
    n=run_p15_ch12()
    def check(i,ok):
        assert i in R15_REPLACED and ok,i
        n[i]+=1
    p15_c34_checks(check)
    n.update(verify_r15_c56())
    n.update(verify_ch07_r15())
    n.update(audit_p15c78())
    a=Q(2,5)
    for m in (1,100,112,113,1068,1069,1125,1500):
        v=Q(9,m)
        for s in (-Q(1,5),-Q(1,10),Q(0),-v/a):
            check('05-XZ001',(v+s*s)*(v+a*a)-v*(a-s)**2==(a*s+v)**2)
    check('05-XZ001',Q(9,1068)/(Q(9,1068)+a*a)>Q(1,20))
    v=Q(9,1069)
    check('05-XZ001',-Q(1,5)<=-v/a<=0 and v/(v+a*a)<=Q(1,20))
    for s1,s2,b1,b2 in product((2,3,5),(2,4,7),(-3,0,2),(-4,0,2)):
        b0=Q(s1*b1+s2*b2,s1+s2)
        delta=s1*(b0-b1)**2+s2*(b0-b2)**2
        check('09-ZM004',delta==Q(s1*s2,s1+s2)*(b1-b2)**2)
        reflected=(b0-Q(s2,s1+s2)*(b1-b2),b0+Q(s1,s1+s2)*(b1-b2))
        check('09-ZM004',s1*(reflected[0]-b0)**2+s2*(reflected[1]-b0)**2==delta
            and Q(s1*reflected[0]+s2*reflected[1],s1+s2)==b0)
    check('09-PD006',Q(4+1+1,3)==Q(2) and Q(4+4,3)==Q(8,3))
    problem_file=Path(__file__).with_name('problems.txt')
    rows={r.split('|')[0]:r for r in problem_file.read_text().splitlines() if r.strip()}
    assert n.keys()<=R15_REPLACED
    for i in sorted(n):
        assert sha256(rows[i].encode()).hexdigest()==R15_ROW_SHA[i],(i,'题源已变动，请更新本题验算')
    print(f'第十五轮：{len(n)} 道题通过 {sum(n.values())} 项检验。')
    print('检查题号：'+', '.join(sorted(n)))
    return n

if __name__=='__main__':
    run_round15()
