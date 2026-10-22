#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从用户持有的原著 PDF 提取第 1--3 章的 40 组插图，不保存或上传整本原著。

用法：
    python3 tools/extract_figures.py "/path/to/Icons of Mathematics.pdf"
需 pip install pymupdf；输出路径 figures/fig-1.1.png ... figures/fig-3.9.png。
矩形坐标系：PDF 页左上角为原点，单位 point。
"""
from pathlib import Path
import argparse
import fitz

ROOT = Path(__file__).resolve().parents[1]
# PDF物理页号，left, top, right, bottom。区域不含页眉、正文、图号和 JSTOR 水印。
CLIPS = {
    "1.1":  (20, 85, 404, 347, 544),
    "1.2":  (22, 65,  65, 368, 144),
    "1.3":  (22, 65, 207, 368, 429),
    "1.4":  (23, 65,  65, 368, 167),
    "1.5":  (24, 65,  64, 368, 172),
    "1.6":  (24, 65, 190, 368, 301),
    "1.7":  (24, 65, 417, 368, 491),
    "1.8":  (25, 65,  67, 368, 175),
    "1.9":  (25, 94, 365, 338, 467),
    "1.10": (26, 65,  68, 368, 171),
    "1.11": (26,125, 259, 307, 362),
    "1.12": (27, 65, 122, 368, 269),
    "1.13": (27, 65, 454, 368, 561),
    "1.14": (28, 65, 420, 368, 559),
    "1.15": (29, 65,  68, 368, 175),
    "1.16": (29, 65, 250, 368, 406),
    "1.17": (30,110,  66, 314, 148),
    "1.18": (30, 67, 342, 365, 437),
    "1.19": (31, 65, 207, 368, 312),
    "1.20": (31, 65, 415, 368, 552),
    "1.21": (32, 65, 159, 368, 261),
    "1.22": (32, 65, 328, 368, 436),
    "1.23": (33, 65,  68, 368, 177),
    "1.24": (33, 65, 257, 368, 349),
    "2.1":  (34, 135, 338, 302, 516),
    "2.2":  (35, 65, 205, 368, 293),
    "2.3":  (35, 65, 340, 368, 451),
    "2.4":  (36, 125, 273, 310, 363),
    "2.5":  (37, 65, 65, 368, 153),
    "2.6":  (37, 65, 360, 368, 462),
    "2.7":  (38, 65, 166, 368, 277),
    "3.1":  (41, 110, 226, 313, 314),
    "3.2":  (42, 65, 357, 368, 476),
    "3.3":  (43, 120, 167, 305, 280),
    "3.4":  (43, 65, 424, 368, 562),
    "3.5":  (44, 65, 105, 368, 313),
    "3.6":  (45, 65, 65, 368, 181),
    "3.7":  (45, 65, 256, 368, 381),
    "3.8":  (46, 94, 390, 333, 506),
    "3.9":  (47, 130, 68, 297, 127),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original_pdf", type=Path)
    parser.add_argument("--dpi", type=int, default=240)
    opts=parser.parse_args()
    if not opts.original_pdf.is_file():
        parser.error("找不到原著 PDF")
    original=fitz.open(str(opts.original_pdf))
    if len(original) != 347:
        parser.error("要求347页底本；当前原著页数不匹配，请确认版本，避免裁剪错位")
    out=ROOT/"figures"
    out.mkdir(exist_ok=True)
    for num,(page,left,top,right,bottom) in CLIPS.items():
        area=fitz.Rect(left,top,right,bottom)
        pix=original[page-1].get_pixmap(clip=area,matrix=fitz.Matrix(opts.dpi/72,opts.dpi/72),
                                        colorspace=fitz.csGRAY,alpha=False)
        dst=out/f"fig-{num}.png"
        pix.save(str(dst))
        print(f"{dst.relative_to(ROOT)}: {pix.width}x{pix.height}")
    print("已从本地原著导出40组插图；须人工与底本逐图核对。")

if __name__ == "__main__":
    main()
