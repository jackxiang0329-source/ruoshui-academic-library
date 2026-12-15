#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《数学图标》481组原书插图裁切映射的静态检查及可选原PDF逐页核验。

默认无需原书PDF，适合GitHub CI：
  python3 tools/audit_figure_clips.py
以合法持有的347页原书PDF核对第1批91组：
  python3 tools/audit_figure_clips.py --round 1 --pdf "/path/to/original.pdf"
六批：1章1—5；2章6—9；3章10—13；4章14—16；5章17—20；6全书解答S1—S20。
PDF检查不生成、复制或上传任何原图；静态/裁切检查不是出版级PDF视觉验收。
"""
import argparse
import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BODY = [24, 7, 9, 23, 28, 20, 17, 16, 22, 22, 34, 19, 15, 14, 20, 34, 22, 16, 12, 13]
SOL = [2, 1, 8, 6, 5, 8, 8, 6, 2, 5, 7, 5, 3, 5, 1, 10, 2, 4, 1, 5]
ROUND_CHAPTERS = {1: range(1, 6), 2: range(6, 10), 3: range(10, 14),
                  4: range(14, 17), 5: range(17, 21)}


def read_clips():
    tree = ast.parse((ROOT / "tools" / "extract_figures.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "CLIPS" for t in node.targets
        ):
            return ast.literal_eval(node.value)
    raise ValueError("找不到静态 CLIPS 字典")


def expected():
    return {
        **{f"{ch}.{k}": ch for ch, count in enumerate(BODY, start=1)
           for k in range(1, count + 1)},
        **{f"S{ch}.{k}": ch for ch, count in enumerate(SOL, start=1)
           for k in range(1, count + 1)},
    }


def select(ids, round_num):
    if round_num == 6:
        return [k for k in ids if k.startswith("S")]
    if round_num is None:
        return list(ids)
    return [k for k in ids if not k.startswith("S")
            and int(k.split(".")[0]) in ROUND_CHAPTERS[round_num]]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--round", type=int, choices=range(1, 7),
                   help="选择1—6批，默认校验全部481组")
    p.add_argument("--pdf", type=Path, default=None,
                   help="可选：合法持有的347物理页英文底本，用于页码/图号/裁切区域检查")
    opts = p.parse_args()
    clips = read_clips()
    ids = expected()
    assert sum(BODY) == 387 and sum(SOL) == 94 and len(ids) == 481
    if set(ids) != set(clips):
        missing = sorted(set(ids) - set(clips))
        extra = sorted(set(clips) - set(ids))
        raise SystemExit(f"映射不完整：缺少 {missing}，多余 {extra}")
    subset = select(ids, opts.round)
    problems = []
    per_chapter_last_page = {}
    for key in subset:
        v = clips[key]
        if len(v) != 5:
            problems.append(f"{key}: 裁切元组长度错误")
            continue
        page, left, top, right, bottom = v
        if not (isinstance(page, int) and 1 <= page <= 347 and
                0 <= left < right <= 432.1 and 0 <= top < bottom <= 648.1):
            problems.append(f"{key}: 页码或坐标非法 {v}")
        if right - left < 20 or bottom - top < 20:
            problems.append(f"{key}: 裁切区域过小 {v}")
        chapter = key.split(".")[0]
        if page < per_chapter_last_page.get(chapter, -1):
            problems.append(f"{key}: 图号次序与PDF页码倒退")
        per_chapter_last_page[chapter] = page
    if opts.pdf:
        try:
            import fitz
        except ImportError as exc:
            raise SystemExit("需要 pip install pymupdf 才能执行原书PDF核验") from exc
        if not opts.pdf.is_file():
            raise SystemExit("找不到所指定的原版PDF")
        doc = fitz.open(str(opts.pdf))
        if len(doc) != 347:
            raise SystemExit(f"原版PDF物理页应为347，实际为{len(doc)}")
        for key in subset:
            page_no, left, top, right, bottom = clips[key]
            page = doc[page_no - 1]
            if right > page.rect.width or bottom > page.rect.height:
                problems.append(f"{key}: 裁切越过PDF实际页面边界")
                continue
            area = fitz.Rect(left, top, right, bottom)
            candidates = page.search_for(f"Figure {key}.")
            if not candidates:
                problems.append(f"{key}: 指定物理页未找到对应图号")
            elif any(area.intersects(r) for r in candidates):
                problems.append(f"{key}: 裁切误包含 Figure {key} 图题")
            pix = page.get_pixmap(clip=area, matrix=fitz.Matrix(0.6, 0.6),
                                 colorspace=fitz.csGRAY, alpha=False)
            if not pix.samples or not any(b < 235 for b in pix.samples):
                problems.append(f"{key}: 区域内容近似空白（需复核）")
        doc.close()
    label = str(opts.round) + "/6" if opts.round else "all"
    if problems:
        raise SystemExit("裁切质检失败：\n" + "\n".join(problems))
    print(f"PASS: {label}；已核对 {len(subset)}/481 组映射"
          + ("、原书图号和裁切区域" if opts.pdf else "（静态数据；未核对原图）"))
    print("注意：未生成图片；未验证原图内容、中文图中文字或中文版PDF印刷效果。")


if __name__ == "__main__":
    main()
