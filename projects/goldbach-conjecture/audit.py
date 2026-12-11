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


# 冻结100项分类；仅登记实际证明使用的独立恒等式或归约。
# 此图不是把 G 与等价命题互相作为证明前提；双向蕴涵是命题间的关系。
CLASS_MAP = {
    "基准猜想": ["001"],
    "等价判据": ["002","003","004","005","006","007","009","010","011","012","031","032","051","061","076","080","093"],
    "无条件结论": ["008","013","014","015","016","017","018","019","020","021","022","023","024","025","026","027","028","029","030","034","035","036","037","038","039","040","041","044","047","053","054","055","056","057","058","059","060","062","064","065","066","067","068","069","070","073","074","075","077","078","079","081","084","085","086","087","088","089","090","092","095","098","099","100"],
    "充分条件": ["033","042","043","049","083","094","096","097"],
    "条件推论": ["045","046","048","050","071"],
    "已知外引定理": ["052","063","072"],
    "已知外引结果": ["082"],
    "条件研究": ["091"],
}
EQ_SUPPORT = {
    "002": [], "003": [], "004": [], "005": ["003"],
    "006": ["003"], "007": ["003"], "009": ["004"],
    "010": ["002"], "011": ["002"], "012": [],
    "031": ["002"], "032": ["031"], "051": [],
    "061": ["002"], "076": [], "080": ["079"], "093": [],
}
# 这部分列的是充分条件或条件推论的证明支持及尚需的输入，
# 不把充分条件的数学前提记作已经证明的事实。
CONDITIONAL_INPUTS = {
    "033": "主弧正下界与次弧严格小量（另需有限范围）",
    "042": "T(N) 的一致 Hardy–Littlewood 主项",
    "043": "T(N) 超过素数幂误差上界",
    "045": "R(N) 的相对渐近",
    "046": "r(N) 的相对渐近",
    "048": "三种相对渐近之一",
    "049": "R(N) 的统一线性下界",
    "050": "R(N) 的统一线性下界",
    "071": "G",
    "083": "充分大范围证明与有限范围证书",
    "094": "已建立算子表示式及严格范数控制",
    "096": "T(N) 的一致正主项和误差界与阈值闭合",
    "097": "已建立算子表示式及单侧二次型下界",
    "091": "Dirichlet GRH 与额外谱假设之一；全文未核验",
}
def logical_audit(tex, ids):
    entries = list(re.finditer(r"(?m)^\\entry\{(\d{3})\}\{([^\n]+)\}\n\\topicclass\{([^}]+)\}",tex))
    require(len(entries)==100, "专题及紧邻分类异常")
    actual = {m[1]:m[3].split(" · ")[0] for m in entries}
    expected = {i:k for k,values in CLASS_MAP.items() for i in values}
    require(len(expected)==100 and actual==expected, "逐项分类异常")
    require(set(EQ_SUPPORT)==set(CLASS_MAP["等价判据"]), "双向判据登记异常")
    need=set(CLASS_MAP["充分条件"]+CLASS_MAP["条件推论"]+CLASS_MAP["条件研究"])
    require(set(CONDITIONAL_INPUTS)==need and all(CONDITIONAL_INPUTS.values()), "条件依赖登记异常")
    # 仅独立局部公式作为依赖；基准猜想不允许作为证明等价性的隐含前提。
    for node, deps in EQ_SUPPORT.items():
        require(all(d in ids and d!="001" and int(d)<int(node) for d in deps), f"等价证明支持异常 {node}")
        require(all(actual[d] in ("等价判据","无条件结论") for d in deps), f"不允许的依赖 {node}")
    for i,m in enumerate(entries):
        body=tex[m.end():entries[i+1].start() if i+1<len(entries) else len(tex)]
        if m[1] in EQ_SUPPORT:
            require(r"\forward" in body and r"\backward" in body, f"缺少双向证明 {m[1]}")
    aux=re.findall(r"\\gb(?:lemma|theorem)\{([^{}]+)\}",tex)
    refs=re.findall(r"\\gbauxref\{([^{}]+)\}",tex)
    require(len(aux)==len(set(aux))==139, "辅助编号异常")
    require(all(k in aux for k in refs), "辅助引用失效")

    # 新增结论的实际局部支持；有向边指向独立的前置辅助结论。
    new_support={
        "ramanujan-divisor-tail":["ramanujan-tail"],
        "shift-log-error":["mean-log","shift-product"],
        "major-ap-transfer":[],
        "major-model-sum":[],
        "singular-integral-cutoff":["orthogonality"],
        "major-minor-budget":["major-model-sum","singular-integral-cutoff","ramanujan-divisor-tail"],
        "selberg-diagonal":[],
        "selberg-optimal":["selberg-diagonal"],
        "selberg-goldbach-upper":["selberg-optimal"],
        "exception-two-errors":["bessel-finite"],
        "prime-ladder":[],
    }
    for node,deps in new_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"辅助依赖顺序 {node}")
    print("第二轮11个辅助结论的前置支持登记通过（非形式化证明）")

    third_support={
        "sampling-sieve":["orthogonality"],
        "farey-large-sieve":["sampling-sieve"],
        "chen-explicit-source":["local-normalization"],
        "parity-identical-data":[],
        "weighted-p2-lower":[],
        "three-factor-switch":["weighted-p2-lower"],
        "ap-character-variance":[],
        "pintz-exception":[],
        "exception-shift-cover":[],
    }
    for node,deps in third_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第三轮辅助依赖 {node}")
    print("第三轮9个辅助结论的前置支持登记通过（非形式化证明）")

    fourth_support={
        "buchstab-exact":[],
        "chen-local-product":[],
        "chen-product-uniform":["chen-local-product","local-normalization"],
        "linear-sieve-initial":[],
        "linear-sieve-budget":["linear-sieve-initial"],
        "noncoprime-ap-exact":[],
        "bv-weighted-remainder":["noncoprime-ap-exact"],
        "exceptional-modulus-split":[],
    }
    for node,deps in fourth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第四轮辅助依赖 {node}")
    print("第四轮8个辅助结论的前置支持登记通过（非形式化证明）")

    fifth_support={
        "geometric-sum":[],
        "type-i-abel":["geometric-sum"],
        "type-ii-hyperbola":["geometric-sum"],
        "primitive-gauss":[],
        "primitive-large-sieve":["primitive-gauss","farey-large-sieve"],
        "vaughan-identity":[],
        "vaughan-exp-split":["vaughan-identity","type-i-abel","type-ii-hyperbola"],
        "minor-arc-exception-budget":["exception-two-errors"],
    }
    for node,deps in fifth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第五轮辅助依赖 {node}")
    print("第五轮8个辅助结论的前置支持登记通过（非形式化证明）")

    sixth_support={
        "dirichlet-approximation":[],
        "rational-block-frequency":[],
        "weighted-frequency":["rational-block-frequency"],
        "divisor-square-moment":[],
        "vaughan-coarse-bound":["vaughan-exp-split","type-i-abel","weighted-frequency","type-ii-hyperbola","rational-block-frequency","divisor-square-moment"],
        "exceptional-character-transfer":["primitive-gauss"],
        "logarithmic-minor-bound":["dirichlet-approximation","vaughan-coarse-bound","minor-arc-exception-budget"],
    }
    for node,deps in sixth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第六轮辅助依赖 {node}")

    seventh_support={
        "ramanujan-finite-norm":[],
        "ramanujan-mean-square-tail":["ramanujan-finite-norm","ramanujan-tail","ramanujan-divisor-tail"],
        "sw-uniform-endpoint":[],
        "variable-major-approx":["sw-uniform-endpoint","major-ap-transfer"],
        "variable-major-model":[],
        "variable-major-mean-square":["variable-major-model","singular-integral-cutoff","ramanujan-finite-norm","ramanujan-mean-square-tail"],
        "variable-major-actual":["variable-major-mean-square","variable-major-approx"],
        "goldbach-almost-all-mean-square":["variable-major-actual","logarithmic-minor-bound","bessel-finite"],
        "goldbach-almost-all-exception":["goldbach-almost-all-mean-square"],
    }
    for node,deps in seventh_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第七轮辅助依赖 {node}")
    print("第七轮9条辅助支持登记通过；Siegel–Walfisz为无条件外引输入，不是本书独立重证")

    eighth_support={
        "singular-higher-moments":[],
        "singular-mixed-shift-moments":["local-normalization","singular-higher-moments"],
        "quantitative-unweight":[],
        "power-minor-conditional-budget":["logarithmic-minor-bound","vaughan-coarse-bound","bessel-finite"],
        "zero-density-weighted-tail":[],
        "weighted-relative-moments":["quantitative-unweight","goldbach-almost-all-mean-square"],
        "unweighted-relative-moments":["quantitative-unweight","weighted-relative-moments"],
    }
    for node,deps in eighth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第八轮辅助依赖 {node}")
    print("第八轮7条辅助支持登记通过；幂次主弧输入仍为明确假设")
    ninth_support={
        "induced-gauss":["primitive-gauss"],
        "twisted-local-finite":[],
        "beta-zero-integral":[],
        "beta-uniform-near-one":["beta-zero-integral"],
        "generalized-series-domination":["twisted-local-finite","induced-gauss"],
        "gallagher-window":[],
        "repulsion-tail-budget":["zero-density-weighted-tail"],
        "zero-pair-budget":["generalized-series-domination","beta-uniform-near-one"],
    }
    for node,deps in ninth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第九轮辅助依赖 {node}")
    print("第九轮8条辅助支持登记通过；真实零点排斥及统一密度输入仍须独立证明")
    tenth_support={
        "twisted-local-factorization":["generalized-series-domination"],
        "conductor-local-vanishing":[],
        "mixed-character-bound":["conductor-local-vanishing","twisted-local-factorization"],
        "real-character-diagonal":["conductor-local-vanishing","mixed-character-bound"],
        "exceptional-model-sign":["real-character-diagonal"],
        "large-conductor-exception-count":[],
    }
    for node,deps in tenth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第十轮辅助依赖 {node}")
    print("第十轮6条辅助支持登记通过；例外零点模型的正性间隙不代替实际主弧余项")
    eleventh_support={
        "prime-power-jacobi":["primitive-gauss"],
        "product-conductor-relative":["twisted-local-factorization","conductor-local-vanishing","prime-power-jacobi","mixed-character-bound"],
        "twisted-tail-uniform":["twisted-local-finite","generalized-series-domination","ramanujan-divisor-tail"],
        "discrete-beta-error":["beta-zero-integral"],
    }
    for node,deps in eleventh_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第十一轮辅助依赖 {node}")
    print("第十一轮4条辅助支持登记通过；直接卷积的乘积导子不能未经转换替换为带共轭的导子")
    twelfth_support={
        "absolute-coefficient-budget":["twisted-tail-uniform"],
        "conductor-valuation-support":["prime-power-jacobi","conductor-local-vanishing","mixed-character-bound","twisted-local-factorization"],
        "conductor-relative-sparsity":["conductor-valuation-support"],
        "finite-zero-accumulation":["discrete-beta-error","generalized-series-domination","exceptional-model-sign"],
        "pintz-explicit-input":[],
    }
    for node,deps in twelfth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第十二轮辅助依赖 {node}")
    print("第十二轮5条辅助支持登记通过；显式公式为外引，保留尺度选择和例外零点分支")
    thirteenth_support={
        "pintz-relative-gap":["twisted-local-factorization","conductor-valuation-support","prime-power-jacobi"],
        "zero-family-sparse-union":["conductor-relative-sparsity"],
        "zero-group-budget":["beta-uniform-near-one"],
    }
    for node,deps in thirteenth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第十三轮辅助依赖 {node}")
    print("第十三轮3条辅助支持登记通过；严格间隙的五条件仅为必要条件")
    fourteenth_support={
        "chen-original-normalization":[],
        "chen-squarefree-transfer":["chen-explicit-source"],
        "chen-half-weight-switch":[],
        "chen-modulus-injection":["bv-weighted-remainder"],
    }
    for node,deps in fourteenth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第十四轮辅助依赖 {node}")
    print("第十四轮4条辅助支持登记通过；陈氏原定理为外引，有限半权归约不代替实际筛下界")
    fifteenth_support={
        "chen-prime-reciprocal-measure":["chen-half-weight-switch"],
        "chen-integral-certificate":["chen-prime-reciprocal-measure"],
        "chen-asymptotic-budget":["chen-half-weight-switch","chen-integral-certificate","linear-sieve-initial"],
    }
    for node,deps in fifteenth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第十五轮辅助依赖 {node}")
    print("第十五轮3条辅助支持登记通过；三项实际筛估计仍是明确前提")
    twentieth_support={
        "chen-enlarged-cardinality":["chen-prime-reciprocal-measure","chen-geometric-boxes"],
        "chen-uniform-sieve-interface":["chen-product-uniform"],
        "chen-level-budget":["chen-uniform-sieve-interface"],
        "chen-nonexplicit-reconstruction":["chen-level-budget","chen-uniform-sieve-interface","chen-enlarged-cardinality","chen-conversion-mean-remainder","chen-asymptotic-budget"],
    }
    for node,deps in twentieth_support.items():
        require(node in aux and all(d in aux and aux.index(d)<aux.index(node) for d in deps),f"第二十轮后续依赖 {node}")
    print("第二十轮及后续4条关键支持链登记通过（非形式化证明）")
    # 直接从正文辅助结论块提取引用。每条依赖必须指向严格前置结论，
    # 因此此显式子图无环；不能据此排除没有交叉引用标记的隐含假设。
    headings=list(re.finditer(r"(?m)^\\gb(?:lemma|theorem)\{([^{}]+)\}",tex))
    order={m[1]:i for i,m in enumerate(headings)}
    require(len(order)==139,"实际辅助标题异常")
    edges=0
    for i,m in enumerate(headings):
        body=tex[m.end():headings[i+1].start() if i+1<len(headings) else len(tex)]
        body=re.split(r"(?m)^\\(?:entry|chapter|backmatter)(?=\{|[\s]|$)",body,maxsplit=1)[0]
        for dep in re.findall(r"\\gbauxref\{([^{}]+)\}",body):
            require(dep in order and order[dep]<i,f"实际辅助引用非前置 {m[1]} -> {dep}")
            edges+=1
    print(f"辅助结论支持登记通过；实际辅助引用{edges}条严格前置（非形式化证明）")




    # 专题引用只能向前或引用本专题；预告性文字不使用证明依赖标记。
    topic_edges=0
    for i,m in enumerate(entries):
        body=tex[m.end():entries[i+1].start() if i+1<len(entries) else len(tex)]
        for dep in re.findall(r"\\topicref\{(\d{3})\}",body):
            require(int(dep)<=int(m[1]),f"专题引用顺序异常 {m[1]} -> {dep}")
            topic_edges+=1
    print(f"专题引用顺序检查：{topic_edges}处；仅为显式顺序约束")
    print("17个双向判据及14个条件输入登记通过；139个辅助编号通过")
    print("登记结构检查不能替代证明的独立数学审查。")

def source_audit():
    tex = (ROOT / "main.tex").read_text(encoding="utf-8")
    bib = (ROOT / "references.bib").read_text(encoding="utf-8")
    ids = re.findall(r"(?m)^\\entry\{(\d{3})\}", tex)
    require(ids == [f"{i:03d}" for i in range(1, len(ids)+1)], "专题顺序或重复错误")
    require(len(ids) == 100, "全书应为100专题")
    chapters = re.findall(r"(?m)^\\chapter\{([^}]+)\}", tex)
    require(len(chapters) == 10, "章节数量异常")
    require(all(len(re.findall(r"(?m)^\\entry\{", part)) == 10 for part in tex.split(r"\chapter{")[1:]), "每章应有10专题")
    classes = re.findall(r"(?m)^\\topicclass\{([^}]+)\}", tex)
    require(len(classes) == len(ids), "逻辑分类数量不符")
    keys = re.findall(r"(?m)^@\w+\{([^,]+),", bib)
    require(len(keys) == len(set(keys)) == 28, "书目数量或重复异常")
    require(all(k.strip() in keys for c in re.findall(r"\\cite\{([^}]+)\}", tex)
                for k in c.split(",")), "失效引文")
    used={k.strip() for c in re.findall(r"\\cite\{([^}]+)\}",tex) for k in c.split(",")}
    require(used==set(keys),"书目存在未引用条目")
    require(all(i in ids for i in re.findall(r"\\topicref\{(\d{3})\}", tex)), "失效专题引用")
    stack = []
    for kind, env in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
        if kind == "begin":
            stack.append(env)
        else:
            require(bool(stack) and stack.pop() == env, f"环境失配 {env}")
    require(not stack, "未闭合环境")
    require("三千弱水杂谈" in tex and "FandolSong-Regular.otf" in tex, "缺失署名或字体")
    logical_audit(tex, ids)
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

def final_batch_audit():
    # 局部素数幂提升及任意模数的精确计数
    moduli=(4,8,9,12,18,25,27,36,45,49,60,72,100,125)
    local=0
    for N in range(4,104,2):
        for d in moduli:
            num=d
            den=1
            for p in (2,3,5,7):
                if d%p==0:
                    num*=p-1 if N%p==0 else p-2
                    den*=p
            require(num%den==0 and num//den==sum(gcd(x*(N-x),d)==1 for x in range(d)), f"局部提升 {N},{d}")
            local+=1

    # 一般多元局部密度用独立循环卷积检验
    multi=0
    for p in (2,3,5,7,11,13,17,19):
        row=[1 if n else 0 for n in range(p)]
        for k in range(2,9):
            row=[sum(row[(n-x)%p] for x in range(1,p)) for n in range(p)]
            for n in range(p):
                c=p-1 if n==0 else -1
                require(p*row[n]==(p-1)**k+(-1)**k*c, f"多元局部 {p},{k},{n}")
                multi+=1

    from math import comb
    bon=0
    for k in range(0,21):
        for J in range(0,23):
            value=sum((-1)**j*comb(k,j) for j in range(min(J,k)+1))
            rhs=1 if k==0 else (-1)**J*(comb(k-1,J) if J<k else 0)
            require(value==rhs, f"容斥 {k},{J}")
            require(value>=int(k==0) if J%2==0 else value<=int(k==0), "截断方向")
            bon+=1

    # 素数阶系数同余及三元表示2的剥离
    X=120
    primes=[p for p in range(2,X+1) if trial(p)]
    odd=[p for p in primes if p>2]
    def power_conv(ps,k):
        row=[1]+[0]*X
        for _ in range(k):
            row=[sum(row[n-p] for p in ps if p<=n) for n in range(X+1)]
        return row
    frob=0
    for k in (2,3,5,7):
        row=power_conv(primes,k)
        for n in range(X+1):
            require(row[n]%k==int(n%k==0 and trial(n//k)), f"Frobenius {k},{n}")
            frob+=1
    all3=power_conv(primes,3)
    odd3=power_conv(odd,3)
    odd2=power_conv(odd,2)
    for n in range(X+1):
        pred=odd3[n]+3*int(n-4 in odd) if n%2 else 3*(odd2[n-2] if n>=2 else 0)+int(n==6)
        require(all3[n]==pred, f"三元剥离 {n}")
    # 分块有序卷积与整表比较
    blocks=[primes[:10],primes[10:20],primes[20:]]
    full=power_conv(primes,2)
    block=Counter()
    for i,P in enumerate(blocks):
        for j in range(i,len(blocks)):
            for x in P:
                for y in blocks[j]:
                    block[x+y]+=1 if i==j else 2
    for n in range(X+1):
        require(block[n]==full[n], f"分块卷积 {n}")

    # 有限奇异级数二阶矩及移位相关，以整周期有理数核验
    from fractions import Fraction
    from math import lcm
    ps=(3,5,7,11)
    period=prod(ps)
    C=prod(Fraction(p*(p-2),(p-1)**2) for p in ps)
    ds=[d for d in range(1,period+1) if period%d==0]
    g={d:prod((Fraction(1,p-2) for p in ps if d%p==0), start=Fraction(1)) for d in ds}
    vals=[2*C*prod(Fraction(p-1,p-2) for p in ps if n%p==0) for n in range(period)]
    actual=sum(v*v for v in vals)/period
    expected=4*C*C*prod(1+(Fraction(p-1,p-2)**2-1)/p for p in ps)
    require(actual==expected and actual>4,"奇异级数二阶矩")
    for a in range(1,21):
        actual=sum(vals[n]*vals[(n+a)%period] for n in range(period))/period
        expected=4*C*C*sum(g[d]*g[e]/lcm(d,e) for d in ds for e in ds if a%gcd(d,e)==0)
        require(actual==expected, f"固定移位相关 {a}")
    print(f"第三批精确回归：局部提升{local}，多元局部{multi}，容斥{bon}，Frobenius{frob}，三元剥离{X+1}，分块卷积{X+1}，二阶矩1，移位相关20")

def review_audit():
    # 精确有限局部因子：以有理数检查均值、方差及固定移位。
    from fractions import Fraction as F
    local = 0
    for p in (3,5,7,11,13,17,19,23,29,31):
        a=1-F(1,(p-1)**2)
        d=F(p,(p-1)**2)
        values=[a+d*int(n==0) for n in range(p)]
        require(sum(values)/p==1,"局部均值")
        require(sum(v*v for v in values)/p==1+F(1,(p-1)**3),"局部二阶矩")
        for shift in range(p):
            actual=sum(values[n]*values[(n+shift)%p] for n in range(p))/p
            expected=1+F(1,(p-1)**3) if shift==0 else 1-F(1,(p-1)**4)
            require(actual==expected,f"移位因子 {p},{shift}")
            local+=1
    # 以确切素因子分解比较 g 与非负卷积。
    def factor(n):
        out={}
        for p in range(2,n+1):
            if p*p>n: break
            while n%p==0:
                out[p]=out.get(p,0)+1
                n//=p
        if n>1:out[n]=out.get(n,0)+1
        return out
    def g(n):
        fs=factor(n)
        return prod((F(1,p-2) for p in fs),start=F(1)) if all(p>2 and k==1 for p,k in fs.items()) else F(0)
    def b(n):
        fs=factor(n)
        return prod((F(2,p*(p-2)) for p in fs),start=F(1)) if all(p>2 and k==1 for p,k in fs.items()) else F(0)
    for n in range(1,1001):
        conv=sum(F(d,n)*b(d) for d in range(1,n+1) if n%d==0)
        require(g(n)<=conv and (g(n)==0 or g(n)==conv), f"非负卷积 {n}")
    # 精确筛分解：包括小素数被筛去的边界。
    sift=0
    for N in range(4,201,2):
        small=[p for p in range(2,isqrt(N)+1) if trial(p)]
        for m in range(2,N):
            require(int(trial(m))==int(all(m%p for p in small))+int(trial(m) and m<=isqrt(N)),f"精确筛 {N},{m}")
            sift+=1
    print(f"第一轮严审精确回归：局部相关 {local}，卷积 {1000}，筛分解 {sift}")

def review2_audit():
    from fractions import Fraction as F
    from math import lcm
    # 逐模数验证有限 Selberg 二次型、最优权重和实际筛余项。
    ps=(2,3,5,7)
    P=prod(ps)
    def mu(d):
        return (-1)**sum(d%p==0 for p in ps)
    count=0
    for N in range(4,102,2):
        def rho(d):
            return prod(1 if N%p==0 else 2 for p in ps if d%p==0)
        def w(d):
            return F(rho(d),d)
        def k(d):
            return prod((1/w(p)-1 for p in ps if d%p==0),start=F(1))
        for L in (1,3,7,15,35,210):
            D=[d for d in range(1,min(P,L)+1) if P%d==0]
            H=sum(1/k(r) for r in D)
            y={r:F(mu(r))/(k(r)*H) for r in D}
            lam={d:sum(mu(r//d)*y[r] for r in D if r%d==0)/w(d) for d in D}
            require(lam[1]==1,"Selberg 权重约束")
            require(all(sum(w(d)*lam[d] for d in D if d%r==0)==y[r] for r in D),"Selberg 反演")
            Q=sum(lam[d]*lam[e]*w(lcm(d,e)) for d in D for e in D)
            require(Q==1/H==sum(k(r)*y[r]**2 for r in D),"Selberg 最优二次型")
            S=sum(gcd(x*(N-x),P)==1 for x in range(2,N-1))
            upper=(N-3)/H+sum(abs(lam[d]*lam[e])*rho(lcm(d,e)) for d in D for e in D)
            require(S<=upper,"实际筛余项")
            r=sum(trial(x) and trial(N-x) for x in range(2,N-1))
            require(r<=upper+2*len(ps),"二元表示上界")
            count+=1
    # 精确的有限阶梯覆盖，不依赖 G 的无限形式。
    B=20
    primes=[p for p in range(3,202,2) if trial(p)]
    require(all(q-p<=B-2 for p,q in zip(primes,primes[1:])),"阶梯间距")
    require(all(any(trial(p) and trial(n-p) for p in range(2,n-1)) for n in range(4,B+1,2)),"有限二元输入")
    ladder=0
    for n in range(7,primes[-1]+B+1,2):
        require(any(4<=n-p<=B for p in primes),"阶梯格点覆盖")
        ladder+=1
    # 检查 gcd 除数上界与离散模型全圆周系数。
    gc=0
    for n in range(1,101):
        for q in range(1,101):
            g=gcd(n,q)
            require(g<=sum(d for d in range(1,g+1) if g%d==0),"gcd 除数上界")
            gc+=1
    tri=0
    for X in range(2,81):
        for n in range(2,X+2):
            require(sum(1<=n-m<=X for m in range(1,X+1))==n-1,"离散积分全圆周系数")
            tri+=1
    print(f"第二轮严审：Selberg参数组 {count}，阶梯格点 {ladder}，gcd {gc}，离散系数 {tri}")

def review3_audit():
    def omega(n):
        count=0
        for p in range(2,isqrt(n)+1):
            while n%p==0:
                count+=1
                n//=p
        return count+int(n>1)
    parity=0
    for k in range(1,5):
        ps=[2,3,5,7][:k]
        P=prod(ps)
        ds=[d for d in range(1,P+1) if P%d==0]
        qs=[q for q in range(11,200) if trial(q)]
        plus=[];minus=[]
        for e,q in zip(ds,qs):
            a,b=e*q,e*q*q
            if omega(a)%2:a,b=b,a
            plus.append(a);minus.append(b)
        require(len(plus)==len(minus)==len(ds),"奇偶数据范围")
        require(all(omega(m)%2==0 for m in plus) and all(omega(m)%2==1 for m in minus),"奇偶分类")
        for d in ds:
            require(sum(m%d==0 for m in plus)==sum(m%d==0 for m in minus),"除数数据相同")
            parity+=1
    weighted=triples=0
    for N in range(4,602,2):
        A=[N-p for p in range(2,N-1) if trial(p)]
        for z in (2,3,5,7,11):
            B=[m for m in A if all(m%p for p in range(2,z+1) if trial(p))]
            y=max(z,next(t for t in range(1,N+1) if t**3>=N))
            qs=[q for q in range(z+1,y+1) if trial(q)]
            p2=sum(omega(m)<=2 for m in B)
            require(all(1-sum(m%q==0 for q in qs)<=int(omega(m)<=2) for m in B),"加权逐点")
            require(p2>=len(B)-sum(m%q==0 for q in qs for m in B),"加权下界")
            weighted+=1
            if z**4<N:continue
            ps=[p for p in range(z+1,N) if trial(p)]
            t=0
            for q in ps:
                if q**3>N-2:break
                for r in ps:
                    if r<q:continue
                    if q*r*r>N-2:break
                    for v in ps:
                        if v<r:continue
                        if q*r*v>N-2:break
                        t+=int(trial(N-q*r*v))
            require(p2==len(B)-t,"三因子转换")
            triples+=1
    shifts=0
    for N in range(7,202,2):
        C=[p for p in range(3,N-3,2) if trial(p)]
        def represented(m):
            return any(trial(p) and trial(m-p) for p in range(2,m-1))
        for sub in (C,C[::2],C[-3:]):
            E=sum(not represented(n) for n in range(4,N-2,2))
            if len(sub)>E:
                require(any(represented(N-p) for p in sub),"例外集移位")
            shifts+=1
    print(f"第三轮严审：奇偶除数数据{parity}，加权下界{weighted}，三因子{triples}，例外选择{shifts}")

def review4_audit():
    from fractions import Fraction as F
    ps=[p for p in range(2,31) if trial(p)]
    A=list(range(1,201))
    def sift(A,P):
        return sum(gcd(m,P)==1 for m in A)
    buchstab=0
    for z in range(2,21):
        for y in range(z,31):
            pz=prod(p for p in ps if p<z)
            py=prod(p for p in ps if p<y)
            rhs=sift(A,pz)-sum(sift([m for m in A if m%p==0],prod(q for q in ps if q<p)) for p in ps if z<=p<y)
            require(sift(A,py)==rhs,"Buchstab 严格端点")
            buchstab+=1
    product_checks=0
    for N in range(4,202,2):
        for z in range(2,31):
            primes=[p for p in ps if p<=z]
            lhs=prod((F(1) if N%p==0 else F(p-2,p-1) for p in primes),start=F(1))
            rhs=2*prod((F(p-1,p) for p in primes),start=F(1))*prod((1-F(1,(p-1)**2) for p in primes if p>2),start=F(1))*prod((F(p-1,p-2) for p in primes if p>2 and N%p==0),start=F(1))
            require(lhs==rhs,"一维局部乘积")
            product_checks+=1
    noncoprime=0
    for N in range(4,202,2):
        for d in range(2,101):
            h=gcd(d,N)
            if h==1:continue
            actual=[p for p in range(2,N-1) if trial(p) and (p-N)%d==0]
            expected=[h] if trial(h) and h<=N-2 and (h-N)%d==0 else []
            require(actual==expected,"非互素剩余类")
            noncoprime+=1
    from itertools import permutations
    split=0
    P0=2*3*5*7*11
    for t in range(1,5):
        for seq in permutations((2,3,5,7),t):
            for limit in (10,30,100,200):
                C=list(range(1,limit+1))
                m=1; P=P0; rhs=0
                for j,p in enumerate(seq):
                    P//=p
                    rhs+=(-1)**j*sift([n for n in C if n%m==0],P)
                    m*=p
                rhs+=(-1)**t*sift([n for n in C if n%m==0],P)
                require(sift(C,P0)==rhs,"例外模数交错筛")
                split+=1
    print(f"第四轮严审：Buchstab {buchstab}，一维乘积 {product_checks}，非互素类 {noncoprime}，交错筛 {split}")

def review5_audit():
    # Lambda 以素数 p 的形式基向量 e_p 表示 log p，进行精确整数比较。
    # 不把浮点对数近似当作恒等式证明。
    from collections import Counter
    X=120
    ps=[p for p in range(2,X+1) if trial(p)]
    mu=[0]*(X+1);mu[1]=1
    for n in range(2,X+1):
        mu[n]=-sum(mu[d] for d in range(1,n) if n%d==0)
    lam=[Counter() for _ in range(X+1)]
    for p in ps:
        k=p
        while k<=X:
            lam[k][p]=1;k*=p
    logs=[Counter() for _ in range(X+1)]
    for n in range(1,X+1):
        for d in range(1,n+1):
            if n%d==0: logs[n].update(lam[d])
    def add(out,c,k):
        for p,v in c.items():out[p]+=k*v
    checks=0
    for U in (1,2,5,11,30,120):
        for V in (1,3,7,12,40,120):
            ak=[Counter() for _ in range(X+1)]
            bm=[0]*(X+1)
            for d in range(1,X+1):
                for m in range(d,X+1,d):
                    if d>U: bm[m]+=mu[d]
                if d<=U:
                    for c in range(1,min(V,X//d)+1):
                        add(ak[d*c],lam[c],mu[d])
            for n in range(1,X+1):
                rhs=Counter(lam[n]) if n<=V else Counter()
                for d in range(1,n+1):
                    if n%d:continue
                    m=n//d
                    if d<=U:add(rhs,logs[m],mu[d])
                    add(rhs,ak[d],-1)
                    if d>U and m>V:add(rhs,lam[m],bm[d])
                require(all(rhs[p]==lam[n][p] for p in ps),f"Vaughan 四项系数 {n},{U},{V}")
                checks+=1
    # 复指数和检查采用数值容差；有限回归不是解析证明。
    from cmath import exp,pi
    from math import log
    bilinear=linear=geom=gauss=0
    def norm(t):return abs(t-round(t))
    def bound(t,L):return min(L,1/(2*norm(t))) if norm(t)>1e-12 else L
    for q in range(1,17):
        for a in range(q):
            alpha=a/q
            for M,L in ((0,1),(2,5),(7,12)):
                val=sum(exp(2j*pi*(n*alpha%1)) for n in range(M+1,M+L+1))
                require(abs(val)<=bound(alpha,L)+1e-8,"几何级数界")
                geom+=1
            for X0,M in ((20,5),(35,8)):
                coeff=[(-1)**m*(m%3+1) for m in range(1,M+1)]
                val=sum(coeff[m-1]*log(n)*exp(2j*pi*(m*n*alpha%1)) for m in range(1,M+1) for n in range(1,X0//m+1))
                upper=2*log(X0)*sum(abs(coeff[m-1])*bound(m*alpha,X0//m) for m in range(1,M+1))
                require(abs(val)<=upper+1e-8,"第一类和")
                linear+=1
            for X0 in (15,24,40):
                I=range(2,8);J=range(3,10)
                aa={m:complex((-1)**m,m%3) for m in I}
                bb={n:complex(n%4,(-1)**n) for n in J}
                val=sum(aa[m]*bb[n]*exp(2j*pi*(m*n*alpha%1)) for m in I for n in J if m*n<=X0)
                upper=sum(abs(v)**2 for v in aa.values())*sum(abs(v)**2 for v in bb.values())*(len(I)+2*sum(bound(h*alpha,len(I)) for h in range(1,len(J))))
                require(abs(val)**2<=upper+1e-7,"双曲线第二类和")
                bilinear+=1
    for p in (3,5,7,11,13,17,19,23):
        def chi(n):
            if n%p==0:return 0
            return 1 if pow(n%p,(p-1)//2,p)==1 else -1
        tau=sum(chi(a)*exp(2j*pi*a/p) for a in range(p))
        require(abs(abs(tau)**2-p)<1e-8,"Gauss 和模长")
        for n in range(p):
            val=sum(chi(a)*exp(2j*pi*(a*n%p)/p) for a in range(p))
            require(abs(val-chi(n)*tau)<1e-8,"Gauss 和频率")
            gauss+=1
    print(f"第五轮严审：Vaughan 精确系数{checks}，几何和{geom}，第一类{linear}，第二类{bilinear}，Gauss 频率{gauss}（后四类数值容差）")

def review6_audit():
    from fractions import Fraction as F
    def norm(t):
        r=t%1
        return min(r,1-r)
    def term(t,Y):
        d=norm(t)
        return min(Y,F(1,2)/d) if d else Y
    approx=block=weighted=divisor=0
    for b in range(1,31):
        for a in range(-b,b+1):
            alpha=F(a,b)
            for H in (1,2,3,5,10,20):
                require(any(norm(q*alpha)<=F(1,H) for q in range(1,H+1)),f"有理逼近 {alpha},{H}")
                approx+=1
    for q in range(2,21):
        harmonic=sum((F(1,j) for j in range(1,q+1)),F(0))
        for a in range(1,q):
            if gcd(a,q)!=1:continue
            for shift in (-1,0,1):
                alpha=F(a,q)+F(shift,q*q)
                for H in (1,q//2,q,2*q+1):
                    for Y in (1,7,100):
                        actual=sum(term(h*alpha,F(Y)) for h in range(1,H+1))
                        upper=(1+F(3*H,q))*(Y+2*q*harmonic)
                        require(actual<=upper,f"分块频率 {q},{a},{shift},{H},{Y}")
                        block+=1
                    X=max(2*q,H,8)
                    M=q//2
                    upper=q+2*q*harmonic
                    while M<H:
                        length=min(M,H-M)
                        upper+=(1+F(3*length,q))*(F(X,M)+2*q*harmonic)
                        M*=2
                    actual=sum(term(h*alpha,F(X,h)) for h in range(1,H+1))
                    require(actual<=upper,f"带权频率 {q},{a},{shift},{H}")
                    weighted+=1
    tau=[0]*501;d4=[0]*501
    for a in range(1,501):
        for n in range(a,501,a):tau[n]+=1
    for a in range(1,501):
        for b in range(1,500//a+1):
            for c in range(1,500//(a*b)+1):
                for n in range(a*b*c,501,a*b*c):d4[n]+=1
    for n in range(1,501):
        require(tau[n]**2<=d4[n],f"逐点约数矩 {n}")
        require(sum(t*t for t in tau[:n+1])<=sum(d4[:n+1])<=n*sum((F(1,j) for j in range(1,n+1)),F(0))**3,f"累计约数矩 {n}")
        divisor+=1
    print(f"第六轮精确回归：逼近 {approx}，分块 {block}，带权 {weighted}，约数矩 {divisor}；合计 {approx+block+weighted+divisor}")

def review7_audit():
    from fractions import Fraction as F
    from math import lcm
    from functools import lru_cache
    @lru_cache(None)
    def divisors(n):
        return tuple(d for d in range(1,n+1) if n%d==0)
    @lru_cache(None)
    def mu(n):
        return 1 if n==1 else -sum(mu(d) for d in divisors(n) if d!=n)
    @lru_cache(None)
    def phi(n):
        return sum(gcd(a,n)==1 for a in range(1,n+1))
    @lru_cache(None)
    def c(q,n):
        return sum(d*mu(q//d) for d in divisors(gcd(q,n)))
    point=norm=ortho=tail=0
    for q in range(1,121):
        for n in range(1,121):
            require(abs(c(q,n))<=gcd(q,n),"Ramanujan逐点界")
            point+=1
        for X in (1,2,7,20,60,121):
            require(sum(c(q,n)**2 for n in range(1,X+1))<=X*q*len(divisors(q)),"Ramanujan区间平方和")
            norm+=1
    for q in range(1,31):
        for r in range(1,31):
            T=lcm(q,r)
            require(sum(c(q,n%q)*c(r,n%r) for n in range(1,T+1))==T*phi(q)*(q==r),"Ramanujan全周期正交")
            ortho+=1
    for X in (5,20,60,120):
        for P in (1,2,5,10,20):
            for Q in (30,60,100):
                weights={q:F(mu(q)**2,phi(q)**2) for q in range(P+1,Q+1)}
                actual=sum(sum(w*c(q,n) for q,w in weights.items())**2 for n in range(1,X+1))
                bound=X*sum(w*(1+isqrt(q*len(divisors(q)))) for q,w in weights.items())**2
                require(actual<=bound,"有限尾范数有理数上界")
                tail+=1
    print(f"第七轮精确回归：逐点 {point}，平方和 {norm}，全周期正交 {ortho}，有限尾 {tail}；合计 {point+norm+ortho+tail}")

def review8_audit():
    from fractions import Fraction as F
    from itertools import product
    from math import lcm
    ps=(3,5,7); P=prod(ps)
    ds=[d for d in range(1,P+1) if P%d==0]
    C=prod(F(p*(p-2),(p-1)**2) for p in ps)
    def h(d,k):
        return prod((F(p-1,p-2)**k-1 for p in ps if d%p==0),start=F(1))
    def V(n):
        return 2*C*prod((F(p-1,p-2) for p in ps if n%p==0),start=F(1))
    point=moment=mix=crt=0
    for k in range(1,7):
        M=(2*C)**k*prod((1+h(p,k)/p for p in ps),start=F(1))
        require(sum(V(n)**k for n in range(1,P+1))/P==M,"有限Euler高阶矩")
        for n in range(1,2*P+1):
            require(V(n)**k==(2*C)**k*sum(h(d,k) for d in ds if n%d==0),"高阶矩逐点展开")
            point+=1
        for X in range(1,P+1):
            require(abs(sum(V(n)**k for n in range(1,X+1))-M*X)<=(2*C)**k*sum(h(d,k) for d in ds),"有限Euler矩取整误差")
            moment+=1
    for shifts in ((0,1,2),(0,3,6),(1,5,11),(0,7,15)):
        delta=prod(abs(a-b) for i,a in enumerate(shifts) for b in shifts[i+1:])
        for mods in product(ds,repeat=3):
            compatible=all((shifts[i]-shifts[j])%gcd(mods[i],mods[j])==0 for i in range(3) for j in range(i+1,3))
            L=lcm(*mods)
            actual=sum(all((n+a)%d==0 for a,d in zip(shifts,mods)) for n in range(L))
            require(actual==int(compatible),"多重CRT相容性")
            if compatible:
                require(delta%(prod(mods)//L)==0,"最小公倍数差值因子")
            crt+=1
        for ks in ((1,1,1),(1,2,3),(2,2,2),(3,1,2)):
            direct=sum(prod(V(n+a)**k for a,k in zip(shifts,ks)) for n in range(P))/P
            local=2**sum(ks)*prod((sum(prod((F(p,p-1) if (n+a)%p==0 else F(p*(p-2),(p-1)**2))**k for a,k in zip(shifts,ks)) for n in range(p))/p for p in ps),start=F(1))
            require(direct==local,"多移位局部平均")
            mix+=1
    print(f"第八轮精确回归：逐点 {point}，有限矩误差 {moment}，混合矩 {mix}，CRT {crt}；合计 {point+moment+mix+crt}")

def review9_audit():
    from fractions import Fraction as F
    from math import lcm,comb,factorial
    from functools import lru_cache
    @lru_cache(None)
    def ds(n):return tuple(d for d in range(1,n+1) if n%d==0)
    @lru_cache(None)
    def mu(n):return 1 if n==1 else -sum(mu(d) for d in ds(n) if d!=n)
    @lru_cache(None)
    def phi(n):return sum(gcd(a,n)==1 for a in range(n))
    @lru_cache(None)
    def c(q,n):return sum(d*mu(q//d) for d in ds(gcd(q,n)))
    chars={1:(1,),3:(0,1,-1),4:(0,1,0,-1),5:(0,1,-1,-1,1),8:(0,1,0,-1,0,-1,0,1)}
    def chi(r,n):return chars[r][n%r]
    def ind(r,q,n):return chi(r,n) if gcd(n,q)==1 else 0
    # 取差的模平方的全 Galois 迹；Ramanujan 和使检查完全整数化。
    gauss=0
    for r in chars:
        for m in range(1,13):
            q=r*m
            coeff=[ind(r,q,a) for a in range(q)]
            for a in range(r):coeff[a*m]-=mu(m)*chi(r,m)*chi(r,a)
            trace=sum(v*w*c(q,(a-b)%q) for a,v in enumerate(coeff) if v for b,w in enumerate(coeff) if w)
            require(trace==0,"诱导Gauss和精确迹")
            gauss+=1
    finite=domination=0
    for r in chars:
        for t in chars:
            L=lcm(r,t)
            for M in (L,2*L,3*L):
                for N in range(2,18,2):
                    K=F(M*sum(ind(r,M,x)*ind(t,M,N-x) for x in range(M)),phi(M)**2)
                    rhs=F(0)
                    for q in ds(M):
                        if q%L:continue
                        v=sum(ind(r,q,x)*ind(t,q,y)*c(q,(x+y-N)%q) for x in range(q) if ind(r,q,x) for y in range(q) if ind(t,q,y))
                        rhs+=F(v,phi(q)**2)
                    require(K==rhs,"广义局部计数有限Fourier展开")
                    finite+=1
                    ordinary=F(M*sum(gcd(x*(N-x),M)==1 for x in range(M)),phi(M)**2)
                    require(abs(K)<=ordinary,"有限支配")
                    domination+=1
    beta=0
    for a in range(1,13):
        for b in range(1,13):
            require(sum(F((-1)**j*comb(b-1,j),a+j) for j in range(b))==F(factorial(a-1)*factorial(b-1),factorial(a+b-1)),"整数Beta积分")
            beta+=1
    print(f"第九轮精确回归：诱导Gauss {gauss}，有限Fourier {finite}，局部支配 {domination}，Beta {beta}；合计 {gauss+finite+domination+beta}")

def review10_audit():
    from fractions import Fraction as F
    from itertools import product
    from math import lcm
    C={1:(1,),3:(0,1,-1),4:(0,1,0,-1),5:(0,1,-1,-1,1),8:(0,1,0,-1,0,-1,0,1)}
    def chi(r,x):return C[r][x%r]
    def local(r,s,N,M):
        a=[x for x in range(M) if gcd(x*(N-x),M)==1]
        return F(sum(chi(r,x)*chi(s,N-x) for x in a),len(a))
    checks=[0]*5
    for r,s in product(C,repeat=2):
        L=lcm(r,s)
        for N in range(2,82,2):
            for M in (L,2*L,3*L,5*L):
                require(local(r,s,N,M)==local(r,s,N,L),"局部提升不变性")
                checks[0]+=1
            if r==s and r>1 and N%r==0:
                require(local(r,s,N,L)==chi(r,-1) and local(1,r,N,L)==0,"实特征对角符号")
                checks[1]+=1
            if (r,s) in [(4,1),(1,4),(8,1),(1,8),(4,8),(8,4)]:
                require(local(r,s,N,L)==0,"不等导子指数")
                checks[2]+=1
    for r in (3,4,5,8):
        for N in range(2,202,2):
            expected=F(-chi(r,N),r-2) if r in (3,5) and gcd(r,N)==1 else F(0)
            require(local(1,r,N,r)==expected,"混合项公式")
            checks[3]+=1
    for X,C0,Y in product((10,37,100,250),(1,2,6,15),(1,3,7,12)):
        R=list(range(Y,Y+7))
        actual=sum(any(C0*n%r==0 for r in R) for n in range(1,X+1))
        require(actual<=F(len(R)*C0*X,Y),"整除异常数")
        checks[4]+=1
    print(f"第十轮精确回归：局部提升、对角、消失、混合项、整除 {checks}；合计 {sum(checks)}")

def review11_audit():
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import product
    from math import lcm
    @lru_cache(None)
    def ds(n):return tuple(d for d in range(1,n+1) if n%d==0)
    @lru_cache(None)
    def mu(n):return 1 if n==1 else -sum(mu(d) for d in ds(n) if d!=n)
    @lru_cache(None)
    def phi(n):return sum(gcd(x,n)==1 for x in range(n))
    @lru_cache(None)
    def ram(q,n):return sum(d*mu(q//d) for d in ds(gcd(q,n)))
    def trace_zero(c,m):
        nz=[(i,v) for i,v in enumerate(c) if v]
        return sum(v*w*ram(m,(i-j)%m) for i,v in nz for j,w in nz)==0
    def allchars(p,a):
        q=p**a;m=phi(q);units=[x for x in range(q) if gcd(x,q)==1]
        if p!=2 or a<=2:
            g=next(g for g in units if len({pow(g,k,q) for k in range(m)})==m)
            ex=[{pow(g,k,q):j*k%m for k in range(m)} for j in range(m)]
        else:
            order=m//2
            ex=[{((-1)**e*pow(5,k,q))%q:(j*e*(m//2)+2*l*k)%m for e in (0,1) for k in range(order)} for j in (0,1) for l in range(order)]
        def cond(chi):
            for b in range(a+1):
                reduced={};ok=True
                for u,e in chi.items():
                    v=u%(p**b)
                    if v in reduced and reduced[v]!=e:ok=False;break
                    reduced[v]=e
                if ok:return b
            raise AssertionError("导子")
        return q,m,units,[c for c in ex if cond(c)==a],cond
    checks=rel=tails=0
    for p,a in [(3,1),(5,1),(7,1),(3,2),(5,2),(2,2),(2,3),(2,4)]:
        q,m,units,chars,cond=allchars(p,a)
        for c,d in product(chars,repeat=2):
            b=cond({u:(c[u]+d[u])%m for u in units})
            for N in range(q):
                counts=[0]*m
                for x in units:
                    y=(N-x)%q
                    if y in d:counts[(c[x]+d[y])%m]+=1
                if b==0:
                    counts[d[q-1]]-=ram(q,N)
                    require(trace_zero(counts,m),"主乘积Jacobi精确符号")
                else:
                    nz=[(j,v) for j,v in enumerate(counts) if v]
                    square=[0]*m
                    for j,v in nz:
                        for k,w in nz:square[(j-k)%m]+=v*w
                    want=p**(2*a-b) if N%p**(a-b)==0 and N%p**(a-b+1)!=0 else 0
                    square[0]-=want
                    require(trace_zero(square,m),"非主乘积Jacobi精确平方模")
                checks+=1
                if N%2==0 or p!=2:
                    den=sum(gcd(x*(N-x),q)==1 for x in range(q))
                    if den and b:
                        want=p**(2*a-b) if N%p**(a-b)==0 and N%p**(a-b+1)!=0 else 0
                        require(want*p**b<=9*den**2,"局部导子相对平方界")
                        rel+=1
    C={1:(1,),3:(0,1,-1),4:(0,1,0,-1),5:(0,1,-1,-1,1),8:(0,1,0,-1,0,-1,0,1)}
    def K(r,s,M,N):
        return F(M*sum(C[r][x%r]*C[s][(N-x)%s] for x in range(M) if gcd(x*(N-x),M)==1),phi(M)**2)
    for r,s in product(C,repeat=2):
        L=lcm(r,s)
        for t in (1,2,3,5,6,7,10,11,14,15):
            if gcd(L,t)>1 or mu(t)==0:continue
            for N in range(2,42,2):
                coeff=sum(mu(t//d)*K(r,s,L*d,N) for d in ds(t))
                require(coeff==K(r,s,L,N)*F(ram(t,N),phi(t)**2),"有限系数乘法分解")
                tails+=1
    print(f"第十一轮精确回归：Jacobi {checks}，局部相对界 {rel}，有限系数 {tails}；合计 {checks+rel+tails}")

def review12_audit():
    from fractions import Fraction as F
    from itertools import product
    from math import lcm
    from functools import lru_cache
    C={1:(1,),3:(0,1,-1),4:(0,1,0,-1),5:(0,1,-1,-1,1),8:(0,1,0,-1,0,-1,0,1)}
    @lru_cache(None)
    def ds(n):return tuple(d for d in range(1,n+1) if n%d==0)
    @lru_cache(None)
    def mu(n):return 1 if n==1 else -sum(mu(d) for d in ds(n) if d!=n)
    @lru_cache(None)
    def phi(n):return sum(gcd(a,n)==1 for a in range(n))
    @lru_cache(None)
    def ram(q,n):return sum(d*mu(q//d) for d in ds(gcd(q,n)))
    def omega(n):return sum(n%p==0 for p in ds(n) if p>1 and all(p%d for d in range(2,isqrt(p)+1)))
    counts=[0]*4
    for r,s in product(C,repeat=2):
        L=lcm(r,s);units=[x for x in range(L) if gcd(x,L)==1]
        vals={x:C[r][x%r]*C[s][x%s] for x in units}
        def factors(d):
            groups={}
            for x,v in vals.items():
                k=x%d
                if k in groups and groups[k]!=v:return False
                groups[k]=v
            return True
        D=next(d for d in ds(L) if factors(d))
        for N in range(2,202,2):
            W=[x for x in units if gcd(N-x,L)==1]
            ratio=F(sum(C[r][x%r]*C[s][(N-x)%s] for x in W),len(W))
            M=L//gcd(L,N)
            if ratio:
                require(M%D==0 and mu(M//D)!=0 and gcd(M//D,D)==1,"剩余整除支集")
            counts[0]+=1
            require(ratio**2*M<=9**omega(M),"剩余整除相对平方界")
            counts[1]+=1
            ps=[p for p in (2,3,5,7,11) if L%p]
            P=prod(ps)
            bL=F(L*len(W),phi(L)**2)*ratio
            coefficients=[bL*F(ram(t,N),phi(t)**2) for t in ds(P)]
            budget=prod((1+F(2,p*(p-2)) for p in ps if p>2),start=F(1))
            require(sum(abs(x) for x in coefficients)<=budget*abs(sum(coefficients)),"绝对系数预算")
            counts[2]+=1
    for L,X,K in product(range(1,101),(30,100,300),(1,2,5,10)):
        actual=sum(L//gcd(L,n)<=K for n in range(1,X+1))
        bound=sum(X*d//L for d in ds(L) if d<=K)
        require(actual<=bound<=F(X*K*len(ds(L)),L),"导子异常计数")
        counts[3]+=1
    print(f"第十二轮精确回归：支集、相对界、绝对系数、异常计数 {counts}；合计 {sum(counts)}")

def review13_audit():
    from math import gcd,lcm
    from itertools import product
    from functools import lru_cache
    from fractions import Fraction as F
    @lru_cache(None)
    def ds(n):return tuple(d for d in range(1,n+1) if n%d==0)
    @lru_cache(None)
    def mu(n):return 1 if n==1 else -sum(mu(d) for d in ds(n) if d!=n)
    @lru_cache(None)
    def ram(m,n):return sum(d*mu(m//d) for d in ds(gcd(m,n)))
    def trace(c,m):
        nz=[(j,v) for j,v in enumerate(c) if v]
        return sum(v*w*ram(m,(j-k)%m) for j,v in nz for k,w in nz)
    def allchars(p,a):
        q=p**a;units=[x for x in range(q) if gcd(x,q)==1];m=len(units)
        if p!=2 or a<=2:
            g=next(g for g in units if len({pow(g,k,q) for k in range(m)})==m)
            ex=[{pow(g,k,q):j*k%m for k in range(m)} for j in range(m)]
        else:
            order=m//2
            ex=[{((-1)**e*pow(5,k,q))%q:(j*e*(m//2)+2*l*k)%m for e in (0,1) for k in range(order)} for j in (0,1) for l in range(order)]
        def cond(c):
            for b in range(a+1):
                r={}
                for x,v in c.items():
                    k=x%p**b
                    if k in r and r[k]!=v:break
                    r[k]=v
                else:return b
            raise AssertionError("导子")
        return q,m,units,ex,cond
    counts=[0,0,0]
    for p,a in [(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(5,1),(5,2),(7,1)]:
        q,m,units,chars,cond=allchars(p,a)
        for c,d in product(chars,repeat=2):
            b1,b2=cond(c),cond(d)
            if max(b1,b2)!=a:continue
            b=cond({x:(c[x]+d[x])%m for x in units})
            for N in range(q):
                if p==2 and N%2:continue
                W=[x for x in units if (N-x)%q in d];den=len(W)
                M=q//gcd(q,N)
                if 36%M==0 and 3%(p**abs(b1-b2))==0 and 36%(p**b)==0:continue
                coeff=[0]*m
                for x in W:coeff[(c[x]+d[(N-x)%q])%m]+=1
                sq=[0]*m
                for j,v in enumerate(coeff):
                    for k,w in enumerate(coeff):sq[(j-k)%m]+=v*w
                # 校验平方模与目标值之差的模平方Galois迹；迹为零才保证代数差为零。
                if b1!=b2 and a>=2:
                    require(trace(sq,m)==0,"不等导子局部迹")
                elif b1!=b2:
                    want=0 if N%p==0 else 1
                    sq[0]-=want;require(trace(sq,m)==0 and 4*want<=3*den**2,"混合项间隙")
                else:
                    want=(p**(2*a-b) if N%p**(a-b)==0 and N%p**(a-b+1)!=0 else 0) if b else ram(q,N)**2
                    sq[0]-=want;require(trace(sq,m)==0 and 4*want<=3*den**2,"Jacobi间隙")
                counts[0]+=1
    for L,X,Y in product(range(1,151),(50,100,300),(2,5,10)):
        require(sum(L//gcd(L,n)<=Y for n in range(1,X+1))<=sum(X*d//L for d in ds(L) if d<=Y),"异常整数计数")
        counts[1]+=1
    for w in product((F(0),F(1,3),F(2,3),F(1)),repeat=4):
        for g in product(range(2),repeat=4):
            require(sum(w[i]*w[j] for i in range(4) for j in range(4) if g[i]!=g[j])==sum(w)**2-sum(sum(w[i] for i in range(4) if g[i]==k)**2 for k in range(2)),"分组权重")
            counts[2]+=1
    print(f"第十三轮精确回归：局部间隙、异常计数、跨组权重 {counts}；合计 {sum(counts)}")

def review14_audit():
    from itertools import product
    ps=[n for n in range(2,2001) if trial(n)]
    def fac(n):
        a=[]
        for p in ps:
            if p*p>n:break
            while n%p==0:a.append(p);n//=p
        if n>1:a.append(n)
        return a
    fs={n:fac(n) for n in range(2,2001)}
    counts=[0,0,0,0]
    # 有理幂边界通过整数幂精确判定；包括小于正文阈值的边界压力测试。
    for N in range(4,1201,2):
        A=[N-p for p in ps if p<=N-2 and gcd(p,N)==1 and p**3>=N]
        B=[m for m in A if fs[m][0]**8>=N]
        triples=[]
        for i,q in enumerate(ps):
            if q**8<N:continue
            if q**3>=N:break
            for j in range(i,len(ps)):
                r=ps[j]
                if r**3<N:continue
                if q*r*r>N-2:break
                for s in ps[j:]:
                    m=q*r*s
                    if m>N-2:break
                    if gcd(m,N)>1:continue
                    triples.append(N-m)
        require(len(set(triples))==len(triples),"转换三元组唯一性")
        C=set(p for p in triples if all(q**3>=N for q in fs[p]))
        good=sum(len(fs[m])<=2 and len(set(fs[m]))==len(fs[m]) for m in B)
        penalty=sum(sum(q**3<N for q in set(fs[m])) for m in B)
        rep=sum(len(set(fs[m]))!=len(fs[m]) for m in B)
        for m in B:
            f=fs[m];k=sum(q**3<N for q in set(f));I=int(N-m in C and len(f)==3)
            if len(set(f))==len(f):
                require(2-k-I<=2*int(len(f)<=2),"逐点半权下界")
                counts[0]+=1
        require(2*good>=2*len(B)-penalty-len(C)-2*rep,"有限半权下界")
        counts[1]+=1
        zmin=next(k for k in range(2,N+1) if k**8>=N)
        require(rep<=N//(zmin-1),"重复因子上界")
        counts[2]+=1
    for D,z,y in product((30,80,150,300),(2,3,5,7),(8,12,19)):
        seen=set()
        for q in ps:
            if not z<=q<y:continue
            for d in range(1,D//q+1):
                if d>1 and (len(fs[d])!=len(set(fs[d])) or max(fs[d])>=z):continue
                require(q*d not in seen,"中间素因子模数单射")
                seen.add(q*d);counts[3]+=1
    print(f"第十四轮精确回归：逐点半权、总下界、重复因子、模数单射 {counts}；合计 {sum(counts)}")

def review15_audit():
    from fractions import Fraction as F
    n=512; a=F(1,8); b=F(1,3); h=(b-a)/n
    lower=F(0); upper=F(0)
    def bounds(x):
        v=(x-1)/(x+1)
        s=2*sum((v**(2*k+1)/(2*k+1) for k in range(12)),F(0))
        return s,s+2*v**25/(25*(1-v*v))
    for j in range(n):
        t=a+j*h
        upper+=h*bounds(2-3*t)[1]/(t*(1-t))
        t+=h
        lower+=h*bounds(2-3*t)[0]/(t*(1-t))
    require(h==F(5,12288),"积分网格")
    require(lower>F(362,1000) and upper<F(364,1000),"转换积分有理证书")
    require(bounds(F(3,2))[0]>F(81,200),"对数下界")
    require(F(81,200)-F(364,1000)>F(1,25),"主项间隙")
    print("转换积分精确证书通过：512个子区间，0.362<c<0.364，主项间隙>0.04")


def review17_audit():
    """转换集合的有限几何分块及精确剩余类误差。"""
    from fractions import Fraction as F
    checks=0
    for N in range(256, 4097, 128):
        X=N-2
        ps=[p for p in range(2,X+1) if trial(p) and N%p]
        qs=[p for p in ps if p**8>=N and p**3<N]
        big=[p for p in ps if p**3>=N]
        # 不用浮点根；直接以最小合格素数为起点的有限分块。
        # 正文以 z 为起点，证明对任何覆盖首因子的半开分块均成立。
        if not qs:
            continue
        original=set()
        for q in qs:
            for i,r in enumerate(big):
                if q*r*r>X:
                    break
                for t in big[i:]:
                    if q*r*t>X:
                        break
                    original.add(N-q*r*t)
        w=F(qs[0])
        outer=set()
        while w<=qs[-1]:
            Q=[q for q in qs if w<=q<w*F(5,4)]
            B=set()
            bound=X*w.denominator//w.numerator
            for i,r in enumerate(big):
                if r*r>bound:
                    break
                for t in big[i:]:
                    if r*t>bound:
                        break
                    B.add(r*t)
            block={N-q*b for q in Q for b in B}
            require(len(block)==len(Q)*len(B) and not outer.intersection(block),"转换分块单射")
            require(all(4*(N-n)<5*X for n in block),"分块放宽界")
            outer.update(block)
            checks+=1
            small=[p for p in range(2,30) if trial(p) and p**3<N]
            for d in [1]+small+[p*q for i,p in enumerate(small) for q in small[i+1:]]:
                T=sum(n%d==0 for n in block)
                if gcd(d,N)>1:
                    require(T==0,"非互素模数")
                else:
                    G=[u for u in range(d) if gcd(u,d)==1]
                    a={u:sum(q%d==u for q in Q) for u in G}
                    b={u:sum(k%d==u for k in B) for u in G}
                    A=F(sum(a.values()),len(G)); C=F(len(B),len(G))
                    E=sum((a[u]-A)*(b[N*pow(u,-1,d)%d]-C) for u in G)
                    require(T==A*len(B)+E,"分块余项恒等式")
                    require(E*E<=sum((v-A)**2 for v in a.values())*sum((v-C)**2 for v in b.values()),"分块余项方差界")
                checks+=1
            w*=F(5,4)
        require(original<=outer,"转换集合包含关系")
        checks+=1
    print(f"第十七轮有限分块及余项回归：{checks}项")



def review18_audit():
    """首素因子互素中心修正：精确有理数有限检验。"""
    from fractions import Fraction as F
    from itertools import combinations
    phi={d:sum(gcd(k,d)==1 for k in range(1,d+1)) for d in range(1,129)}
    checks=0
    for N in range(256,2049,128):
        ps=[p for p in range(2,60) if trial(p) and N%p]
        Q=[p for p in ps if p**8>=N and p**3<N]
        P=[p for p in ps if p**3<N]
        ds=[1]+P+[p*q for p,q in combinations(P,2)]
        for D in (1,8,16,32,64,128):
            eligible=[d for d in ds if d<=D]
            H=sum((F(1,t) for t in range(1,D+1)),F(0))
            for k in range(len(Q)+1):
                qs=Q[:k]
                lhs=sum((F(sum(d%q==0 for q in qs),phi[d]) for d in eligible),F(0))
                rhs=sum((F(1,q-1)*sum((F(1,phi[t]) for t in range(1,D//q+1)),F(0)) for q in qs),F(0))
                bound=F(len(qs),min(qs)-1)*H*H if qs else F(0)
                require(lhs<=rhs<=bound,"首因子中心修正")
                checks+=1
    print(f"第十八轮首因子中心修正：{checks}项精确有限回归")



def review19_audit():
    """大导子几何分块的有限预算回归（不验证解析大筛本身）。"""
    from fractions import Fraction as F
    n=0
    for start in range(2,40):
        for D in range(1,180):
            R=start
            rs=[]
            while R<=D:
                rs.append(R)
                R*=2
            require(sum((F(1,r) for r in rs),F(0))<=F(2,start),"导子倒数几何和")
            require(sum(rs)<=2*D,"导子正幂几何和")
            n+=1
    m=0
    for u in range(1,18):
        for v in range(1,18):
            for r in range(1,22):
                require((u*u+4*r*r)*(v*v+4*r*r)<=(u*v+2*r*(u+v)+4*r*r)**2,"大筛根式展开")
                m+=1
    print(f"第十九轮有限预算回归：几何和{n}组，平方支集根式{m}组")



def review20_audit():
    """有限中心修正及有符号扩大集合；不验证渐近解析定理。"""
    from fractions import Fraction as F
    ps=[p for p in range(2,600) if trial(p)]
    checks=[0,0,0]
    for N in range(256,600,2):
        qs=[q for q in ps if q**8>=N and q**3<N and N%q]
        big=[p for p in ps if p**3>=N and N%p]
        zps=[p for p in ps if p**8<N]
        A={N-p for p in ps if p<=N-2 and p**3>=N and N%p}
        M=len(A)
        def g(d):
            if gcd(d,N)>1:
                return F(0)
            return F(1,sum(gcd(k,d)==1 for k in range(1,d+1)))
        def rem(d):
            return sum(x%d==0 for x in A)-M*g(d)
        for q in qs:
            Aq={x for x in A if x%q==0}
            for d in [1]+zps+[p*r for i,p in enumerate(zps) for r in zps[i+1:]]:
                require(sum(x%d==0 for x in Aq)-len(Aq)*g(d)==rem(q*d)-rem(q)*g(d),"子集余项中心修正")
                checks[0]+=1
        if not qs:
            continue
        for factor in [F(5,4),F(3,2),F(7,4)]:
            w=F(qs[0])
            D=set()
            C={N-q*r*s for q in qs for r in big for s in big if r<=s and q*r*s<=N-2}
            while w<=qs[-1]:
                Q=[q for q in qs if w<=q<w*factor]
                B={r*s for r in big for s in big if r<=s and w*r*s<=N-2}
                D.update(N-q*b for q in Q for b in B)
                w*=factor
            require(C<=D and all(N-n<factor*N for n in D) and 0 not in D,"扩大集合包含及放宽界")
            weights=Counter(map(abs,D))
            for d in range(1,41):
                require(sum(n%d==0 for n in D)==sum(a for n,a in weights.items() if n%d==0),"绝对值整除加权")
                require(sum(gcd(n,d)==1 for n in D)==sum(a for n,a in weights.items() if gcd(n,d)==1),"绝对值筛加权")
                checks[1]+=1
            checks[2]+=1
    require(checks==[724,20160,504],"第二十轮计数口径")
    print(f"第二十轮有限回归：{checks}；共{sum(checks)}组")



def review22_audit():
    """原转换集合精确计数、端点及空集边界；不检验渐近定理。"""
    from bisect import bisect_right
    from fractions import Fraction as F
    ps=[p for p in range(2,2049) if trial(p)]
    checks=[0,0,0,0]
    diag=0
    for N in range(256,2049,2):
        X=N-2
        Q=[q for q in ps if q**8>=N and q**3<N]
        B=[p for p in ps if p**3>=N and p<=X]
        products=set()
        coprime=set()
        count=0
        for q in Q:
            for i,r in enumerate(B):
                if q*r*r>X:
                    break
                count+=bisect_right(ps,X//(q*r))-bisect_right(ps,r)+1
                for t in B[i:]:
                    if q*r*t>X:
                        break
                    k=q*r*t
                    require(k not in products,"原转换乘积单射")
                    products.add(k)
                    if r==t:
                        diag+=1
                    if gcd(k,N)==1:
                        coprime.add(k)
        require(count==len(products),"原转换集合精确素数计数")
        checks[0]+=1
        deleted=sum(X//p for p in ps if N%p==0 and p**8>=N)
        require(len(products)-len(coprime)<=deleted,"非互素乘积删除上界")
        checks[1]+=1
        for v in ps[:12]:
            def g(p):
                return F(0) if N%p==0 else F(1,p-1)
            less=F(1)
            incl=F(1)
            for p in ps:
                if p>v:
                    break
                incl*=1-g(p)
                if p<v:
                    less*=1-g(p)
            require(incl==less*(1-g(v)),"严格筛端点因子")
            checks[2]+=1
        require(sum([])==0,"空集合总量")
        checks[3]+=1
    require(checks==[897,897,10764,897] and diag==4809,"第二十二轮回归计数")
    print(f"第二十二轮有限回归：{checks}；共{sum(checks)}组；枚举含{diag}个对角三元组")



def review23_audit():
    """缩小分块的有限边缘区间、整除界与真实中心相减。"""
    from fractions import Fraction as F
    ps=[p for p in range(2,1501) if trial(p)]
    phi={d:sum(gcd(a,d)==1 for a in range(1,d+1)) for d in range(1,65)}
    checks=[0,0,0]
    extras=neg=0
    for N in range(256,1501,4):
        X=N-2
        Q=[q for q in ps if q**8>=N and q**3<N and N%q]
        big=[r for r in ps if r**3>=N and N%r]
        if not Q:
            continue
        C=set()
        for q in Q:
            for i,r in enumerate(big):
                if q*r*r>X:
                    break
                for t in big[i:]:
                    if q*r*t>X:
                        break
                    C.add(N-q*r*t)
        for eta in (F(1,3),F(1,8),F(1,16)):
            # 以最小合格素数为起点测试任意覆盖首因子的半开分块。
            w=F(Q[0])
            outer=set()
            while w<=Q[-1]:
                qs=[q for q in Q if w<=q<w*(1+eta)]
                if qs:
                    bound=X*w.denominator//w.numerator
                    bs=set()
                    for i,r in enumerate(big):
                        if r*r>bound:
                            break
                        for t in big[i:]:
                            if r*t>bound:
                                break
                            bs.add(r*t)
                    outer.update(N-q*b for q in qs for b in bs)
                w*=1+eta
            E=outer-C
            require(C<=outer and all(2-eta*X<n<2 for n in E) and len(E)<=eta*X+1,"边缘区间包含与基数")
            checks[0]+=1
            extras+=len(E)
            neg+=sum(n<0 for n in E)
            for d in range(1,65):
                e=sum(n%d==0 for n in E)
                a=sum(n%d==0 for n in C)
                b=sum(n%d==0 for n in outer)
                require(e<=eta*X/d+1,"边缘区间倍数上界")
                checks[1]+=1
                require(F(a)-F(len(C),phi[d])==(F(b)-F(len(outer),phi[d]))-(F(e)-F(len(E),phi[d])),"真实中心精确相减")
                checks[2]+=1
    require(checks==[924,59136,59136] and extras==691 and neg==679,"第二十三轮回归计数")
    print(f"第二十三轮有限回归：{checks}；共{sum(checks)}组，边缘元素混合计数{extras}，其中负数{neg}")



def review24_audit():
    """Ramanujan平方的非负局部展开及尖锐区间上界。"""
    from fractions import Fraction as F
    Q,X=360,720
    mu=[1]*(Q+1)
    phi=list(range(Q+1))
    ps=[]
    for p in range(2,Q+1):
        if phi[p]==p:
            ps.append(p)
            for d in range(p,Q+1,p):
                phi[d]-=phi[d]//p
                mu[d]*=-1
            for d in range(p*p,Q+1,p*p):
                mu[d]=0
    checks=[0,0,0]
    endpoints=0
    for q in range(1,Q+1):
        ds=[d for d in range(1,q+1) if q%d==0]
        h={1:1}
        rem=q
        for p in ps:
            if rem%p:
                continue
            k=0
            while rem%p==0:
                rem//=p
                k+=1
            h={d*e:a*b for d,a in h.items()
               for e,b in [(p**(k-1),p**(2*k-2)),(p**k,p**(2*k-1)*(p-2))]}
        require(sum(F(v,d) for d,v in h.items())==phi[q],"非负展开整周期平均")
        checks[0]+=1
        acc=0
        for n in range(1,X+1):
            c=sum(d*mu[q//d] for d in ds if n%d==0)
            require(c*c==sum(v for d,v in h.items() if n%d==0),"Ramanujan平方局部展开")
            checks[1]+=1
            acc+=c*c
            require(acc<=n*phi[q],"有限区间尖锐上界")
            if n%q==0:
                require(acc==n*phi[q],"整周期取等号")
                endpoints+=1
            checks[2]+=1
    require(checks==[360,259200,259200] and endpoints==4502,"第二十四轮回归计数")
    print(f"第二十四轮精确回归：{checks}；共{sum(checks)}组，另核对{endpoints}个整周期取等端点")



def review25_audit():
    """有限奇素数乘积的无约束边际分解与移位局部平均。"""
    from fractions import Fraction as F
    from itertools import product
    from math import lcm
    ps=(3,5,7)
    ds=[prod(p for p,b in zip(ps,bits) if b)
        for bits in product((0,1),repeat=len(ps))]
    checks=[0,0,0]
    for ks in [(1,1),(1,2),(2,2),(1,1,1),(1,2,3)]:
        m=len(ks)
        h=[{d:prod((F(p-1,p-2)**k-1 for p in ps if d%p==0),start=F(1))
            for d in ds} for k in ks]
        marg=[{d:F(0) for d in ds} for _ in ks]
        total=F(0)
        for tup in product(ds,repeat=m):
            w=prod((h[j][d] for j,d in enumerate(tup)),start=F(1))/lcm(*tup)
            total+=w
            for j,d in enumerate(tup):
                marg[j][d]+=w
        rhs=prod((1+(prod((1+h[j][p] for j in range(m)),start=F(1))-1)/p
                  for p in ps),start=F(1))
        require(total==rhs,"无约束主项Euler乘积")
        checks[0]+=1
        for j in range(m):
            for d in ds:
                v=F(1)
                for p in ps:
                    other=prod((1+h[i][p] for i in range(m) if i!=j),start=F(1))
                    v*=h[j][p]*other/p if d%p==0 else 1+(other-1)/p
                require(v==marg[j][d],"固定除数边际主项")
                checks[1]+=1
        for shifts in product(range(5),repeat=m):
            direct=sum((prod((sum(h[j][d] for d in ds if (n+shifts[j])%d==0)
                        for j in range(m)),start=F(1))
                        for n in range(1,106)),F(0))/105
            loc=prod((sum((prod((1+h[j][p] if (t+shifts[j])%p==0 else F(1)
                       for j in range(m)),start=F(1)) for t in range(p)),F(0))/p
                       for p in ps),start=F(1))
            require(direct==loc,"混合矩局部平均含重复移位")
            checks[2]+=1
    require(checks==[5,96,325],"第二十五轮回归计数")
    print(f"第二十五轮有限回归：{checks}；共{sum(checks)}组")



def review26_audit():
    """公共绝对尾包络的有限素数乘积精确回归。"""
    from itertools import product
    from fractions import Fraction as F
    ps=(2,3,5,7,11)
    ds=sorted(prod(p for p,b in zip(ps,bits) if b)
              for bits in product((0,1),repeat=len(ps)))
    phi={d:prod(p-1 for p in ps if d%p==0) for d in ds}
    den=phi[ds[-1]]**2
    checks=[0,0,0]
    for N in range(2,242,2):
        c={t:prod(p-1 if N%p==0 else -1 for p in ps if t%p==0) for t in ds}
        coeff={t:c[t]*(den//phi[t]**2) for t in ds}
        for L in range(1,31):
            eligible=[t for t in ds if gcd(t,L)==1]
            signed=sum(coeff[t] for t in eligible)
            expected=prod((1+F(c[p],phi[p]**2) for p in ps if gcd(p,L)==1),start=F(1))
            require(F(signed,den)==expected and 2*signed>=den,"有限遗漏局部乘积")
            checks[0]+=1
            for T in (1,2,4,8,16,32,64):
                common=sum(abs(coeff[t]) for t in ds if t>T)
                tail=sum(abs(coeff[t]) for t in eligible if t>T)
                require(tail<=common,"公共非负尾支配")
                checks[1]+=1
                require(den*tail<=2*signed*common,"有限相对尾支配")
                checks[2]+=1
    require(checks==[3600,25200,25200],"第二十六轮回归计数")
    print(f"第二十六轮有限精确回归：{checks}；共{sum(checks)}组")



def review27_audit():
    """单导子异常集的有限整除归约；不验证解析零点估计。"""
    from math import lcm
    counts=[0,0,0]
    for a in range(1,61):
        for b in range(1,61):
            L=lcm(a,b)
            for n in range(1,121):
                ga,gb=gcd(a,n),gcd(b,n)
                require(gcd(L,n)==lcm(ga,gb)<=ga*gb,"最小公倍数与最大公因数恒等式")
                counts[0]+=1
                for t in (2,3,5):
                    if ga<t and gb<t and L>=t**4:
                        require(L//gcd(L,n)>t*t,"单导子排除蕴涵")
                        counts[1]+=1
    for r in range(1,121):
        for t in range(2,13):
            for X in (30,60,120):
                require(sum(gcd(r,n)>=t for n in range(1,X+1))<=sum(X//d for d in range(t,r+1) if r%d==0),"单导子异常数的有限倍数界")
                counts[2]+=1
    require(counts==[432000,520171,3960],"第二十七轮回归计数")
    print(f"第二十七轮有限回归：{counts}；共{sum(counts)}组")



def review28_audit():
    """抵消核的有限数值检查；不是解析不等式的证明。"""
    from math import expm1, log, fsum
    ncheck=0
    for N in (4,5,8,16,31,64,127,256,1024):
        for d in (0.5,0.25,0.1,0.01,0.0001,1e-10,1e-25,1e-45):
            g=min(1,d*log(N))
            vals=[-expm1(-d*log(n*(N-n))) for n in range(1,N)]
            gd=fsum(vals)
            require(0.25*N*g<=gd<=2*N*g,"离散抵消间隙数值检查")
            require(all(v>=0 for v in vals),"离散抵消核非负")
            ncheck+=2
    require(ncheck==144,"第二十八轮有限数值检查计数")
    print(f"第二十八轮抵消核有限数值检查：{ncheck}组")



def review29_audit():
    """符号分布的精确有理数反演及抵消核有限数值检查。"""
    from fractions import Fraction as F
    from math import expm1, exp, log, fsum
    checks=[0,0]
    for ps in ((3,),(5,),(7,),(11,),(3,5),(3,7),(5,7),(3,5,7)):
        r=prod(ps)
        def chi(x):
            return prod(0 if x%p==0 else 1 if pow(x%p,(p-1)//2,p)==1 else -1 for p in ps)
        for N in range(2,242,2):
            W=[x for x in range(r) if gcd(x*(N-x),r)==1]
            A=F(sum(chi(x) for x in W),len(W))
            B=F(sum(chi(x)*chi(N-x) for x in W),len(W))
            for s in (1,-1):
                for t in (1,-1):
                    require(F(sum(chi(x)==s and chi(N-x)==t for x in W),len(W))==(1+(s+t)*A+s*t*B)/4,"四符号比例反演")
                    checks[0]+=1
    for N in (16,17,32,64,127,256,1024):
        for d in (0.5,0.1,0.01,1e-5,1e-15,1e-35):
            g=min(1,d*log(N))
            def f(n,s):
                return -expm1(-d*log(n)) if s==1 else 1+exp(-d*log(n))
            for s in (1,-1):
                for t in (1,-1):
                    scale=g**((s==1)+(t==1))
                    D=fsum(f(n,s)*f(N-n,t) for n in range(1,N))
                    require(N*scale/32<=D<=4*N*scale,"四符号离散抵消核数值界")
                    checks[1]+=1
    require(checks==[3840,168],"第二十九轮回归计数")
    print(f"第二十九轮：{checks[0]}组精确有理数反演；{checks[1]}组数值检查")



def review30_audit():
    """基本判别式实特征的边际比例与统一一阶间隙（有限整数检查）。"""
    def squarefree(n):
        return all(n%(p*p) for p in range(2,isqrt(n)+1))
    def kr(d,n):
        if n==0:
            return int(abs(d)==1)
        v=1
        while n%2==0:
            if d%2==0:
                return 0
            if d%8 in (3,5):
                v=-v
            n//=2
        a=d%n if n>1 else 0
        while a:
            while a%2==0:
                a//=2
                if n%8 in (3,5):
                    v=-v
            if a%4==n%4==3:
                v=-v
            a,n=n%a,a
        return v if n==1 else 0
    Ds=[D for D in range(-150,151) if D not in (0,1) and
        ((D%4==1 and squarefree(abs(D))) or
         (D%4==0 and D//4%4 in (2,3) and squarefree(abs(D//4))))]
    checks=[0,0,0]
    exceptional=0
    for disc in Ds:
        r=abs(disc)
        ch=[kr(disc,x) for x in range(r)]
        for N in range(2,242,2):
            W=[x for x in range(r) if gcd(x*(N-x),r)==1]
            require(bool(W),"允许剩余类非空")
            a=sum(ch[x] for x in W)
            pp=sum(ch[x]==ch[(N-x)%r]==1 for x in W)
            require(pp<=sum(ch[x]==1 for x in W),"符号边际上界")
            checks[0]+=1
            if r!=3:
                require(3*abs(a)<=len(W) and 3*pp<=2*len(W),"统一混合符号间隙")
                checks[1]+=1
                for num,den in ((1,100),(1,5),(1,2),(1,1)):
                    h=sum(num**((ch[x]==1)+(ch[(N-x)%r]==1))*
                          den**((ch[x]==-1)+(ch[(N-x)%r]==-1)) for x in W)
                    require(3*h>=len(W)*num*den,"一阶统一间隙")
                    checks[2]+=1
            elif pp==len(W):
                exceptional+=1
    require(len(Ds)==92 and checks==[11040,10920,43680] and exceptional==40,
            "第三十轮有限回归计数")
    print(f"第三十轮精确整数检查：{checks}，合计{sum(checks)}组")


def log_audit(path):
    s = Path(path).read_text(encoding="utf-8", errors="replace")
    bad = re.findall(r"(?mi)^.*(?:Overfull \\[hv]box|Missing character:|Undefined control sequence|There were undefined references|Citation .* undefined|Reference .* undefined|multiply defined|destination with the same identifier|duplicate destination|LaTeX Error:|Emergency stop|Fatal error).*$", s)
    require(not bad, "\n".join(bad))
    print("最终 TeX 日志无所列硬错误及溢出。")


def pdf_navigation_audit(doc, expected_topics):
    """同时校验直接跳转与命名目标；PyMuPDF 1.26.7。"""
    import fitz
    names=doc.resolve_names()
    internal=external=0
    def target(link,where):
        pg=link.get("page",-1)
        require(isinstance(pg,int) and 0<=pg<len(doc),f"无效目标 {where}")
        if link["kind"]==fitz.LINK_NAMED:
            name=link.get("nameddest")
            require(name in names and names[name].get("page")==pg,f"无效命名目标 {where}: {name}")
        return pg
    for i,page in enumerate(doc):
        for link in page.get_links():
            if link["kind"] in (fitz.LINK_GOTO,fitz.LINK_NAMED):
                target(link,f"第{i+1}页");internal+=1
            elif link["kind"]==fitz.LINK_URI:
                require(bool(link.get("uri")),f"空外链第{i+1}页");external+=1
            else:
                raise AssertionError(f"未支持的链接类型 {link['kind']}")
    destinations=[]
    for level,title,page,dest in doc.get_toc(simple=False):
        require(1<=page<=len(doc),f"无效书签页 {title}")
        require(dest["kind"] in (fitz.LINK_GOTO,fitz.LINK_NAMED),f"非内部书签 {title}")
        require(target(dest,title)==page-1,f"书签页不一致 {title}")
        match=re.match(r"^\s*(\d{3})(?:\s|$)",title)
        if level==2 and match:
            number=int(match.group(1))
            named=dest.get("nameddest")
            if named:
                require(named==f"section.{number}",f"专题名称目标不一致 {title}")
            require(names.get(f"section.{number}",{}).get("page")==page-1,f"专题命名目标页不一致 {title}")
            destinations.append(number)
    require(destinations==list(range(1,expected_topics+1)),f"专题书签异常 {destinations}")
    return internal,external,len(destinations)

def pdf_audit(path):
    """实际PDF预检；需要 PyMuPDF，不替代人工校样。"""
    import fitz
    with fitz.open(path) as doc:
        require(len(doc)>0 and not doc.needs_pass,"PDF空或加密")
        text=[]
        for i,page in enumerate(doc):
            require(abs(page.rect.width-595.28)<2 and abs(page.rect.height-841.89)<2,f"非A4第{i+1}页")
            page_text=page.get_text()
            require("\ufffd" not in page_text,f"Unicode替换字符第{i+1}页")
            require("三千弱水杂谈" in page_text,f"缺少可抽取署名或水印第{i+1}页")
            text.append(page_text)
        for term in ("哥德巴赫","前言","参考文献"):
            require(term in "".join(text),f"缺少可抽取文本 {term}")
        internal,external,topics=pdf_navigation_audit(doc,100)
        require(internal>0,"整本讲义缺少内部链接")
        print(f"PDF预检：{len(doc)}页，{topics}专题书签，{internal}内部链接，{external}外链；中文署名或水印逐页可抽取")
        print("仍须人工逐页视觉校样。")


def review31_audit():
    """近1权重换算数值回归及合成算术预算精确检查。"""
    from math import log, exp, expm1
    from fractions import Fraction as F
    count=0
    for X in (10**3,10**6,10**12,10**30):
        for H in (1,2,5,10):
            for i in range(11):
                for j in range(11):
                    d=(i+j)*H/(10*log(X))
                    for k in range(11):
                        N=X*(.5+.05*k)
                        err=expm1(d*log(X/N))
                        t=2*H*log(2)/log(X)
                        require(err<=t*exp(t)*(1+1e-12),"近1权重换算数值界")
                        count+=1
    checks=0
    for eta in (F(1,10),F(1,5),F(1,2)):
        for b in (F(1,2),F(1),F(2)):
            for n in range(1,12):
                for mask in range(32):
                    weights=[F(i+1,n+5) for i in range(5)]
                    good=sum(w for i,w in enumerate(weights) if mask>>i&1)
                    total=sum(weights)
                    actual=sum(w*(F(1) if mask>>i&1 else eta/b)
                               for i,w in enumerate(weights))
                    require(actual<=good+eta*total/b,"合成算术预算")
                    checks+=1
    require(count==21296 and checks==3168,"第三十一轮回归计数")
    print(f"第三十一轮：{count}组数值换算，{checks}组合成有理数预算")



def review33_audit():
    """有限分块与导子区间的精确检查，不验证解析大筛。"""
    from fractions import Fraction as F
    checks=[0,0,0]
    for R0 in range(2,65):
        for D in range(1,257):
            R=R0
            starts=[]
            while R<=D:
                starts.append(R)
                R*=2
            require(sum((F(1,r) for r in starts),F(0))<=F(2,R0),"导子倒数几何级数")
            require(sum(starts)<2*D,"导子末项几何级数")
            checks[0]+=2
            require(all(sum(r<=k<2*r for r in starts)==1 for k in range(R0,D+1)),"导子区间不重不漏")
            checks[1]+=1
    ps=[p for p in range(2,1025) if trial(p)]
    for N in range(256,1025,8):
        qset=[q for q in ps if q**8>=N and q**3<N and N%q]
        big=[p for p in ps if p**3>=N and N%p]
        for eta in (F(1,2),F(1,7),F(1,32)):
            if not qset:
                continue
            # 从首个合格素数起分块，验证一般半开覆盖的有限性质。
            w=F(qset[0]); blocks=[]
            while w<=qset[-1]:
                qs=[q for q in qset if w<=q<w*(1+eta)]
                bound=(N-2)*w.denominator//w.numerator
                bs=set()
                for i,a in enumerate(big):
                    if a*a>bound:
                        break
                    for b in big[i:]:
                        if a*b>bound:
                            break
                        bs.add(a*b)
                for q in qs:
                    blocks.extend(N-q*b for b in bs)
                w*=1+eta
            require(len(blocks)==len(set(blocks)) and all(gcd(n,N)==1 and n!=0 for n in blocks),"分块单射及扩大集合互素无零")
            checks[2]+=1
    require(checks==[32256,16128,288],"第三十三轮回归计数")
    print(f"第三十三轮有限精确检查：{checks}，共{sum(checks)}组")



def review34_audit():
    """四素数除数闭集上的最优权重、退化密度精确回归。"""
    from fractions import Fraction as F
    from math import lcm
    ps=(2,3,5,7)
    ds=[prod(p for i,p in enumerate(ps) if mask>>i&1) for mask in range(16)]
    mu={d:(-1)**mask.bit_count() for mask,d in enumerate(ds)}
    profiles=((F(1,2),F(1,3),F(2,5),F(1,7)),
              (F(1,4),F(3,4),F(1,5),F(6,7)),
              (F(0),F(1,3),F(0),F(2,7)),(F(0),)*4)
    counts=[0,0,0,0]; sets=0
    for mask in range(1,1<<16,2):
        D=[d for i,d in enumerate(ds) if mask>>i&1]
        if any(e not in D for d in D for e in ds if d%e==0):
            continue
        sets+=1
        for profile in profiles:
            def w(d):
                return prod((v for p,v in zip(ps,profile) if d%p==0),start=F(1))
            E=[d for d in D if w(d)>0]
            k={d:prod((1/v-1 for p,v in zip(ps,profile) if d%p==0),start=F(1)) for d in E}
            H=sum((1/k[d] for d in E),F(0))
            y={d:F(mu[d],1)/k[d]/H for d in E}
            lam={d:sum((mu[r//d]*y[r] for r in E if r%d==0),F(0))/w(d)
                 if d in E else F(0) for d in D}
            require(lam[1]==1,"最优权重归一化")
            counts[0]+=1
            for d in E:
                Hd=sum((1/k[t] for t in E if gcd(t,d)==1 and d*t in E),F(0))
                require(lam[d]==mu[d]*Hd/(w(d)*k[d]*H),"最优权重显式公式")
                counts[1]+=1
                require(abs(lam[d])<=1 and mu[d]*lam[d]>0,"最优权重符号与绝对界")
                counts[2]+=1
            require(sum((lam[d]*lam[e]*w(lcm(d,e)) for d in D for e in D),F(0))==1/H,
                    "含零密度的二次型最小值")
            counts[3]+=1
    require(sets==167 and counts==[668,3402,3402,668],"第三十四轮有限回归计数")
    print(f"第三十四轮精确回归：{counts}，合计{sum(counts)}组")



def review35_audit():
    """有限Euler乘积权重及截断：精确整数与有理数检查。"""
    from fractions import Fraction as F
    from math import factorial
    checks=[0,0,0,0]
    for v in (2,3,5,11,19,31,43,47):
        ps=[p for p in range(2,v+1) if trial(p)]
        require(prod(p**(v//p) for p in ps)<=factorial(v)<=v**v,"阶乘素因子预算")
        checks[0]+=1
        for N in (4,6,10,12,30,42,60,210,330,2310,30030,510510):
            rho={p:1 if N%p==0 else 2 for p in ps}
            weights=[(1,1)]
            for p in ps:
                weights=[item for d,w in weights for item in ((d,w*(p-rho[p])),(d*p,w*rho[p]))]
            total=prod(ps)
            require(sum(w for d,w in weights)==total,"归一化总质量")
            checks[1]+=1
            for p in ps:
                require(sum(w for d,w in weights if d%p==0)*p==rho[p]*total,"素因子边际权重")
                checks[1]+=1
            cut=v**8
            require(2*sum(w for d,w in weights if d<=cut)>=total,"截断保留一半质量")
            checks[2]+=1
            Z=prod((F(p,p-rho[p]) for p in ps),start=F(1))
            base=prod((F(p,p-1)**2 for p in ps),start=F(1))
            loss=F(1,2)*prod((F(p-2,p-1) for p in range(3,N+1,2) if N%p==0 and trial(p)),start=F(1))
            require(Z>=base*loss,"奇异级数局部乘积比较")
            checks[3]+=1
    require(checks==[8,804,96,96],"第三十五轮回归计数")
    print(f"第三十五轮精确回归：{checks}，共{sum(checks)}组")



def review36_audit():
    """精确局部密度的实际平方自由集合构造。"""
    from fractions import Fraction as F
    from itertools import product
    checks=[0,0,0,0]
    for ps in ((),(2,),(2,3),(2,3,5),(2,3,5,7)):
        for profile in product((F(0),F(1,2),F(2,3)),repeat=len(ps)):
            P=prod(ps); M=prod(w.denominator for w in profile)
            ds=[prod(p for p,b in zip(ps,bits) if b) for bits in product((0,1),repeat=len(ps))]
            A=[set(),set()]; q=max(ps,default=1)+1
            def fresh():
                nonlocal q
                while any(q%d==0 for d in range(2,isqrt(q)+1)): q+=1
                p=q; q+=1; return p
            for e in ds:
                count=prod(w.numerator if e%p==0 else w.denominator-w.numerator for p,w in zip(ps,profile))
                k=sum(e%p==0 for p in ps)
                for _ in range(count):
                    u,v,t=fresh(),fresh(),fresh()
                    A[(k+1)%2].add(e*u); A[(k+2)%2].add(e*v*t)
            require(len(A[0])==len(A[1])==M and not A[0]&A[1],"集合基数及不交")
            checks[0]+=1
            for d in ds:
                target=M*prod((w for p,w in zip(ps,profile) if d%p==0),start=F(1))
                require(all(sum(n%d==0 for n in a)==target for a in A),"精确除数统计")
                checks[1]+=1
            def factors(n):
                ans=[]; p=2
                while p*p<=n:
                    while n%p==0: ans.append(p); n//=p
                    p+=1
                if n>1: ans.append(n)
                return ans
            for parity,a in enumerate(A):
                for n in a:
                    fs=factors(n)
                    require(len(fs)==len(set(fs)) and len(fs)%2==parity,"平方自由及奇偶")
                    checks[2]+=1
                    if gcd(n,P)==1:
                        require(len(fs)==(1 if parity else 2),"筛后素数或半素数")
                        checks[3]+=1
            target=M*prod((1-w for w in profile),start=F(1))
            require(target>0 and all(sum(gcd(n,P)==1 for n in a)==target for a in A),"筛后精确基数")
            checks[0]+=1
    require(checks==[242,1555,3110,242],"第三十六轮回归计数")
    print(f"第三十六轮有限精确回归：{checks}，共{sum(checks)}组")



def review37_audit():
    """有限局部密度相同而双线性绝对和不同的实际构造。"""
    from fractions import Fraction as F
    from itertools import product
    from math import isqrt
    def prime(n):
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    checks=[0,0,0]
    for ps in ((),(2,),(2,3),(2,3,5),(2,3,5,7)):
        P=prod(ps); q=P+3
        while not prime(q): q+=1
        T=q-1
        ds=[prod(p for p,b in zip(ps,bits) if b) for bits in product((0,1),repeat=len(ps))]
        for profile in product((F(0),F(1,2),F(2,3)),repeat=len(ps)):
            M=prod(w.denominator for w in profile)
            pos=2*T+1; A=[set(),set()]
            def fresh():
                nonlocal pos
                while not prime(pos): pos+=1
                u=pos; pos+=1; return u
            for e in ds:
                k=sum(e%p==0 for p in ps)
                mass=prod(w.numerator if e%p==0 else w.denominator-w.numerator for p,w in zip(ps,profile))
                for _ in range(mass):
                    u=fresh(); odd=e*u if k%2==0 else e*u*fresh()
                    v=fresh(); even=e*q*v if k%2==0 else e*q*v*fresh()
                    A[1].add(odd); A[0].add(even)
            require(len(A[0])==len(A[1])==M and not A[0]&A[1],"双线性反例集合基数")
            checks[0]+=1
            for d in ds:
                target=M*prod((w for p,w in zip(ps,profile) if d%p==0),start=F(1))
                require(all(sum(n%d==0 for n in a)==target for a in A),"同一精确局部密度")
                checks[1]+=1
            for parity,a in enumerate(A):
                sums={}
                for k in a:
                    for n in range(T+1,2*T+1):
                        if k%n==0:
                            m=k//n
                            sums[m]=sums.get(m,0)+(-1)**parity
                require(sum(abs(v) for v in sums.values())==(M if parity==0 else 0),"有限双线性绝对和")
                checks[2]+=1
    require(checks==[121,1555,242],"第三十七轮回归计数")
    print(f"第三十七轮精确回归：{checks}，合计{sum(checks)}组")


def review38_audit():
    """有限向量方差分解、尖锐界及严格门槛的整数回归。"""
    from itertools import product
    checks=0
    for n in range(1,7):
        for u in product(range(5),repeat=n):
            S=sum(u)
            if not S:
                continue
            Q=sum(x*x for x in u)
            Z=u.count(0)
            k=n-Z
            D=n*Q-S*S
            require(Z*n*Q<=n*D,"方差零值界")
            require((Z*n*Q==n*D)==(len({x for x in u if x})==1),"等号充要条件")
            require(k*D==Z*S*S+n*(k*Q-S*S),"方差精确分解")
            if (n-1)*D<S*S:
                require(Z==0,"严格全覆盖门槛")
            checks+=1
    print(f"第三十八轮有限向量精确回归：{checks}组")

def review39_audit():
    """高阶中心矩尖锐界与等号、严格门槛的整数回归。"""
    from itertools import product
    checks=0
    for n in range(1,7):
        for u in product(range(4),repeat=n):
            S=sum(u)
            if not S:
                continue
            Z=u.count(0)
            h=n-Z
            for p in (2,3,4,5):
                D=sum(abs(n*x-S)**p for x in u)
                lhs=h**(p-1)*D
                rhs=S**p*(Z*h**(p-1)+Z**p)
                require(lhs>=rhs,"高阶中心矩零值界")
                require((lhs==rhs)==(len({x for x in u if x})==1),"高阶中心矩等号")
                if n>1 and (n-1)**(p-1)*D<S**p*((n-1)**(p-1)+1):
                    require(Z==0,"高阶中心矩严格门槛")
                checks+=1
    print(f"第三十九轮高阶中心矩精确回归：{checks}组")

def review40_audit():
    """有限截断窗的端点和精确平方积分回归；不检验解析外引。"""
    from fractions import Fraction as F
    from itertools import product
    checks=0
    for n in range(1,6):
        for u in product((-1,0,2),repeat=n):
            for h in (F(1,2),F(1),F(3,2),F(2),F(5,2)):
                knots=sorted({F(j)+v for j in range(1,n+1) for v in (F(0),h)})
                integral=F(0)
                peak=0
                for a,b in zip(knots,knots[1:]):
                    x=(a+b)/2
                    z=sum(u[j-1] for j in range(1,n+1) if x-h<j<=x)
                    y=min(x,F(n))
                    length=max(F(0),y-(x-h))
                    clipped=sum(u[j-1] for j in range(1,n+1) if y-length<j<=y)
                    require(z==clipped and 0<=length<=h,"截断窗端点")
                    integral+=(b-a)*z*z
                    peak=max(peak,abs(z))
                pair=sum(u[i-1]*u[j-1]*max(F(0),h-abs(i-j)) for i in range(1,n+1) for j in range(1,n+1))
                require(integral==pair and 0<=integral<=(n+h)*peak**2,"窗平方积分")
                checks+=1
    print(f"第四十轮截断窗精确回归：{checks}组")

def review41_audit():
    """例外导子整除裁剪及有限计数上界；非零点估计验证。"""
    from math import gcd, isqrt
    checks=0
    for P in (4,9,16,25,36,64,100,144,225):
        X=3*P
        B=isqrt(P)
        for r in range(1,P+1):
            ds=[d for d in range(1,r+1) if r%d==0]
            actual=sum(gcd(N,r)>B for N in range(1,X+1))
            budget=sum(X//d for d in ds if d>B)
            require(actual<=budget,"例外导子整除并集")
            require(budget*B<=X*len(ds),"整除并集上界")
            checks+=1
    for a in range(4):
        for mask in range(16):
            r=2**a*prod(p for i,p in enumerate((3,5,7,11)) if mask>>i&1)
            for N in range(2,202,2):
                if all(r%p or N%p==0 for p in (5,7,11)):
                    require(24*gcd(N,r)>=r,"小素因子导子上界")
                    checks+=1
    print(f"第四十一轮有限整除预算回归：{checks}组")

def review42_audit():
    """公共模数整除划分及非负有序对平方和的有限回归。"""
    from itertools import product
    from math import lcm, gcd
    checks=0
    for rs in product(range(1,6),repeat=3):
        for C,Y in product((1,2,3),(2,5,10)):
            X=60
            groups={}
            for N in range(1,X+1):
                active=tuple(r for r in sorted(set(rs)) if C*N%r==0)
                q=lcm(*active)
                require(C*N%q==0 and N%(q//gcd(q,C))==0,"公共模数整除")
                groups.setdefault(active,[]).append(N)
            bad=0
            for active,ns in groups.items():
                q=lcm(*active)
                require(len(ns)<=X*gcd(q,C)//q,"公共模数类计数")
                if q>Y:
                    bad+=len(ns)
            require(Y*bad<=2**len(set(rs))*C*X,"公共模数排除集")
            checks+=1
    for n in range(1,5):
        pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
        for mask in range(1<<len(pairs)):
            parent=list(range(n))
            def root(i):
                while parent[i]!=i:
                    i=parent[i]
                return i
            edges=[(i,j) for b,(i,j) in enumerate(pairs) if mask>>b&1]
            for i,j in edges:
                parent[root(i)]=root(j)
            for w in product(range(3),repeat=n):
                exact=sum(x*x for x in w)+2*sum(w[i]*w[j] for i,j in edges)
                sums={}
                for i,x in enumerate(w):
                    k=root(i)
                    sums[k]=sums.get(k,0)+x
                require(exact<=sum(x*x for x in sums.values()),"同类有序对平方和")
                checks+=1
    print(f"第四十二轮公共模数与同类预算回归：{checks}组")

def review43_audit():
    """有限整数容量凸预算回归与已知TeX行首方括号回归。"""
    from itertools import product, combinations_with_replacement
    tex=(ROOT/"main.tex").read_text(encoding="utf-8")
    require(r"\\sum_{\\substack{q\\le Q\\\\{}[r_i,r_j]\\mid q}}" in tex,"最小公倍数换行保护")
    require(r"\\sum_{\\substack{q\\le Q\\\\[r_i,r_j]\\mid q}}" not in tex,"危险的换行可选参数")
    checks=0
    for n in range(1,5):
        for caps0 in combinations_with_replacement(range(5),n):
            caps=caps0[::-1]
            for L in range(sum(caps)+2):
                left=L
                y=[]
                for c in caps:
                    y.append(min(c,left))
                    left-=y[-1]
                for x in product(*(range(c+1) for c in caps)):
                    if sum(x)>L:
                        continue
                    for k in (2,3):
                        require(sum(v**k for v in x)<=sum(v**k for v in y),"凸预算贪心极值")
                    checks+=1
    print(f"第四十三轮凸预算精确回归：{checks}组")

def review44_audit():
    """Pintz末节小数及显式间隙的有理数证书。"""
    from fractions import Fraction as F
    from math import factorial
    x=F(19,21)*F(99,25)
    require(sum((x**j/factorial(j) for j in range(8)),F(0))>F(104,3),"指数级数尾项界")
    require((F(23,10)*F(52,5)/5)**7<25**4,"幂次小量的精确比较")
    require(2-F(49,2)/25==F(51,50),"线性间隙常数")
    a,b,c,d,e=map(F,("0.622","6.805","0.0722","0.0826","0.0751"))
    v=a*a+c*(2*a+b)+(d-c)*(2*a+2*d)+(e-c)*2*e
    require(v==F("0.98311306") and v<F("0.9832"),"原文式9.22至9.26")
    a,b,c=map(F,("0.86671","1.74516","0.0715"))
    v=a*a+c*(2*a+b)
    require(v==F("0.9999046941") and v<F("0.99991"),"原文式9.30")
    print("第四十四轮5项有理数证书通过；不核验零点密度输入")

AUDIT_TESTS = {
    "finite_audit": finite_audit,
    "advanced_audit": advanced_audit,
    "final_batch_audit": final_batch_audit,
    "review_audit": review_audit,
    "review2_audit": review2_audit,
    "review3_audit": review3_audit,
    "review4_audit": review4_audit,
    "review5_audit": review5_audit,
    "review6_audit": review6_audit,
    "review7_audit": review7_audit,
    "review8_audit": review8_audit,
    "review9_audit": review9_audit,
    "review10_audit": review10_audit,
    "review11_audit": review11_audit,
    "review12_audit": review12_audit,
    "review13_audit": review13_audit,
    "review14_audit": review14_audit,
    "review15_audit": review15_audit,
    "review17_audit": review17_audit,
    "review18_audit": review18_audit,
    "review19_audit": review19_audit,
    "review20_audit": review20_audit,
    "review22_audit": review22_audit,
    "review23_audit": review23_audit,
    "review24_audit": review24_audit,
    "review25_audit": review25_audit,
    "review26_audit": review26_audit,
    "review27_audit": review27_audit,
    "review28_audit": review28_audit,
    "review29_audit": review29_audit,
    "review30_audit": review30_audit,
    "review31_audit": review31_audit,
    "review33_audit": review33_audit,
    "review34_audit": review34_audit,
    "review35_audit": review35_audit,
    "review36_audit": review36_audit,
    "review37_audit": review37_audit,
    "review38_audit": review38_audit,
    "review39_audit": review39_audit,
    "review40_audit": review40_audit,
    "review41_audit": review41_audit,
    "review42_audit": review42_audit,
    "review43_audit": review43_audit,
    "review44_audit": review44_audit,
}

def main(argv):
    """分离源码门禁与有限回归，便于定位失败；默认仍执行全部检查。"""
    if not argv:
        source_audit()
        for name, test in AUDIT_TESTS.items():
            print(f"开始 {name}", flush=True)
            test()
    elif argv == ["--source"]:
        source_audit()
    elif argv == ["--list-tests"]:
        print("\n".join(AUDIT_TESTS))
    elif len(argv)==2 and argv[0]=="--test" and argv[1] in AUDIT_TESTS:
        print(f"开始 {argv[1]}", flush=True)
        AUDIT_TESTS[argv[1]]()
    elif len(argv)==2 and argv[0]=="--log":
        log_audit(argv[1])
    elif len(argv)==2 and argv[0]=="--pdf":
        pdf_audit(argv[1])
    else:
        raise SystemExit("用法：audit.py [--source | --list-tests | --test 名称 | --log main.log | --pdf main.pdf]")

if __name__ == "__main__":
    main(sys.argv[1:])
