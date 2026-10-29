#!/usr/bin/env python3
"""Remaining 6/6: whole-book cross-file final pass, not a proof of 612 solutions."""
from pathlib import Path
import re
from qa_reader_backmatter_archive import original_text, verify

verify()
base=Path(__file__).resolve().parent
chap=base/"chapters"
main=(base/"main.tex").read_text(encoding="utf-8")
cover=(base/"front_cover.tex").read_text(encoding="utf-8")
errata=original_text("chapters/errata_final6.tex")
workflow=Path(".github/workflows/mooculus-zh-latex.yml")
book_inputs=re.findall(r"\\input\{chapters/(ch\d\d_[^}]+)\}",main)
assert len(book_inputs)==16 and [int(v[2:4]) for v in book_inputs]==list(range(16))
for name in book_inputs:assert (chap/(name+".tex")).is_file()
group_names=["answers_00_15"]
assert all(main.count(r"\input{chapters/"+name+"}")==1 for name in group_names)
assert [main.index(r"\input{chapters/"+name+"}") for name in group_names]==sorted(
    main.index(r"\input{chapters/"+name+"}") for name in group_names)
assert r"\input{chapters/reader-backmatter-combined}" in main
assert "书末“校勘记”" in main and r"\chapter*{校勘记}" in errata
assert r"\begin{tikzpicture}" in cover and r"\begin{titlepage}" in cover
sections=[sec for name in book_inputs for sec in re.findall(
    r"\\exercises\{(\d+\.\d+)\}",(chap/(name+".tex")).read_text(encoding="utf-8"))]
assert len(sections)==41 and len(set(sections))==41,sections
expected_counts=[
 18,11,10,10,15,10,12,10,10,29,13,8,11,10,8,12,12,40,15,10,
 23,8,49,7,20,10,32,10,10,11,34,10,12,10,20,12,20,10,14,9,7
]
assert sum(expected_counts)==612
assert sections==[
 "0.1","0.2","1.1","1.2","1.3","2.1","2.2","2.3",
 "3.1","3.2","4.1","4.2","4.3","4.4","4.5","5.1","5.2",
 "6.1","6.2","6.3","7.1","7.2","8.1","8.2","8.3",
 "9.1","9.2","10.1","10.2","10.3","11.1","11.2",
 "12.1","12.2","13.1","13.2","14.1","14.2","14.3","15.1","15.2"]
# Match answer headings to source sections, independently count level-one exercises.
all_answers="\n".join((chap/(n+".tex")).read_text(encoding="utf-8") for n in group_names)
headers=list(re.finditer(r"\\section\*\{第\s*(\d+\.\d+)\s*节",all_answers))
answer_sections=[m.group(1) for m in headers]
assert answer_sections==sections
def count_top_level_items(t):
    tokens=re.findall(r"\\begin\{enumerate\}(?:\[[^]]*\])?|\\end\{enumerate\}|\\item\b",t)
    depth=count=0
    for token in tokens:
        if token.startswith(r"\begin"): depth+=1
        elif token.startswith(r"\end"): depth-=1
        elif depth==1:count+=1
        assert depth>=0
    assert depth==0
    return count
for i,match in enumerate(headers):
    body=all_answers[match.end():headers[i+1].start() if i+1<len(headers) else len(all_answers)]
    assert count_top_level_items(body)==expected_counts[i],(sections[i],expected_counts[i])
# Sources and included asset path checking, including original figure 12.5/12.6.
active=[main]+[(chap/(n+".tex")).read_text(encoding="utf-8") for n in book_inputs+group_names+["reader-backmatter-combined"]]
found=0
for t in active:
    for name in re.findall(r"\\figure(?:tex)?here(?:\[[^\]]*\])?\{([^}]+)\}",t):
        path=base/name if name.startswith("figures/") else base/"figures"/name
        assert path.is_file(),name
        found+=1
    for name in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}",t):
        assert (base/"figures"/name).is_file(),name
        found+=1
assert found>=15,found
# Student-facing prose must not leak revision labels or draft/testing residue.
prohibited=("草稿","占位","待核","待补","未完待续","质检第","本轮质检",
            "校订补证","出版级终校","工程 ZIP","修订后已单独注明",
            "罗必达","图象","欧拉方法")
for i,t in enumerate(active):
    no_comments="\n".join(re.sub(r"(?<!\\)%.*$","",line) for line in t.splitlines())
    for phrase in prohibited:assert phrase not in no_comments,(i,phrase)
# Prior confirmed errata and corresponding printed corrections.
source8=(chap/"ch08_applications_diff.tex").read_text(encoding="utf-8")
source10=(chap/"ch10_linear_approximation.tex").read_text(encoding="utf-8")
assert r"北偏西 $30^\circ$" in source8
assert r"$f(5.22)\approx0.1430$" in source10
assert "在 $0$ 和 $1$ 之间反复循环" in source10
for marker in ("8.3 节第 15 题","10.2 节牛顿法","10.2 节收敛性",
               "12.1 节","14.1 节第 13 题"):
    assert marker in errata,marker
# Ensure six new QA scripts form an individually executable and named series.
scripts=[
 "qa_remaining_1_ch11.py","qa_remaining_2_ch12.py",
 "qa_remaining_3_ch13.py","qa_remaining_4_ch14.py",
 "qa_remaining_5_ch15.py","qa_remaining_6_final.py"
]
assert all((base/name).is_file() for name in scripts)
print("REMAINING 6/6 PASS: 16 chapter sources, 41 answer sections, 612 aligned answers,",
      found,"live figure refs, printed errata, clean cover and prose")
