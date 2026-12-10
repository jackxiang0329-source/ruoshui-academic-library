#!/usr/bin/env python3
"""哥德巴赫讲义结构与有限数学回归；不验证无限猜想。"""
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
def require(ok, message):
    if not ok:
        raise AssertionError(message)

def source_audit():
    tex = (ROOT / "main.tex").read_text(encoding="utf-8")
    bib = (ROOT / "references.bib").read_text(encoding="utf-8")
    ids = re.findall(r"(?m)^\\entry\{(\d{3})\}", tex)
    require(ids == [f"{i:03d}" for i in range(1, len(ids)+1)], "专题顺序或重复错误")
    require(len(ids) == 60, "第二批应为60专题；后续扩充时同步更新登记")
    chapters = re.findall(r"(?m)^\\chapter\{([^}]+)\}", tex)
    require(len(chapters) == 10, "章节数量异常")
    require(all(len(re.findall(r"(?m)^\\entry\{", part)) == 6 for part in tex.split(r"\chapter{")[1:]), "每章应有6专题")
    classes = re.findall(r"(?m)^\\topicclass\{([^}]+)\}", tex)
    require(len(classes) == len(ids), "逻辑分类数量不符")
    keys = re.findall(r"(?m)^@\w+\{([^,]+),", bib)
    require(len(keys) == len(set(keys)) == 9, "书目数量或重复异常")
    require(all(k.strip() in keys for c in re.findall(r"\\cite\{([^}]+)\}", tex)
                for k in c.split(",")), "失效引文")
    require(all(i in ids for i in re.findall(r"\\topicref\{(\d{3})\}", tex)), "失效专题引用")
    stack = []
    for kind, env in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
        if kind == "begin":
            stack.append(env)
        else:
            require(bool(stack) and stack.pop() == env, f"环境失配 {env}")
    require(not stack, "未闭合环境")
    require("三千弱水杂谈" in tex and "FandolSong-Regular.otf" in tex, "缺失署名或字体")
    print("源码结构:", len(ids), "专题;", len(chapters), "章;", len(keys), "书目")
    print("逻辑分类:", dict(Counter(x.split(" · ")[0] for x in classes)))

def trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def finite_audit(X=5000):
    b = [True]*(X+1)
    b[0:2] = [False, False]
    for p in range(2, isqrt(X)+1):
        if b[p]:
            for n in range(p*p, X+1, p):
                b[n] = False
    require(b == [trial(n) for n in range(X+1)], "筛表与独立试除不一致")
    primes = [n for n in range(2,X+1) if b[n]]
    conv = [0]*(X+1)
    for p in primes:
        for q in primes:
            if p+q>X:
                break
            conv[p+q] += 1
    for N in range(4,X+1,2):
        u = sum(b[p] and b[N-p] for p in range(2,N//2+1))
        require(conv[N] == 2*u-int(b[N//2]), f"对称计数 {N}")
        require(u>0, f"有限范围发现例外 {N}")
        if N>=6:
            odd = sum(b[p] and b[N-p] for p in range(3,N,2))
            require(odd==conv[N], f"奇素数编码 {N}")
    moduli = (2,3,5,6,10,15,30,42,105,210)
    checks = 0
    for N in range(4,202,2):
        for d in moduli:
            expected = prod(p-1 if N%p==0 else p-2 for p in (2,3,5,7) if d%p==0)
            actual = sum(gcd(x*(N-x),d)==1 for x in range(d))
            require(actual==expected, f"局部计数 {N},{d}")
            checks += 1
    print(f"有限回归：筛表 {X+1} 项，偶数 {(X-2)//2} 项，CRT {checks} 项")
    print("有限测试不能推出无限猜想。")

def advanced_audit():
    def mobius(n):
        count = 0
        p = 2
        while p*p <= n:
            if n%p == 0:
                n //= p
                if n%p == 0:
                    return 0
                count += 1
            p += 1
        if n>1:
            count += 1
        return (-1)**count

    def c(q,n):
        return sum(d*mobius(q//d) for d in range(1,q+1)
                   if q%d==0 and n%d==0)

    # Ramanujan 和的有限正交验证使用复数容差，
    # 另用整数除数公式验证素数值及互素乘性。
    from cmath import exp, pi
    ram = 0
    for q in range(1,61):
        for n in range(-20,21):
            z = sum(exp(2j*pi*(a*n%q)/q) for a in range(1,q+1)
                    if gcd(a,q)==1)
            require(abs(z-c(q,n))<1e-8, f"Ramanujan 正交 {q},{n}")
            ram += 1
    multiplicative = 0
    for a in range(1,16):
        for b in range(1,16):
            if gcd(a,b)!=1:
                continue
            for n in range(0,21):
                require(c(a*b,n)==c(a,n)*c(b,n), f"Ramanujan 乘性 {a},{b},{n}")
                multiplicative += 1
    ternary = 0
    for p in (2,3,5,7,11,13,17,19):
        for n in range(p):
            actual=sum(1 for x in range(1,p) for y in range(1,p)
                       if (n-x-y)%p!=0)
            require(p*actual==(p-1)**3-c(p,n), f"三元局部 {p},{n}")
            ternary += 1
    # 有理数奇异级数有限乘积平均：完整周期上严格等于2。
    from fractions import Fraction
    primes=(3,5,7,11)
    period=prod(primes)
    factors=prod(Fraction(p*(p-2),(p-1)**2) for p in primes)
    avg=sum(2*factors*prod(Fraction(p-1,p-2) for p in primes if n%p==0)
            for n in range(1,period+1))/period
    require(avg==2, "有限奇异级数周期平均")
    X=120
    ps=[p for p in range(2,X+1) if trial(p)]
    base=X+2
    encoded=sum(base**p for p in ps)**2
    bits=sum(1<<p for p in ps)
    coverage=0
    for p in ps:
        coverage |= bits<<p
    conv=Counter(p+q for p in ps for q in ps)
    for n in range(2*X+1):
        require(encoded//base**n%base==conv[n], f"无进位编码 {n}")
        require((coverage>>n)&1==int(conv[n]>0), f"位集合 {n}")
    seg=0
    for L in range(2,82):
        U=L+37
        marked=set()
        for p in ps:
            if p*p>U:
                break
            start=max(p*p,p*((L+p-1)//p))
            marked.update(range(start,U+1,p))
        require(all((n not in marked)==trial(n) for n in range(L,U+1)), f"分段筛 {L}")
        seg += U-L+1
    print(f"深化回归：Ramanujan数值 {ram}，整数乘性 {multiplicative}，三元局部 {ternary}，周期平均1，编码/位集各 {2*X+1}，分段筛 {seg}")
    print("复指数和用数值容差，其余上述检查为精确有限算术。")

def log_audit(path):
    s = Path(path).read_text(encoding="utf-8", errors="replace")
    bad = re.findall(r"(?m)^.*(?:Overfull \\[hv]box|Missing character:|Undefined control sequence|There were undefined references|Citation .* undefined|Reference .* undefined|multiply defined).*$", s)
    require(not bad, "\n".join(bad))
    print("最终 TeX 日志无所列硬错误及溢出。")

if __name__ == "__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--log":
        log_audit(sys.argv[2])
    elif len(sys.argv)==1:
        source_audit()
        finite_audit()
        advanced_audit()
    else:
        raise SystemExit("用法：audit.py [--log main.log]")
