#!/usr/bin/env python3
"""Vector crops of Part III solution sketches from the supplied original PDF. Coordinates in PDF points."""
from pathlib import Path
import sys
import fitz
# The copyrighted original PDF is intentionally not stored in this repository.
# Regenerate crops using: python3 extract_round7_figures.py /path/to/original.pdf
ROOT = Path(__file__).resolve().parent
source_path = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else ROOT / "source.pdf"
if not source_path.is_file():
    raise SystemExit("Original source PDF not found; supply its path as argument 1.")
S = fitz.open(source_path)
O=Path(__file__).resolve().parent/'figures';O.mkdir(exist_ok=True)
# (diagram id, pdf page number, source-coordinate rectangle (x0,y0,x1,y1))
CLIPS=[
('1-1',162,(76,307,428,575)),('1-2',162,(76,594,430,655)),
('1-3',163,(76,89,430,277)),('2-1',163,(80,324,427,452)),('2-2',163,(77,473,431,651)),
('2-3',164,(75,90,431,228)),('3-2',164,(76,378,431,491)),('3-3',164,(75,493,431,614)),
('3-5',165,(76,80,431,167)),('3-6',165,(77,180,433,323)),('3-7',165,(77,338,433,424)),('4-1',165,(75,537,430,650)),
('5-1',166,(75,232,429,361)),('5-2',166,(292,385,431,477)),('5-3',166,(75,497,431,626)),
('6-2',167,(75,153,430,314)),('7-1',167,(201,498,431,653)),
('8-4',168,(75,427,431,601)),('8-7',169,(77,89,431,346)),('9-5',169,(303,542,429,651)),
('10-1',170,(76,126,429,248)),('10-2',170,(76,286,431,385)),('10-3',170,(76,399,430,476)),('10-5-6',170,(77,511,430,613)),
('11-2',171,(72,146,431,294)),('12-1',171,(206,430,431,509)),('12-2',171,(174,546,431,629)),
('13-1',172,(75,119,430,263)),('13-3',172,(76,323,431,405)),('13-4',172,(76,421,430,535)),('13-5',172,(75,549,430,654)),
('15-1',173,(76,400,431,525)),('15-5',174,(75,87,431,223)),('16-1',174,(343,264,430,312)),('16-2-a',174,(76,403,429,469)),('16-2-c',174,(76,537,428,606)),
('17-2',175,(241,371,431,463)),('17-5',175,(75,553,431,652)),('18-4',176,(147,237,427,386)),
('20-3',177,(76,160,431,305)),('20-8',177,(77,515,431,591)),
]
for ident,p,r in CLIPS:
    clip=fitz.Rect(r)
    doc=fitz.open()
    out=doc.new_page(width=clip.width,height=clip.height)
    out.show_pdf_page(out.rect,S,p-1,clip=clip)
    doc.save(O/f'sol-{ident}.pdf',garbage=4,deflate=True)
    doc.close()
print('extracted',len(CLIPS),'diagram groups')
