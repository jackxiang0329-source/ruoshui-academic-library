"""独立编译 TikZ 图，逐图记录源码、共享样式哈希及诊断；不替代全书编译。"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
WRAPPER = r'''\documentclass[border=4pt]{standalone}
\usepackage{mathtools,amssymb,tikz,xeCJK}
\IfFontExistsTF{Noto Serif CJK SC}{\setCJKmainfont{Noto Serif CJK SC}}{\setCJKmainfont{FandolSong-Regular}}
\input{figure-style.tex}
\begin{document}
\input{figure.tex}
\end{document}
'''


def digest(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def run_one(source, output, render):
    work = output / source.stem
    work.mkdir(parents=True, exist_ok=True)
    for name in ("test.pdf", "preview.png", "test.log"):
        (work / name).unlink(missing_ok=True)
    shutil.copyfile(source, work / "figure.tex")
    shutil.copyfile(ROOT / "figure-style.tex", work / "figure-style.tex")
    (work / "test.tex").write_text(WRAPPER, encoding="utf-8")
    row = {"slug": source.stem, "blob": digest(source), "style_blob": digest(ROOT / "figure-style.tex"), "status": "failed"}
    try:
        with (work / "compile.log").open("w", encoding="utf-8") as log:
            proc = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "test.tex"], cwd=work, stdout=log, stderr=subprocess.STDOUT, timeout=90)
        if proc.returncode or not (work / "test.pdf").is_file():
            row["error"] = f"XeLaTeX exit {proc.returncode}"
            return row
        info = subprocess.check_output(["pdfinfo", "test.pdf"], cwd=work, text=True, timeout=15)
        pages = re.search(r"(?m)^Pages:\s+(\d+)", info)
        size = re.search(r"(?m)^Page size:\s+([\d.]+) x ([\d.]+) pts", info)
        if not pages or int(pages[1]) != 1 or not size:
            row["error"] = "预期单页且具有有效页面尺寸"
            return row
        row["pages"] = int(pages[1])
        row["width_pt"], row["height_pt"] = map(float, size.groups())
        row["rendered"] = False
        if render:
            subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-scale-to", "1200", "-png", "-singlefile", "test.pdf", "preview"], cwd=work, check=True, timeout=30, capture_output=True)
        row["rendered"] = bool(render)
        row["status"] = "compiled"
    except (subprocess.SubprocessError, OSError) as exc:
        row["error"] = str(exc)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--only", nargs="+", help="只编译指定图源名，不含.tex")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs 必须为正整数")
    sources = sorted((ROOT / "figures").glob("*.tex"))
    if args.only:
        names = set(args.only)
        sources = [p for p in sources if p.stem in names]
        if {p.stem for p in sources} != names:
            parser.error("存在未知图源名")
    elif len(sources) != 300:
        parser.error("全量模式要求300幅图源")
    if not sources:
        parser.error("未找到图源")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(lambda p: run_one(p, output, args.render), sources))
    failed = [r for r in rows if r["status"] != "compiled"]
    (output / "report.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"独立编译：{len(rows)-len(failed)}/{len(rows)}；失败：{len(failed)}；视觉验收另计。")
    for row in failed:
        print(row["slug"], row.get("error"))
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
