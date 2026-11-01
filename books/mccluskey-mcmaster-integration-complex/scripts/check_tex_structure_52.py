#!/usr/bin/env python3
"""Source-structural QA for all 52 included TeX chapter modules.

Scans TeX grouping braces, $-math delimiters and environment stacks after
dropping non-escaped comments. This is conservative: a passing result does
NOT replace real XeLaTeX macro expansion or PDF inspection.
"""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]

def unescaped(text,index):
    j=index-1
    while j>=0 and text[j]=='\\':
        j-=1
    return (index-j-1)%2==0

def without_comments(text):
    lines=[]
    for line in text.splitlines():
        for i,c in enumerate(line):
            if c=='%' and unescaped(line,i):
                line=line[:i]
                break
        lines.append(line)
    return '\n'.join(lines)

def audit(path):
    source=without_comments(path.read_text(encoding='utf-8'))
    stack=[]
    for match in re.finditer(r'\\(begin|end)\{([^}]+)\}',source):
        kind,env=match.groups()
        if kind=='begin':
            stack.append(env)
        elif not stack or stack.pop()!=env:
            raise AssertionError(f'{path.name}: unmatched end {{{env}}}')
    if stack:
        raise AssertionError(f'{path.name}: unclosed environments {stack}')
    brace=math_dollars=0
    for i,c in enumerate(source):
        if not unescaped(source,i):
            continue
        if c=='{': brace+=1
        elif c=='}': brace-=1
        elif c=='$': math_dollars+=1
        if brace<0:
            raise AssertionError(f'{path.name}: stray closing brace')
    if brace or math_dollars%2:
        raise AssertionError(f'{path.name}: braces={brace}, dollars={math_dollars}')
    for start,end in ((r'\[',r'\]'),(r'\(',r'\)')):
        first=len(re.findall(r'(?<!\\)\\'+re.escape(start[-1]),source))
        last=len(re.findall(r'(?<!\\)\\'+re.escape(end[-1]),source))
        if first!=last:
            raise AssertionError(f'{path.name}: math {start}/{end} count {first}/{last}')
    if '**' in source:
        raise AssertionError(f'{path.name}: Markdown bold in TeX body')
    return (len(re.findall(r'\\chapter\{',source)),
            len(re.findall(r'\\section\{',source)))

def main():
    tex=(ROOT/'main.tex').read_text(encoding='utf-8')
    names=re.findall(r'\\input\{chapters/([^}]+)\}',tex)
    assert len(names)==52, f'expected 52 chapter TeX inputs, found {len(names)}'
    assert len(names)==len(set(names)), 'duplicate chapter source input'
    chapters=sections=0
    for name in names:
        ch,se=audit(ROOT/'chapters'/(name+'.tex'))
        chapters+=ch
        sections+=se
    assert chapters==11, f'expected 11 chapters, found {chapters}'
    assert sections==60, f'expected 60 numbered sections, found {sections}'
    print(f'PASS {len(names)} TeX modules, {chapters} chapters, {sections} sections')
    print('PASS grouping braces, math delimiters, environment stacks, raw Markdown')
    print('LIMIT: source-only structural preflight, no XeLaTeX/PDF acceptance')

if __name__=='__main__':
    main()
