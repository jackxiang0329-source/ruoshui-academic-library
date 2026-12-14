#!/usr/bin/env python3
"""校验有限定稿台账；发布模式不替代整书实编及视觉验收。"""
import argparse
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def need(ok, message):
    if not ok:
        raise SystemExit(message)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--release", action="store_true")
    args = p.parse_args()
    rows = read("audit/final-review.tsv")
    reg = read("topic-register.tsv")
    expected = {f"{p}{n:03d}" for p in ("TK","XZ","PD","JS","ZM") for n in range(1,101)}
    need(len(rows) == len(reg) == 500 and {r["题号"] for r in rows} == {r["题号"] for r in reg} == expected, "题号或题量异常")
    need(Counter(r["冻结难度登记"] for r in rows) == {"压轴":300,"较难综合":200}, "难度比例异常")
    levels = {r["题号"]:(r["知识模块"],r["难度标签"]) for r in reg}
    statuses = {"数学终审":{"待终审","通过","需整改"},"难度终审":{"待终审","初步复核符合","通过","需整改"},"实质去重终审":{"待全书比对","确认重合待整改","候选待复核","通过","需整改"}}
    for r in rows:
        need((r["模块"],r["冻结难度登记"]) == levels[r["题号"]], "登记不一致："+r["题号"])
        for k, allowed in statuses.items():
            need(r[k] in allowed, "非法状态："+r["题号"])
        ready = all(r[k] == "通过" for k in statuses)
        need(r["冻结状态"] in {"未冻结","数学内容冻结（去重例外）","已冻结"}, "非法冻结状态")
        need((r["冻结状态"] == "已冻结") == ready, "冻结状态不一致："+r["题号"])
        if r["冻结状态"] == "数学内容冻结（去重例外）":
            need(r["数学终审"] == "通过", "数学冻结不一致")
        if any(not r[k].startswith("待") for k in statuses):
            need(bool(r["证据或问题"].strip()), "缺证据："+r["题号"])
    for k in (*statuses,"冻结状态"):
        print(k, dict(Counter(r[k] for r in rows)))
    blocked = sum(r["冻结状态"] != "已冻结" for r in rows)
    if args.release:
        need(not blocked, f"发布阻断：{blocked}题未最终冻结")
    print(f"台账结构通过；最终冻结 {500-blocked}/500")

if __name__ == "__main__":
    main()
