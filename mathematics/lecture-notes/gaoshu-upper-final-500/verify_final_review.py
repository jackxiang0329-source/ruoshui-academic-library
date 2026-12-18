#!/usr/bin/env python3
"""校验有限定稿台账；发布模式不替代整书实编及视觉验收。"""
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from assemble import DIFFICULTY_QUOTA, QUESTION_IDS, REGISTER, REGISTER_FIELDS, read_tsv

ROOT = Path(__file__).resolve().parent

REVIEW_LEDGER = Path("audit/final-review.tsv")
REVIEW_FIELDS = ("题号", "模块", "冻结难度登记", "数学终审", "难度终审",
                 "实质去重终审", "冻结状态", "证据或问题")


def need(ok, message):
    if not ok:
        raise SystemExit(message)

@dataclass(frozen=True)
class LedgerSummary:
    counts: dict
    total: int
    blocked: int

    def report(self, *, release=False):
        lines = [f"{k} {counts}" for k, counts in self.counts.items()]
        message = (f"发布阻断：{self.blocked}题未最终冻结"
                   if release and self.blocked
                   else f"台账结构通过；最终冻结 {self.total-self.blocked}/{self.total}")
        return "\n".join([*lines, message, ""])


def validate_review(root=ROOT):
    try:
        rows = list(read_tsv(root / REVIEW_LEDGER, REVIEW_FIELDS, "终审台账"))
        reg = list(read_tsv(root / REGISTER, REGISTER_FIELDS, "考点登记"))
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from None
    total = len(QUESTION_IDS)
    need(len(rows) == len(reg) == total and {r["题号"] for r in rows} == {r["题号"] for r in reg} == QUESTION_IDS, "题号或题量异常")
    need(Counter(r["冻结难度登记"] for r in rows) == DIFFICULTY_QUOTA, "难度比例异常")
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
    counts = {k: dict(Counter(r[k] for r in rows)) for k in (*statuses, "冻结状态")}
    blocked = total - counts["冻结状态"].get("已冻结", 0)
    return LedgerSummary(counts, total, blocked)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--release", action="store_true")
    args = p.parse_args()
    review = validate_review()
    print(review.report(release=args.release), end="")
    return int(args.release and review.blocked > 0)

if __name__ == "__main__":
    raise SystemExit(main())
