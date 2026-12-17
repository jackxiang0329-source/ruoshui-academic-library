#!/usr/bin/env python3
"""第一批精编替换，保持原题号、章节及客观题答案分布。"""
from pathlib import Path
import re
from collections import Counter
ROOT=Path(__file__).resolve().parent

def fields(line):
    # 仅将数学模式之外的竖线视为字段分隔符。
    chunks=[]; start=0; math=False; display=False; i=0
    while i<len(line):
        if line.startswith(r'\[',i): display=True; i+=2; continue
        if line.startswith(r'\]',i): display=False; i+=2; continue
        if line[i]=='$' and (i==0 or line[i-1]!='\\'): math=not math
        if line[i]=='|' and not math and not display: chunks.append(line[start:i]); start=i+1
        i+=1
    chunks.append(line[start:]); return chunks

SPECS={'TK':'01-fill.tex','XZ':'02-choice.tex','PD':'03-judgment.tex'}
def apply():
    sources={k:(ROOT/v).read_text(encoding='utf-8') for k,v in SPECS.items()}
    counts=Counter()
    for line in (ROOT/'revision12.tsv').read_text(encoding='utf-8').splitlines():
        if not line.strip(): continue
        fs=fields(line); id,level,tag,q=fs[:4]; prefix=id[:2]; n=id[2:]; s=sources[prefix]
        if prefix=='TK':
            assert len(fs)==6,(id,len(fs)); ans,reason=fs[4:]; qp=r'(?m)^\\qitem\{'+n+r'\}.*$'; ap=r'(?m)^\\aitem\{'+n+r'\}\{基础\}.*$'
            qnew=r'\qitem{'+n+'}{'+q+'}'; anew=r'\aitem{'+n+'}{'+level+'}{'+tag+'}{'+ans+'}{'+reason+'}'
        elif prefix=='XZ':
            assert len(fs)==9,(id,len(fs)); opts=fs[4:8]; reason=fs[8]
            qp=r'\\subsection\*\{'+id+r'\}\n[\s\S]*?\\end\{enumerate\}'; ap=r'\\noindent\\textbf\{'+id+r'：([ABCD])\}\\quad 基础\\quad\\textit\{[^{}]+\}\\par\n[\s\S]*?\\par\\medskip'
            m=re.search(ap,s); assert m,id; key=m[1]; opts.insert('ABCD'.index(key),opts.pop(0)); qnew=r'\subsection*{'+id+'}\n'+q+'\n'+r'\begin{enumerate}[label=\Alph*.,leftmargin=2em,itemsep=1pt]'+'\n'+'\n'.join(r'\item '+x for x in opts)+'\n'+r'\end{enumerate}'
            anew=r'\noindent\textbf{'+id+'：'+key+r'}\quad '+level+r'\quad\textit{'+tag+r'}\par'+'\n'+reason+r'\par\medskip'
        else:
            assert len(fs)==6,(id,len(fs)); key,reason=fs[4:]; qp=r'\\noindent\\textbf\{'+id+r'\}\\quad [\s\S]*?\\hfill（\\quad）\\par\\medskip'; ap=r'\\noindent\\textbf\{'+id+'：'+key+r'\}\\quad 基础\\quad\\textit\{[^{}]+\}\\par\n[\s\S]*?\\par\\medskip'
            qnew=r'\noindent\textbf{'+id+r'}\quad '+q+r'\hfill（\quad）\par\medskip'; anew=r'\noindent\textbf{'+id+'：'+key+r'}\quad '+level+r'\quad\textit{'+tag+r'}\par'+'\n'+reason+r'\par\medskip'
        s,nq=re.subn(qp,lambda _:qnew,s); s,na=re.subn(ap,lambda _:anew,s); assert nq==na==1,(id,nq,na); sources[prefix]=s; counts[prefix]+=1
    for k,s in sources.items():
        if k=='TK':
            levels=Counter(re.findall(r'\\aitem\{\d{3}\}\{([^{}]+)\}',s))
            s=re.sub(r'难度分布：基础\d+题，中等综合\d+题，较难综合\d+题，压轴\d+题。','难度分布：'+ '，'.join(f'{k}{levels[k]}题' for k in ['基础','中等综合','较难综合','压轴'])+'。',s)
        (ROOT/SPECS[k]).write_text(s,encoding='utf-8')
    print(counts)
if __name__=='__main__': apply()
