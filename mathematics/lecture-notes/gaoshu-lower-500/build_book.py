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
VENDOR = ROOT.parents[2] / 'vendor' / 'elegantbook' / '4.7'
SERIES = ROOT.parents[2] / 'vendor' / '500-series' / 'series-layout.tex'
TYPES = dict(TK='填空', XZ='单项选择', PD='判断', JS='计算', ZM='证明')
CHAPTER = {8:'向量代数与空间解析几何', 9:'多元函数微分法及其应用',
           10:'重积分', 11:'曲线积分与曲面积分', 12:'无穷级数'}
CHAPTER_GUIDE = {
    8: '先画草图，标明点、直线与平面的位置和方向。涉及距离时，注意区分有向距离与通常的距离；参数变化时，不能漏掉平行、相切和退化的情形。',
    9: '先看定义域及其边界，再选用偏导数、全微分或拉格朗日乘数法。驻点不一定是极值点；二阶判别失效时，须回到函数的变化来判断。',
    10: '先画投影区域，再写积分限。换元时要核对新区域、对应关系及雅可比行列式的绝对值；求质量与质心时，须把密度计入积分。',
    11: '先标明曲线的方向和曲面的法向，再选用格林公式、高斯公式或斯托克斯公式。若需补面形成闭曲面，要交代补面的方向，并从总通量中扣除补面通量。',
    12: '幂级数先求收敛半径，再分别检验两个端点。估计余项时，须说明所用的敛散性及估计范围；交换极限与求和时，要给出依据。',
}
CAP = {8:(9,7), 9:(15,9), 10:(13,8), 11:(13,8), 12:(10,8)}

def run(*cmd, cwd=ROOT):
    return subprocess.run(cmd, cwd=cwd, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=True).stdout

def bank():
    assert [sum(CAP[c][i] for c in CAP)*5 for i in (0,1)] == [300,200]
    groups = Counter()
    answers = Counter()
    seen = set()
    items = []
    for n, line in enumerate((ROOT/'problems.txt').read_text().splitlines(), 1):
        if not line.strip() or line.startswith('#'):
            continue
        cells = line.split('|')
        if len(cells)==7:
            c,t,d,topic,q,key,a = cells
            explicit = None
        elif len(cells)==8:
            explicit,c,t,d,topic,q,key,a = cells
        else:
            raise ValueError(f'{n}: invalid number of fields')
        c = int(c)
        assert c in CHAPTER and t in TYPES and d in ('H','M')
        assert all((topic,q,key,a))
        normalized = re.sub(r'\s+', '', q)
        assert normalized not in seen, f'{n}: exact question duplicate'
        seen.add(normalized)
        if t == 'XZ':
            assert key in ('A','B','C','D') and q.count(r'\opts{')==1
        if t == 'PD':
            assert key in ('正确。','错误。')
        answers[t,key] += 1
        groups[c,t,d]+=1
        assert groups[c,t,d] <= CAP[c][0 if d=='H' else 1]
        if explicit is None:
            assert len(items)<25, 'New questions need an explicit immutable ID'
            ident=f'{c}-{t}001'
        else:
            ident=explicit
        assert re.fullmatch(rf'{c}-{t}\d{{3}}',ident)
        assert not any(x[0]==ident for x in items),f'{n}: duplicate ID'
        items.append((ident,c,t,d,topic,q,key,a))
    assert len(items)>=25
    if len(items)==25:
        assert Counter(x[1] for x in items)=={c:5 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:5 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':15,'M':10}
    assert all(answers['XZ',k]<=25 for k in 'ABCD')
    assert all(answers['PD',k]<=50 for k in ['正确。','错误。'])
    if len(items)==50:
        assert Counter(x[1] for x in items)=={c:10 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:10 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':30,'M':20}
    if len(items)==75:
        assert Counter(x[1] for x in items)=={c:15 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:15 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':45,'M':30}
    if len(items)==90:
        assert Counter(x[1] for x in items)=={c:18 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:18 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':54,'M':36}
    if len(items)==105:
        assert Counter(x[1] for x in items)=={c:21 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:21 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':63,'M':42}
    if len(items)==120:
        assert Counter(x[1] for x in items)=={c:24 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:24 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':72,'M':48}
    if len(items)==135:
        assert Counter(x[1] for x in items)=={c:27 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:27 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':81,'M':54}
    if len(items)==150:
        assert Counter(x[1] for x in items)=={c:30 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:30 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':90,'M':60}
    if len(items)==165:
        assert Counter(x[1] for x in items)=={c:33 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:33 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':99,'M':66}
    if len(items)==180:
        assert Counter(x[1] for x in items)=={c:36 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:36 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':108,'M':72}
    if len(items)==195:
        assert Counter(x[1] for x in items)=={c:39 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:39 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':117,'M':78}
    if len(items)==210:
        assert Counter(x[1] for x in items)=={c:42 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:42 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':126,'M':84}
    if len(items)==265:
        assert Counter(x[1] for x in items)=={c:53 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:53 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':159,'M':106}
    if len(items)==320:
        assert Counter(x[1] for x in items)=={c:64 for c in CHAPTER}
        assert Counter(x[2] for x in items)=={t:64 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':192,'M':128}
    if len(items)==375:
        assert Counter(x[1] for x in items)=={8:73,9:77,10:75,11:75,12:75}
        assert Counter(x[2] for x in items)=={t:75 for t in TYPES}
        assert Counter(x[3] for x in items)=={'H':225,'M':150}
    if len(items)==500:
        assert [answers['XZ', k] for k in 'ABCD'] == [25]*4
        assert [answers['PD', k] for k in ('正确。','错误。')] == [50]*2
        assert len(groups)==50 and all(groups[c,t,d]==CAP[c][d=='M']
                                  for c in CHAPTER for t in TYPES for d in ('H','M'))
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

def make(items, output, answers=False, pagebreaks=(), closing=()):
    # Guard the two punctuation regressions even for a partial proof.
    assert close_choices(r'题\opts{$\frac{1}{2}$}{乙}{丙}{丁}。')==r'题\opts{$\frac{1}{2}$}{乙}{丙}{丁}'
    assert layout_text(r'于是 \[a=b\]。')==r'于是 \[a=b\text{。}\]'
    assert close_choices(r'结果为（\quad）。\opts{甲}{乙}{丙}{丁}。')==r'结果为：\opts{甲}{乙}{丙}{丁}'
    part='解答篇' if answers else '试题篇'
    lines=[r'\AnswerPart' if answers else r'\QuestionPart',r'\SetVolumePart{'+part+'}',
           r'\setcounter{chapter}{7}']
    if answers:
        lines+=[r'\renewcommand{\theHchapter}{answer.\arabic{chapter}}']
    final_id=(max(items,key=lambda r:(r[1],list(TYPES).index(r[2]),r[0]))[0]
              if answers and len(items)==500 else None)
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
                    data += [topic,layout_text(key),layout_text(a,solution=True)]
                else:
                    if typ=='TK':
                        # A full stop after the last answer blank contributes no information.
                        q=re.sub(r'\s*\\blank\s*[。．.]?\s*$',lambda _:r' \blank',q)
                        q=re.sub(r'(\\blank\s*\$)\s*[。．.]\s*$',r'\1',q)
                    data += [layout_text(close_choices(q) if typ=='XZ' else q)]
                command = (r'\ClosingAnswer' if answers and (ident==final_id or ident in closing) else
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
    shutil.copy2(SERIES, job/'series-layout.tex')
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
    if balance and len(items)==500:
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
    links=len(expected)
    raw = (job/'main.pdf').read_bytes()
    (out/'gaoshu-lower-current.pdf').write_bytes(raw)
    report={'examples':len(items),'pages':len(doc),'reciprocal_links':links,
            'latex_passes':2,'link_geometry_checked':checked_geometry,'type_bookmarks':len(bookmarks),'chapter_tail_breaks':accepted,'chapter_tail_answers':accepted_answers,'sha256':hashlib.sha256(raw).hexdigest()}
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
