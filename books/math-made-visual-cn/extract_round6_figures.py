"""Hand-inspected per-figure bounds on the user's source Math Made Visual PDF.
Coordinates are PDF points, physical pages 1-indexed. Keeps original vector artwork.
"""
from pathlib import Path
import fitz
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parent
src=root.parent/'数学可视化：用图像理解数学.pdf'
if not src.exists():
 src=root/'source.pdf'
D=fitz.open(src)
figs={
'II-1':(136,109,298,394,408),'II-2':(136,102,509,402,627),
'II-3':(137,73,69,432,306),'II-4':(137,73,433,436,628),
'II-5':(138,164,67,340,314),'II-6':(140,157,305,346,394),
'II-7':(147,73,67,435,446),
'II-8':(148,79,235,431,323),'II-9':(148,78,462,431,562),
'II-10':(149,127,66,380,190),'II-11':(149,126,298,380,387),'II-12':(149,116,525,388,630),
'II-13':(150,75,233,432,366),'II-14':(150,110,525,387,628),
'II-15':(151,76,112,432,236),'II-16':(151,105,538,390,630),
'II-17':(152,73,302,434,448),'II-18':(153,78,231,430,337),
'II-19':(154,65,397,435,533),'II-20':(155,77,490,434,629),
'II-21':(156,73,192,434,354),'II-22':(156,72,468,435,576),
'II-23':(157,78,157,435,317),'II-24':(157,72,500,436,627),
'II-25':(158,76,64,430,294)
}
outdir=root/'figures';outdir.mkdir(exist_ok=True)
can=Image.new('RGB',(4*295,((len(figs)+3)//4)*226),'white');draw=ImageDraw.Draw(can)
audit=[]
for i,(tag,(p,x0,y0,x1,y1)) in enumerate(figs.items()):
 rect=fitz.Rect(x0,y0,x1,y1);out=fitz.open();pout=out.new_page(width=rect.width,height=rect.height)
 pout.show_pdf_page(pout.rect,D,p-1,clip=rect)
 out.save(outdir/f'fig-{tag}.pdf',garbage=3,deflate=True);out.close()
 pix=D[p-1].get_pixmap(matrix=fitz.Matrix(1.7,1.7),clip=rect,alpha=False)
 im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.thumbnail((278,189))
 x=(i%4)*295;y=(i//4)*226
 draw.text((x+9,y+4),f'Figure {tag} source p{p}',fill='black')
 can.paste(im,(x+(295-im.width)//2,y+25))
 audit.append(f'{tag} p{p} bounds=({x0},{y0},{x1},{y1}) aspect={rect.width/rect.height:.3f}')
can.save(root/'round6_figure_contact.jpg',quality=87)
(root/'round6_figure_bounds.txt').write_text('\n'.join(audit)+'\n')
print('EXTRACTED',len(figs))
