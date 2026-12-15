#!/usr/bin/env python3
"""将本轮21条详细解答替换到计算题分册；不改动题干和标签。"""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parent
p=ROOT/'04-calculation.tex';s=p.read_text(encoding='utf8');q,a=s.split(r'\chapter{计算题答案与解析}')
for line in (ROOT/'expand15.tsv').read_text(encoding='utf8').splitlines():
    id,reason=line.split('|',1)
    pat=r'(\\noindent\\textbf\{'+id+r'\}\\quad (?:基础|中等综合|较难综合|压轴)\\quad\\textit\{[^{}]+\}\\par\n)[\s\S]*?(\\par\\medskip)'
    a,n=re.subn(pat,lambda m:m[1]+reason+m[2],a)
    assert n==1,id
p.write_text(q+r'\chapter{计算题答案与解析}'+a,encoding='utf8')
