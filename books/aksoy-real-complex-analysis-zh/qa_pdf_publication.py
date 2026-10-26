#!/usr/bin/env python3
"""Preflight for the reader PDF (not a substitute for page-by-page inspection)."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

def output(*argv):
    p = subprocess.run(argv, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError(f"{' '.join(argv)} failed: {p.stderr.strip()}")
    return p.stdout

def check(pdf, expected_pages):
    if not pdf.is_file() or pdf.stat().st_size == 0:
        raise RuntimeError("PDF missing or empty")
    head = output('pdfinfo', str(pdf))
    m = re.search(r'^Pages:\s+(\d+)', head, flags=re.M)
    if not m:
        raise RuntimeError('pdfinfo cannot determine page count')
    pages = int(m.group(1))
    if pages < 1 or expected_pages and pages != expected_pages:
        raise RuntimeError(f'Wrong page count: {pages}; expected {expected_pages or "nonempty"}')
    details = output('pdfinfo', '-f', '1', '-l', str(pages), '-box', str(pdf))
    sizes = re.findall(r'^Page\s+(\d+)\s+size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts', details, flags=re.M)
    if len(sizes) != pages:
        raise RuntimeError(f'Only {len(sizes)} page geometries for {pages} pages')
    wrong = [int(p) for p, w, h in sizes if abs(float(w) - 481.89) > .2 or abs(float(h) - 680.31) > .2]
    if wrong:
        raise RuntimeError(f'Unexpected trim size on pages: {wrong[:20]}')
    fonts_raw = output('pdffonts', str(pdf)).splitlines()[2:]
    fonts = [row for row in fonts_raw if row.strip()]
    if not fonts:
        raise RuntimeError('PDF contains no embedded fonts')
    unembedded = []
    for row in fonts:
        cols = row.split()
        if len(cols) < 6 or cols[-5] != 'yes':
            unembedded.append(cols[0] if cols else row)
    if unembedded:
        raise RuntimeError('Unembedded fonts: ' + ', '.join(unembedded))
    return {'pass': True, 'pages': pages, 'size_mm': [170, 240], 'fonts_found': len(fonts),
            'fonts_embedded': True, 'pdf_bytes': pdf.stat().st_size,
            'limitations': 'File structure, trim size and embedding only; human visual and mathematical proofread remain necessary'}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--expect-pages', type=int)
    args = parser.parse_args()
    try:
        report = check(args.pdf, args.expect_pages)
    except Exception as exc:
        print(json.dumps({'pass': False, 'error': str(exc)}, ensure_ascii=False, indent=2))
        return 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0

if __name__ == '__main__':
    sys.exit(main())
