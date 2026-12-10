#!/usr/bin/env python3
"""用完整PARI局部约化交叉验证既有部分Tate实现；缺失或不一致一律失败。"""
import ast
import json
import shutil
import subprocess
from math import gcd, prod
from pathlib import Path
from audit_elliptic_local import compute, factors, vp

ROOT = Path(__file__).resolve().parent


def cases():
    return [(a, c-a) for c in range(2, 81) for a in range(1, c)
            if gcd(a, c-a) == 1] + [(-1, 32)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def kodaira(code):
    if 1 <= code <= 4:
        return [("I0", 1), ("II", 1), ("III", 2), ("IV", 3)][code-1]
    if code > 4:
        return (f"I{code-4}", code-4)
    if -4 <= code <= -1:
        return [("I0*", 5), ("II*", 9), ("III*", 8), ("IV*", 7)][-code-1]
    if code < -4:
        return (f"I{-code-4}*", -code+1)
    raise ValueError("非法Kodaira编码")


def parse(stdout, expected):
    rows = {}
    ended = False
    for line in stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        require(not ended, "结束标记之后仍有输出")
        if line == "ABC_END":
            ended = True
            continue
        require(line.startswith("ABC_ROW "), f"无法识别的GP输出：{line}")
        row = ast.literal_eval(line[8:])
        require(isinstance(row, list) and len(row) == 5, "非法曲线记录")
        a, b, disc, n, local = row
        require(all(type(v) is int for v in (a, b, disc, n)), "非整数曲线数据")
        require((a, b) in expected and (a, b) not in rows, "意外或重复曲线")
        rows[a, b] = (disc, n, local)
    require(ended and set(rows) == set(expected), "GP输出未完整覆盖样本")
    return rows


def validate(expected, rows, reference=compute):
    known = resolved = local_known = local_resolved = 0
    results = []
    for a, b in expected:
        disc, n, local = rows[a, b]
        ref = reference(a, b)
        require(disc == ref["D"] and n > 0, f"{a,b} 极小判别式或导子错误")
        require(isinstance(local, list), "非法局部记录")
        seen = {}
        for item in local:
            require(isinstance(item, list) and len(item) == 4 and
                    all(type(v) is int for v in item), "非法局部数据")
            p, f, code, tam = item
            require(p in ref["local"] and p not in seen, f"{a,b} 意外或重复素数 {p}")
            require(f >= 0 and tam > 0, "非法导子指数或Tamagawa数")
            name, components = kodaira(code)
            require(f == vp(disc, p)+1-components, f"{a,b,p} Ogg公式不符")
            require((f == 0) == (disc % p != 0), f"{a,b,p} 好坏约化不符")
            previous = ref["local"][p]
            if previous is None:
                local_resolved += 1
            else:
                require((name, f) == previous[:2], f"{a,b,p} 局部类型或导子不一致")
                if previous[2] is None:
                    local_resolved += 1
                else:
                    require(tam == previous[2], f"{a,b,p} Tamagawa数不一致")
                    local_known += 1
            seen[p] = (name, f, tam)
        require(set(seen) == set(factors(abs(disc))) | {2}, f"{a,b} 素数覆盖不完整")
        require(n == prod(p**v[1] for p,v in seen.items()), f"{a,b} 全局导子与局部乘积不符")
        if ref["N"] is None:
            resolved += 1
        else:
            require(n == ref["N"], f"{a,b} 全局导子不一致")
            known += 1
        results.append({"a": a, "b": b, "D": disc, "N": n, "local": seen})
    return {"curves": len(expected), "previously_known": known,
            "previously_unresolved": resolved, "local_compared": local_known,
            "local_new": local_resolved, "rows": results}


def main():
    gp = shutil.which("gp")
    require(gp is not None, "缺少PARI/GP；完整导子验证未执行")
    expected = cases()
    require(len(expected) == 1966 and len(set(expected)) == 1966, "样本范围错误")
    run = subprocess.run([gp, "-q", "-f", str(ROOT/"audit_elliptic_pari.gp")],
                         cwd=ROOT, capture_output=True, text=True, timeout=180)
    diagnostics = ROOT/"build-diagnostics"
    diagnostics.mkdir(exist_ok=True)
    (diagnostics/"pari-stdout.txt").write_text(run.stdout, encoding="utf-8")
    (diagnostics/"pari-stderr.txt").write_text(run.stderr, encoding="utf-8")
    require(run.returncode == 0 and not run.stderr.strip(), "GP执行报错；查看诊断日志")
    report = validate(expected, parse(run.stdout, set(expected)))
    (diagnostics/"pari-crosscheck.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k != "rows"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
