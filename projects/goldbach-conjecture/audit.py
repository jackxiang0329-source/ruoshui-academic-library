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
    require(len(ids) == 30, "第一批应为30专题；后续扩充时同步更新登记")
    chapters = re.findall(r"(?m)^\\chapter\{([^}]+)\}", tex)
    require(len(chapters) == 10, "章节数量异常")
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
    else:
        raise SystemExit("用法：audit.py [--log main.log]")
