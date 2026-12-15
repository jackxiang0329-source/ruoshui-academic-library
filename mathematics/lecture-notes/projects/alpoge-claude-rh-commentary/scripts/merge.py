#!/usr/bin/env python3
"""Merge the QC17 TeX volumes; preserve chapter bookmarks and print page numbers."""
from pathlib import Path
import json
import re
import fitz

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / 'build'
META = json.loads((ROOT / 'meta' / 'book_structure.json').read_text(encoding='utf-8'))
front = fitz.open(BUILD / 'Frontmatter_Designed.pdf')
out = fitz.open()
out.insert_pdf(front)
marks = [[1, '封面', 1], [1, '编校说明', 2], [1, '总目录', 3], [1, '统一术语表', len(front)]]
for part in META['parts']:
    p = BUILD / f"Part_{part['part']}_Editorial.pdf"
    doc = fitz.open(p)
    offset = len(out)
    out.insert_pdf(doc)
    marks.append([1, part['title'], offset + 1])
    count = 0
    for i, page in enumerate(doc):
        text = page.get_text(sort=True)
        match = re.search(r'第[一二三四五六七八九十百]+章[ \n\r]+([^\n]{2,})', text)
        if match:
            count += 1
            marks.append([2, f'{count}. {match.group(1).strip()}', offset + i + 1])
    doc.close()
for index in range(1, len(out)):
    page = out[index]
    w, h = page.rect.width, page.rect.height
    page.insert_textbox(fitz.Rect(w-53, h-43, w-23, h-23), str(index+1),
                        fontname='helv', fontsize=9.5, color=(.10, .21, .29),
                        align=2, overlay=True)
out.set_toc(marks)
target = BUILD / 'Alpoge_Claude_中文译注_QC17_合订阅读版.pdf'
out.save(target, garbage=4, deflate=True)
assert len(out) == META['pages'], f"Expected {META['pages']} pages, got {len(out)}"
assert len(marks) == META['bookmarks'], f"Expected {META['bookmarks']} bookmarks, got {len(marks)}"
print(f"QC17 compilation verified: {len(out)} pages, {len(marks)} bookmarks")
