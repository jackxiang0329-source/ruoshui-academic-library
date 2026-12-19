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
TYPES = dict(TK='填空', XZ='单项选择', PD='判断', JS='计算', ZM='证明')
CHAPTER = {8:'向量代数与空间解析几何', 9:'多元函数微分法及其应用',
           10:'重积分', 11:'曲线积分与曲面积分', 12:'无穷级数'}
CHAPTER_GUIDE = {
    8: '先画清空间对象与方向。距离题区分有向量和距离的绝对值；参数改变时，分别处理相交、相切与退化。',
    9: '先判定义域和边界，再用偏导数、全微分或乘子条件。判极值不能只列驻点；退化时应回到原函数作估计。',
    10: '先画投影，再写积分限。换元要核对区域、覆盖次数与雅可比；求质量矩时，别把体积和密度混为一谈。',
    11: '先标曲线的方向和曲面的法向，再选格林、高斯或斯托克斯公式。遇到开面，封闭前先记清补面的方向和贡献。',
    12: '半径和两个端点分开判断；估计截断误差时，先弄清绝对收敛能否使用，不能把逐点极限直接换进和号。',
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
    # Bind a concluding lead to its short inline formula (including page turns).
    text=re.sub(r'(恰为|即为|等于|可写为|分别为|得到|可得|所以)\s+(\$(?:\\.|[^$]){1,45}\$)(?=[。；，！？])',r'\1~\2',text)
    if not solution:
        return text
    # Only break between complete prose sentences. Math and brace groups are atomic.
    # Explicit small skips from authors represent paragraph boundaries.
    text=re.sub(r'\s*(?:\\par\s*)?\\smallskip\b(?:\s*\\noindent\b)?\s*',r'\\par ',text)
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
    return ''.join(parts)

def make(items, output, answers=False):
    # Guard the two punctuation regressions even for a partial proof.
    assert close_choices(r'题\opts{$\frac{1}{2}$}{乙}{丙}{丁}。')==r'题\opts{$\frac{1}{2}$}{乙}{丙}{丁}'
    assert layout_text(r'于是 \[a=b\]。')==r'于是 \[a=b\text{。}\]'
    assert close_choices(r'结果为（\quad）。\opts{甲}{乙}{丙}{丁}。')==r'结果为：\opts{甲}{乙}{丙}{丁}'
    lines=[r'\part{'+('解答篇' if answers else '试题篇')+'}',r'\setcounter{chapter}{7}']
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
            lines += [r'\Needspace{9\baselineskip}',r'\section*{'+label+'题}']
            for ident,_,_,d,topic,q,key,a in group:
                if not answers and typ=='XZ':
                    lines += [r'\Needspace{8\baselineskip}']
                data=[ident,label,{'H':'压轴','M':'较难综合'}[d]]
                if answers:
                    data += [topic,layout_text(key),layout_text(a,solution=True)]
                else:
                    if typ=='TK':
                        # A full stop after the last answer blank contributes no information.
                        q=re.sub(r'\s*\\blank\s*[。．.]?\s*$',lambda _:r' \blank',q)
                        q=re.sub(r'(\\blank\s*\$)\s*[。．.]\s*$',r'\1',q)
                    data += [layout_text(close_choices(q) if typ=='XZ' else q)]
                command = (r'\ClosingAnswer' if ident==final_id else
                           r'\Answer' if answers else r'\Question')
                lines += [command+''.join('{'+v+'}' for v in data)]
    output.write_text('\n'.join(lines)+'\n')

def build(items):
    out = ROOT/'build'
    out.mkdir(exist_ok=True)
    # Always start a fresh build to prevent old auxiliary files from masking defects.
    job = out/'native'
    if job.exists():
        shutil.rmtree(job)
    job.mkdir()
    shutil.copy2(ROOT/'main.tex',job/'main.tex')
    edition = r'\newcommand{\ExampleCount}{'+str(len(items))+'}'+'\n'
    if len(items)==500:
        edition += r'\newcommand{\CompleteVolume}{}'+'\n'
    (job/'edition.tex').write_text(edition)
    cls = (VENDOR/'elegantbook.cls').read_bytes()
    assert hashlib.sha1(f'blob {len(cls)}\0'.encode()+cls).hexdigest() == 'ad8bb9ce1d0669c8846cc90708901b823aedb72e'
    (job/'elegantbook.cls').write_bytes(cls)
    make(items, job/'questions.tex')
    make(items, job/'answers.tex', answers=True)
    for i in (1,2):
        cmd = ['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-file-line-error','main.tex']
        res = subprocess.run(cmd,cwd=job,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (job/f'pass-{i}.txt').write_text(res.stdout)
        if res.returncode != 0:
            raise RuntimeError(res.stdout[-4500:])
    log=(job/'main.log').read_text(errors='replace')
    for p in (r'Overfull \\[hv]box',r'Missing character:',r'undefined references',r'Undefined control sequence',
              r'destination with the same identifier',r'Rerun to get cross-references'):
        assert not re.search(p, log), '\n'.join(l for l in log.splitlines() if re.search(p,l))
    import fitz
    doc = fitz.open(job/'main.pdf')
    assert len(doc)>2
    names = doc.resolve_names()
    actual = Counter()
    for page in doc:
        for l in page.get_links():
            k=l.get('nameddest')
            if isinstance(k,str):
                actual[k]+=1
    expected = {f'{v}:{x[0]}' for v in ('q','a') for x in items}
    assert expected <= names.keys()
    # In different MuPDF versions a named link can be exposed directly or as its resolved page.
    if sum(actual[k] for k in expected)==len(expected):
        links=len(expected)
    else:
        from pypdf import PdfReader
        pdf=PdfReader(job/'main.pdf')
        targets=[str(obj.get_object().get('/A',{}).get('/D','')) for page in pdf.pages for obj in page.get('/Annots',[])]
        assert all(targets.count(k)==1 for k in expected),[k for k in expected if targets.count(k)!=1]
        links=len(expected)
    raw = (job/'main.pdf').read_bytes()
    (out/'gaoshu-lower-current.pdf').write_bytes(raw)
    report={'examples':len(items),'pages':len(doc),'reciprocal_links':links,
            'latex_passes':2,'sha256':hashlib.sha256(raw).hexdigest()}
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
