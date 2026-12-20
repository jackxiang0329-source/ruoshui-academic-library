#!/usr/bin/env python3
"""Validate the question bank and build the selected examples with ElegantBook 4.7."""
import argparse
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
VENDOR = ROOT.parents[3] / 'vendor' / 'elegantbook' / '4.7'
TYPES = dict(TK='填空', XZ='单项选择', PD='判断', JS='计算', ZM='证明')
CHAPTER = {
    1:'行列式', 2:'矩阵及其运算', 3:'矩阵的初等变换与线性方程组',
    4:'向量组的线性相关性', 5:'相似矩阵及二次型', 6:'线性空间与线性变换',
}
CHAPTER_GUIDE = {
    1:'先辨认可以消去或提取的结构，再决定按行、列展开还是化成三角形。参数取到零时，不要沿用需要除以它的步骤。',
    2:'矩阵乘法一般不能换序。先检查阶数、可逆性与乘法的左右位置，再推导恒等式；用小阶矩阵验证反例。',
    3:'先做初等行变换，再用系数矩阵与增广矩阵的秩判定相容性。涉及参数时，把可能为零的主元单列出来。',
    4:'区分线性相关、张成同一空间和构成一组基。证明无关时，写出零组合的全部系数；涉及坐标时说明顺序和基。',
    5:'相似变换与合同变换保留的量不同。先核对方阵是否实对称、能否对角化，再解释重特征值或零特征值对结论的影响。',
    6:'本章可选读。分清向量、所选基和坐标，用具体的有限维实空间理解线性变换及其矩阵表示。',
}
CAP = {1:(80,48), 2:(85,51), 3:(95,57), 4:(80,48), 5:(110,66), 6:(50,30)}

def run(*cmd, cwd=ROOT):
    return subprocess.run(cmd, cwd=cwd, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=True).stdout

def bank():
    assert sum(n for n,_ in CAP.values())==500
    assert sum(h for _,h in CAP.values())==300
    counts, grades, answers, group = Counter(),Counter(),Counter(),Counter()
    seen, ids, items = set(),set(),[]
    for line_no,line in enumerate((ROOT/'problems.txt').read_text(encoding='utf-8').splitlines(),1):
        if not line.strip() or line.startswith('#'):
            continue
        cells=line.split('|')
        assert len(cells)==8,(line_no,len(cells))
        ident,ch,typ,d,topic,q,key,solution=map(str.strip,cells)
        ch=int(ch)
        assert ch in CHAPTER and typ in TYPES and d in ('H','M')
        assert re.fullmatch(rf'{ch}-{typ}\d{{3}}',ident) and ident not in ids,ident
        assert all((topic,q,key,solution)) and len(solution)>=65,ident
        norm=re.sub(r'\s+','',q)
        assert norm not in seen,ident
        seen.add(norm); ids.add(ident)
        if typ=='XZ':
            assert key in 'ABCD' and len(key)==1 and q.count(r'\opts{')==1,ident
        if typ=='PD':
            assert key in ('正确。','错误。'),ident
        if typ=='TK':
            assert r'\blank' in q,ident
        counts[ch]+=1; grades[ch,d]+=1; group[ch,typ]+=1; answers[typ,key]+=1
        assert counts[ch]<=CAP[ch][0] and group[ch,typ]<=CAP[ch][0]//5,ident
        assert grades[ch,d]<=(CAP[ch][1] if d=='H' else CAP[ch][0]-CAP[ch][1]),ident
        items.append((ident,ch,typ,d,topic,q,key,solution))
    assert items and len(items)<=500
    assert all(answers['XZ',k]<=25 for k in 'ABCD')
    assert all(answers['PD',k]<=50 for k in ('正确。','错误。'))
    if len(items)==60:
        assert counts=={c:10 for c in CHAPTER}
        assert all(group[c,t]==2 for c in CHAPTER for t in TYPES)
        assert all(grades[c,'H']==6 and grades[c,'M']==4 for c in CHAPTER)
        assert [answers['XZ',k] for k in 'ABCD']==[3]*4
        assert [answers['PD',k] for k in ('正确。','错误。')]==[6]*2
    if len(items)==90:
        assert counts=={c:15 for c in CHAPTER}
        assert all(group[c,t]==3 for c in CHAPTER for t in TYPES)
        assert all(grades[c,'H']==9 and grades[c,'M']==6 for c in CHAPTER)
        assert [answers['XZ',k] for k in 'ABCD']==[5,5,4,4]
        assert [answers['PD',k] for k in ('正确。','错误。')]==[9]*2
    if len(items)==210:
        assert counts=={c:35 for c in CHAPTER}
        assert all(group[c,t]==7 for c in CHAPTER for t in TYPES)
        assert all(grades[c,'H']==21 and grades[c,'M']==14 for c in CHAPTER)
        assert [answers['XZ',k] for k in 'ABCD']==[11,11,10,10]
        assert [answers['PD',k] for k in ('正确。','错误。')]==[21]*2
    if len(items)==320:
        assert counts=={1:55,2:55,3:55,4:55,5:55,6:45}
        assert all(group[c,t]==(11 if c<=5 else 9) for c in CHAPTER for t in TYPES)
        assert all(grades[c,'H']==(33 if c<=5 else 27) for c in CHAPTER)
        assert all(grades[c,'M']==(22 if c<=5 else 18) for c in CHAPTER)
        assert [answers['XZ',k] for k in 'ABCD']==[16]*4
        assert [answers['PD',k] for k in ('正确。','错误。')]==[32]*2
    if len(items)==500:
        assert all(counts[c]==CAP[c][0] and grades[c,'H']==CAP[c][1] for c in CHAPTER)
        assert all(group[c,t]==CAP[c][0]//5 for c in CHAPTER for t in TYPES)
        assert [answers['XZ',k] for k in 'ABCD']==[25]*4
        assert [answers['PD',k] for k in ('正确。','错误。')]==[50]*2
    return items

def close_choices(text):
    """Drop punctuation that only follows the four-option block, never inside choices."""
    start=text.find(r'\opts{')
    if start<0:
        return text
    pos=start+len(r'\opts')
    for _ in range(4):
        while pos<len(text) and text[pos].isspace():
            pos+=1
        if pos>=len(text) or text[pos]!='{':
            return text
        depth=1
        pos+=1
        while pos<len(text) and depth:
            if text[pos]=='\\' and pos+1<len(text) and text[pos+1] in ('{','}'):
                pos+=2
                continue
            depth+=(text[pos]=='{')-(text[pos]=='}')
            pos+=1
        if depth:
            return text
    if re.fullmatch(r'\s*[。．.]+\s*',text[pos:]):
        text=text[:pos]
    # A choice set below the stem already marks where the response belongs.
    # A trailing empty bracket can wrap onto a line of its own; use a colon.
    stem=re.sub(r'[。．.:：]?\s*[（(]\s*\\(?:quad|qquad)\s*[）)]\s*[。．.]?\s*$', '：', text[:start])
    return stem+text[start:]

DISPLAY_PUNCT=re.compile(r'(\\\[)(.*?)(\\\])\s*([，。；：、！？])',re.S)
TEX_BOUNDARY=re.compile(r'\\\[(?:.*?)\\\]|\$(?:\\.|[^$])*?\$|\\(?:[A-Za-z]+|.)|[{}。！？]',re.S)
CUES=re.compile(r'^(?:再(?:将|对|看|求|考察|设|取|令|用|由|证)|接着|最后|反过来|反之|另一方面|下面|为证|要证|为求|至于|特别地|若要|例如|当.{0,16}时)')
def layout_text(text, solution=False):
    # Preserve punctuation as part of a display, instead of leaving an orphan text line.
    text=DISPLAY_PUNCT.sub(lambda m: m[1]+m[2].rstrip()+r'\text{'+m[4]+'}'+m[3],text)
    # A display has one closing sentence mark, not one per cases row plus another outside.
    text=text.replace(r'.\end{cases}\text{。}',r'\end{cases}\text{。}')
    # Chinese text in mathematical subscripts needs the CJK text font.
    text=re.sub(r'\\mathrm\{([\u3400-\u9fff]+)\}',lambda m:r'\text{'+m[1]+'}',text)
    # Give an explicit list of four coordinates full text width.
    text=re.sub(r'(顶点位置依次为)\s*\$(\(a,0\),\(0,c\),\(-b,0\),\(0,-d\))\$，',
                lambda m:m[1]+r'\['+m[2]+r'\text{，}\]',text)
    # Keep this short notation note together rather than opening a page on half a phrase.
    text=text.replace('记上划线为面积平均。',r'\mbox{记上划线为面积平均。}')
    # Keep the cosine recurrence intact at the power-series page boundary.
    text=text.replace(r"再用余弦递推式 $2\cos\theta\cos(n\theta)=\cos((n-1)\theta)+\cos((n+1)\theta)$ 合并同次幂。",
                      r"再使用余弦递推式 \[2\cos\theta\cos(n\theta)=\cos((n-1)\theta)+\cos((n+1)\theta)\text{。}\] 合并同次幂。")
    # Give the table of four inward boundary derivatives its own line.
    text=text.replace(r"相应方向导数依次是 $f_x(0,y),-f_x(1,y),f_y(x,0),-f_y(x,1)$，按题设均严格为负。",
                      r"相应方向导数依次为 \[f_x(0,y),-f_x(1,y),f_y(x,0),-f_y(x,1)\text{。}\] 按题设，它们均严格为负。")
    # Keep the complete short phrase with its inline second differential.
    text=re.sub(r'故二次微分为\s+(\$(?:\\.|[^$]){1,80}\$)(。)',
                lambda m: r'\mbox{故二次微分为 '+m[1]+m[2]+'}',text)
    # This complete short result must not leave its '=' before a page turn.
    text=text.replace(r"整理得 $W=q\sin\theta/(1-2q\cos\theta+q^2)$，",
                      r"\par 整理上述等式，得到 \[W=q\sin\theta/(1-2q\cos\theta+q^2)\text{。}\] ")
    # Bind a concluding lead to its short inline formula (including page turns).
    text=re.sub(r'(恰为|即为|等于|可写为|分别为|得到|可得|所以)\s+(\$(?:\\.|[^$]){1,45}\$)(?=[。；，！？])',r'\1~\2',text)
    # Keep a chained extremum value with its Chinese lead across a page boundary.
    text=re.sub(r'(最[大小]值为)\s+(\$[^$\n]{1,24}=[^$\n]{1,24}\$)(?=。)',r'\1~\2',text)
    # Set a long scaled finite sum on its own line, without changing its factors.
    text=text.replace(r'另一和为 $-\pi^{-1}N^{-1}\sum_{n=1}^N[\sin(u n/N)/(n/N)]$。',
                      r'另一和为 \[-\pi^{-1}N^{-1}\sum_{n=1}^N[\sin(u n/N)/(n/N)]\text{。}\]')
    if not solution:
        return text
    # Only break between complete prose sentences. Math and brace groups are atomic.
    # Explicit small skips from authors represent paragraph boundaries.
    text=re.sub(r'\s*(?:\\par\s*)?\\smallskip(?![A-Za-z])(?:\s*\\noindent(?![A-Za-z]))?\s*',r'\\par ',text)
    parts=re.split(r'(\\par\b\s*)',text)
    for j in range(0,len(parts),2):
        part=parts[j]
        if len(part)<155:
            continue
        depth=0
        start=0
        cuts=[]
        for m in TEX_BOUNDARY.finditer(part):
            token=m[0]
            if token=='{':
                depth+=1
            elif token=='}':
                depth-=1
            elif token in '。！？' and depth==0:
                end=m.end()
                before=part[start:end]
                after=part[end:].lstrip()
                num=sum('\u3400'<=c<='\u9fff' for c in before)
                if len(after)>=72 and (num>=73 or (num>=34 and CUES.match(after))):
                    cuts.append(end)
                    start=end
        if cuts:
            bounds=[0]+cuts+[len(part)]
            parts[j]=r'\par '.join(part[l:r].strip() for l,r in zip(bounds,bounds[1:]))
    # A step title is a paragraph label, not an extra level in the contents.
    # Tint only existing labels; never turn a formula or arbitrary emphasis into a heading.
    joined=''.join(parts)
    return re.sub(r'(^|\\par(?![A-Za-z])\s*)(\\noindent(?![A-Za-z])\s*)?\\textbf\{([^\{\}\n$]{2,72})\}',
                  lambda m:m[1]+(m[2] or '')+r'\SolutionStep{'+m[3]+'}',joined)

SOLUTION_LEAD=r'\textbf{切入点：}'
def solution_parts(text):
    if not text.startswith(SOLUTION_LEAD):
        return '',text
    lead,sep,proof=text[len(SOLUTION_LEAD):].partition(r'\par ')
    assert sep and lead.strip() and proof.strip() and SOLUTION_LEAD not in proof
    return lead.strip(),proof.strip()


def make(items, output, answers=False, pagebreaks=(), closing=()):
    # Guard the two punctuation regressions even for a partial proof.
    assert close_choices(r'题\opts{$\frac{1}{2}$}{乙}{丙}{丁}。')==r'题\opts{$\frac{1}{2}$}{乙}{丙}{丁}'
    assert layout_text(r'于是 \[a=b\]。')==r'于是 \[a=b\text{。}\]'
    assert close_choices(r'结果为（\quad）。\opts{甲}{乙}{丙}{丁}。')==r'结果为：\opts{甲}{乙}{丙}{丁}'
    part='解答篇' if answers else '试题篇'
    lines=[r'\AnswerPart' if answers else r'\QuestionPart',r'\SetVolumePart{'+part+'}',
           r'\setcounter{chapter}{0}']
    if answers:
        lines+=[r'\renewcommand{\theHchapter}{answer.\arabic{chapter}}']
    final_id=(max(items,key=lambda r:(r[1],list(TYPES).index(r[2]),r[0]))[0]
              if answers and items else None)
    for c,name in CHAPTER.items():
        chapter=[r for r in items if r[1]==c]
        if not chapter:
            continue
        lines+=[r'\chapter{'+name+'}']
        if not answers:
            lines += [r'\ChapterGuide{'+CHAPTER_GUIDE[c]+'}']
        for typ,label in TYPES.items():
            group=sorted((r for r in chapter if r[2]==typ),key=lambda r:r[0])
            if not group:
                continue
            bookmark='group.'+('answer' if answers else 'question')+f'.{c}.{typ}'
            # The screen outline exposes the five item types without expanding the print TOC.
            lines += [r'\Needspace{12\baselineskip}',r'\pdfbookmark[1]{'+label+'题}{'+bookmark+'}',
                      r'\section*{'+label+'题}']
            for ident,_,_,d,topic,q,key,a in group:
                if (not answers and ident in pagebreaks) or (answers and ident in closing):
                    lines += [r'\clearpage']
                data=[ident,label,{'H':'压轴','M':'较难综合'}[d]]
                if answers:
                    lead,proof=solution_parts(a)
                    data += [topic,layout_text(key),layout_text(lead),layout_text(proof,solution=True)]
                else:
                    if typ=='TK':
                        # A full stop after the last answer blank contributes no information.
                        q=re.sub(r'\s*\\blank\s*[。．.]?\s*$',lambda _:r' \blank',q)
                        q=re.sub(r'(\\blank\s*\$)\s*[。．.]\s*$',r'\1',q)
                    data += [layout_text(close_choices(q) if typ=='XZ' else q)]
                command = (r'\ClosingAnswer' if answers and (ident==final_id or ident in closing) else
                           r'\LongAnswer' if answers and len(key)>=170 else
                           r'\Answer' if answers else r'\ChoiceQuestion' if typ=='XZ' else r'\Question')
                lines += [command+''.join('{'+v+'}' for v in data)]
    output.write_text('\n'.join(lines)+'\n')

def chapter_tail_pages(doc):
    """Index the question chapters; the first answer divider is not a chapter page."""
    toc=doc.get_toc()
    ends=[p-1 for level,title,p in toc if level==1 and '解答篇' in title]
    if len(ends)!=1:
        return {}
    starts=[p-1 for level,_,p in toc if level==2 and p-1<ends[0]]
    if len(starts)!=len(CHAPTER):
        return {}
    return {c:(lo,hi-1) for c,(lo,hi) in zip(CHAPTER,zip(starts,starts[1:]+ends))
            if hi-lo>=3}

def body_row_bottoms(page):
    h=page.rect.height
    bottoms=[]
    for block in page.get_text('dict', flags=0)['blocks']:
        for line in block.get('lines',()):
            if abs(line['dir'][1])>.12:
                continue # angled watermark
            for span in line['spans']:
                y=span['bbox'][3]
                if h*.043<y<h*.89 and span['text'].strip():
                    bottoms.append(y)
    return sorted(bottoms)

def choose_tail_breaks(doc):
    """Move at most three *whole* questions before a very short chapter tail."""
    names=doc.resolve_names()
    plans={}
    for c,(_,tail) in chapter_tail_pages(doc).items():
        prev=doc[tail-1]
        last=doc[tail]
        h=prev.rect.height
        a,b=body_row_bottoms(prev),body_row_bottoms(last)
        ids=[(h-v['to'][1],k[2:]) for k,v in names.items()
             if k.startswith(f'q:{c}-') and v['page']==tail-1 and 'to' in v]
        has_tail=any(k.startswith(f'q:{c}-') and v['page']==tail
                     for k,v in names.items())
        if not a or not b or not has_tail or b[-1]>h*.33:
            continue
        candidates=[]
        for y,ident in sorted(ids)[-3:]:
            remaining=max((v for v in a if v<y-2),default=0)
            estimated=b[-1]+a[-1]-y+13
            if remaining>=h*.47 and estimated<=h*.86:
                candidates.append((min(estimated,remaining),ident))
        if candidates and max(candidates)[0]>min(a[-1],b[-1])+52:
            plans[c]=(max(candidates)[1],tail)
    return plans

def choose_answer_closings(doc):
    """Move a modest chapter-end answer off an otherwise unlabelled tiny tail."""
    toc=doc.get_toc()
    starts_all=[p-1 for lv,_,p in toc if lv==2]
    if len(starts_all)!=2*len(CHAPTER):
        return {}
    starts=starts_all[len(CHAPTER):]
    names=doc.resolve_names()
    plans={}
    for c,(_,hi) in zip(CHAPTER,zip(starts,starts[1:]+[len(doc)])):
        tail=hi-1
        if tail<1:
            continue
        prev,last=doc[tail-1],doc[tail]
        h=prev.rect.height
        a,b=body_row_bottoms(prev),body_row_bottoms(last)
        if not a or not b or b[-1]>h*.23:
            continue
        chapter_hits=[(v['page'],h-v['to'][1],k[2:]) for k,v in names.items()
                      if k.startswith(f'a:{c}-') and 'to' in v]
        if not chapter_hits:
            continue
        page,y,ident=max(chapter_hits)
        if page!=tail-1:
            continue
        remaining=max((v for v in a if v<y-2),default=0)
        estimated=b[-1]+a[-1]-y+13
        if remaining>=h*.47 and h*.265<=estimated<=h*.70:
            plans[c]=(ident,tail)
    return plans

def accept_tail_breaks(before,after,plans,closings=None):
    closings=closings or {}
    if len(before)!=len(after) or before.get_toc()!=after.get_toc():
        return False
    all_plans=[('q:',ident,tail,.34) for ident,tail in plans.values()]
    all_plans += [('a:',ident,tail,.26) for ident,tail in closings.values()]
    touched={i for _,_,tail,_ in all_plans for i in (tail-1,tail)}
    if any(before[i].get_text()!=after[i].get_text() for i in range(len(before)) if i not in touched):
        return False
    names=after.resolve_names()
    for prefix,ident,tail,min_tail in all_plans:
        if names.get(prefix+ident,{}).get('page')!=tail:
            return False
        h=after[tail].rect.height
        b0,b1=[max(body_row_bottoms(before[i]),default=0) for i in (tail-1,tail)]
        a0,a1=[max(body_row_bottoms(after[i]),default=0) for i in (tail-1,tail)]
        tail_floor=(.27 if prefix=='q:' and b1<h*.17 else min_tail)
        if a0<h*.46 or a1<h*tail_floor or min(a0,a1)<min(b0,b1)+52:
            return False
    return bool(all_plans)

def typeset(items,job,pagebreaks=(),closing=()):
    if job.exists():
        shutil.rmtree(job)
    job.mkdir()
    shutil.copy2(ROOT/'main.tex',job/'main.tex')
    shutil.copy2(ROOT.parents[3]/'vendor'/'500-series'/'series-layout.tex',job/'series-layout.tex')
    edition = r'\newcommand{\ExampleCount}{'+str(len(items))+'}'+'\n'
    if len(items)==500:
        edition += r'\newcommand{\CompleteVolume}{}'+'\n'
    (job/'edition.tex').write_text(edition)
    cls = (VENDOR/'elegantbook.cls').read_bytes()
    assert hashlib.sha1(f'blob {len(cls)}\0'.encode()+cls).hexdigest() == 'ad8bb9ce1d0669c8846cc90708901b823aedb72e'
    (job/'elegantbook.cls').write_bytes(cls)
    make(items,job/'questions.tex',pagebreaks=pagebreaks)
    make(items,job/'answers.tex',answers=True,closing=closing)
    for i in (1,2):
        cmd=['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-file-line-error','main.tex']
        res=subprocess.run(cmd,cwd=job,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (job/f'pass-{i}.txt').write_text(res.stdout)
        if res.returncode:
            raise RuntimeError(res.stdout[-4500:])
    log=(job/'main.log').read_text(errors='replace')
    for pattern in (r'Overfull \\[hv]box',r'Missing character:',r'undefined references',
                    r'Undefined control sequence',r'destination with the same identifier',
                    r'Rerun to get cross-references'):
        if re.search(pattern,log):
            raise RuntimeError('\n'.join(l for l in log.splitlines() if re.search(pattern,l)))

def build(items,balance=True):
    import fitz
    out=ROOT/'build'
    out.mkdir(exist_ok=True)
    job=out/'native'
    typeset(items,job)
    doc=fitz.open(job/'main.pdf')
    assert len(doc)>2
    accepted=[]
    accepted_answers=[]
    if balance and len({r[1] for r in items})==len(CHAPTER):
        plans=choose_tail_breaks(doc)
        closings=choose_answer_closings(doc)
        # Try jointly first. If one incompatible question-tail plan spoils a
        # good answer-tail fit, retry just the answers against the same proof.
        trials=[(plans,closings)] if plans or closings else []
        if plans and closings:
            trials.append(({},closings))
        candidate=out/'native-balanced'
        for qplan,aplan in trials:
            try:
                typeset(items,candidate,[i for i,_ in qplan.values()],
                        [i for i,_ in aplan.values()])
                with fitz.open(candidate/'main.pdf') as proposed:
                    adopt=accept_tail_breaks(doc,proposed,qplan,aplan)
            except RuntimeError as exc:
                print('章尾试排保留原稿：'+str(exc)[-180:])
                adopt=False
            if adopt:
                doc.close()
                shutil.rmtree(job)
                candidate.rename(job)
                doc=fitz.open(job/'main.pdf')
                accepted=[ident for ident,_ in qplan.values()]
                accepted_answers=[ident for ident,_ in aplan.values()]
                break
            if candidate.exists():
                shutil.rmtree(candidate)
    doc.close()
    return finish_build(items,job,accepted,accepted_answers)

def printed_answer_gate(doc, items, names):
    """Verify the printed choices and keys, not just the link destinations."""
    import fitz
    keys={r[0]:r[6] for r in items if r[2] in ('XZ','PD')}
    pages={}
    for ident in keys:
        prefixes=('q:', 'a:') if '-XZ' in ident else ('a:',)
        for prefix in prefixes:
            address=prefix+ident
            pages.setdefault(names[address]['page'],set()).add(address)
    counts=Counter()
    for pn,targets in pages.items():
        page=doc[pn]
        anchors=sorted(page.rect.height-a['to'][1]+10 for key,a in names.items()
                       if key[:2] in ('q:', 'a:') and a['page']==pn)
        hits={l['nameddest']:l['from'].y0 for l in page.get_links()
              if l.get('nameddest')}
        for address in targets:
            answer=address.startswith('a:')
            ident=address[2:]
            y=hits.get(('q:' if answer else 'a:')+ident,
                       page.rect.height-names[address]['to'][1]+10)
            limit=next((z-1 for z in anchors if z>y+4),page.rect.height-38)
            box=fitz.Rect(70,y,530,min(limit,y+106) if answer else limit)
            region=page.get_textbox(box)
            if answer:
                match=re.search(r'答案\s*[:：]\s*(正确|错误|[ABCD]\b)',region)
                assert match and match[1]==keys[ident].rstrip('。'),(ident,region)
                counts['choice_printed_keys' if '-XZ' in ident else 'judgment_printed_keys']+=1
            else:
                labels=re.findall(r'(?m)^\s*([A-D])\s*[.．、]',region)
                assert labels==list('ABCD'),(ident,labels)
                counts['choice_option_blocks']+=1
    c=sum(r[2]=='XZ' for r in items); j=sum(r[2]=='PD' for r in items)
    assert counts=={'choice_printed_keys':c,'judgment_printed_keys':j,'choice_option_blocks':c},counts
    return dict(counts)


def printed_solution_gate(doc, items, names):
    """Check every answer opening in the compiled PDF at its own anchor."""
    import fitz
    wanted=[r[0] for r in items if solution_parts(r[7])[0]]
    by_page={}
    for ident in wanted:
        target=names['a:'+ident]
        by_page.setdefault(target['page'],[]).append((doc[target['page']].rect.height-target['to'][1]+9,ident))
    for pn,targets in by_page.items():
        page=doc[pn]
        ys=sorted(page.rect.height-target['to'][1]+9 for key,target in names.items()
                  if key.startswith('a:') and target['page']==pn)
        for y,ident in targets:
            stop=next((yy-1 for yy in ys if yy>y+4),page.rect.height-39)
            text=re.sub(r'\s+','',page.get_textbox(fitz.Rect(69,y,532,stop)))
            pos=[text.find(x) for x in ('答案：','切入点：','推导：')]
            assert -1<pos[0]<pos[1]<pos[2],(ident,text)
    return len(wanted)


def finish_build(items,job,accepted,accepted_answers):
    import fitz
    out=ROOT/'build'
    doc=fitz.open(job/'main.pdf')
    names = doc.resolve_names()
    groups={(c,t) for _,c,t,*_ in items}
    bookmarks={f'group.{part}.{c}.{typ}.1':TYPES[typ]+'题'
               for part in ('question','answer') for c,typ in groups}
    outline={row[3].get('nameddest'):row[1] for row in doc.get_toc(simple=False)
             if row[0]==3}
    assert outline==bookmarks, (outline,bookmarks)
    for part,side in [('question','q'),('answer','a')]:
        for c,t in groups:
            first=min(r[0] for r in items if r[1:3]==(c,t))
            target=names[f'group.{part}.{c}.{t}.1']
            delta=names[f'{side}:{first}']['page']-target['page']
            assert 0<=delta<=1, (first,delta)
    expected = {f'{v}:{x[0]}' for v in ('q','a') for x in items}
    assert expected <= names.keys()
    actual = Counter()
    checked_geometry = 0
    for page in doc:
        for link in page.get_links():
            key=link.get('nameddest')
            if key not in expected:
                continue
            actual[key]+=1
            reverse=('q:' if key.startswith('a:') else 'a:')+key[2:]
            hit=link['from']
            assert names[reverse]['page']==page.number, (key, page.number)
            assert names[key]['page']==link.get('page'), (key, link.get('page'))
            # The hotspot covers the full heading, and its anchor lands just above it.
            anchor_y=page.rect.height-names[reverse]['to'][1]
            assert 430<hit.width<450 and 14<hit.height<19, (key, hit)
            assert 8<hit.y0-anchor_y<14 and key[2:] in page.get_textbox(hit), (key, hit)
            checked_geometry += 1
    if set(actual)==expected:
        assert all(amount==1 for amount in actual.values()), actual
    else:
        # Some MuPDF versions resolve named links without exposing the original names.
        from pypdf import PdfReader
        pdf=PdfReader(job/'main.pdf')
        locations={}
        for page_number,page in enumerate(pdf.pages):
            for obj in page.get('/Annots',[]):
                annotation=obj.get_object()
                key=str(annotation.get('/A',{}).get('/D',''))
                if key in expected:
                    assert key not in locations, (key, page_number)
                    locations[key]=page_number
                    reverse=('q:' if key.startswith('a:') else 'a:')+key[2:]
                    assert names[reverse]['page']==page_number, (key, page_number)
        assert locations.keys()==expected, expected-locations.keys()
    printed=printed_answer_gate(doc,items,names)
    printed['structured_solutions']=printed_solution_gate(doc,items,names)
    links=len(expected)
    raw = (job/'main.pdf').read_bytes()
    (out/'linear-algebra-500-current.pdf').write_bytes(raw)
    report={'examples':len(items),'pages':len(doc),'reciprocal_links':links,
            **printed,'latex_passes':2,'link_geometry_checked':checked_geometry,'type_bookmarks':len(bookmarks),'chapter_tail_breaks':accepted,'chapter_tail_answers':accepted_answers,'sha256':hashlib.sha256(raw).hexdigest()}
    (out/'result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    items=bank()
    print(f'已录入 {len(items)} 例，章目、题型、难度与题号校验通过。')
    run_result = run(sys.executable,str(ROOT/'verify_math.py'))
    print(run_result.strip())
    if not args.check:
        build(items)

if __name__=='__main__':
    main()
