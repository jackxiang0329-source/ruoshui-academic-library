#!/usr/bin/env python3
"""A reproducible repository-wide static QA gate for the nine translated chapters.
Performs structural verification; it is NOT a substitute for XeLaTeX or page review.
"""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

BOOK = Path(__file__).resolve().parent.parent
MAIN = BOOK / "main.tex"
INPUT = re.compile(r"\\input\{([^{}]+)\}")
LABEL = re.compile(r"\\label\{([^{}]+)\}")
REF = re.compile(r"\\(?:eq)?ref\{([^{}]+)\}")
ENV = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")
RESULT_ENV = ("definition", "proposition", "example", "theorem",
              "principle", "lemma", "fact", "fakeprop",
              "notation", "outline", "corollary", "note")
EXERCISES = {1:28,2:30,3:38,4:31,5:28,6:11,7:16,8:30,9:36}

def recursively_load(path, gathered, stack):
    path = path.resolve()
    assert path.is_relative_to(BOOK.resolve()), f"Unsafe TeX input: {path}"
    assert path.is_file(), f"Missing TeX input: {path}"
    if path in stack:
        raise AssertionError(f"Recursive TeX include: {path}")
    s = path.read_text(encoding="utf-8")
    gathered.append((path,s))
    for child in INPUT.findall(s):
        recursively_load(BOOK/(child if child.endswith(".tex") else child+".tex"),
                         gathered,(*stack,path))

def scan():
    files=[]
    recursively_load(MAIN, files, ())
    by_chapter=defaultdict(Counter)
    labels=defaultdict(set)
    references=[]
    problems=[]
    for path,s in files:
        name=path.relative_to(BOOK).as_posix()
        chapter_match=re.search(r"chapters/ch(\d\d)(?:-|\.tex$)",name)
        ch=int(chapter_match.group(1)) if chapter_match else 0
        by_chapter[ch]["files"]+=1
        by_chapter[ch]["exercises"]+=len(re.findall(r"\\begin\{qexercise\}",s))
        by_chapter[ch]["results"]+=sum(
            len(re.findall(r"\\begin\{"+env+r"\}",s))
            for env in RESULT_ENV)
        for a in LABEL.findall(s): labels[a].add(name)
        for a in REF.findall(s): references.append((name,a))
        # LaTeX environments cannot straddle separately included section files
        # except main.tex and full files; this project requires each file balanced.
        stack=[]
        for direction,env in ENV.findall(s):
            if direction=="begin":stack.append(env)
            elif not stack or stack.pop()!=env:
                problems.append(f"Environment mismatch in {name}: {env}")
        if stack:
            problems.append(f"Unclosed environments in {name}: {stack}")
    for ch,expected in EXERCISES.items():
        got=by_chapter[ch]["exercises"]
        if got!=expected:
            problems.append(f"Chapter {ch} expected {expected} exercises, got {got}")
    if by_chapter[9]["results"]!=18:
        problems.append(f"Chapter 9 result count not 18: {by_chapter[9]['results']}")
    for label,names in labels.items():
        if len(names)>1:
            problems.append(f"Duplicate label {label}: {sorted(names)}")
    for name,ref in references:
        if ref not in labels:
            problems.append(f"Unresolved \\ref{{{ref}}} in {name}")
    expected=9
    main_source=MAIN.read_text(encoding="utf-8")
    n_chapters=len(re.findall(r"\\chapter\{", "\n".join(
        source for p,source in files if "/chapters/" in str(p))))
    if n_chapters!=expected:
        problems.append(f"Expected {expected} real chapters, found {n_chapters}")
    if len(set(p for p,_ in files))!=len(files):
        print("INFO: Some shared files included more than once; check intentional reuse.")
    print("Chapters: 9, chapter exercises:",
          ", ".join(f"{ch}: {by_chapter[ch]['exercises']}"
                    for ch in EXERCISES))
    print("Total numbered exercises:",sum(v["exercises"] for v in by_chapter.values()))
    print("Chapter 9 results:",by_chapter[9]["results"])
    print("TeX included files:",len(files),"labels:",len(labels),
          "references:",len(references))
    if problems:
        print("\n".join("FAIL: "+p for p in problems))
        sys.exit(1)
    print("Full-book source QA passed (static only).")

if __name__=="__main__":
    scan()
