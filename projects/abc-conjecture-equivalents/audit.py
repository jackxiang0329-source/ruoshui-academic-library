"""核查源码结构及完全幂代换的有限回归；不验证ABC猜想。"""
from pathlib import Path
from math import gcd
import re
import json

s = Path(__file__).with_name("main.tex").read_text(encoding="utf-8")
nums = re.findall(r"\\entry\{(\d{3})\}", s)
layout = json.loads(Path(__file__).with_name("chapter-layout.json").read_text(encoding="utf-8"))
assert sorted(nums) == [f"{i:03d}" for i in range(1,101)]
assert nums == layout["order"]
assert len(layout["chapters"]) == 10
assert [i for ch in layout["chapters"] for i in ch["ids"]] == nums
assert re.findall(r"\\chapter\{([^\n]+)\}", s) == [ch["title"] for ch in layout["chapters"]]
assert len(re.findall(r"\\topicclass\{[^}]+\}", s)) == 100
assert all(k in nums for k in re.findall(r"\\topicref\{(\d{3})\}", s))
stack = []
for kind, env in re.findall(r"\\(begin|end)\{([^}]+)\}", s):
    if kind == "begin":
        stack.append(env)
    else:
        assert stack and stack.pop() == env, env
assert not stack
bib = Path(__file__).with_name("references.bib").read_text(encoding="utf-8")
keys = re.findall(r"^@\w+\{([^,]+),", bib, re.M)
assert len(keys) == 62
assert r"\addbibresource{references.bib}" in s
assert r"\printbibliography" in s
assert r"\begin{thebibliography}" not in s
assert len(set(keys)) == len(keys)
for cite in re.findall(r"\\cite\{([^}]+)\}", s):
    assert all(key.strip() in keys for key in cite.split(","))
# 每个专题分别核对方向，避免全局总数相等掩盖错放或漏写。
dependency = json.loads(Path(__file__).with_name("proof-dependencies.json").read_text(encoding="utf-8"))
equivalent = set(dependency["categories"]["equivalence"])
entries = list(re.finditer(r"\\entry\{(\d{3})\}\{([^}]+)\}", s))
assert len(entries) == 100 and len(equivalent) == 44
for i, entry in enumerate(entries):
    body = s[entry.start():entries[i+1].start() if i+1<len(entries) else len(s)]
    expected = int(entry.group(1) in equivalent)
    assert len(re.findall(r"\\forward\b",body)) == expected, entry.group(1)
    assert len(re.findall(r"\\backward\b",body)) == expected, entry.group(1)
    assert len(re.findall(r"\\topicclass\{[^}]+\}",body)) == 1, entry.group(1)
print("逐专题方向检查：44项各含一正一反，其余56项无方向宏。")
def rad(n):
    n = abs(n)
    result, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            result *= p
            while n % p == 0:
                n //= p
        p += 1
    return result*n
count = 0
for c in range(2, 31):
    for b in range(1, c):
        a = c-b
        if gcd(a,b) != 1:
            continue
        R = rad(a)*rad(b)*rad(c)
        for k in range(2, 5):
            A, B, C = c**k-b**k, b**k, c**k
            Q = sum(c**(k-1-j)*b**j for j in range(k))
            assert A+B == C and gcd(A,B) == 1 and A == a*Q
            assert Q <= k*c**(k-1)
            assert rad(A)*rad(B)*rad(C) <= k*R*c**(k-1)
            count += 1
print(f"编号、环境、引用和方向段落结构检查通过：{len(nums)}条")
print(f"完全幂代换有限回归通过：{count}组；不是无限命题的证明。")

# 固定同余限制：验证欧拉指数选取、互素性及整除条件。
congruence_count = 0
for D in range(1, 31):
    phi = sum(gcd(i, D) == 1 for i in range(1, D+1))
    k = phi
    while k < max(2, (D-1).bit_length()):
        k += phi
    for c in range(2, 31):
        for a in range(1, c):
            if gcd(a, c) != 1:
                continue
            A, B, C = c**k-a**k, a**k, c**k
            assert A+B == C and gcd(A,B) == 1 and A*B*C % D == 0
            congruence_count += 1
print(f"固定同余限制有限回归通过：{congruence_count}组")

# Frey 曲线 j 不变量：整数交叉相乘和约分界。
frey_count = 0
for c in range(2, 101):
    for a in range(1, c):
        b = c-a
        if gcd(a,b) != 1:
            continue
        t = a*a+a*b+b*b
        c4, disc = 16*t, 16*a*a*b*b*c*c
        common = gcd(c4**3, disc)
        assert common <= 2**12
        assert c4**3//common >= t**3
        assert 4*t >= 3*c*c
        numerator = 256*(c*c-a*c+a*a)**3
        denominator = a*a*b*b*c*c
        assert c4**3*denominator == disc*numerator
        frey_count += 1
print(f"Frey 曲线 j 不变量有限回归通过：{frey_count}组")

# 单位分数三元组：精确交叉相乘、互素性、根基和高度下界。
unit_count = 0
for c in range(2, 101):
    for a in range(1, c):
        b = c-a
        if gcd(a,b) != 1:
            continue
        x, y, z = a*c, b*c, a*b
        assert z*(x+y) == x*y
        assert gcd(gcd(x,y),z) == 1
        assert rad(x*y*z) == rad(a*b*c)
        assert 2*max(x,y,z) >= c*c
        unit_count += 1
print(f"单位分数三元组有限回归通过：{unit_count}组")

# 勾股参数化及奇次幂和；根基乘积上界用精确整数验证。
pyth_count = odd_count = four_count = 0
for c in range(3, 101):
    for a in range(c//2+1, c):
        b = c-a
        if gcd(a,b) != 1:
            continue
        X, Y, Z = 2*a*b, a*a-b*b, a*a+b*b
        g = gcd(gcd(X,Y), Z)
        x, y, z = X//g, Y//g, Z//g
        assert g in (1,2) and x*x+y*y == z*z
        assert gcd(x,y)==gcd(x,z)==gcd(y,z)==1
        assert 4*z >= c*c
        assert rad(x)*rad(y)*rad(z) <= 2*rad(a)*rad(b)*rad(c)*c**3
        pyth_count += 1
for c in range(2,31):
    for a in range(1,c):
        b = c-a
        if gcd(a,b) != 1:
            continue
        for k in (3,5):
            v = a**k+b**k
            assert v%c==0 and v//c<=c**(k-1)
            assert rad(a)*rad(b)*rad(v)<=rad(a)*rad(b)*rad(c)*c**(k-1)
            odd_count += 1
for t in range(2,1001):
    assert (t-1)**3+3*t*(t-1)+1==t**3
    four_count += 1
print(f"勾股、奇次幂和、四项反例恒等式：{pyth_count}、{odd_count}、{four_count}组通过")

# 第一轮审校：局部赋值代数界及Frey高度/奇偶性。
local_count = frey_review_count = 0
for u in range(31):
    for v in range(31):
        m = min(3*u,2*v)
        if 0 < m < 12:
            assert m+1 <= u+v+2
            local_count += 1
for a in range(1,101):
    for b in range(1,101):
        if gcd(a,b) != 1:
            continue
        t = a*a+a*b+b*b
        assert 4*t >= 3*(a+b)**2
        assert (16*t)%32 == 16
        frey_review_count += 1
print(f"局部赋值与Frey代数回归：{local_count}、{frey_review_count}组")

# 第二轮审校：倒数轨道、勾股互素、Euler函数计数、局部剥离。
q = 1
for _ in range(12):
    nxt = q*q+1
    assert nxt > q
    q = nxt
pyth_review = phi_review = local_review = 0
for a in range(2,101):
    for b in range(1,a):
        if gcd(a,b)!=1:
            continue
        X,Y,Z=2*a*b,a*a-b*b,a*a+b*b
        g=gcd(gcd(X,Y),Z)
        assert g == (2 if a%2 and b%2 else 1)
        assert X*X+Y*Y==Z*Z
        assert gcd(X//g,Y//g)==gcd(X//g,Z//g)==gcd(Y//g,Z//g)==1
        pyth_review+=1
for c in range(2,501):
    n, phi, p = c,c,2
    while p<=n:
        if n%p==0:
            phi=phi//p*(p-1)
            while n%p==0:
                n//=p
        p+=1
    assert sum(gcd(a,c-a)==1 for a in range(1,c))==phi
    phi_review+=1
for n in range(1,1001):
    for S in ((2,3),(2,5,7),(3,11)):
        x,P=n,1
        for p in S:
            P*=p
            while x%p==0:
                x//=p
        assert x*P>=rad(n)
        local_review+=1
print(f"第二轮回归：12、{pyth_review}、{phi_review}、{local_review}组")

# 二次深化：独立辅助结论编号及链接目标。
aux_labels = re.findall(r"\\abc(?:lemma|theorem)\{([^}]+)\}", s)
assert len(aux_labels) == len(set(aux_labels))
assert set(re.findall(r"\\abcauxref\{([^}]+)\}", s)) <= set(aux_labels)
print(f"独立辅助结论编号与引用：{len(aux_labels)}项")
# 临界指数传递的精确有理数恒等式
from fractions import Fraction
transfer_count = 0
for u in range(1, 8):
    for v in range(8):
        for p in range(1, 11):
            for q in range(1, 11):
                eps = Fraction(p,q)
                delta = u*eps/(u+v*(1+eps))
                assert u-v*delta > 0
                assert u*(1+delta)/(u-v*delta) == 1+eps
                transfer_count += 1
print(f"临界指数传递有限回归：{transfer_count}组")

# 几何专项：有理点行列式及二次映射的固定约分界。
geometry_count = 0
for x in range(-40,41):
    for y in range(0,41):
        if gcd(x,y) != 1:
            continue
        F,G = x*x+y*y,x*x-y*y
        assert gcd(F,G) == (2 if x%2 and y%2 else 1)
        assert max(x*x,y*y) <= F <= 2*max(x*x,y*y)
        for u,v in ((0,1),(1,1),(1,0),(2,3),(-3,5)):
            L = u*y-v*x
            assert abs(L) <= 2*max(abs(x),abs(y))*max(abs(u),abs(v))
            geometry_count += 1
print(f"射影坐标和固定约分有限回归：{geometry_count}组")

# 第三专项：平移结果式与固定因子有限回归。
shift_checks = fixed_checks = 0
for j in range(1,21):
    J = j*j*(j*j+4)
    for n in range(-100,101):
        assert J % gcd(n*n+1,(n+j)**2+1) == 0
        shift_checks += 1
for a in range(-3,4):
    for b in range(-3,4):
        for c in range(1,4):
            B = gcd(gcd(a,a+b+c),a+2*b+4*c)
            for n in range(-40,41):
                assert (a+b*n+c*n*n) % B == 0
                fixed_checks += 1
print(f"多项式平移结果式与固定因子：{shift_checks}、{fixed_checks}组")

# 第五专项：临界轨道的强整除与普通原始因子。
critical = [0]
for _ in range(13):
    critical.append(critical[-1]**2+1)
critical_count = 0
for i in range(1,14):
    for j in range(1,14):
        assert gcd(critical[i],critical[j]) == critical[gcd(i,j)]
        critical_count += 1
for n in range(2,14):
    old_product = 1
    for j in range(1,n):
        if n%j == 0:
            old_product *= critical[j]
    assert old_product < critical[n]
print(f"临界轨道强整除：{critical_count}组，真因子乘积12组")

# 单临界多项式 x^d+b：Möbius 反演与原始部分（精确整数）。
def mobius_small(n):
    sign, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign

rigid_checks = mobius_checks = coprime_checks = old_checks = 0
for d in range(2, 6):
    for b in range(1, 7):
        u, D = [0], [0]
        for n in range(1, 7):
            u.append(u[-1]**d + b)
        for n in range(1, 7):
            for m in range(1, 7):
                assert gcd(u[m], u[n]) == u[gcd(m, n)]
                rigid_checks += 1
            numerator = denominator = previous = old_product = 1
            for r in range(1, n+1):
                if n % r:
                    continue
                sign = mobius_small(n//r)
                if sign == 1:
                    numerator *= u[r]
                elif sign == -1:
                    denominator *= u[r]
                if r < n:
                    previous *= D[r]
                    old_product *= u[r]
            assert numerator % denominator == 0
            D.append(numerator//denominator)
            assert D[n]*previous == u[n]
            mobius_checks += 1
            if n >= 2:
                assert D[n] > 1 and old_product < u[n]
                old_checks += 1
            for r in range(1, n):
                assert gcd(D[r], D[n]) == 1
                coprime_checks += 1
print(f"单临界轨道回归：强整除{rigid_checks}、反演{mobius_checks}、互素{coprime_checks}、增长{old_checks}组")

# Fermat 提升：驯分歧指数的循环群计算、野分歧统一上界。
tame_count = wild_count = 0
for n in range(2, 31):
    for s in range(-15, 16):
        for t in range(-15, 16):
            reached, pending = {0}, [0]
            while pending:
                x = pending.pop()
                for v in (s, t):
                    y = (x+v) % n
                    if y not in reached:
                        reached.add(y)
                        pending.append(y)
            assert len(reached) == n//gcd(gcd(n,s),t)
            tame_count += 1
    for p in range(2,n+1):
        if n%p or any(p%q==0 for q in range(2,p)):
            continue
        k, power = 0, 1
        while power*p <= n*n:
            power *= p
            k += 1
        for e in range(1,n*n+1):
            v, m = 0, e
            while m%p == 0:
                m //= p
                v += 1
            for e0 in range(1,9):
                assert e-1+e*e0*v <= e*e0*(1+k)
                wild_count += 1
print(f"Fermat提升有限回归：循环群{tame_count}组、不同指数上界{wild_count}组")

# 固定有限覆盖的相对次数界：以整数幂计算局部不同指数上界。
cover_checks = conversion_checks = 0
for q in range(1,26):
    for prime in (2,3,5,7,11,13,17,19,23,29,31):
        k, power = 0, 1
        while power*prime <= q:
            power *= prime
            k += 1
        for e in range(1,q+1):
            for e0 in range(1,7):
                v, n = 0, e
                while n%prime == 0:
                    n //= prime
                    v += 1
                assert e-1+e*e0*v <= e*e0*(1+k)
                cover_checks += 1
for x in range(1,41):
    for y in range(1,41):
        eta = Fraction(x,y)
        epsilon = eta/(1+eta)
        assert 0 < epsilon < 1 and epsilon/(1-epsilon) == eta
        conversion_checks += 1
print(f"有限覆盖不同指数代数上界{cover_checks}组、误差换算{conversion_checks}组")

# 多项 ABC 的非线性例外曲线及零和分块：精确整数回归。
from itertools import product
conic_checks = subset_checks = normalization_checks = block_checks = 0
for k in range(2,513):
    c = 2**k
    b = c-1
    x = (1,2*b,b*b,-c*c)
    assert sum(x)==0 and x[1]**2 == 4*x[0]*x[2] and 2*b < 2*c
    conic_checks += 1
    for mask in range(1,15):
        assert sum(x[j] for j in range(4) if mask & (1<<j)) != 0
        subset_checks += 1
for x in product((-4,-2,-1,1,2,4),repeat=4):
    if sum(x)!=0:
        continue
    def zero(mask):
        return sum(x[j] for j in range(4) if mask & (1<<j))==0
    assert all(not zero(s) for s in range(1,15)) == all(not zero(s) for s in range(1,8))
    normalization_checks += 1
    remaining = 15
    while remaining:
        block = min((s for s in range(1,16) if s & remaining == s and zero(s)),
                    key=lambda s: bin(s).count("1"))
        assert all(not zero(s) for s in range(1,16) if s!=block and s & block==s)
        remaining ^= block
    block_checks += 1
print(f"例外二次曲线{conic_checks}组、真子和{subset_checks}组、归一化{normalization_checks}组、分块{block_checks}组")

# 三角签名分类、本原加权幂值射影归一化及固定系数公因子界。
from math import lcm
sig_count = coeff_count = ratio_count = 0
for u in range(2,61):
    for v in range(u,61):
        for w in range(v,61):
            chi = Fraction(1,u)+Fraction(1,v)+Fraction(1,w)-1
            sph = u==2 and (v==2 or (v==3 and w<=5))
            eu = (u,v,w) in ((2,3,6),(2,4,4),(3,3,3))
            assert (chi>0)==sph and (chi==0)==eu
            if chi>0:
                d = 2/chi
                assert d.denominator==1 and all(int(d)%i==0 for i in (u,v,w))
            elif chi<0:
                assert -chi>=Fraction(1,42)
            sig_count += 1
for A in range(1,6):
    for B in range(1,6):
        for C in range(1,6):
            L = lcm(A,B,C)
            for x in range(1,8):
                for y in range(1,8):
                    for z in range(1,8):
                        if gcd(gcd(x,y),z)!=1:
                            continue
                        g = gcd(gcd(A*x**2,B*y**3),C*z**7)
                        assert L%g==0
                        coeff_count += 1
for u,v,w in ((2,3,7),(3,3,4),(2,4,5),(2,5,5),(3,4,5)):
    seen = {}
    for x in range(1,15):
        for y in range(1,15):
            for z in range(1,15):
                if gcd(gcd(x,y),z)!=1:
                    continue
                X,Y,Z = x**u,y**v,z**w
                h = gcd(gcd(X,Y),Z)
                key = (X//h,Y//h,Z//h)
                assert key not in seen or seen[key]==(x,y,z)
                seen[key] = (x,y,z)
                ratio_count += 1
assert 1-Fraction(41,42)*Fraction(83,82)==Fraction(1,84)
print(f"签名分类{sig_count}组、系数公因子{coeff_count}组、射影幂值{ratio_count}组")

# 抽屉原理的同余碰撞构造：只检验有限的小参数，非渐近证明。
from itertools import product
collision_checks = 0
for k in range(1,7):
    primes = (3,5,7,11,13,17)[:k]
    P = 1
    for p in primes:
        P *= p
    for A in (2,3,4)+((4*primes[-1],) if k<=3 else ()):
        N = (A+1)**k
        M = 1 << (N.bit_length()-1)
        seen = {}
        pair = None
        for powers in product(range(A+1),repeat=k):
            u = 1
            for p,e in zip(primes,powers):
                u *= p**e
            t = u%M
            if t in seen:
                pair = (u,seen[t])
                break
            seen[t] = u
        assert pair is not None
        u,v = sorted(pair,reverse=True)
        g = gcd(u,v)
        c,a,b = u//g,v//g,(u-v)//g
        assert a+b==c and gcd(a,b)==1 and b%M==0 and 2*M>N
        ac = a*c
        for p in primes:
            while ac%p==0:
                ac //= p
        assert ac==1
        if A==4*primes[-1]:
            assert N>=4**k*P
        collision_checks += 1
assert Fraction(6563,1000)**2/16 == Fraction(26920605625,10000000000)
print(f"抽屉原理同余碰撞：{collision_checks}组；极端下界常数换算通过")

# 实与p进对数方法的局部代数恒等式、模数整除（不检验外部深层定理）。
def vp_positive(n,p):
    assert n>0
    e = 0
    while n%p==0:
        n //= p
        e += 1
    return e
valuation_checks = modulus_checks = power_checks = 0
for c in range(2,131):
    for a in range(1,c):
        b = c-a
        if gcd(a,b)!=1 or a==b:
            continue
        for p in range(2,c+1):
            if c%p or any(p%q==0 for q in range(2,p)):
                continue
            assert vp_positive(abs(a*a-b*b),p)>=vp_positive(c,p)
            valuation_checks += 1
for x in range(10):
    for y in range(10):
        for z in range(10):
            if x+y+z==0:
                continue
            c = 2**x*3**y*5**z
            for d in range(1,13):
                Q = 2**(x//d)*3**(y//d)*5**(z//d)
                rem = 2**(x%d)*3**(y%d)*5**(z%d)
                assert Q**d*rem == c
                modulus_checks += 1
                for q in range(1,d+1):
                    assert c%Q**q==0
                    power_checks += 1
print(f"局部赋值{valuation_checks}组、模数分解{modulus_checks}组、模数幂整除{power_checks}组")

# 加权多项式评价矩阵：模1009满列秩足以推出对应整数矩阵的有理满列秩。
def bounded_vectors(m,K):
    if m==0:
        yield ()
    else:
        for i in range(K+1):
            for v in bounded_vectors(m-1,K-i):
                yield (i,)+v
rank_cases = ((2,2,(0,1)),(2,2,(-2,3)),(2,3,(0,1)),
              (2,3,(4,-3)),(3,2,(0,1,2)),(3,2,(-3,4,-1)))
prime = 1009
for m,q,v in rank_cases:
    D,K=(m+1)*q,(m+2)*q
    mon=[(r,)+y for r in range(m+1) for y in bounded_vectors(m,D-1-q*r)]
    pts=[]
    for y in bounded_vectors(m,K):
        vy=sum(a*b for a,b in zip(v,y))
        pts.extend(((j-vy)//(m*q),)+y for j in range(K) if (j-vy)%(m*q)==0)
    basis={}
    for point in pts:
        row=[]
        for ex in mon:
            value=1
            for x,e in zip(point,ex):
                value=value*pow(x,e,prime)%prime
            row.append(value)
        for k in range(len(row)):
            if not row[k]:
                continue
            if k in basis:
                c=row[k]
                for j in range(k,len(row)):
                    row[j]=(row[j]-c*basis[k][j])%prime
            else:
                inv=pow(row[k],prime-2,prime)
                basis[k]=[x*inv%prime for x in row]
                break
        if len(basis)==len(mon):
            break
    assert len(basis)==len(mon)
    print(f"加权评价矩阵 m={m}, q={q}, v={v}: {len(pts)}个格点，秩{len(mon)}")
pair_checks=0
for c in range(2,201):
    for a in range(1,c):
        b=c-a
        if gcd(a,b)!=1:
            continue
        x,y,z=rad(a),rad(b),rad(c)
        assert min(x*y,x*z,y*z)**3<=(x*y*z)**2
        pair_checks+=1
print(f"例外集根基数对比较：{pair_checks}组")

# 加权插值与有限群正交计数的独立标准库审计。
import runpy
runpy.run_path(str(Path(__file__).with_name("audit_height.py")))

# 分箱碰撞校正：遍历小复合模数及全部箱内配对。
collision_box_checks=correction_pair_checks=0
for Q0 in range(2,41):
    units=[u for u in range(1,Q0) if gcd(u,Q0)==1]
    for M in range(1,Q0):
        B=3
        bins={}
        for j,u in enumerate(units):
            for rho in range(1,M+1):
                key=(j%B,rho*u%Q0)
                bins.setdefault(key,[]).append((j,rho,u))
        largest=max(bins.values(),key=len)
        assert len(largest)*Q0*B>=len(units)*M
        assert len({j for j,rho,u in largest})==len(largest)
        for (_,r),items in bins.items():
            g=gcd(r,Q0)
            Q=Q0//g
            _,rho0,u0=items[0]
            for j,rho,u in items:
                assert gcd(rho,Q0)==g and rho%g==0
                assert gcd(rho//g,Q)==1
                assert ((rho//g)*u-(rho0//g)*u0)%Q==0
                correction_pair_checks+=1
        collision_box_checks+=1
print(f"分箱碰撞{collision_box_checks}组、校正因子{correction_pair_checks}项通过")

# 前两章终审：固定幂次的误差参数与本原单位分数参数。
chapter12_parameter_checks = chapter12_unit_checks = chapter12_sign_checks = 0
for k in range(2,31):
    for x in range(1,21):
        for y in range(1,21):
            eps = Fraction(x,y)
            delta = eps/(k+(k-1)*eps)
            assert 0 < delta < Fraction(1,k-1)
            assert (1+delta)/(1-(k-1)*delta)==1+eps
            chapter12_parameter_checks += 1
for c in range(2,101):
    for x in range(1,c):
        y=c-x
        if gcd(x,y)!=1:
            continue
        A,B,C=x*c,y*c,x*y
        assert gcd(gcd(A,B),C)==1 and A*B==C*(A+B) and 2*max(A,B)>=c*c
        chapter12_unit_checks += 1
        for sign in (1,-1):
            assert sign*x+sign*y-sign*c==0 and gcd(gcd(x,y),c)==1
            chapter12_sign_checks += 1
print(f"前两章终审回归：误差参数{chapter12_parameter_checks}组、单位分数{chapter12_unit_checks}组、符号{chapter12_sign_checks}组")

# 第三、四章终审：局部碰撞、双仿射Bezout及一次赋值。
chapter34_cross = chapter34_forms = chapter34_wieferich = chapter34_pell = 0
marks=((0,1),(1,1),(1,0),(2,1),(-3,5))
for x in range(-20,21):
    for y in range(21):
        if gcd(x,y)!=1:
            continue
        for i,(u,v) in enumerate(marks):
            for U,V in marks[i+1:]:
                L,K,D=u*y-v*x,U*y-V*x,u*V-U*v
                assert U*L-u*K==D*x and V*L-v*K==D*y
                assert D%gcd(L,K)==0
                chapter34_cross+=1
        for d in range(1,5):
            for a in range(-2,3):
                for b in range(a+1,3):
                    F,G=x**d+a*y**d,x**d+b*y**d
                    M,Z=max(abs(x),abs(y)),max(abs(F),abs(G))
                    assert F-G==(a-b)*y**d and b*F-a*G==(b-a)*x**d
                    assert abs(a-b)%gcd(F,G)==0
                    assert Z*max(2,abs(a)+abs(b))>=abs(a-b)*M**d
                    chapter34_forms+=1
for g in range(2,21):
    for n in range(1,31):
        N=g**n-1
        for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
            if N%p==0 and N%(p*p)!=0:
                assert pow(g,p-1,p*p)!=1
                chapter34_wieferich+=1
u,v=1,0
for j in range(1,101):
    u,v=3*u+4*v,2*u+3*v
    assert u*u-2*v*v==1
    chapter34_pell+=1
print(f"第三四章终审回归：行列式{chapter34_cross}、齐次型{chapter34_forms}、非Wieferich{chapter34_wieferich}、Pell{chapter34_pell}组")

# 第五、六章终审：变指数固定差、固定因子与扭曲的精确代数回归。
chapter56_signatures=chapter56_gap=chapter56_divisor=chapter56_twist=0
for p in range(2,31):
    for q in range(2,31):
        if (p,q)==(2,2):
            continue
        assert 6*(p+q)<=5*p*q
        chapter56_signatures+=1
for A in range(1,4):
    for B in range(1,4):
        for p in range(2,7):
            for q in range(2,7):
                if (p,q)==(2,2):
                    continue
                for x in range(1,9):
                    for y in range(1,9):
                        U,V=A*x**p,B*y**q
                        k=abs(U-V)
                        if not k:
                            continue
                        M,g=max(U,V),gcd(U,V)
                        assert k%g==0 and (x*y)**6<=M**5
                        assert gcd(gcd(U//g,V//g),k//g)==1
                        chapter56_gap+=1
for a in range(-2,3):
    for b in range(-2,3):
        for c in range(-2,3):
            for d in (1,2):
                def f(n):
                    return a+b*n+c*n*n+d*n*n*n
                B=gcd(gcd(f(0),f(1)),gcd(f(2),f(3)))
                assert B>0
                for n in range(-20,21):
                    assert f(n)%B==0
                    chapter56_divisor+=1
for d in range(3,8):
    for x in range(-8,9):
        for y in range(-8,9):
            if not y or gcd(x,y)!=1:
                continue
            F=x**d+2*y**d
            if not F:
                continue
            v,D,z=abs(F),(-1 if F<0 else 1),1
            p=2
            while p*p<=v:
                e=0
                while v%p==0:
                    v//=p
                    e+=1
                D*=p**(e%2)
                z*=p**(e//2)
                p+=1
            D*=v
            assert D*z*z==F
            t=Fraction(x,y)
            if d%2==0:
                w=Fraction(z,y**(d//2))
                assert t**d+2==D*w*w
            else:
                w=Fraction(z,y**((d+1)//2))
                assert t**d+2==D*y*w*w
            chapter56_twist+=1
print(f"第五六章终审回归：签名{chapter56_signatures}、固定差{chapter56_gap}、固定因子{chapter56_divisor}、扭曲{chapter56_twist}组")

# 第七、八章终审：替代Frey模型的局部估计与临界轨道刚性。
chapter78_curves=chapter78_local=chapter78_critical=0
for c in range(2,201):
    for a in range(1,c):
        b=c-a
        if gcd(a,b)!=1:
            continue
        A,B=2*(a-b),c*c
        q=A*A-3*B
        C4,C6=16*q,-64*A**3+288*A*B
        disc=16*B*B*(A*A-4*B)
        assert disc==-256*a*b*c**4 and C4**3-C6**2==1728*disc
        def v2(n):
            assert n
            return (abs(n)&-abs(n)).bit_length()-1
        e=v2(c)
        assert v2(q)==(0 if e==0 else 2 if e==1 else 5 if e==2 else 4)
        assert v2(C4)<=9 and 2*abs(disc)>=256*c**5
        n=a*b*c
        p=2
        while p*p<=n:
            if n%p==0:
                if p!=2:
                    assert C4%p!=0
                    chapter78_local+=1
                while n%p==0:
                    n//=p
            p+=1
        if n>2:
            assert C4%n!=0
            chapter78_local+=1
        chapter78_curves+=1
for d in range(2,5):
    for b in range(1,5):
        u=[0]
        for n in range(1,7):
            u.append(u[-1]**d+b)
        D=[0]
        for n in range(1,7):
            old=1
            for r in range(1,n):
                if n%r==0:
                    old*=D[r]
            assert u[n]%old==0
            D.append(u[n]//old)
            assert n==1 or D[n]>1
            for r in range(1,n):
                assert gcd(D[n],D[r])==1 and gcd(u[n],u[r])==u[gcd(n,r)]
                chapter78_critical+=1
print(f"第七八章回归：曲线{chapter78_curves}组、奇素数局部{chapter78_local}项、轨道刚性{chapter78_critical}组")

# 第九十章终审：不同指数与截断损失、校正因子、Frobenius及标量反演。
chapter910_local=chapter910_units=chapter910_frob=chapter910_inverse=0
for e in range(1,21):
    for f in range(1,11):
        for w in range(9):
            if e==1 and w>0:
                continue
            for I in (0,1):
                delta=e-1+w
                loss=f*I*(e-1)
                disc=f*delta
                assert disc>=loss
                assert (disc==loss)==(w==0 and (I==1 or e==1))
                chapter910_local+=1
for Q0 in range(2,81):
    for rho in range(1,Q0):
        g=gcd(rho,Q0)
        Q=Q0//g
        assert Q>1 and gcd(rho//g,Q)==1
        chapter910_units+=1
for p in (2,3,5,7,11,13):
    for a in range(p):
        for b in range(p):
            assert (pow(a,p,p)+pow(b,p,p))%p==pow((a+b)%p,p,p)
            chapter910_frob+=1
from math import exp, log
for k in (0.01,0.1,0.5,1,2,10,100):
    for j in range(4,81):
        W=exp(j/4+1)
        Y=k*W/log(W)
        if log(Y)-log(k)<=0:
            continue
        bound=Y/k*(log(Y)-log(k)+log(log(Y)-log(k)))
        assert bound<=W*(1+1e-12)
        chapter910_inverse+=1
print(f"第九十章：不同指数{chapter910_local}组、校正因子{chapter910_units}组、Frobenius{chapter910_frob}组、浮点反演{chapter910_inverse}组")


# Szpiro局部指数余量及四次幂半稳定归约（有限回归，不代替证明）。
szpiro_limits = {}
for p in (2, 3, 5):
    maximum, checked = -1, 0
    for u in range(101):
        for v in range(101):
            m = min(3*u, 2*v)
            if (p == 2 and u >= 8 and v >= 11) or (p == 3 and u >= 5 and v >= 9) or (p == 5 and m >= 12):
                continue
            for q in (0, 1):
                f = 2 if p == 5 and m > 0 else 0
                if p == 5 and u == v == 0 and q == 1:
                    f = 1  # 此时截断根基只能来自坏约化
                e = m+q-u-v-f
                assert e <= {2:4, 3:3, 5:0}[p]
                maximum = max(maximum, e)
                checked += 1
    szpiro_limits[p] = (checked, maximum)
ss_count = ss_good = ss_mult = 0
for c in range(2, 81):
    for a in range(1, c):
        b = c-a
        if gcd(a,b) != 1:
            continue
        C, B = c**4, b**4
        A = C-B
        R0 = rad(a)*rad(b)*rad(c)
        R1 = rad(A)*rad(B)*rad(C)
        assert gcd(A,B)==1 and R1 <= 4*R0*c**3
        z = (A,B,-C)
        assert sum(x%2==0 for x in z)==1
        i = next(i for i,x in enumerate(z) if x%2==0)
        bb, aa = z[i], z[(i+1)%3]
        if aa%4 != 3:
            aa, bb = -aa, -bb
        cc = aa+bb
        assert bb%16 == 0 and aa%4 == 3
        assert gcd(aa,bb)==1 and max(abs(aa),abs(bb),abs(cc))==C
        q = aa*aa+aa*bb+bb*bb
        assert 4*q >= 3*C*C and q%2==1
        disc = (aa*bb*cc)**2//256
        assert disc>0 and gcd(q,disc)==1
        ss_count += 1
        ss_good += bb%32!=0
        ss_mult += bb%32==0
assert (ss_count,ss_good,ss_mult)==(1965,971,994)
print(f"Szpiro局部余量有限检查：{szpiro_limits}；半稳定四次幂归约：{ss_count}组（2处良好{ss_good}，乘法{ss_mult}）")


# 固定非分裂三次型：整数恒等式、无约分和临界高度比较。
fixed_cubic_count = fixed_cubic_positive = 0
for x in range(-128,129):
    for y in range(-128,129):
        if gcd(x,y)!=1 or x*y*(x-y)==0:
            continue
        P=x**3-3*x*y*y+y**3
        Q=x*y*(x-y)
        W=x*x-x*y+y*y
        M=max(abs(x),abs(y))
        H=max(abs(P),abs(Q))
        assert P*P-3*P*Q+9*Q*Q==W**3
        assert gcd(P,Q)==gcd(Q,W)==1
        assert 3*M*M<=4*W and W<=3*M*M and M**3<=8*H
        fixed_cubic_count+=1
        fixed_cubic_positive+=0<y<x<=80
assert fixed_cubic_count==40170 and fixed_cubic_positive==1965
print(f"固定非分裂三次型回归：{fixed_cubic_count}组（含正整数子集{fixed_cubic_positive}组）")


# 低重数根基及射影局部距离：有限整数回归。
low_count=0
for n in range(1,10001):
    x=n
    fs=[]
    p=2
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p
                e+=1
            fs.append((p,e))
        p+=1
    if x>1: fs.append((x,1))
    for k in range(2,9):
        L=1
        for p,e in fs:
            if e<k: L*=p
        assert n*L**(k-1)%rad(n)**k==0
        low_count+=1
assert low_count==70000
def projective_vp(n,p):
    if n==0: return float("inf")
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e
real_count=local_count=0
for F,d,A,targets in [
    (lambda x,y:y*(2*x-y)*(x*x+y*y),4,6,[(1,0),(1,2)]),
    (lambda x,y:x*(3*x-y)*(x-y),3,8,[(0,1),(1,3),(1,1)])
]:
    for x in range(-30,31):
        for y in range(-30,31):
            N=F(x,y)
            if gcd(x,y)!=1 or N==0: continue
            M=max(abs(x),abs(y))
            for a,b in targets:
                det=x*b-y*a
                assert abs(N)*max(abs(a),abs(b))<=d*A*M**(d-1)*abs(det)
                real_count+=1
                for p in (2,3,5,7):
                    assert projective_vp(N,p)>=projective_vp(det,p)
                    local_count+=1
assert (real_count,local_count)==(11094,44376)
print(f"低重数根基{low_count}组；射影实距离{real_count}项、有限位置{local_count}项")


# 非本原幂值归一化及第二大双曲签名：有限回归。
gap_count=gap_nonprimitive=0
for A in range(1,5):
    for B in range(1,5):
        for x in range(1,13):
            for y in range(1,13):
                for p in range(2,6):
                    for q in range(2,6):
                        U,V=A*x**p,B*y**q
                        if U==V: continue
                        g=gcd(U,V)
                        assert gcd(U//g,V//g)==1
                        assert rad(A*B*x*y)%(rad(U//g)*rad(V//g))==0
                        gap_count+=1
                        gap_nonprimitive+=g>1
assert (gap_count,gap_nonprimitive)==(36510,26270)
sig_count=sig_second=0
for u in range(2,101):
    for v in range(u,101):
        for w in range(v,101):
            n,d=u*v+u*w+v*w,u*v*w
            if n>=d: continue
            assert 42*n<=41*d
            sig_count+=1
            if (u,v,w)==(2,3,7): continue
            assert 24*n<=23*d
            sig_second+=1
assert (sig_count,sig_second)==(166545,166544)
print(f"非本原归一化{gap_count}组（公因子大于1：{gap_nonprimitive}）；双曲签名{sig_count}组")


# 一次赋值的必要性样例：f(T)=T(T-1)^2仅有0作为简单逆像。
def dynamics_vp(n,p):
    if n==0: return float("inf")
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e
dynamics_descent=0
for p in (2,3,5,7,11,13,17,19):
    for a in range(2,101):
        x=a
        for n in range(1,4):
            y=x*(x-1)**2
            if dynamics_vp(y,p)==1:
                assert dynamics_vp(x,p)==1
            dynamics_descent+=1
            x=y
assert dynamics_descent==2376
print(f"动态一次赋值下降样例：{dynamics_descent}项")


# 相对不同指数上界的归一化余量（只核查数值包络）。
different_count=0
for p in (2,3,5,7,11,13):
    for q in range(1,65):
        L=0
        z=q
        while z>=p:
            z//=p
            L+=1
        for e in range(1,q+1):
            v=0
            t=e
            while t%p==0:
                t//=p
                v+=1
            for e0 in range(1,17):
                delta=e-1+e*e0*v
                assert q*delta<=e*e0*(q-1+q*L)
                different_count+=1
assert different_count==199680
print(f"相对不同指数数值包络：{different_count}项")


# 根基分层计数的必要组合关系与指定矩阶。
moment_triples=0
moment_rad=[0]+[rad(n) for n in range(1,401)]
for c in range(2,401):
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        b=c-a
        R=moment_rad[a]*moment_rad[b]*moment_rad[c]
        pair=min(moment_rad[a]*moment_rad[b],moment_rad[a]*moment_rad[c],moment_rad[b]*moment_rad[c])
        assert pair**3<=R**2 and R<c**3
        moment_triples+=1
assert moment_triples==48677
for p in range(1,101):
    for q in range(1,101):
        m=2*q//(3*p)+1
        assert 3*m*p>2*q
print(f"根基分层组合关系：{moment_triples}组；指定矩阶10000组")


# Pasten加权插值行数及整除指数：精确整数计数，不依赖浮点数。
from math import comb as weighted_comb
weighted_cases=0
for m in range(2,21):
    for q in (2,3,5,7,11,13,17,19,23,29,31):
        D=(m+1)*q
        K=D+q
        L=(D+1)//2-1
        N1=weighted_comb(L+m,m)
        N0=sum(weighted_comb(D-1-q*r+m,m) for r in range(m+1))
        J=sum((D-j)*weighted_comb(j+m-1,m-1) for j in range(L+1))
        assert J*(m+1)==N1*((m+1)*D-m*L)
        assert N0<=(m+1)*2**m*N1 and N0+N1<=2**(2*D)
        assert 2*K+4<=4*D
        weighted_cases+=1
assert weighted_cases==209
print(f"加权插值行数与整除指数：{weighted_cases}组")


# 根基预算与混合矩：既约比例的注入、有限预算下界和指定整数偏移。
from collections import defaultdict
mixed_groups = defaultdict(set)
mixed_count = 0
for c in range(2, 401):
    for a in range(1, c):
        if gcd(a, c) != 1:
            continue
        R = rad(a) * rad(c-a) * rad(c)
        assert R < c**3
        key = (a, c)
        assert key not in mixed_groups[R]
        mixed_groups[R].add(key)
        mixed_count += 1
assert (mixed_count, len(mixed_groups)) == (48677, 17647)
mixed_budgets = 0
for T in range(2, 401, 7):
    lower = sum(1 for c in range(2, T+1) for a in range(1, c)
                if gcd(a,c) == 1)
    observed = sum(len(v) for r,v in mixed_groups.items() if r <= T**3)
    assert observed >= lower
    mixed_budgets += 1
assert mixed_budgets == 57
for p in range(1, 101):
    for q in range(1, 101):
        k = (q+p-1)//p
        assert k*p >= q
print(f"混合高度矩：{mixed_count}组有序三元组，{len(mixed_groups)}种根基，{mixed_budgets}个预算，10000组偏移参数")
