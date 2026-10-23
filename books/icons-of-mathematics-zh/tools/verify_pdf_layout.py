#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""完整译稿PDF的A4/图像/字体/错引/溢出版式自动预检，不能替代人眼逐页终验。

用法：python3 tools/verify_pdf_layout.py main.pdf --logs pass-1.log pass-2.log pass-3.log
仅在图片授权、中文正式索引等全部验收后，方可使用 --print-ready 作印前阻断检查。
"""
import argparse
from pathlib import Path
import re
import sys

import fitz

ROOT = Path(__file__).resolve().parents[1]
INDEX_SOURCE = ROOT / "backmatter" / "source-index.tex"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf", type=Path)
    p.add_argument("--logs", nargs="*", type=Path, default=[])
    p.add_argument("--print-ready", action="store_true")
    opts = p.parse_args()
    issues = []
    warnings = []
    if not opts.pdf.is_file():
        raise SystemExit("PDF不存在；禁止缺图假成书")
    doc = fitz.open(opts.pdf)
    if len(doc) < 150:
        issues.append(f"整书PDF只有{len(doc)}页，可能丢失章节")
    total_images = 0
    chars = 0
    cjk_chars = 0
    bad_pages = []
    for i, pg in enumerate(doc, 1):
        if abs(pg.rect.width - 595.28) > 3 or abs(pg.rect.height - 841.89) > 3:
            bad_pages.append(i)
        total_images += len(pg.get_images(full=True))
        plain = pg.get_text()
        chars += len(plain)
        cjk_chars += len(re.findall(r"[\u3400-\u9fff]", plain))
        if "\ufffd" in plain or "\x00" in plain:
            issues.append(f"PDF第{i}页有乱码替换或NUL字符")
    if bad_pages:
        issues.append(f"非A4物理页：{bad_pages[:25]}")
    if total_images < 481:
        issues.append(f"PDF中实际图片实例数{total_images}，小于应有的481组")
    cover = doc[0]
    if "数学图标" not in cover.get_text():
        issues.append("首页未提取到中文书名；须检查封面CJK字体")
    if len(cover.get_drawings()) < 40:
        issues.append("首页未检测到预期的LaTeX/TikZ矢量几何封面")
    if cjk_chars < 10000:
        issues.append(f"PDF的可检索中文字数仅{cjk_chars}，可能缺字、缺章节或未嵌字体")
    if not opts.logs or len(opts.logs) != 3:
        warnings.append("没有提供完整3轮XeLaTeX日志，不能认定成书编译验收")
        if opts.print_ready:
            issues.append("印前验收必须提供三轮XeLaTeX日志")
    for logfile in opts.logs:
        if not logfile.is_file():
            issues.append(f"缺XeLaTeX日志：{logfile}")
            continue
        data = logfile.read_text(errors="replace")
        for pattern, label in [
            (r"Missing character: There is no", "缺失印刷字形"),
            (r"LaTeX Warning: There were undefined references", "引用未定义"),
        ]:
            if re.search(pattern, data, re.I):
                warnings.append(f"{logfile}: {label}")
        over = [float(x) for x in re.findall(r"Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide\)", data)]
        if over:
            warnings.append(f"{logfile}: {len(over)}处行溢出，最大{max(over):.1f}pt")
            if opts.print_ready and max(over) > 1.5:
                issues.append(f"{logfile}: 最大行溢出{max(over):.1f}pt，超出出版级门槛")
        if opts.print_ready and (re.search(r"Missing character: There is no", data) or
                                 "There were undefined references" in data):
            issues.append(f"{logfile}: 存在缺字或未解交叉引用")
    if opts.print_ready and "原书页码" in INDEX_SOURCE.read_text(encoding="utf-8"):
        issues.append("现有中英索引仍指向英文原著的页码，须按中文版页码重新生成正式主题索引")
    print(f"PDF布局检查：页数={len(doc)}，A4异常={len(bad_pages)}，"
          f"实际图像实例={total_images}，可检索中文字数={cjk_chars}，"
          f"总文本字符={chars}")
    for msg in warnings:
        print("CHECK: " + msg, file=sys.stderr)
    for msg in issues:
        print("FAIL: " + msg, file=sys.stderr)
    if issues:
        raise SystemExit(1)
    if opts.print_ready:
        print("印前自动检查通过；仍需权利许可与全书逐页人工视觉和数学终检")
    else:
        print("DRAFT PDF自动预检通过；这不是出版级成品验收")


if __name__ == "__main__":
    main()
