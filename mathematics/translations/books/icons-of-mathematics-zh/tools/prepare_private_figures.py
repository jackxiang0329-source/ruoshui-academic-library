#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从合法持有的347页英文原书生成可追溯的481组私有PNG，不提交原PDF。
python3 tools/prepare_private_figures.py /private/path/original.pdf
python3 tools/prepare_private_figures.py /private/path/original.pdf --output-dir /tmp/sample --only 1.1,S14.4,S20.5 --dpi 110
默认输出到书籍 figures/；拒绝覆盖非空目标目录，防止损坏已有人工修图。
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

try:
    import fitz
except ImportError as exc:
    raise SystemExit("请安装 PyMuPDF: python3 -m pip install pymupdf") from exc

from extract_figures import CLIPS

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("original_pdf", type=Path)
    p.add_argument("--output-dir", type=Path, default=ROOT / "figures")
    p.add_argument("--dpi", type=int, default=240)
    p.add_argument("--only", help="仅为抽样质检提取给定图号，逗号分隔；不能用于成书")
    p.add_argument("--expect-sha256", help="如给出，先验证原书PDF SHA-256（64位十六进制）")
    a = p.parse_args()

    if not a.original_pdf.is_file():
        p.error("找不到用户持有的原书PDF")
    if not 90 <= a.dpi <= 600:
        p.error("DPI必须在90—600之间")
    if len(CLIPS) != 481:
        raise SystemExit(f"图号映射不完整：{len(CLIPS)}/481")
    chosen = a.only.split(",") if a.only else list(CLIPS)
    if not chosen or len(chosen) != len(set(chosen)):
        p.error("--only 图号为空或重复")
    unknown = [i for i in chosen if i not in CLIPS]
    if unknown:
        p.error(f"无法识别图号: {unknown}")
    dest = a.output_dir.resolve()
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise SystemExit(f"拒绝覆盖已有图片或文件：{dest}；请先检查并手动整理该目录")
    actual_sha = sha256(a.original_pdf)
    if a.expect_sha256 and actual_sha.lower() != a.expect_sha256.lower():
        raise SystemExit("原书PDF SHA-256不符，拒绝生成图片")
    doc = fitz.open(str(a.original_pdf))
    if len(doc) != 347:
        raise SystemExit(f"原书PDF应有347页，当前为{len(doc)}页，拒绝错位提取")

    dest.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".figures-staging-", dir=dest.parent))
    manifest = {
        "schema": 1, "original_pdf_sha256": actual_sha,
        "original_pdf_pages": 347, "dpi": a.dpi,
        "complete": len(chosen) == 481,
        "figures": {},
    }
    try:
        for fid in chosen:
            physical_page, x0, y0, x1, y1 = CLIPS[fid]
            pg = doc[physical_page - 1]
            rect = fitz.Rect(x0, y0, x1, y1)
            if not pg.rect.contains(rect):
                raise ValueError(f"{fid}的裁切坐标超出第{physical_page}页")
            pix = pg.get_pixmap(
                clip=rect, matrix=fitz.Matrix(a.dpi / 72, a.dpi / 72),
                colorspace=fitz.csRGB, alpha=False
            )
            if pix.width < 150 or pix.height < 40:
                raise ValueError(f"{fid}的提取分辨率不足: {pix.width}×{pix.height}")
            target = staging / f"fig-{fid}.png"
            pix.save(target)
            manifest["figures"][fid] = {
                "page": physical_page, "rect": [x0, y0, x1, y1],
                "width": pix.width, "height": pix.height,
                "file": target.name, "sha256": sha256(target)
            }
        (staging / "source_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8"
        )
        if dest.exists():
            dest.rmdir()  # empty directory only
        staging.rename(dest)
        print(f"完成提取 {len(chosen)}/481 组PNG，输出目录：{dest}")
        print(f"原书SHA-256：{actual_sha}")
        if len(chosen) != 481:
            print("注意：抽样生成，不允许作为完整成书图像源。", file=sys.stderr)
    finally:
        doc.close()
        if staging.exists():
            shutil.rmtree(staging)


if __name__ == "__main__":
    main()
