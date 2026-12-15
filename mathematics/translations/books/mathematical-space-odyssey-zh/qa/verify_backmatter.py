#!/usr/bin/env python3
"""Reference bibliography, 7-page original-page index and author biographies QA.

Authoritative source: the user-uploaded A Mathematical Space Odyssey,
physical PDF pages 275–288 (printed 259–272).
This tests transcription structure and coverage; not a complete LaTeX build.
"""
from pathlib import Path
import re
from merged_backmatter import archive_section, verify_archive

ROOT=Path(__file__).resolve().parents[1]
BACK=ROOT/"backmatter"

def split_pages(text, stem, total):
    """Preserve original per-page coverage tests after joining source files."""
    chunks=re.split(r"(?m)^% --- source: ([a-z]+-\d\d\.tex) ---[ \t]*$", text)
    names=chunks[1::2]
    expect=[f"{stem}-{i:02d}.tex" for i in range(1,total+1)]
    assert names == expect, (names, expect)
    assert len(chunks) == 1 + 2*total
    return chunks[2::2]

def scan():
    verify_archive()
    reference=archive_section("backmatter/references.tex")
    original_index=archive_section("backmatter/index.tex")
    bio=archive_section("backmatter/about-authors.tex")
    ref_text=split_pages(reference, "references", 3)
    idx_text=split_pages(original_index, "index", 7)
    rcounts=[len(re.findall(r"\\BackRef\{",x)) for x in ref_text]
    icounts=[len(re.findall(r"\\Idx(?:Sub)?\{",x)) for x in idx_text]
    assert rcounts==[26,31,31],rcounts
    assert icounts==[47,55,57,64,63,62,42],icounts
    assert sum(rcounts)==88 and sum(icounts)==390
    assert "\\chapter*{参考文献}" in ref_text[0]
    assert "\\chapter*{索引（原著页码）}" in idx_text[0]
    assert idx_text[0].count(r"\begin{multicols}{2}")==1
    assert idx_text[-1].count(r"\end{multicols}")==1
    assert "\\chapter*{作者简介}" in bio
    assert len(re.findall(r"\\section\*\{",bio))==2
    assert "Claudi Alsina" in bio and "Roger B. Nelsen" in bio

    all_text="\n".join(ref_text+idx_text+[bio])
    for env in ["multicols"]:
        assert all_text.count(r"\begin{"+env+"}")==all_text.count(r"\end{"+env+"}"),env
    source_names=[f"references-{i:02d}.tex" for i in range(1,4)] + [f"index-{i:02d}.tex" for i in range(1,8)] + ["about-authors.tex"]
    for filename,text in zip(source_names,ref_text+idx_text+[bio]):
        assert "TODO" not in text and "**" not in text
    # Original page may start an environment closed on a following page.
    for filename, data in (
        ("references", reference), ("index", original_index), ("authors", bio)
    ):
        assert data.count(r"\begin{") == data.count(r"\end{"), filename
    whole=(BACK/"book-endmatter-combined.tex").read_text(encoding="utf-8")
    assert whole.count(r"\begin{") == whole.count(r"\end{")
    refs="\n".join(ref_text)
    assert "Loomis" in refs and "Whitney" in refs
    assert "Loyd" in refs and "Tuckerman" in refs and "Shephard" in refs

    idx="\n".join(idx_text)
    assert "120, 12" in idx  # original printed index has a dubious truncated page number
    assert "原著的印刷页码" in idx
    for token in ("三浦折叠","等边三角面多面体","球面余弦定理","勾股定理",
                  "哈密顿回路","Loomis--Whitney","维拉尔索圆"):
        assert token in idx,token
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    assert main.index(r"\backmatter")>main.index(r"\input{solutions/solutions-06.tex}")
    combined_command=r"\input{backmatter/book-endmatter-combined.tex}"
    assert main.count(combined_command)==1
    for old_name in ("references.tex","index.tex","about-authors.tex"):
        assert r"\input{backmatter/"+old_name+"}" not in main
    print("PASS: 88 bibliography records, 390 index entries/subentries, 2 full biographies")
    print("PASS: source pagination preserved; 1 back-matter TeX bundle (3 Git-SHA sections, 11 original audit segments) wired to ElegantBook")

if __name__=="__main__":
    scan()
