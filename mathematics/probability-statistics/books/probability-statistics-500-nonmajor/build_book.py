#!/usr/bin/env python3
"""检查题库配额，生成 ElegantBook PDF 并核对逐题双向跳转。"""
from collections import Counter
from pathlib import Path
import json, re, shutil, subprocess
import fitz

ROOT=Path(__file__).resolve().parent
CLASS=ROOT.parents[3]/'vendor/elegantbook/4.7/elegantbook.cls'
SERIES=ROOT.parents[3]/'vendor/500-series/series-layout.tex'
NAMES=('概率论的基本概念','随机变量及其分布','多维随机变量及其分布','随机变量的数字特征','大数定律及中心极限定理','样本及抽样分布','参数估计','假设检验','方差分析及回归分析（选读）')
TYPES={'TK':'填空题','XZ':'单项选择题','PD':'判断题','JS':'计算题','ZM':'证明题'}
# Each entry is the planned count, per question type, in a chapter.
GUIDES={1: ('先明确等可能的对象是什么；有筛选或补报时，分开写原始试验与观察事件。', '复核条件概率时，先找分母事件是否为正，再检查重叠事件是否被重复计入。'), 2: ('先问记录值怎样由原变量得到；分布函数要保留跳点，不能只计算密度。', '检验变换结果时，核对逆像、支撑区间及端点是否有概率质量。'), 3: ('先画支撑域，再从给定的边缘条件找切片；不要把不相关误认为独立。', '比对两种条件分布，先看各自的取值范围，再看归一化因子从哪里来。'), 4: ('混有共享变量时，先拆方差和协方差；求上下界还要判断是否能取到。', '先指出哪些交叉项因独立或不相关而消失，再核对取等是否满足原条件。'), 5: ('先辨清收敛的是原量还是中心化后的量；阈值随样本量移动时，先做尺度比较。', '大数定律给集中位置，中心极限定理给波动尺度；随机分母必须单独处理。'), 6: ('先识别真正独立的样本组，再检查总体条件、抽样分布与自由度。', '同一个样本的多个统计量未必独立；判断时应区分一般抽样性质和正态总体特有的结论。'), 7: ('先看估计目标和允许使用的数据；无偏、一致与低均方误差不是一回事。', '比较估计量时，要在相同参数下分别核对偏差、方差和可识别范围。'), 8: ('先写清零假设、拒绝域和实际备择；同一条规则在不同参数下有不同的误判概率。', '重算检验时，要区分校准阈值、计算功效和观察数据后计算尾概率。'), 9: ('先区分组内与组间变化；回归题要分清均值估计与单次观测预测。', '平方和拆分要明确分母和自由度；比较合并前后结果时，留意权重和重心是否变化。')}
CAPS=[11,12,13,12,8,10,14,14,6]
H_CAPS=[7,7,8,7,5,6,8,8,4]

def load():
    rows={}
    for line in (ROOT/'problems.txt').read_text().splitlines():
        if not line.strip(): continue
        i,g,t,s,o,a,k,p=line.split('|')
        m=re.fullmatch(r'(0[1-9])-(TK|XZ|PD|JS|ZM)(\d{3})',i)
        assert m and i not in rows and g in ['H','M'],i
        c,typ,no=int(m[1]),m[2],int(m[3])
        assert all([t,s,a,k,p]) and no>0,i
        if typ=='XZ':
            choices=o.split('@')
            assert len(set(choices))==4 and a in 'ABCD' and len(a)==1,i
        else:
            assert o=='~',i
        if typ=='PD': assert a in ['正确。','错误。'],i
        for v in [t,s,o,a,k,p]:
            assert not re.search(r'(?<!\\)%',v),(i,'正文中的百分号须写成 \\%')
            assert v.count('$')%2==0 and '草稿' not in v,i
        rows[i]=(c,typ,no,g,t,s,o,a,k,p)
    assert len(rows)<=500 and len({r[5] for r in rows.values()})==len(rows)
    assert len({r[8] for r in rows.values()})==len(rows)
    assert sum(CAPS)==100 and sum(H_CAPS)==60
    if len(rows)==500:
        assert Counter(r[1] for r in rows.values())==dict.fromkeys(TYPES,100)
        assert Counter(r[3] for r in rows.values())=={'H':300,'M':200}
    for c,(n,h) in enumerate(zip(CAPS,H_CAPS),1):
        for typ in TYPES:
            group=[r for r in rows.values() if r[:2]==(c,typ)]
            assert sorted(r[2] for r in group)==list(range(1,len(group)+1)),(c,typ)
            g=Counter(r[3] for r in group)
            assert g['H']<=h and g['M']<=n-h,(c,typ,g)
    return rows

def proof_paragraphs(value):
    # Paragraph breaks may only follow Chinese sentence endings in prose.
    # Keep authored display formulas and environments in one piece.
    value=re.sub(r'\\\]\s*([。，；！？])',r'\\,\\text{\1}\\]',value)
    def split(segment):
        spans=re.split(r'(\$[^$]*\$|\\\[.*?\\\]|\\begin\{[^{}]+\}.*?\\end\{[^{}]+\})',segment,flags=re.S)
        pos=0
        cuts=[]
        for k,span in enumerate(spans):
            if k%2==0:
                cuts.extend(pos+m.end() for m in re.finditer(r'[。！？](?:[”’」』）】]+)?',span))
            pos+=len(span)
        if len(segment)<145 or len(cuts)<2:
            return segment
        at=0
        parts=[]
        for end in cuts:
            if end-at>=86 and len(segment)-end>=50:
                parts.append(segment[at:end].strip())
                at=end
        if at:
            return r'\par '.join(parts+[segment[at:].strip()])
        return segment
    return r'\par '.join(split(x.strip()) for x in re.split(r'\\par\b',value))


def stem_paragraphs(value):
    # Only split before an unmistakable task cue and outside TeX math.
    # Keep short statements intact and honor explicit author paragraph commands.
    if len(value)<165 or r'\par' in value:
        return value
    protect=r'(\$[^$]*\$|\\\[.*?\\\]|\\begin\{[^{}]+\}.*?\\end\{[^{}]+\})'
    prose=re.split(protect,value,flags=re.S)
    offset=0
    for k,segment in enumerate(prose):
        if k%2==0:
            for m in re.finditer(r'[。！？]\s*(?=求|试求|证明|试证|判断：?|请|另设检验)',segment):
                i=offset+m.end()
                if i>=95 and 16<=len(value)-i:
                    return value[:i]+r'\par '+value[i:]
        offset+=len(segment)
    return value

def write_tex(rows, out):
    n=len(rows)
    subtitle='完整本' if n==500 else f'当前收录 {n} 例'
    (out/'edition.tex').write_text(r'\def\ExampleCount{'+str(n)+'}\n'+r'\def\EditionLabel{'+subtitle+'}\n')
    q,a=[],[]
    for c,name in enumerate(NAMES,1):
        if not any(r[0]==c for r in rows.values()): continue
        q.append(r'\chapter{'+name+'}')
        a.append(r'\chapter{'+name+'}')
        q.append(r'\ChapterGuide{复习要点}{'+GUIDES[c][0]+'}')
        a.append(r'\AnswerGuide{核对要点}{'+GUIDES[c][1]+'}')
        for typ,kind in TYPES.items():
            chapter=[(i,r) for i,r in rows.items() if r[:2]==(c,typ)]
            if not chapter: continue
            if len(chapter)>1:
                number_text=f'{c}.{list(TYPES).index(typ)+1}'
                counted_kind=f'{kind}（{len(chapter)} 题）'
                toc_entry=rf'\protect\numberline{{{number_text}}}{counted_kind}'
                qsec=rf'\BookSection{{q-{c}-{typ}}}{{{counted_kind}}}{{a-{c}-{typ}}}{{看本节解析}}{{{toc_entry}}}{{{number_text}}}'
                asec=rf'\BookSection{{a-{c}-{typ}}}{{{counted_kind}}}{{q-{c}-{typ}}}{{回本节试题}}{{{toc_entry}}}{{{number_text}}}'
                if typ!='XZ':
                    q.append(r'\Needspace{12\baselineskip}'+qsec)
                a.append(r'\Needspace{15\baselineskip}'+asec)
            for number,(i,(_,_,_,g,t,s,o,key,k,p)) in enumerate(sorted(chapter)):
                if typ=='XZ':
                    q.append(r'\par\addvspace{13pt}\noindent\begin{minipage}{\linewidth}\setlength{\parskip}{5.5pt}')
                    if number==0 and len(chapter)>1:
                        q.append(qsec)
                label=(kind+' · ' if len(chapter)==1 else '')+('压轴' if g=='H' else '较难综合')
                stem=stem_paragraphs(s)
                if typ=='XZ':
                    q.extend([rf'\Problem{{{i}}}{{{t}}}{{{label}}}',rf'\StemBody{{{stem}}}'])
                else:
                    q.append(rf'\QuestionBlock{{{i}}}{{{t}}}{{{label}}}{{{stem}}}')
                if typ=='XZ':
                    q.append(r'\ChoiceOptions'+''.join('{'+v+'}' for v in o.split('@')))
                    q.append(r'\end{minipage}\par')
                a.append(rf'\SolutionBlock{{{i}}}{{{t}}}{{{label}}}{{{key}}}{{{k}}}{{{proof_paragraphs(p)}}}')
    for fname,lines in [('questions.tex',q),('answers.tex',a)]:
        (out/fname).write_text('\n'.join(lines)+'\n')

def check_pdf(file, rows):
    with fitz.open(file) as doc:
        names=doc.resolve_names()
        for i in rows:
            assert 'q:'+i in names and 'a:'+i in names,i
        # A running header is not a substitute for the title margin.
        for i in rows:
            for prefix in ('q:','a:'):
                loc=names[prefix+i]
                assert doc[loc['page']].rect.height-loc['to'][1]>=75, (prefix+i,'题号侵入上边距')
        expected=set(rows)
        found=Counter()
        for page in doc:
            for link in page.get_links():
                name=link.get('nameddest') or link.get('name') or ''
                if name not in names or not name.startswith(('q:','a:')): continue
                target=name[2:]
                assert target in rows
                reverse=('a:' if name.startswith('q:') else 'q:')+target
                assert names[reverse]['page']==page.number, (name,page.number)
                found[name]+=1
        # Fall back to raw named annotations if the PDF engine resolves names first.
        if len(found)!=2*len(expected):
            from pypdf import PdfReader
            found=Counter()
            for number,page in enumerate(PdfReader(file).pages):
                for ref in page.get('/Annots',[]):
                    ann=ref.get_object()
                    name=str(ann.get('/A',{}).get('/D',''))
                    if not name.startswith(('q:','a:')): continue
                    reverse=('a:' if name.startswith('q:') else 'q:')+name[2:]
                    assert names[reverse]['page']==number,(name,number)
                    found[name]+=1
        assert len(found)==2*len(rows) and set(found.values())=={1},found
        found_links=found
        sections={(r[0],r[1]) for r in rows.values()}
        expected_sections={'sect:'+p+f'-{c}-{typ}' for c,typ in sections
                           if sum(r[:2]==(c,typ) for r in rows.values())>1 for p in 'qa'}
        if expected_sections:
            from pypdf import PdfReader
            actual=Counter()
            for number, page in enumerate(PdfReader(file).pages):
                for ref in page.get('/Annots',[]):
                    dest=str(ref.get_object().get('/A',{}).get('/D',''))
                    if not dest.startswith('sect:'): continue
                    assert dest in expected_sections and dest in names, dest
                    reverse='sect:'+('a' if dest[5]=='q' else 'q')+dest[6:]
                    assert names[reverse]['page']==number, (dest,number)
                    actual[dest]+=1
            assert set(actual)==expected_sections and set(actual.values())=={1}, actual
        positions={}
        page_lines=[]
        option_loc=[]
        for page in doc:
            lines=[]
            labels_at=[]
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines',[]):
                    words=''.join(sp['text'] for sp in line['spans']).strip()
                    if abs(line['dir'][1])>.02 or not words: continue
                    x,y=line['bbox'][:2]
                    lines.append((y,x,words))
                    if re.match(r'^[A-D][.．]',words):
                        anchor=next(sp for sp in line['spans'] if sp['text'].strip())
                        lx,ly=anchor['origin']
                        labels_at.append((ly,lx,words))
            page_lines.append(sorted(lines))
            option_loc.append(sorted(labels_at))
        for i in rows:
            for prefix in ['q:','a:']:
                k=prefix+i
                pn=names[k]['page']
                x,y=names[k]['to']
                hits=[(ly,lx) for ly,lx,msg in page_lines[pn]
                      if msg.startswith(i) and abs(lx-x)<5 and abs(ly-(doc[pn].rect.height-y))<16]
                assert len(hits)==1, (k,pn,hits)
                positions[k]=(pn,hits[0][0])
        def grouped(prefix):
            loc=sorted((pn,y,k[2:]) for k,(pn,y) in positions.items() if k.startswith(prefix))
            for j,(pn,y,i) in enumerate(loc):
                endp,endy=loc[j+1][:2] if j+1<len(loc) else (len(doc),0)
                if prefix=='q:' and j+1==len(loc):
                    endp,endy=min(positions[k] for k in positions if k.startswith('a:'))
                yield i,[(page,words) for page in range(pn,min(endp+1,len(doc)))
                          for ly,lx,words in page_lines[page]
                          if (page,ly)>(pn,y+0.3) and (page,ly)<(endp,endy-0.3)]
        sol_count=key_count=choice_count=0
        for i,lines in grouped('a:'):
            strings=[x[1] for x in lines]
            columns=[]
            for label in ('答案','切入点','解析'):
                idx=next((j for j,w in enumerate(strings) if w.startswith(label)),None)
                assert idx is not None,(i,label,strings[:15])
                columns.append(idx)
            assert columns==sorted(set(columns)),(i,columns)
            sol_count+=1
            if rows[i][1] in ('PD','XZ'):
                k=rows[i][7]
                found=''.join(strings[columns[0]:columns[1]])
                assert re.sub(r'[\s：:]','',found).startswith('答案'+k),(i,found,k)
                key_count+=1
        grid_count=0
        for i,lines in grouped('q:'):
            if rows[i][1]!='XZ': continue
            labels=[(p,w[0]) for p,w in lines if re.match(r'^[A-D][.．]',w)]
            assert sorted(v for p,v in labels)==list('ABCD') and {p for p,v in labels}=={positions['q:'+i][0]},(i,labels)
            page,y=positions['q:'+i]
            candidates=[(ly,lx,w) for ly,lx,w in option_loc[page] if ly>y]
            pos={k:next((ly,lx) for ly,lx,w in candidates if w.startswith(k)) for k in 'ABCD'}
            (ay,ax),(by,bx),(cy,cx),(dy,dx)=(pos[k] for k in 'ABCD')
            if bx-ax>50:
                assert abs(ay-by)<3 and abs(cy-dy)<3 and cy-ay>7 and abs(ax-cx)<2 and abs(bx-dx)<2,(i,pos)
                grid_count+=1
            else:
                assert ax-3<min(bx,cx,dx)<=max(bx,cx,dx)<ax+3 and ay<by<cy<dy,(i,pos)
            choice_count+=1
        return dict(pages=len(doc),reciprocal_links=len(found_links),section_links=len(expected_sections),solution_groups=sol_count,objective_printed_keys=key_count,choice_blocks=choice_count,choice_two_columns=grid_count)


def check_printed_toc(file, toc, rows):
    """Resolve each printed exercise-type entry to the matching section."""
    from pypdf import PdfReader
    groups=Counter(r[:2] for r in rows.values())
    entries=[line for line in toc.read_text().splitlines() if line.startswith(r'\contentsline {section}')]
    expected=[(part,c,typ) for part in 'qa' for c in range(1,len(NAMES)+1)
              for typ in TYPES if groups[(c,typ)]>1]
    assert len(entries)==len(expected), (len(entries),len(expected))
    with fitz.open(file) as doc:
        names=doc.resolve_names()
        first_question=min(names['q:'+i]['page'] for i in rows)
        printed_links=Counter()
        for page in PdfReader(file).pages[:first_question]:
            for ref in page.get('/Annots',[]):
                dest=str(ref.get_object().get('/A',{}).get('/D',''))
                if dest: printed_links[dest]+=1
        for (part,c,typ),line in zip(expected,entries):
            m=re.search(r'\{([^{}]+)\}%?$',line)
            assert m,line
            dest=m[1]
            label=rf'\numberline {{{c}.{list(TYPES).index(typ)+1}}}{TYPES[typ]}（{groups[c,typ]} 题）'
            target=f'sect:{part}-{c}-{typ}'
            assert label in line and printed_links[dest]>=1, (label,line)
            assert names[dest]['page']==names[target]['page'], (dest,target)
    return len(entries)


def main():
    rows=load()
    b=ROOT/'build'
    b.mkdir(exist_ok=True)
    shutil.copyfile(CLASS,b/'elegantbook.cls')
    shutil.copyfile(SERIES,b/'series-layout.tex')
    shutil.copyfile(ROOT/'main.tex',b/'main.tex')
    write_tex(rows,b)
    for k in [1,2]:
        result=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','main.tex'],cwd=b,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (b/f'pass-{k}.txt').write_bytes(result.stdout)
        if result.returncode: raise RuntimeError(result.stdout.decode(errors='replace')[-3000:])
    log=(b/'main.log').read_text(errors='replace')
    assert not re.search(r'(^Missing character:|There were undefined references|undefined on input line|destination with the same identifier|^Overfull \\hbox)',log,re.M), '\n'.join(l for l in log.splitlines() if 'Overfull' in l or 'undefined' in l or 'Missing' in l)
    pdf=ROOT/'probability-statistics-500-current.pdf'
    stats=check_pdf(b/'main.pdf',rows)
    stats['printed_toc_entries']=check_printed_toc(b/'main.pdf',b/'main.toc',rows)
    shutil.copyfile(b/'main.pdf',pdf)
    print(json.dumps(dict(examples=len(rows),types=Counter(r[1] for r in rows.values()),levels=Counter(r[3] for r in rows.values()),**stats,xelatex_passes=2),ensure_ascii=False))

if __name__=='__main__':
    main()
