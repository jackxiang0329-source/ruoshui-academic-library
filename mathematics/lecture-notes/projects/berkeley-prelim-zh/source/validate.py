import json,re
from pathlib import Path
from collections import Counter
import fitz
from PIL import Image,ImageDraw
p=fitz.open('final/main.pdf')
ref=Counter(x['url'] for x in json.loads(Path('page-map.json').read_text()))
assert sum(ref.values())==1889
ref.update(x['url'] for x in json.loads(Path('figure-source-links.json').read_text()))
extra_links=json.loads(Path('continuation-links.json').read_text())
ref.update(x['url'] for x in extra_links)
actual=Counter(); prompts=0; orphan=[]; ims=[]
for pg in p:
 for link in pg.get_links():
    uri=link.get('uri','')
    if '#page=' in uri: actual[uri]+=1
 lines=pg.get_text().splitlines()
 for i,t in enumerate(lines):
    if t=='对应原卷页': assert lines[i+1].startswith('题意'), (pg.number+1,lines[i+1]); prompts+=1
 geom=[(x['bbox'],''.join(s['text'] for s in x['spans']).strip()) for b in pg.get_text('dict')['blocks'] for x in b.get('lines',[])]
 for (x0,y0,x1,y1),t in geom:
    if t in {'。','，','；','：','？','！'} and not any(txt and txt!=t and min(y1,yb)>max(y0,ya) for (xa,ya,xb,yb),txt in geom): orphan.append((pg.number+1,t))
 x=pg.get_pixmap(matrix=fitz.Matrix(.22,.22),alpha=False)
 ims.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
assert actual==ref and prompts==1889, (actual-ref,ref-actual,prompts)
assert not orphan,orphan
assert not re.search(r'Overfull|Missing character|undefined|multiply defined',Path('final/main.log').read_text())
w,h=ims[0].size; im=Image.new('RGB',((w+6)*6,(h+13)*((len(ims)+5)//6)),'#e7ebf0');d=ImageDraw.Draw(im)
for j,x in enumerate(ims):
 a,b=j%6*(w+6),j//6*(h+13);im.paste(x,(a,b));d.text((a+3,b+h),str(j+1),fill='black')
im.save('final/pages.jpg')
print(f'{len(p)} pages; {len(p.get_toc())} bookmarks; 1889 source links and prompt headings; no missing characters, clipped boxes or isolated punctuation flagged.')

internal=[x for pg in p for x in pg.get_links() if x.get('kind') in (fitz.LINK_GOTO,fitz.LINK_NAMED) and 'page' in x]
assert len(internal)==102 and all(0<=x['page']<len(p) for x in internal)
for _,title,page,metadata in p.get_toc(simple=False):
    if '年' in title:
        assert title.replace(' ','') in p[page-1].get_text().replace(' ','').replace('\n',''), (title,page)
print('102 internal contents links resolve to PDF pages; every sitting bookmark points to matching heading.')
