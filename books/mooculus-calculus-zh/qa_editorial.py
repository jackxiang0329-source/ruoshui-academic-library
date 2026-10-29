#!/usr/bin/env python3
"""Publication-facing editorial checks for the Chinese MOOCULUS book.

The checker is intentionally conservative. It detects common draft traces and
structural regressions; semantic translation accuracy still needs human review.
"""
from pathlib import Path
import re
import hashlib
from qa_reader_backmatter_archive import original_text, verify

verify()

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
groups=['answers_00_15.tex']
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
assert r'\chapter*{校勘记}' in original_text("chapters/errata_final6.tex")
assert '微积分基本定理（第二种形式）' in original_text("chapters/index_zh.tex")
assert '线性法则' in main  # front-matter theorem register matches Chapter 11


# Chapter 0–5 are compiled from two source-exact bundles. Verify the original
# six Git blobs at byte level before evaluating the logical chapter order.
CHAPTER_BUNDLES = (
    ("chapters-00-02.tex", (
        ("ch00_functions.tex", "e1ecd3c79db61d09e928743a681223d77437aedc", 11750),
        ("ch01_limits.tex", "5e7223e0156864bacf9a73f11e35416b76788850", 15953),
        ("ch02_infinity_continuity.tex", "9baa78554fb5ea8d47a3704c25c0cba51bd0bd35", 12630),
    )),
    ("chapters-03-05.tex", (
        ("ch03_derivatives.tex", "0072c10795330c570fd0c8c27ba69d5548893295", 12089),
        ("ch04_curve_sketching.tex", "7bf3af161f8fdad42a1059cad5facd3ef3fbeba9", 13263),
        ("ch05_product_quotient.tex", "72f2e66364749bf68f4a4d36ab16cf145e9ce17a", 6237),
    )),
)
bundle_to_chapters = {}
for bundle, parts in CHAPTER_BUNDLES:
    raw = (chapters/bundle).read_bytes()
    last = 0
    logical_names = []
    for old_name, expected_sha, expected_size in parts:
        header = (
            f"% === BEGIN ARCHIVED CHAPTER chapters/{old_name} "
            f"SHA {expected_sha} BYTES {expected_size} ===\n"
        ).encode("utf-8")
        footer = f"% === END ARCHIVED CHAPTER chapters/{old_name} ===\n".encode("utf-8")
        assert raw.count(header) == raw.count(footer) == 1, old_name
        offset = raw.find(header, last)
        assert offset >= last, ("archived chapter source order", old_name)
        start = offset+len(header)
        original_bytes = raw[start:start+expected_size]
        assert len(original_bytes) == expected_size and original_bytes.endswith(b"\n")
        assert raw[start+expected_size:start+expected_size+len(footer)] == footer, old_name
        sha = hashlib.sha1(
            b"blob " + str(len(original_bytes)).encode("ascii") + b"\0" + original_bytes
        ).hexdigest()
        assert sha == expected_sha, ("archived source bytes changed", old_name, sha)
        assert original_bytes.count(b"\\chapter{") == 1, old_name
        assert not (chapters/old_name).exists(), ("stale physical chapter", old_name)
        logical_names.append(old_name.removesuffix(".tex"))
        last = start+expected_size+len(footer)
    bundle_to_chapters[bundle.removesuffix(".tex")] = logical_names

# Chapter numbers 0–15 must occur in original order in the compilation entry.
physical_inputs=re.findall(
    r'(?m)^\s*\\input\{chapters/((?:ch\d\d_[^}]*|chapters-\d\d-\d\d))\}', main
)
chapter_inputs=[]
for name in physical_inputs:
    chapter_inputs.extend(bundle_to_chapters.get(name,[name]))
assert len(chapter_inputs)==16,chapter_inputs
assert [int(ch[2:4]) for ch in chapter_inputs]==list(range(16)),chapter_inputs
assert physical_inputs.count('chapters-00-02') == 1
assert physical_inputs.count('chapters-03-05') == 1

# Four historical Markdown QA streams are now one archive. The original
# Markdown UTF-8 blobs remain byte-exact and recoverable.
HISTORY = (
    ("strict-rounds-1-6.md", "6c0ba625bb3aeb9b5706c9751f42eecd83d102f3", 23849, True),
    ("remaining-rounds-1-6.md", "0898634430a32e98f34f9cdc50ed0ecd3068ce87", 7372, False),
    ("post-six-audits.md", "699a4f463a7936f56a8c7ef8774e0988d1d52915", 12673, False),
    ("publication-polish.md", "3c79867bfcf9b46b26ff6c1c0f49bf38a443a11e", 16101, True),
)
history = (root / "qa/qa-history-combined.md").read_bytes()
cursor = 0
for old_name, old_sha, old_size, had_final_lf in HISTORY:
    begin = (f"<!-- BEGIN ARCHIVED DOCUMENT qa/{old_name} SHA {old_sha} "
             f"BYTES {old_size} -->\n").encode("utf-8")
    end = f"<!-- END ARCHIVED DOCUMENT qa/{old_name} -->\n".encode("utf-8")
    start = history.find(begin, cursor)
    assert start >= cursor and history.count(begin) == 1, old_name
    content_start = start + len(begin)
    old_content = history[content_start:content_start + old_size]
    assert len(old_content) == old_size, old_name
    actual_sha = hashlib.sha1(
        b"blob " + str(old_size).encode("ascii") + b"\0" + old_content
    ).hexdigest()
    assert actual_sha == old_sha, ("Historical Markdown changed", old_name)
    assert old_content.endswith(b"\n") == had_final_lf, old_name
    sep = b"" if had_final_lf else b"\n"
    cursor = content_start + old_size
    assert history[cursor:cursor + len(sep) + len(end)] == sep + end, old_name
    cursor += len(sep) + len(end)
    assert not (root / "qa" / old_name).exists(), old_name

print('EDITORIAL PASS:',checked,'reader-facing files;',
      '16 logical chapters, 6/6 original chapter Git blobs restored, 5 answer headings; TikZ cover; terminology checks')
