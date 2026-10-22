#!/usr/bin/env python3
"""Publication-facing editorial checks for the Chinese MOOCULUS book.

The checker is intentionally conservative. It detects common draft traces and
structural regressions; semantic translation accuracy still needs human review.
"""
from pathlib import Path
import re

root=Path(__file__).resolve().parent
main=(root/'main.tex').read_text(encoding='utf-8')
cover=(root/'front_cover.tex').read_text(encoding='utf-8')
style=(root/'elegant_translation_compat.sty').read_text(encoding='utf-8')
glossary=(root/'术语与中文行文规范.md').read_text(encoding='utf-8')
chapters=root/'chapters'

def without_tex_comments(text):
    # A percent character escaped as \% is not a TeX comment.
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', line)
                     for line in text.splitlines())

targets={'main.tex':main}
for file in sorted(chapters.glob('*.tex')):
    if file.name=='exercise_coverage_audit.tex':
        # This is a QA-only document, intentionally not published.
        continue
    targets['chapters/'+file.name]=file.read_text(encoding='utf-8')

prohibited=[
    '草稿','占位','待核','待补','未完待续','质检第','本轮质检',
    '校订补证','校订说明','译注','旧稿','排版测试','工程 ZIP',
    '未经逐题独立证明','出版级终校','本部分完整覆盖原书',
    '修订后已单独注明',r'\textbf{核验：}',
    '罗必达','图象','欧拉方法','乘积求导法则','商的求导法则',
    '一一函数','一一对应（单射）','驻点／临界点',
    '垫片法','圆环法','微积分基本定理（形式一）',
    '微积分基本定理（形式二）','原著证明采用',
    '按原书记号约定','本译稿','本次修订说明',
]
checked=0
for name,text in targets.items():
    body=without_tex_comments(text)
    for phrase in prohibited:
        if phrase in body:
            line=body[:body.index(phrase)].count('\n')+1
            raise AssertionError(f'{name}:{line}: student-facing draft or deprecated term {phrase}')
    checked+=1

# Ensure the cover is pure TikZ/LaTeX and remains a self-contained title page.
assert r'\input{front_cover}' in main
assert r'\begin{titlepage}' in cover and r'\end{titlepage}' in cover
assert r'\begin{tikzpicture}' in cover and r'\end{tikzpicture}' in cover
assert '通俗易懂的' in cover and '高等数学' in cover
assert 'Jim Fowler' in cover and 'Bart Snapp' in cover
assert '从函数与极限到积分及其应用' in cover
assert 'CC BY-NC-SA 3.0' in main
assert r'\begin{document}' in main and r'\end{document}' in main

# The running edition presents answer sections in numerical chapter order.
groups=['answers_0_2_zh.tex','answers_3_5_zh.tex','answers_6_8_zh.tex',
        'answers_9_11_zh.tex','answers_12_15.tex']
positions=[]
for answer in groups:
    marker=r'\input{chapters/'+answer.replace('.tex','')+'}'
    assert main.count(marker)==1,answer
    positions.append(main.index(marker))
assert positions==sorted(positions),positions
assert not re.search(r'(?m)^\s*\\input\{chapters/exercise_coverage_audit\}',main), \
    'QA statistics table should not enter reader-facing PDF'
for file in groups:
    text=(chapters/file).read_text(encoding='utf-8')
    assert '习题参考答案' in text.splitlines()[0:6].__str__(),file
assert r'\setlength{\parindent}{2em}' in style
assert '定义域' in glossary and '驻点' in glossary and '最值定理' in glossary
assert '临界点' in glossary and '原函数' in glossary and '不定积分' in glossary
assert '单射' in glossary and '垫圈法' in glossary and '不定式' in glossary
assert r'\chapter*{版权与译本说明}' in main
assert r'\chapter*{校勘记}' in (chapters/'errata_final6.tex').read_text(encoding='utf-8')
assert '微积分基本定理（第二种形式）' in (chapters/'index_zh.tex').read_text(encoding='utf-8')
assert '线性法则' in main  # front-matter theorem register matches Chapter 11

# Chapter numbers 0–15 must occur in original order in the compilation entry.
chapter_inputs=re.findall(r'(?m)^\s*\\input\{chapters/(ch\d\d_[^}]*)\}',main)
assert len(chapter_inputs)==16,chapter_inputs
assert [int(ch[2:4]) for ch in chapter_inputs]==list(range(16)),chapter_inputs
print('EDITORIAL PASS:',checked,'reader-facing files;',
      '16 chapters and 5 answer groups in order; TikZ cover; terminology checks')
