#!/usr/bin/env python3
"""检查实际 PDF 题号锚点及试题、解析、索引之间的内部导航（需要 PyMuPDF）。"""
import argparse
import json
from pathlib import Path
import re
import fitz

from assemble import QUESTION_IDS


NAV_ID = r"[A-Z]{2}\d{3}"
NAV_DEST = re.compile(rf"[qa]:{NAV_ID}")


def navigation_targets(names, page_count, expected, *, sample_only=False):
    """全书与抽样共用锚点规则。抽样可读取整书，但不把未抽题丢作不存在。"""
    targets = {k: v for k, v in names.items() if NAV_DEST.fullmatch(k)}
    wanted = {f"{kind}:{num}" for kind in "qa" for num in expected}
    permitted = ({f"{kind}:{num}" for kind in "qa" for num in QUESTION_IDS}
                 if sample_only else wanted)
    missing, extra = wanted - targets.keys(), targets.keys() - permitted
    if missing or extra:
        raise ValueError(f"锚点缺失：{sorted(missing)}；额外：{sorted(extra)}")
    if not all(0 <= v.get("page", -1) < page_count for v in targets.values()):
        raise ValueError("存在无效目标页面")
    return targets, wanted


def check(pdf, expected, *, sample_only=False):
    with fitz.open(pdf) as doc:
        targets, wanted = navigation_targets(doc.resolve_names(), len(doc), expected, sample_only=sample_only)
        if max(targets[f"q:{num}"]["page"] for num in expected) >= min(targets[f"a:{num}"]["page"] for num in expected):
            raise ValueError("试题篇与解析篇页面顺序异常")
        last_answer = max(v["page"] for name, v in targets.items() if name.startswith("a:"))
        links = {}
        for page in doc:
            for link in page.get_links():
                dest = link.get("nameddest")
                if dest not in wanted:
                    continue
                if link.get("page") != targets[dest]["page"]:
                    raise ValueError("内部跳转目标页面不一致：" + dest)
                # 同一页可能有多个题号；必须检查可点击文字，而非仅检查起止页码。
                rect = fitz.Rect(link["from"])
                if rect.is_empty or rect.is_infinite or not page.rect.contains(rect):
                    raise ValueError("内部跳转链接矩形无效：" + dest)
                label = re.sub(r"\s+", "", page.get_textbox(rect + (-2, -2, 2, 2)))
                ids = re.findall(r"(?:TK|XZ|PD|JS|ZM)\d{3}", label)
                if ids != [dest[2:]]:
                    raise ValueError(f"题号文字与跳转目标不一致：{label!r} -> {dest}")
                links.setdefault(dest, set()).add(page.number)
        forward, back, index = set(), set(), set()
        for num in expected:
            qpage = targets[f"q:{num}"]["page"]
            apage = targets[f"a:{num}"]["page"]
            if qpage in links.get(f"a:{num}", set()):
                forward.add(num)
            if apage in links.get(f"q:{num}", set()):
                back.add(num)
            if any(page > last_answer for page in links.get(f"q:{num}", set())):
                index.add(num)
        for label, found in [("试题至解析", forward), ("解析至试题", back), ("索引至试题", index)]:
            if found != expected:
                raise ValueError(f"{label}缺失：{sorted(expected-found)}")
        return {"pages": len(doc), "question_ids": len(expected), "named_destinations": len(targets),
                "question_to_answer": len(forward), "answer_to_question": len(back), "index_to_question": len(index)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--sample-ids", nargs="+", help="仅用于样例诊断，不能作为全书验收")
    args = parser.parse_args()
    expected = QUESTION_IDS
    if args.sample_ids:
        supplied = set(args.sample_ids)
        if not supplied <= expected:
            raise ValueError("样例题号异常")
        expected = supplied
    result = check(args.pdf, expected, sample_only=bool(args.sample_ids))
    result["sample_only"] = bool(args.sample_ids)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("PDF 内部导航检查通过；仍需逐页视觉验收。")


if __name__ == "__main__":
    main()
