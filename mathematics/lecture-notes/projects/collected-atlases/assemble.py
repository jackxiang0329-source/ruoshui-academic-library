#!/usr/bin/env python3
"""Collect the existing TikZ atlases under a shared XeLaTeX master."""
import argparse
import json
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MOVED_VOLUMES = {"tongji-calculus-tikz", "complex-analysis-tikz"}
VOLUMES = [
    ("elementary-mathematics-tikz", "初等数学", "从数轴与代数关系出发，读懂函数图像、几何构造和初等概率。"),
    ("analytic-geometry-tikz", "解析几何", "用向量、方程和投影描述直线、平面、二次曲面与空间轨迹。"),
    ("tongji-linear-algebra-tikz", "线性代数", "沿同济版知识体系，从行列式与线性方程组走向基、特征值和二次型。"),
    ("tongji-calculus-tikz", "高等数学", "沿同济版知识体系，从极限、导数与积分走向级数和微分方程。"),
    ("probability-statistics-tikz", "概率论与数理统计", "从等可能样本点走向随机变量、抽样分布、统计推断和回归。"),
    ("discrete-mathematics-tikz", "离散数学", "借助真值表、偏序图和网络，讨论逻辑、计数、图与有限自动机。"),
    ("complex-analysis-tikz", "复变函数", "对照原像与像，学习解析映射、积分、级数、留数和分支。"),
    ("ordinary-differential-equations-tikz", "常微分方程", "用方向场、相线和相图理解初值、稳定性、周期轨道与边值问题。"),
    ("math-physics-equations-tikz", "数理方程", "围绕热、波与势方程，观察特征、边界条件、模态和解的传播。"),
    ("numerical-analysis-tikz", "数值分析", "从舍入与敏感性出发，比较近似算法的收敛、误差和稳定性。"),
    ("operations-research-modeling-tikz", "运筹学与数学建模", "从约束、目标和数据出发，构造模型并检验可行性、最优性与稳健性。"),
]
FIGURE = re.compile(r"\\(?:Atlas|Complex|Geometry|Prob)Figure\{([^{}]+)\}\{(.*)\}\{([^{}]+)\}")
HEADING = re.compile(r"\\(chapter|section)\{(.+)\}")
NUMBER_REF = re.compile(r"图[ ~]+([0-9]{3})(?![0-9])")
FIGURE_REF = re.compile(r"\\ref\{fig:([^{}]+)\}")
REVIEW_ROW = re.compile(r"^\|\s*(\d{2,3})\s*\|\s*(.*?)\s*\|$")
# Exact, checked changes applied to the collected edition. The standalone sources
# stay usable independently. Details are included in the edition's review report.
CORRECTIONS = {
    (1, 95): [("分步独立选择用乘法原理计数", "逐步计数用乘法原理"),
              ("每条边表示一个允许的搭配。", "从根到每个叶节点的一条完整路径表示一种搭配。")],
    (4, 24): [(r"由 $x^2+y^2=4$ 可得", r"在 $y\ne0$ 的局部支上，由 $x^2+y^2=4$ 可得")],
    (6, 52): [("度数总和为 $3+2+3+2=10$，恰是五条边的两倍。因为每条无向边有两个端点。",
               "每条无向边给度数总和贡献 $2$，故四个顶点的度数总和 $3+2+3+2=10$ 恰是五条边的两倍。")],
    (7, 99): [(r"$w=cos t$",r"$w=\cos t$")],
    (9, 51): [(r"$sin(n\pi x)$",r"$\sin(n\pi x)$")],
    (11, 13): [(r"在 $c=2$，二者之间整边最优。", r"当 $c=2$ 时，二者之间的整条边最优；当 $c=0$ 时，$y=4$ 上的可行线段全为最优解。")],
    (11, 40): [(r"$w$ 从 $0$ 到 $1$ 时，最优方案依次为 $(4,2)$、$(2,3)$、$(1,5)$。",
                r"在 $0\le w\le1$ 内，最优方案依次为 $(4,2)$、$(2,3)$、$(1,5)$；在 $w=1/3$、$2/3$ 时，相邻的两个方案并列最优。")],
}

def formatted_number(n):
    return f"{n:03d}"

def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--analysis-root", type=Path,
        default=HERE.parents[2] / "ruoshui-math-analysis",
        help="checkout containing topics/tongji-calculus-tikz and topics/complex-analysis-tikz",
    )
    args = parser.parse_args()
    analysis_topics = args.analysis_root.resolve() / "topics"
    for slug in sorted(MOVED_VOLUMES):
        if not (analysis_topics / slug / "main.tex").is_file():
            parser.error(f"missing {slug} source in {analysis_topics}; set --analysis-root")
    built = HERE / "_generated"
    built.mkdir(exist_ok=True)
    metadata = []
    references = []
    edits = []
    volumes_tex = []
    for volume, (slug, title, blurb) in enumerate(VOLUMES, 1):
        source = (analysis_topics if slug in MOVED_VOLUMES else HERE.parent) / slug
        source_from_here = Path(os.path.relpath(source, HERE)).as_posix()
        tex = (source / "main.tex").read_text(encoding="utf-8")
        preamble = tex[tex.index(r"\definecolor"):tex.index(r"\newcommand{\BookTitle}")]
        manuscript = tex.split(r"\mainmatter", 1)[1].split(r"\end{document}", 1)[0]
        entries = []
        labels = {}
        for line in manuscript.splitlines():
            if match := FIGURE.fullmatch(line.strip()):
                file, caption, label = match.groups()
                number = int(file.split("-", 1)[0])
                assert number == len(labels) + 1 and label not in labels, (slug, file, label)
                assert (source / "figures" / (file + ".tex")).is_file(), (slug, file)
                labels[label] = number
                entries.append(("figure", file, caption, label))
            elif match := HEADING.fullmatch(line.strip()):
                entries.append(match.groups())
            elif line.strip() and not line.lstrip().startswith(("%", r"\clearpage", r"\addtocontents",
                       r"\Needspace", r"\begingroup", r"\endgroup", r"\setlength", r"\renewcommand")):
                raise ValueError(f"{slug}: unhandled body line {line}")
        assert len(labels) == 100 and len(list((source / "figures").glob("*.tex"))) == 100, slug
        chapters = [e[1] for e in entries if e[0] == "chapter"]
        sections = [e[1] for e in entries if e[0] == "section"]
        metadata.append({"number": volume, "slug": slug, "title": title, "blurb": blurb,
                         "chapters": chapters, "sections": sections})
        review = {}
        for line in (source / "quality-check.md").read_text(encoding="utf-8").splitlines():
            if match := REVIEW_ROW.fullmatch(line):
                n, cells = match.groups()
                review.setdefault(int(n), cells.split(" | ")[-1])
        assert set(review) == set(range(1, 101)), (slug, sorted(set(range(1, 101)) - review.keys()))
        half = (len(chapters) + 1) // 2
        links = [rf"\AtlasChapterLink{{{i}}}{{{chapter}}}" for i, chapter in enumerate(chapters, 1)]
        columns = [
            f"{links[i]} & {links[i + half] if i + half < len(links) else ''}"
            + r"\\[4pt]" for i in range(half)
        ]
        book = [rf"\AtlasVolume{{{title}}}{{{blurb}}}{{", *columns, "}", preamble]
        chapter_number = 0
        figure_metadata = []
        for entry in entries:
            if entry[0] != "figure":
                command = "AtlasChapter" if entry[0] == "chapter" else "section"
                book.append(rf"\{command}{{{entry[1]}}}")
                if entry[0] == "chapter":
                    chapter_number += 1
                    book.append(rf"\label{{atlas:{volume}-{chapter_number}}}")
                continue
            _, file, caption, label = entry
            n = labels[label]
            original = caption
            for before, after in CORRECTIONS.get((volume, n), []):
                assert caption.count(before) == 1, (slug, n, before)
                caption = caption.replace(before, after, 1)
                edits.append([volume, n, before, after])
            if (volume, n) == (11, 13):
                review[n] += " 端点 c=0 时，最优线段为 y=4、0≤x≤2；c=2 时最优线段为 x+y=6。"
            if (volume, n) == (11, 40):
                review[n] += " 以三个候选仿射函数的下包络复核；两个交点分别有两个并列最优方案。"
            if (volume, n) == (1, 95):
                review[n] += " 配对计数对应根到叶的完整路径。"
            # Give long inline expressions explicit legal breakpoints.
            caption = caption.replace(r"$000,001,011,010,110,111,101,100$",
                                      r"$000,001,011,010,$\allowbreak\ $110,111,101,100$")
            if (volume, n) == (9, 22):
                caption = caption.replace(
                    r"$\int_0^L\sin(m\pi x/L)\sin(n\pi x/L)\,dx=0$",
                    r"$\int_0^L\sin(m\pi x/L)\allowbreak\sin(n\pi x/L)\,dx=0$")
            key = f"{volume}-{formatted_number(n)}"
            def link(target):
                assert 1 <= target <= 100, (key, target)
                references.append((key, f"{volume}-{formatted_number(target)}"))
                return rf"\hyperlink{{fig:{volume}-{formatted_number(target)}}}{{{formatted_number(target)}}}"
            caption = FIGURE_REF.sub(lambda m: link(labels[m.group(1)]), caption)
            caption = NUMBER_REF.sub(lambda m: "图~" + link(int(m.group(1))), caption)
            book.append(rf"\AtlasFigure{{{formatted_number(n)}}}{{{source_from_here}/figures/{file}.tex}}{{{caption}}}")
            figure_metadata.append({"number": n, "file": file, "original": original,
                                    "caption": caption, "review": review[n]})
        metadata[-1]["figures"] = figure_metadata
        book_file = f"volume-{volume:02d}.tex"
        (built / book_file).write_text("\n".join(book) + "\n", encoding="utf-8")
        volumes_tex.append(rf"\input{{_generated/{book_file}}}")
    assert len(edits) == sum(map(len, CORRECTIONS.values()))
    (built / "volumes.tex").write_text("\n".join(volumes_tex) + "\n", encoding="utf-8")
    write_json(built / "inventory.json", {"volumes": metadata, "references": references, "edits": edits})

if __name__ == "__main__":
    main()
