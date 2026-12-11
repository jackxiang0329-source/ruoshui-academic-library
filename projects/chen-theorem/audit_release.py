#!/usr/bin/env python3
"""出版产物核验：检查实际文件，不替代数学审计或逐页校样。"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_nonempty(path):
    require(path.is_file() and path.stat().st_size > 0, f"文件缺失或为空：{path}")
    return path.read_text(encoding="utf-8", errors="strict")


def command(*args):
    env = dict(os.environ, LC_ALL="C")
    return subprocess.run(args, env=env, check=True, capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout


def check_logs(log, blg, bbl, bib):
    bad = (r"undefined references|undefined citations|Citation .* undefined|"
           r"Reference .* undefined|Missing character:|Overfull \\[hv]box|"
           r"LaTeX Error|Undefined control sequence|Emergency stop|"
           r"Fatal error occurred|No pages of output|Rerun to get cross-references right|"
           r"Please \(re\)run Biber|Please rerun LaTeX|Font shape .* undefined|"
           r"destination with the same identifier")
    match = re.search(bad, log, re.I)
    require(not match, f"TeX日志存在待修问题：{match.group(0) if match else ''}")
    pages = re.findall(r"Output written on .*?\.(?:xdv|pdf) \((\d+) pages?[,)]", log)
    require(len(pages) == 1 and int(pages[0]) > 0, "TeX日志缺少唯一的有效输出页数")
    require(not re.search(r"\b(?:WARN|ERROR|FATAL)\s+-", blg), "Biber日志存在警告或错误")
    require(re.search(r"\bINFO\s+-\s+Output to .*?\.bbl\b", blg), "Biber日志缺少成功输出标记")
    expected = re.findall(r"(?m)^\s*@\w+\{([^,]+),", bib)
    actual = re.findall(r"\\entry\{([^}]+)\}\{[^}]*\}\{[^}]*\}", bbl)
    require(expected and len(set(expected)) == len(expected), "书目键为空或重复")
    require(set(actual) == set(expected) and len(actual) == len(expected), "Biber条目与书目键不一致")
    return int(pages[0]), len(actual)


def check_pdf(info, page_info, fonts, pages):
    def field(key):
        match = re.search(r"^"+re.escape(key)+r":\s*(.+)$", info, re.M)
        require(match, f"PDF信息缺少字段：{key}")
        return match.group(1).strip()
    require(int(field("Pages")) == pages, "TeX与PDF页数不一致")
    require(field("Encrypted").split()[0] == "no", "PDF不应加密")
    require(field("JavaScript").split()[0] == "no", "PDF不应含JavaScript")
    sizes = re.findall(r"^Page\s+(\d+)\s+size:\s+([\d.]+) x ([\d.]+) pts", page_info, re.M)
    require(len(sizes) == pages and {int(n) for n,_,_ in sizes} == set(range(1,pages+1)), "未取得所有页纸张尺寸")
    for n,w,h in sizes:
        require(abs(float(w)-595.28)<1 and abs(float(h)-841.89)<1, f"第{n}页不是纵向A4")
    rows = [line.split() for line in fonts.splitlines()[2:] if line.strip()]
    require(rows, "PDF字体清单为空")
    for row in rows:
        require(len(row)>=6 and row[-5] == "yes", f"字体未嵌入：{row[0]}")
    return len(rows)


def verify(stem, bib):
    log, blg, bbl = (read_nonempty(stem.with_suffix(ext)) for ext in (".log", ".blg", ".bbl"))
    pages, entries = check_logs(log, blg, bbl, read_nonempty(bib))
    pdf = stem.with_suffix(".pdf")
    require(pdf.is_file() and pdf.stat().st_size>0, "PDF文件缺失或为空")
    count = check_pdf(command("pdfinfo", str(pdf)),
                      command("pdfinfo", "-f", "1", "-l", str(pages), str(pdf)),
                      command("pdffonts", str(pdf)), pages)
    return {"状态":"通过", "范围":"出版产物机器预检，不代表逐页人工验收",
            "页数":pages, "书目条目":entries, "嵌入字体数":count, "纸张":"A4"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stem", type=Path, help="不带扩展名的TeX输出路径")
    parser.add_argument("bib", type=Path, help="实际参考文献数据库路径")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.stem, args.bib), ensure_ascii=False, indent=2))
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"出版产物检查失败：{error}\n")
