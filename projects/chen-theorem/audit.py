#!/usr/bin/env python3
"""结构及有限整数回归；不是解析证明的机器验证。"""
from pathlib import Path
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from functools import lru_cache
import re
import sys

# 本脚本以 assert 表达有限数学断言，禁止 -O 或 PYTHONOPTIMIZE 静默跳过。
if not __debug__:
    raise SystemExit("禁止使用优化模式运行数学审计（请移除 -O / PYTHONOPTIMIZE）")

root = Path(__file__).resolve().parent
tex = (root / "main.tex").read_text(encoding="utf-8")
bib = (root / "references.bib").read_text(encoding="utf-8")
labels = re.findall(r"\\label\{([^}]+)\}", tex)
assert len(labels) == len(set(labels))
assert set(re.findall(r"\\ref\{([^}]+)\}", tex)) <= set(labels)
keys = set(re.findall(r"@\w+\{([^,]+),", bib))
cites = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", tex) for k in group.split(",")}
assert cites == keys
stack = []
for typ, name in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
    if typ == "begin":
        stack.append(name)
    else:
        assert stack and stack.pop() == name, name
assert not stack
# 章节重组后，以稳定章标签核查结构，而非沿用原先五章的断言。
chapter_labels = re.findall(r"\\chapter\{[^}]+\}\\label\{(ch:[^}]+)\}", tex)
assert chapter_labels == [
    "ch:scope", "ch:finite", "ch:1966", "ch:1973base",
    "ch:conversion", "ch:remainder", "ch:mainterm", "ch:theoremone",
    "ch:theoremtwo", "ch:1978", "ch:half", "ch:strong",
    "ch:mixed", "ch:verification",
], chapter_labels
# 仅检查显式 LaTeX 引用，不把无环性误作数学独立性或完整性。
nodes = re.findall(
    r"\\begin\{(?:cllemma|clprop)\}\[[^\n]*?\]\\label\{([^}]+)\}"
    r"([\s\S]*?)\\end\{proof\}", tex)
assert len(nodes) == len(re.findall(r"\\begin\{proof\}", tex))
proof_index = {label: i for i, (label, _) in enumerate(nodes)}
assert len(proof_index) == len(nodes)
edges = {
    label: set(re.findall(r"\\ref\{([^}]+)\}", body)) & proof_index.keys()
    for label, body in nodes
}
# 所有显式证明间引用须指向本书已在前文出现的结论。
assert all(proof_index[dep] < proof_index[label]
           for label, deps in edges.items() for dep in deps), "出现前向证明依赖"
print(f"结构检查：{len(chapter_labels)}章、{len(nodes)}项编号证明、"
      f"{sum(map(len, edges.values()))}条显式证明依赖")
assert Fraction("9.976") - (Fraction("15.355") + Fraction("4.4")) / 2 == Fraction("0.0985")

if "--log" in sys.argv:
    log = Path(sys.argv[sys.argv.index("--log")+1]).read_text(errors="replace")
    bad = r"undefined references|undefined citations|Citation .* undefined|Reference .* undefined|Missing character:|Overfull \\[hv]box|LaTeX Error|Rerun to get cross-references right"
    assert not re.search(bad, log, re.I), "编译日志存在待修问题"
    print("通过：最终 TeX 日志检查")
    sys.exit(0)

@lru_cache(maxsize=None)
def factors(n):
    result = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result

@lru_cache(maxsize=None)
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

checks = 0
for N in range(6, 2002, 2):
    A = [N-p for p in range(3, N-1, 2) if prime(p)]
    R = sum(len(factors(a)) <= 2 for a in A)
    total = 0
    E = 0
    for a in A:
        fs = factors(a)
        if any(q**10 <= N for q in fs):
            continue
        k = sum(q**3 <= N for q in set(fs))
        repeated = len(fs) != len(set(fs))
        Q = len(fs) == 3 and not repeated and k == 1
        w2 = 2-k-int(Q)-2*int(repeated)
        assert w2 <= 2*int(len(fs)<=2), (N,a)
        total += w2
        E += repeated
        checks += 1
    assert 2*R >= total, N
    zfloor = 1
    while (zfloor+1)**10 <= N:
        zfloor += 1
    assert E*zfloor <= N
    checks += 2
    for d in range(1, 32, 2):
        count = sum(a % d == 0 for a in A)
        assert count == sum(prime(p) and p%d==N%d for p in range(3,N-1,2))
        if gcd(d,N)>1:
            assert count <= 1
        checks += 1
print(f"通过：结构、书目、精确系数及有限回归 {checks} 项")

assert not re.search(r"\\(?:AA|PP|ind|lcm)(?![A-Za-z])", tex)
assert Fraction("2.6408") - Fraction("3.9404")/2 == Fraction("0.6706")
assert Fraction("0.6706") - Fraction("0.67") == Fraction("0.0006")
assert sum(Fraction(7,10)**j / __import__("math").factorial(j) for j in range(4)) > 2

# 有限局部因子与原特征和的整数/有理数回归。
extra = 0
ps = [p for p in range(3, 100) if prime(p)]
for x in range(6, 402, 2):
    for z in (4, 7, 11, 20, 50, 100):
        lhs = rhs = Fraction(1)
        for q in ps:
            if q >= z:
                continue
            if x % q:
                lhs *= Fraction(q-2, q-1)
            rhs *= Fraction(q-1, q) * (1-Fraction(1,(q-1)**2))
            if x % q == 0:
                rhs *= Fraction(q-1,q-2)
        assert lhs == rhs
        extra += 1
for k in range(1, 202, 2):
    fs = factors(k)
    if len(set(fs)) != len(fs):
        continue
    for n in range(-20, 81):
        if gcd(n,k) > 1:
            continue
        local = 1
        for q in fs:
            local *= (q-2) if n % q == 1 else -1
        # 由原特征的模数分解及Möbius反演计算独立表达式
        total = 0
        for d in range(1,k+1):
            if k%d == 0 and (n-1)%d == 0:
                phi = sum(gcd(j,d)==1 for j in range(1,d+1))
                total += (-1)**len(factors(k//d))*phi
        assert local == total and abs(local) <= gcd(n-1,k)
        extra += 1
print(f"第二批新增有限回归 {extra} 项；另核对精确系数及指数级数下界")


# 第三批：整数除数函数、Farey分离、二进块以及欧拉权重。
from math import comb
third = 0
for n in range(1,2001):
    fs = Counter(factors(n))
    d = d4 = 1
    for a in fs.values():
        d *= a+1
        d4 *= comb(a+3,3)
    assert d*d <= d4
    phi = n
    for p in fs:
        phi = phi//p*(p-1)
    # 以有限调和和代替对数，核对证明中的更精确乘积界。
    assert Fraction(n,phi) <= 2*sum((Fraction(1,j) for j in range(1,n+1)),Fraction(0))
    third += 2
for X in range(1,31):
    pts = sorted({Fraction(b,q)%1 for q in range(1,X+1) for b in range(1,q+1) if gcd(b,q)==1})
    for j in range(len(pts)):
        for k in range(j+1,len(pts)):
            gap = pts[k]-pts[j]
            assert min(gap,1-gap) >= Fraction(1,X*X)
            third += 1
for D in range(1,51):
    for Q in range(D+1,101):
        B = D
        blocks = []
        while B<Q:
            blocks.append(B)
            B *= 2
        assert sum(blocks)<2*Q and sum((Fraction(1,b) for b in blocks),Fraction(0))<Fraction(2,D)
        third += 1
print(f"第三批新增有限回归 {third} 项")


# 第四批：平方自由权重、最小公倍数重数、最大公因数调和界。
from math import lcm
fourth = 0
for d in range(1,501):
    fs = factors(d)
    if len(set(fs)) != len(fs):
        continue
    divisors = [j for j in range(1,d+1) if d%j==0]
    assert sum(lcm(a,b)==d for a in divisors for b in divisors)==3**len(fs)
    fourth += 1
for h in range(1,101):
    divisors = [j for j in range(1,h+1) if h%j==0]
    for D in range(1,51):
        lhs = sum((Fraction(gcd(h,k),k) for k in range(1,D+1)),Fraction(0))
        rhs = len(divisors)*sum((Fraction(1,k) for k in range(1,D+1)),Fraction(0))
        assert lhs <= rhs
        fourth += 1
for x in range(6,82,2):
    for R in range(1,41):
        def f_sf(k):
            fs=factors(k)
            out=1
            for p in fs:
                out*=p-2
            return out
        def A(U,b):
            return sum((Fraction(1,f_sf(k)) for k in range(1,U+1)
                        if gcd(k,b)==1 and len(factors(k))==len(set(factors(k)))),Fraction(0))
        norm=A(R,x)
        for d in range(1,R+1):
            fs=factors(d)
            if gcd(d,x)!=1 or len(set(fs))!=len(fs):
                continue
            phi=d
            for p in fs:
                phi=phi//p*(p-1)
            assert Fraction(phi,f_sf(d))*A(R//d,x*d)<=norm
            fourth += 1
print(f"第四批新增有限回归 {fourth} 项")


# 第五批：二维筛对角化和权重、逆级数系数及分块覆盖。
fifth = 0
def mob(n):
    fs = factors(n)
    return 0 if len(fs)!=len(set(fs)) else (-1)**len(fs)
for ps0 in ((3,5),(3,5,7),(5,7,11),(3,7,11,13)):
    all_d = [1]
    for p in ps0:
        all_d += [p*d for d in all_d]
    def g2(d):
        return Fraction(2**len(factors(d)),d)
    def f2(d):
        result=Fraction(1)
        for p in factors(d):
            result*=Fraction(p-2,2)
        return result
    for R in range(1,61):
        ds=[d for d in all_d if d<=R]
        G=sum((1/f2(d) for d in ds),Fraction(0))
        weights={d: Fraction(mob(d),1)/g2(d)/f2(d)/G*
                 sum((1/f2(k) for k in ds if d*k<=R and gcd(k,d)==1),Fraction(0))
                 for d in ds}
        assert weights[1]==1 and all(abs(v)<=1 for v in weights.values())
        assert sum((weights[d]*weights[e]*g2(lcm(d,e)) for d in ds for e in ds),Fraction(0))==1/G
        fifth+=2
tau_table = [0]*6401
for d0 in range(1,6401):
    for n0 in range(d0,6401,d0):
        tau_table[n0]+=1
for H in range(1,81):
    coeff=Counter()
    for d in range(1,H+1):
        for e in range(1,H+1):
            coeff[d*e]+=mob(d)
    assert coeff[1]==1
    for n in range(2,H+1):
        assert coeff[n]==0
        fifth+=1
    for n in range(H+1,H*H+1):
        assert abs(coeff[n])<=tau_table[n]
        fifth+=1
for V in (3,7,16,31):
    for D in range(V+1,201):
        B=V
        seen=set(range(2,V+1))
        while B<D:
            part=set(range(B+1,min(2*B,D)+1))
            assert not (seen&part)
            seen |= part
            B*=2
        assert seen==set(range(2,D+1))
        fifth+=1
print(f"第五批新增有限回归 {fifth} 项（二维优化、逆级数、导体分块）")


# 第六批：统一截断参数的有限有理数检查。
# K 代表 L^64；此处只检查代数约束，不模拟渐近阈值。
sixth = 0
for B in range(2,41):
    for T in range(1,81):
        for W in (1,2,3,5):
            for K in (2,16,64):
                H = (K*W*W*max(B*T,B*B)+T-1)//T
                assert H>=B and H>=K*W*W*B and H*T>=K*W*W*B*B
                X = Fraction(B,T)+Fraction(1,B)
                assert W*W*X*Fraction(B,H)<=Fraction(2,K)
                assert W*W*X*(Fraction(B,H)+Fraction(1,B)+Fraction(B*B,H*H)) <= Fraction(4,K)+W*W*(Fraction(1,T)+Fraction(1,B*B))
                sixth+=3
# 每个互异素因子对 3^omega <= q^2 的局部界。
for q in range(1,2001):
    assert 3**len(set(factors(q)))<=q*q
    sixth+=1
print(f"第六批新增有限回归 {sixth} 项（截断参数及权重）")


# 第七批：一维 Selberg 二次型、根基归约和积分(24)的整数证书。
seventh = 0
def phi7(d):
    out=d
    for p in set(factors(d)):
        out=out//p*(p-1)
    return out
def f7(d):
    out=1
    for p in factors(d):
        out*=p-2
    return out
for x in range(6,42,2):
    for R in range(1,31):
        ds=[d for d in range(1,R+1) if gcd(d,x)==1 and mob(d)!=0]
        S=sum((Fraction(1,f7(d)) for d in ds),Fraction(0))
        w={d:Fraction(mob(d)*phi7(d),f7(d))/S*
             sum((Fraction(1,f7(k)) for k in ds if k*d<=R and gcd(k,d)==1),Fraction(0))
             for d in ds}
        for r0 in ds:
            assert sum((w[d]/phi7(d) for d in ds if d%r0==0),Fraction(0))==Fraction(mob(r0),f7(r0))/S
            seventh+=1
        assert sum((w[d]*w[e]/phi7(lcm(d,e)) for d in ds for e in ds),Fraction(0))==1/S
        seventh+=1
for k in range(1,51):
    for U in range(1,81):
        Vk=sum((Fraction(1,phi7(n)) for n in range(1,U+1) if gcd(n,k)==1 and mob(n)!=0),Fraction(0))
        H=sum((Fraction(1,n) for n in range(1,U+1)),Fraction(0))
        assert Vk>=Fraction(phi7(k),k)*H
        seventh+=1
def ceildiv(a,b):
    return (a+b-1)//b
N=4096
J=10**12
lower=upper=0
for j in range(N+1):
    d=30*N
    a=3*N+7*j
    v,w=d-3*a,3*d-3*a
    ell=sum(2*J*v**n//(n*w**n) for n in range(1,20,2))
    rr=sum(ceildiv(2*J*v**n,n*w**n) for n in range(1,20,2))
    rr+=ceildiv(2*J*v**21*w*w,21*w**21*(w*w-v*v))
    assert ell<=rr
    if j>0:
        lower+=ell*d*d//(a*(d-a))
    if j<N:
        upper+=ceildiv(rr*d*d,a*(d-a))
    seventh+=1
lo=7*lower//(30*N)
hi=ceildiv(7*upper,30*N)
assert (lo,hi)==(490827284343,491163149320)
assert (8+Fraction(24,10000))*Fraction(hi,J)/(1-Fraction(1,10000))<Fraction(39404,10000)
print(f"第七批新增有限回归 {seventh} 项；积分(24)证书 [{lo}/{J}, {hi}/{J}]")


# 第八批：公式(27)的精确对数上下界与最后常数。
J0=10**15
def log_interval8(p,q):
    v,w=p-q,p+q
    lo=sum(2*J0*v**n//(n*w**n) for n in range(1,40,2))
    hi=sum(ceildiv(2*J0*v**n,n*w**n) for n in range(1,40,2))
    hi+=ceildiv(2*J0*v**41*w*w,41*w**41*(w*w-v*v))
    return lo,hi
a,b=log_interval8(2,1)
c,d=log_interval8(4,3)
e,f=log_interval8(3,2)
assert (a,b,c,d,e,f)==(693147180559937,693147180559958,287682072451776,287682072451797,405465108108161,405465108108180)
Klo=2*J0-9*d-b+3*e
assert Klo==-65890508301648
Clo=Fraction(8*(2*a+Klo),4*J0)
assert Clo==Fraction(10563230822545808,4000000000000000)>Fraction(26408,10000)
assert Fraction(26408,10000)-Fraction(39404,20000)==Fraction(6706,10000)
assert Fraction(6706,10000)-Fraction(67,100)==Fraction(6,10000)
# 核对负系数乘对数有理上界所得的部分分式恒等式。
eighth=0
for j in range(1001):
    v=3+Fraction(j,1000)
    lhs=(1/v-Fraction(5,2)/(v*(5-v)))*((v-5)/2+2/(v-1))
    rhs=Fraction(1,2)-Fraction(9,4)/v-Fraction(1,4)/(5-v)+Fraction(3,4)/(v-1)
    assert lhs==rhs and (1/v-Fraction(5,2)/(v*(5-v)))<0
    eighth+=2
print(f"第八批部分分式与符号精确回归 {eighth} 项；另验证公式(27)定点对数证书及0.67最终余量")


# 第九批：固定移位的组合扣除与异常集合包含关系。
ninth = 0
for h in range(-20,21,2):
    if h==0:
        continue
    for X in range(40,401,10):
        U=X+h
        A=[p+h for p in range(3,X+1,2)
           if prime(p) and p+h>=3 and gcd(p,h)==1]
        R2=sum(prime(p) and p+h>=2 and len(factors(p+h))<=2 for p in range(2,X+1))
        total=Qh=exception=0
        for a in A:
            fs=factors(a)
            if any(q**10<=U for q in fs):
                continue
            k=sum(q**3<=U for q in set(fs))
            rep=len(fs)!=len(set(fs))
            bad=len(fs)==3 and not rep and k==1
            total+=2-k-int(bad)-2*int(rep)
            if bad:
                Qh+=1
                p=a-h
                p1,p2,p3=fs
                assert p1**10>U and p1**3<=U<p2**3
                assert p1*p2*p2<=U and p1*p2*p3<=U
                if p**4<=U:
                    exception+=1
                else:
                    assert prime(p)
            ninth+=1
        assert 2*R2>=total
        # 独立枚举转换计数，按第三素数不排序的定义。
        primes=[p for p in range(2,U+1) if prime(p)]
        Om=0
        small=[p for p in primes if p**4<=U]
        for p1 in primes:
            if not (p1**10>U and p1**3<=U):
                continue
            for p2 in primes:
                if not (p2**3>U and p1*p2*p2<=U):
                    continue
                for p3 in primes:
                    if p1*p2*p3>U:
                        break
                    if all((p1*p2*p3-h)%q!=0 for q in small):
                        Om+=1
        assert Qh<=Om+exception and exception**4<=U
        ninth+=2
print(f"第九批固定移位有限回归 {ninth} 项")


# 第十批：1978年排序补偿权、双参数平均所需组合恒等式和常数再利用。
tenth=0
for k in range(0,101):
    assert max(k-2,0)==sum((-1)**(j-3)*(j-2)*comb(k,j) for j in range(3,k+1))
    tenth+=1
from itertools import combinations
for x in range(100,1001,10):
    for kden,sden in ((12,4),(10,4),(9,4)):
        for a in range(3,x,2):
            fs=factors(a)
            if len(fs)!=len(set(fs)) or gcd(a,x)!=1 or any(p**kden<x for p in fs):
                continue
            small=[p for p in fs if p**sden<x]
            s1=len(small)
            s2=s3=s4=0
            for p,q in combinations(fs,2):
                if p*q*q>=x or any(v<q for v in fs if v not in (p,q)):
                    continue
                if p**sden>=x:
                    s2+=1
                elif q**sden>=x:
                    s3+=1
            for p,q,r0 in combinations(small,3):
                if all(v>=q for v in fs if v not in (p,q,r0)):
                    s4+=1
            if len(fs)>=3:
                assert (s2,s3,s4)==(int(s1==0),int(s1==1),max(s1-2,0))
            assert 2-s1-2*s2-s3+s4<=2*int(len(fs)<=2)
            tenth+=1
assert Fraction(10563230822545808,4000000000000000)-4*Fraction(491163149320,10**12)==Fraction("0.676155108356452")>Fraction("0.676")
print(f"第十批排序及补偿有限回归 {tenth} 项；另核对0.676常数")


# 第十一批：十五项逐点核对，采用满足 H/A<=C、F^3<x 的整数阈值，
# 单独核验纯有限代数，不模拟解析极限或全部原参数。
eleventh=0
coverage=[0]*16
domains=((30000,3,8,17,20,25,50,range(3,30000,2)),
         (90000,3,12,19,29,41,56,range(3,90000,2)),
         (400000,5,14,23,37,53,115,range(5,400000,2)),
         (10**8,3,12,101,107,137,300,(3*5*7*13,13*107*109*113)))
for x0,A,B,C,E,F,H,candidates in domains:
    assert 0<A<B<C<E<F and H<=A*C and F**3<x0
    for a0 in candidates:
        fs0=factors(a0)
        if len(set(fs0))!=len(fs0) or any(p<A for p in fs0):
            continue
        def ok(selected,t):
            return all(v>=t for v in fs0 if v not in selected)
        def S(t):
            return int(min(fs0)>=t)
        U=[0]*16
        V=J=G=K=Jp=S1p=S3p=S4a=0
        for p in fs0:
            U[1]+=int(A<=p<B and ok((p,),p))
            U[2]+=int(A<=p<F)
            U[3]+=int(A<=p<E)
            V+=int(A<=p<B)
            S1p+=int(B<=p<E and ok((p,),B))
        for p,q in combinations(fs0,2):
            U[4]+=int(A<=p<q<B)
            U[5]+=int(A<=p<B<=q and p*q<H)
            U[6]+=int(A<=p<B and C<=q<E and ok((p,q),p))
            bound=p*q*q<x0
            U[7]+=int(F<=p and bound and ok((p,q),q))
            U[8]+=int(E<=p and bound and ok((p,q),q))
            U[9]+=int(A<=p<F<=q and bound and ok((p,q),q))
            U[10]+=int(B<=p<E<=q and bound and ok((p,q),F))
            G+=int(A<=p<B<=q<C and ok((p,q),p))
            S3p+=int(B<=p<E<=q and bound and ok((p,q),q))
        for p,q,r0 in combinations(fs0,3):
            U[11]+=int(B<=p<q<r0<E and ok((p,q,r0),q))
            U[12]+=int(B<=p<E and F<=q<r0 and p*r0*r0<x0 and ok((p,q,r0),q))
            J+=int(A<=p<q<r0<B and ok((p,q,r0),p))
            Jp+=int(A<=p<q<B<=r0 and q*r0<H and ok((p,q,r0),p))
            K+=int(B<=p<E<=q<r0<F and ok((p,q,r0),r0))
            S4a+=int(A<=p<q<r0<F and ok((p,q,r0),q))
        for p,q,r0,s0 in combinations(fs0,4):
            U[13]+=int(A<=p<q<r0<s0<B and ok((p,q,r0,s0),q))
            U[14]+=int(A<=p<q<r0<B<=s0 and r0*s0<H and ok((p,q,r0,s0),q))
            U[15]+=int(B<=p<E<=q<r0<s0<F and ok((p,q,r0,s0),r0))
        assert 2*S(B)==2*S(A)-U[1]-V+U[4]-J
        assert S1p==U[3]-V-G-U[6]
        assert S3p==U[10]-U[12]+K
        assert G>=U[5]-Jp
        assert S4a-J-Jp-K>=-U[13]-U[14]+U[15]
        rhs=4*S(A)-U[1]-U[2]-U[3]+U[4]+U[5]+U[6]-2*U[7]-2*U[8]-U[9]-U[10]+U[11]+U[12]-U[13]-U[14]+U[15]
        assert rhs<=4*int(len(fs0)<=2)
        for j in range(1,16):
            coverage[j]+=U[j]
        eleventh+=6
assert all(coverage[1:]), coverage
print(f"第十一批十五项逐点有限回归 {eleventh} 项")


# 第十三批：任意模数原特征和的素数幂分解。
# 两种整数表达式独立计算，不用浮点复数。
thirteenth=0
for k in range(1,501):
    ds=[d for d in range(1,k+1) if k%d==0]
    pp=Counter(factors(k))
    for n in range(-30,101):
        if gcd(n,k)!=1:
            continue
        value=1
        for p,j in pp.items():
            P=p**j
            value*=phi7(P)*int((n-1)%P==0)-phi7(P//p)*int((n-1)%(P//p)==0)
        independent=sum(mob(k//d)*phi7(d) for d in ds if (n-1)%d==0)
        assert value==independent and abs(value)<=gcd(n-1,k)
        assert phi7(k)*int((n-1)%k==0)<=gcd(n-1,k)
        thirteenth+=3
print(f"第十三批任意模数原特征和精确回归 {thirteenth} 项")

# 第十六批：容量分解与平方自由分块的独立有限回归。
from itertools import product
sixteenth=0
for v in product(range(1,6),repeat=3):
    for B in range(1,6):
        seq=(*v,B)
        pref=1
        D=1
        for q in seq:
            D=max(D,pref*q*q)
            pref*=q
        for R in range(1,min(D,80)+1):
            P1=P2=1
            for q in seq:
                if P1*q<=R:
                    P1*=q
                else:
                    assert P2*q*R<=D
                    P2*=q
            assert P1<=R and P2*R<=D and P1*P2==pref
            sixteenth+=1
# 重复大素数区间：独立枚举无序集合与卷积的有序元组。
for intervals in (((),()),((5,7),),((5,7),(5,7)),
                  ((5,7),(11,13)),((5,7),(5,7),(11,13)),
                  ((5,7),(5,7),(11,13),(11,13))):
    if any(not I for I in intervals):
        continue
    for mask in ((5,7,11,13),(5,11,13),(7,13),()):
        allowed=tuple(tuple(p for p in I if p in mask) for I in intervals)
        coeff=Counter()
        expected=Counter()
        from math import prod, factorial
        scale=prod(factorial(k) for k in Counter(intervals).values())
        for b in (1,2,3,6):
            sign=(-1)**len(factors(b))
            for ps in product(*allowed):
                coeff[b*prod(ps)]+=sign
                if len(set(ps))==len(ps):
                    expected[b*prod(ps)]=sign
        for n,val in coeff.items():
            fs=factors(n)
            if len(fs)==len(set(fs)):
                assert val==scale*expected[n]
            else:
                assert any(p>3 and fs.count(p)>1 for p in fs)
            assert abs(val)<=scale
            sixteenth+=1
        assert set(expected)<=set(coeff)
print(f"第十六批容量与分块权精确回归 {sixteenth} 项")

# 第十七批：多重集、零补数、非既约主项及矩形外覆盖。
seventeenth=0
for x0 in range(8,61,2):
    weights={n:(n*n+3*n+x0)%5 for n in range(1,2*x0+1)}
    W=sum(weights.values())
    positive=Counter()
    for n,c in weights.items():
        if n!=x0:
            positive[abs(x0-n)]+=c
    assert sum(positive.values())==W-weights[x0]
    seventeenth+=1
    for d in range(1,2*x0+1):
        if gcd(d,x0)!=1:
            continue
        ph=phi7(d)
        r=Fraction(sum(c for n,c in weights.items() if (n-x0)%d==0))-Fraction(sum(c for n,c in weights.items() if gcd(n,d)==1),ph)
        R=Fraction(sum(c for n,c in positive.items() if n%d==0))-Fraction(sum(positive.values()),ph)
        assert R-r==-weights[x0]+Fraction(weights[x0],ph)-Fraction(sum(c for n,c in weights.items() if gcd(n,d)>1),ph)
        seventeenth+=1
# 矩形左端为有理数；检查保留矩形的全域乘积范围，
# 以及合规尺度 4MN>x。使用公比 5/4、xi=1/2。
for x0 in range(20,121):
    ends=[Fraction(1)]
    while ends[-1]<=x0:
        ends.append(ends[-1]*Fraction(5,4))
    for M,M1 in zip(ends,ends[1:]):
        for N,N1 in zip(ends,ends[1:]):
            if M*N<=x0 and M1*N1>Fraction(x0,2):
                assert 4*M*N>x0 and M*N<=x0
                assert M*N>Fraction(8*x0,25) and M1*N1<=Fraction(25*x0,16)
                seventeenth+=2
print(f"第十七批多重集及矩形尺度有限回归 {seventeenth} 项")

# 第十九批专项复审：区别三个不同素因子与三个计重数素因子。
# 本段的计数与历史回归部分重叠，单列报告，不加入历史累计。
review_M = 3000
review_spf = list(range(review_M+1))
for p in range(2,isqrt(review_M)+1):
    if review_spf[p]==p:
        for n in range(p*p,review_M+1,p):
            if review_spf[n]==n:
                review_spf[n]=p
review_f=[()]*(review_M+1)
for a in range(2,review_M+1):
    review_f[a]=(review_spf[a],)+review_f[a//review_spf[a]]
review_primes=[p for p in range(3,review_M+1,2) if review_spf[p]==p]
review_cases=review_checked=review_old_extra=review_q=0
for N in range(6,review_M+1,2):
    total=R=0
    for p in review_primes:
        if p>=N-1:
            break
        a=N-p
        fs=review_f[a]
        R+=len(fs)<=2
        if any(q**10<=N for q in fs):
            continue
        ds=set(fs)
        k=sum(q**3<=N for q in ds)
        E=len(ds)!=len(fs)
        Q=len(fs)==3 and not E and k==1
        old=len(ds)==3 and k==1
        review_old_extra+=old and E
        assert not(Q and E)
        assert 2-k-int(Q)-2*int(E)<=2*int(len(fs)<=2)
        total+=2-k-int(Q)-2*int(E)
        if Q:
            p1,p2,p3=fs
            assert p1**10>N and p1**3<=N<p2**3 and p2<p3
            assert p1*p2*p2<N and p1*p2*p3<N
            review_q+=1
        review_checked+=1
    assert 2*R>=total
    review_cases+=1
assert (review_cases,review_checked,review_old_extra,review_q)==(1498,346375,81,7609)
assert review_f[1989]==(3,3,13,17) and review_spf[1994-1989]==1994-1989
assert all(q**10>1994 for q in review_f[1989])
assert sum(q**3<=1994 for q in set(review_f[1989]))==1
assert 8*9*(81*17+16)==100296<110000
print(f"第十九批专项复审：{review_cases}个偶数，{review_checked}个筛后候选，旧定义多计{review_old_extra}个平方因子候选，正确Q={review_q}；四次矩常数算术检查通过")

# 第二十批专项审校：维数1/2 Selberg权、特征核与Euler修正、截断长度。
# 独立有理数/整数测试；与历史回归可能重叠，单独报告。
def review_conversion():
    from fractions import Fraction as F
    from math import gcd, prod
    from itertools import combinations
    ps=(3,5,7,11)
    D=sorted(prod(c) for j in range(5) for c in combinations(ps,j))
    mu=lambda d:(-1)**sum(d%p==0 for p in ps)
    selberg=0
    for x in (2,6,10,14,22,30,210):
        for R in (1,3,5,7,11,15,21,35,77,231):
            for dim in (1,2):
                ds=[d for d in D if d<=R and gcd(d,x)==1]
                g={d:prod((F(1,p-1) if dim==1 else F(2,p) for p in ps if d%p==0),start=F(1)) for d in ds}
                f={d:prod((1/(F(1,p-1) if dim==1 else F(2,p))-1 for p in ps if d%p==0),start=F(1)) for d in ds}
                G=sum(1/f[d] for d in ds)
                lam={d:mu(d)*sum(1/f[k] for k in ds if d*k<=R and gcd(k,d)==1)/(g[d]*f[d]*G) for d in ds}
                assert lam[1]==1 and all(abs(v)<=1 for v in lam.values())
                y={r:sum(lam[d]*g[d] for d in ds if d%r==0) for r in ds}
                assert all(y[r]==F(mu(r),1)/(f[r]*G) for r in ds)
                assert sum(f[r]*y[r]**2 for r in ds)==1/G
                selberg+=len(ds)+3
    def kernel(l,n,x):
        if gcd(n,l)>1:
            return 0
        return prod((p-1)*int((n-x)%p==0)-1 for p in ps if l%p==0)
    char=0
    for d in D:
        divisors=[l for l in D if l>1 and d%l==0]
        phi=prod(p-1 for p in ps if d%p==0)
        for x in (2,4,8,16,32):
            for A in range(1,21):
                for p in (2,3,5,7,11,13):
                    for j in (1,2,3):
                        n=p**j
                        an=A*n
                        actual=phi*int((an-x)%d==0)-int(gcd(an,d)==1)
                        replacement=int(gcd(A,d)==1)*sum(kernel(l,an,x) for l in divisors)
                        correction=int(gcd(A,d)==1)*sum(kernel(l,an,x) for l in divisors if d//l%p==0)
                        assert actual==replacement-correction,(d,x,A,p,j)
                        char+=1
    blocks=0
    for L in (2,3,5):
        for B in (2,5,20,100):
            for T in (2,7,30,200):
                for W in (1,3,9):
                    u=L**64*W**2*max(F(B),F(B*B,T))
                    H=(u.numerator+u.denominator-1)//u.denominator
                    assert H>=B
                    assert W**2*(F(B,T)+F(1,B))*F(B,H)<=F(2,L**64)
                    assert F(B*B,H*H)<=F(B,H)
                    blocks+=1
    assert (selberg,char,blocks)==(968,28800,144)
    print(f"第二十批专项复审：Selberg={selberg}，特征/Euler={char}，截断={blocks}，合计={selberg+char+blocks}")
review_conversion()

# 第二十一批：主项积分的独立整数复算及固定偶数移位的闭端点。
# 专项范围与历史回归可能重叠，不加入历史累计。
def review_main_shift():
    from fractions import Fraction as F
    from math import gcd, isqrt
    def ceil(n,d):
        return -(-n//d)
    def log_bounds(p,q,J,K):
        v,w=p-q,p+q
        lo=hi=0
        for k in range(1,2*K,2):
            a,b=2*J*v**k,k*w**k
            lo+=a//b
            hi+=ceil(a,b)
        k=2*K+1
        hi+=ceil(2*J*v**k*w*w,k*w**k*(w*w-v*v))
        return lo,hi
    N=4096; J=10**12; d=30*N
    left=right=0
    for j in range(N+1):
        a=3*N+7*j
        lo,hi=log_bounds(2*d-3*a,d,J,10)
        if j:
            right+=lo*d*d//(a*(d-a))
        if j<N:
            left+=ceil(hi*d*d,a*(d-a))
    I=(7*right//d,ceil(7*left,d))
    assert I==(490827284343,491163149320),I
    J=10**15
    l2,u2=log_bounds(2,1,J,20)
    l43,u43=log_bounds(4,3,J,20)
    l32,u32=log_bounds(3,2,J,20)
    K4=2*J-9*u43-u2+3*l32
    profile=F(8*(2*l2+K4),4*J)
    assert profile==F(10563230822545808,4000000000000000)
    assert profile-4*F(I[1],10**12)>F('0.676')
    M=1300; spf=list(range(M+1))
    for p in range(2,isqrt(M)+1):
        if spf[p]==p:
            for n in range(p*p,M+1,p):
                if spf[n]==n:
                    spf[n]=p
    fs=[()]*(M+1)
    for n in range(2,M+1):
        fs[n]=(spf[n],)+fs[n//spf[n]]
    ps=[n for n in range(2,M+1) if spf[n]==n]
    cases=checks=triples=small=endpoint=0
    for h in (-30,-12,-6,-2,2,6,12,30):
        for X2 in (*range(201,2002,17),862):
            U2=X2+2*h
            if U2<6:
                continue
            A=[p+h for p in ps if 3<=p and 2*p<=X2 and p+h>=3 and gcd(p,h)==1]
            total=0
            R=sum(1 for p in ps if 2*p<=X2 and p+h>=2 and len(fs[p+h])<=2)
            R_sf=sum(1 for p in ps if 2*p<=X2 and p+h>=2 and len(fs[p+h])<=2 and len(set(fs[p+h]))==len(fs[p+h]))
            for a in A:
                ff=fs[a]
                if any(2*q**10<=U2 for q in ff):
                    continue
                k=sum(2*q**3<=U2 for q in set(ff))
                E=len(set(ff))<len(ff)
                Q=len(ff)==3 and not E and k==1
                w=2-k-int(Q)-2*int(E)
                assert w<=2*int(len(ff)<=2 and not E)
                total+=w; checks+=1
                if Q:
                    p1,p2,p3=ff; p=a-h
                    assert 2*p1**10>U2 and 2*p1**3<=U2<2*p2**3 and p2<p3
                    assert 2*p1*p2*p2<U2 and 2*p1*p2*p3<=U2
                    if 2*p**4>U2:
                        assert all(p%q for q in ps if 2*q**4<=U2)
                        triples+=1
                    else:
                        small+=1
                    if 2*a==U2:
                        endpoint+=1
            assert total<=2*R_sf<=2*R
            cases+=1
    assert (cases,checks,triples,small,endpoint)==(856,82179,418,0,1)
    print(f"第二十一批专项复审：积分两组端点复算一致；固定移位参数组{cases}，筛后候选{checks}，三元组注入{triples}，闭端点{endpoint}")
review_main_shift()

# 第二十二批：换元的精确有理数核对、独立Buchstab递推和常数合成。
# 专项检验不重复纳入历史有限计数累计。
def review_double_sieve():
    from array import array
    from fractions import Fraction as F
    H=1048576
    J=10**14
    C=array('q',[0])*(9*H//2+1)
    maximum=at=0
    for i in range(H,len(C)):
        C[i]=J if i<=2*H else C[i-1]+(-(-C[i-H]//(i-H-1)))
        if i>7*H//2:
            v=-(-(H*C[i])//(i-1))
            if v>maximum:
                maximum,at=v,i
    assert (maximum,at)==(56152196161473,4422410)
    a,b,h=F(1,12),F(29,250),F(1,3)
    checks=0
    for l,r,kind in ((2*a,a+b,4),(a+b,2*b,4),(a+b,2*b,5),(2*b,h,5)):
        for i in range(1001):
            v=l+(r-l)*i/1000
            lo=max(a,v-b) if kind==4 else a
            hi=v/2 if kind==4 else min(b,v-b)
            raw=hi*(v-lo)/(lo*(v-hi))
            formula=((v-a)/a if v<=a+b else b/(v-b)) if kind==4 else ((v-a)*(v-b)/(a*b) if v<=2*b else b*(v-a)/(a*(v-b)))
            assert raw==formula and formula>=1
            checks+=1
    assert checks==4004
    w=(4,-1,-1,-1,1,1,-2,-2,-1,-1,-1,-1)
    half=(1347333891240080,389260319383114,2043926295379162,1733247390463598,69628195036902,211328429675248,461001566280,43448362919296,517240282787688,546922689239224,2362430991251,18494620342302)
    strong=(13473609226226944,3891860388041530,20432155407981906,17327283332284220,697373640990636,2118112078681956,4608890092102,434368536720094,5161956935944999,5468385604048281,23309818845844,182859411930934)
    n=sum(i*j for i,j in zip(w,strong))
    d=sum(10*half[i]-strong[i] for i in (8,10,11))
    assert sum(i*j for i,j in zip(w,half))==331019432114979
    assert (n,d)==(3344156871878262,12847174490633)
    assert F(n-d,4*10**15)>F('0.832')
    assert F(4*n-d,16*10**15)>F('0.835')
    assert F(n,4*10**15)>F('0.836')
    print(f"第二十二批专项复审：Buchstab={H}小区间，换元={checks}有理数检查，三路线整数合成通过")
review_double_sieve()
