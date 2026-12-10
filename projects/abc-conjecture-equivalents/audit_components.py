#!/usr/bin/env python3
"""独立组件编译：实际执行 XeLaTeX/Biber，不替代完整 ElegantBook 构建。"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRE = r"""\documentclass[a4paper,11pt]{book}
\usepackage[UTF8,scheme=plain,fontset=fandol]{ctex}
\usepackage{amsmath,amssymb,mathtools}
\usepackage[a4paper,margin=20mm]{geometry}
\DeclareMathOperator{\rad}{rad}
"""
def extract(text):
    """匹配当前源码中的 $...$ 及 \[...\]；不把注释当公式。"""
    # 按行移除未转义的 % 注释，同时保留换行。
    text = re.sub(r"(?<!\\)%[^\n]*", "", text)
    # 此项目当前只使用这两种数学模式。
    pat = re.compile(r"(?<!\\)\$(.*?)(?<!\\)\$|\\\[(.*?)\\\]", re.S)
    inline, display = [], []
    for m in pat.finditer(text):
        if m.group(1) is not None:
            inline.append(m.group(1))
        else:
            display.append(m.group(2))
    return list(dict.fromkeys(inline)), list(dict.fromkeys(display))

def fnv32(text):
    h = 2166136261
    for ch in text:
        h = ((h ^ ord(ch)) * 16777619) & 0xffffffff
    return f"{h:08x}"

def run(args, work, log):
    result = subprocess.run(args, cwd=work, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                            errors="replace")
    (work / log).write_text(result.stdout, encoding="utf-8")
    if result.returncode:
        raise RuntimeError(f"{args[0]} failed ({result.returncode}); {result.stdout[-3000:]}")

def check_log(path):
    log = path.read_text(encoding="utf-8", errors="replace")
    errors = re.findall(r"^.*(?:Overfull \\[hv]box|Missing character:|MATH-WIDE|Undefined control sequence|There were undefined references|Citation .* undefined|Reference .* undefined).*$", log, re.M)
    if errors:
        raise RuntimeError(f"{path.name}: " + "\n".join(errors[:20]))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT/"main.tex")
    parser.add_argument("--bib", type=Path, default=ROOT/"references.bib")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    source = args.source.read_text(encoding="utf-8")
    inline, display = extract(source)
    bib = args.bib.read_text(encoding="utf-8")
    assert inline and display
    for cmd in ("xelatex", "latexmk", "biber"):
        if not shutil.which(cmd):
            raise RuntimeError(f"缺少依赖: {cmd}")
    report = {
        "scope": "independent book-class component tests only; not full ElegantBook",
        "source_sha256": hashlib.sha256(args.source.read_bytes()).hexdigest(),
        "inline_unique": len(inline), "display_unique": len(display),
        "inline_fnv32": fnv32("\0".join(inline)),
        "display_fnv32": fnv32("\0".join(display)),
        "bib_fnv32": fnv32(bib),
        "bib_entries": len(re.findall(r"^@\w+\{([^,]+),", bib, re.M)),
    }
    with tempfile.TemporaryDirectory(prefix="abc-components-") as name:
        work = Path(name)
        (work/"display.tex").write_text(PRE + r"\begin{document}" + "\n" +
            "\n".join(r"\[" + x + r"\]" for x in display) + "\n" +
            r"\end{document}" + "\n", encoding="utf-8")
        inline_pre = r"""
\newsavebox{\mathauditbox}
\newcommand{\mathaudit}[2]{\sbox{\mathauditbox}{$#2$}%
  \ifdim\wd\mathauditbox>\linewidth\typeout{MATH-WIDE #1: \the\wd\mathauditbox}\fi
  \noindent\texttt{#1}\quad\usebox{\mathauditbox}\par}
"""
        (work/"inline.tex").write_text(PRE + inline_pre + r"\begin{document}" + "\n" +
            "\n".join(r"\mathaudit{" + str(i) + "}{" + x + "}" for i,x in enumerate(inline,1)) +
            "\n" + r"\end{document}" + "\n", encoding="utf-8")
        for part in ("display", "inline"):
            run(["xelatex","-interaction=nonstopmode","-halt-on-error","-file-line-error",part+".tex"], work, part+".stdout")
            check_log(work/(part+".log"))
            assert (work/(part+".pdf")).stat().st_size > 0
        (work/"references.bib").write_text(bib, encoding="utf-8")
        (work/"bibliography.tex").write_text(PRE + r"""
\usepackage{csquotes}
\usepackage[backend=biber,style=numeric,sorting=none]{biblatex}
\usepackage[hidelinks]{hyperref}
\addbibresource{references.bib}
\begin{document}
\nocite{*}
\printbibliography[title={参考文献}]
\end{document}
""", encoding="utf-8")
        run(["latexmk","-gg","-xelatex","-interaction=nonstopmode","-halt-on-error",
             "-file-line-error","bibliography.tex"], work, "bibliography.stdout")
        check_log(work/"bibliography.log")
        blg = (work/"bibliography.blg").read_text(encoding="utf-8", errors="replace")
        if re.search(r"\b(?:WARN|ERROR)\s+-", blg):
            raise RuntimeError(blg)
        bbl = (work/"bibliography.bbl").read_text(encoding="utf-8")
        assert len(re.findall(r"\\entry\{", bbl)) == report["bib_entries"]
        assert (work/"bibliography.pdf").stat().st_size > 0
        report["result"] = "pass"
        report["pdf_sizes"] = {k: (work/(k+".pdf")).stat().st_size for k in ("display","inline","bibliography")}
    output = json.dumps(report, ensure_ascii=False, indent=2)
    print(output)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output+"\n",encoding="utf-8")

if __name__ == "__main__":
    main()
