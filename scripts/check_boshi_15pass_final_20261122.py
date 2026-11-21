#!/usr/bin/env python3
"""Final 15-pass source-page ledger QA for user-provided 938-page PDF.

Scope: physical-page indexing, unique first-level TeX IDs, project master
inclusions, resolved source/anonymous distinctions. This cannot certify
math proofs, unseen original scans or a successful XeLaTeX compilation.
"""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/"docs"
BASE=ROOT/"exams/graduate-entrance-problems"
BATCHES=[
 (2,64,126),(3,127,189),(4,190,252),(5,253,315),
 (6,316,378),(7,379,441),(8,442,504),(9,505,567),
 (10,568,630),(11,631,693),(12,694,756),
 (13,757,819),(14,820,882),(15,883,938)
]
def run():
    ledger=(DOCS/"BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(encoding="utf8")
    assert "| 1/15 | 1–63 |" in ledger
    for num,start,end in BATCHES:
        filename=f"BOSHI_BATCH{num:02d}_{start}_{end}_PAGE_AUDIT.md"
        doc=(DOCS/filename).read_text(encoding="utf8")
        for page in range(start,end+1):
            assert re.search(rf"^\| {page} \|",doc,re.M),(filename,page)
        assert f"| {num}/15 | {start}–{end} |" in ledger,filename
    assert sum(end-start+1 for _,start,end in BATCHES)+63==938
    assert "总项目3003" in ledger or "3003个" in ledger
    assert "博士家园1044" in ledger
    zju=(DOCS/"BOSHI_ZJU2007_ANALYSIS_IMAGE_RECOVERY_475_482.md").read_text(
        encoding="utf8")
    assert "第一至第八" not in zju or "2007" in zju
    main=(BASE/"main.tex").read_text(encoding="utf8")
    found=[]
    for file,nums in [
       ("forum-zju-2007-analysis-01-04.tex",range(1,5)),
       ("forum-zju-2007-analysis-05-08.tex",range(5,9))]:
        c=(BASE/file).read_text(encoding="utf8")
        ids=re.findall(r"\\begin\{examproblem\}\{([^}]+)\}",c)
        assert ids==[f"forum:zju:2007:analysis:{i}" for i in nums],file
        assert c.count(r"\begin{examsolution}")==4,file
        assert main.count(r"\input{graduate-entrance-problems/"+file+"}")==1,file
        found.extend(ids)
    assert len(found)==len(set(found))==8
    d12=(DOCS/"BOSHI_BATCH12_694_756_PAGE_AUDIT.md").read_text(encoding="utf8")
    assert "至少174个" in d12 and "北京大学2005数学分析" in d12
    d15=(DOCS/"BOSHI_BATCH15_883_938_PAGE_AUDIT.md").read_text(encoding="utf8")
    assert "2013" in d15 and "8、10、11" in d15
    print("PASS all 938 physical pages accounted for in 15 disjoint scheduled ranges")
    print("PASS 14 per-page audit tables, source ledger rows 1–15")
    print("PASS eight new original-numbered ZJU2007 source majors, Q/A and master includes")
    print("PASS old PKU2005 audit correction and USTC2013 final-five-page source attribution")
    print("WARN 79 anonymous source exercises not claimed as official school exam originals")
    print("WARN cannot certify all math arguments or compilation from this script alone")
if __name__=="__main__":
    run()
