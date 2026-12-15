#!/usr/bin/env python3
"""Run original publication regressions on a temporary projection of the compact book.
No tracked source or publication state is modified. Errors remain blocking.
"""
from pathlib import Path
import re, shutil, subprocess, sys, tempfile

BOOK=Path(__file__).resolve().parents[1]
REPO=BOOK.parents[1]
MARK=re.compile(r"^% --- (?:原分节：|源分节 )(ch\d\d-[\w-]+\.tex)(?: ---|（正文原样合并）---)\n",re.M)
NAMES=["verify_whole_book.py","verify_ch01_ch02_editorial.py","verify_ch03_ch04_editorial.py","verify_ch05_ch06_editorial.py","verify_ch07_ch08_editorial.py","verify_ch09_editorial.py","verify_figure_round01.py","verify_figure_round02.py","verify_figure_round03.py","verify_figure_round04.py","verify_figure_round05.py","verify_figure_round06.py","verify_final_release.py","verify_publication_copy.py"]
COUNTS=[5,5,4,6,8,5,9,6,7]

def main():
    with tempfile.TemporaryDirectory(prefix="proofs-publication-") as temp:
        root=Path(temp)
        book=root/"books"/BOOK.name
        shutil.copytree(BOOK,book,ignore=shutil.ignore_patterns("*.pdf","*.aux","*.log","__pycache__","build"))
        workflow=root/".github/workflows/proofs-full-book-qa.yml"
        workflow.parent.mkdir(parents=True)
        shutil.copy2(REPO/".github/workflows/proofs-full-book-qa.yml",workflow)
        driver=(book/"main.tex").read_text(encoding="utf8")
        for i,count in enumerate(COUNTS,1):
            chapter=f"ch{i:02d}"
            path=book/"chapters"/f"{chapter}.tex"
            source=path.read_text(encoding="utf8")
            marks=list(MARK.finditer(source))
            assert marks and not source[:marks[0].start()].strip(), chapter
            files={}
            for j,m in enumerate(marks):
                body=source[m.end():marks[j+1].start() if j+1<len(marks) else len(source)]
                if not body.strip():
                    continue
                assert m[1] not in files, m[1]
                files[m[1]]=body
            assert len(files)==count,(chapter,len(files))
            path.unlink()
            for name,body in files.items():
                (path.parent/name).write_text(body,encoding="utf8")
            needle=r"\input{chapters/"+chapter+".tex}"
            assert driver.count(needle)==1,chapter
            driver=driver.replace(needle,"\n".join(r"\input{chapters/"+name+"}" for name in files))
        (book/"main.tex").write_text(driver,encoding="utf8")
        for name in NAMES:
            shutil.copy2(BOOK/"qa/publication-original"/name,book/"qa"/name)
        for name in NAMES:
            print("===== publication regression:",name,flush=True)
            subprocess.run([sys.executable,str(book/"qa"/name)],cwd=book,check=True)

if __name__=="__main__":
    main()
