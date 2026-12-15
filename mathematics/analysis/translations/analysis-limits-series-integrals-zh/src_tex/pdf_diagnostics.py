#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Portable replacement for three historical Windows-only PDF/TeX helper scripts.

  python3 pdf_diagnostics.py log build1.log
  python3 pdf_diagnostics.py probe source.pdf --start 181 --end 300
  python3 pdf_diagnostics.py render source.pdf 181 182 --output-dir ./pages
Only probe/render require PyMuPDF (fitz).
"""
from __future__ import annotations
import argparse
from pathlib import Path

def log_check(path):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    errors = [(i, s) for i, s in enumerate(lines, 1) if s.startswith("!")]
    for i, s in errors:
        print(f"L{i}: {s}")
    print("错误总数:", len(errors))
    print("Output:", [s.strip() for s in lines if "Output written" in s])
    print("缺字:", [s for s in lines if "Missing character" in s])

def probe(path, start, end):
    import fitz
    with fitz.open(path) as doc:
        print("总页数:", len(doc))
        for page in range(start, min(end, len(doc)) + 1):
            text = " ".join(doc[page - 1].get_text().split())[:90]
            print(page, "|", text)

def render(path, pages, output, dpi):
    import fitz
    output.mkdir(parents=True, exist_ok=True)
    with fitz.open(path) as doc:
        for page in pages:
            if not 1 <= page <= len(doc):
                raise ValueError(f"page {page} outside 1..{len(doc)}")
            out = output / f"_page{page}.png"
            doc[page - 1].get_pixmap(dpi=dpi).save(out)
            print("saved", out)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    l = sub.add_parser("log")
    l.add_argument("file", type=Path)
    r = sub.add_parser("probe")
    r.add_argument("pdf", type=Path)
    r.add_argument("--start", type=int, default=181)
    r.add_argument("--end", type=int, default=300)
    v = sub.add_parser("render")
    v.add_argument("pdf", type=Path)
    v.add_argument("pages", type=int, nargs="+")
    v.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    v.add_argument("--dpi", type=int, default=150)
    a = p.parse_args()
    if a.command == "log":
        log_check(a.file)
    elif a.command == "probe":
        if a.start < 1 or a.end < a.start:
            p.error("require 1 <= --start <= --end")
        probe(a.pdf, a.start, a.end)
    else:
        if a.dpi <= 0:
            p.error("--dpi must be positive")
        render(a.pdf, a.pages, a.output_dir, a.dpi)

if __name__ == "__main__":
    main()
