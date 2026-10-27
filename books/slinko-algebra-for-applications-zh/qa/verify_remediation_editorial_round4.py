#!/usr/bin/env python3
"""Slinko five-stage remediation 4/5: publisher-facing source and glossary QA.

Mechanical checks only: bilingual glossary strict CSV schema, no duplicate
English headwords, original-page TOC and actual LaTeX headings consistency,
standalone TikZ figure input closure, index links, bibliographic count and
absence of editorial work-log fragments in the touched publication sources.

This is NOT a PDF layout proof, complete visual signoff or remote CI PASS.
"""
from __future__ import annotations

import csv
from pathlib import Path
from merged_tex import from_chapters
import re

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "chapters"
FIG = ROOT / "figures"

HEADINGS = {
    "6.1.2": ("Shamir 门限方案", "ch6_1_2.tex"),
    "7.1.4": ("矩阵编码技术", "ch7_1_4.tex"),
    "7.3.1": ("数字指纹的基础", "ch7_3_1.tex"),
    "7.3.2": ("防诬陷码", "ch7_3_2.tex"),
    "7.3.3": ("具有可识别亲本性质的码", "ch7_3_3.tex"),
    "8.1.3": ("霍夫曼最优码", "ch8_1_3.tex"),
}

FIGURES = {
    "figures/elliptic_types.tex": "ch3_3_1.tex",
    "figures/elliptic_addition.tex": "ch3_3_1.tex",
    "figures/binary_symmetric_channel.tex": "ch7_1_1.tex",
    "figures/prefix_code_tree.tex": "ch8_1_2.tex",
    "figures/huffman_tree_example8_1_6.tex": "ch8_1_3.tex",
}


def check_glossary() -> int:
    with (ROOT / "TERMS.csv").open(
        encoding="utf-8-sig", newline=""
    ) as fh:
        rows = list(csv.reader(fh, strict=True))
    assert rows[0] == ["English", "规范简体中文", "备注"], rows[0]
    assert all(len(row) == 3 for row in rows), [
        (i, row) for i, row in enumerate(rows, 1) if len(row) != 3
    ]
    records = rows[1:]
    assert len(records) == 230, len(records)
    assert all(row[0].strip() and row[1].strip() for row in records)
    keys = [row[0].strip().casefold() for row in records]
    assert len(keys) == len(set(keys)), "duplicate English term in TERMS.csv"
    lookup = {r[0]: (r[1], r[2]) for r in records}
    assert lookup["Frameproof Code"][0] == "防诬陷码"
    assert lookup["Identifiable Parent Property"][0] == "可识别亲本性质"
    assert lookup["One-Time Pad"][1].find("不复用") >= 0
    assert "翻转概率小于1/2" in lookup["Maximum Likelihood Decoding"][1]
    assert lookup["Nearest Neighbour Decoding"][0] == "最近邻解码"
    return len(records)


def check_original_toc() -> int:
    prelims = (CH/"prelims.tex").read_text(encoding="utf-8")
    for sec, (heading, chapter) in HEADINGS.items():
        assert rf"\tocline{{{sec}}}{{{heading}}}" in prelims, (sec,heading)
        content = (CH/chapter).read_text(encoding="utf-8")
        assert (
            rf"\section{{{heading}}}" in content
            or rf"\subsection{{{heading}}}" in content
        ), chapter
    # Old inconsistent glossary labels must not re-enter the original-page TOC.
    assert r"\tocline{7.3.2}{防栽赃码}" not in prelims
    assert r"\tocline{7.3.3}{具有可识别父集性质的码}" not in prelims
    return len(HEADINGS)


def check_figures_and_includes() -> int:
    master = (ROOT/"main.tex").read_text(encoding="utf-8")
    assert r"\usepackage{tikz,pgfplots}" in master
    chapters = set(CH.glob("*.tex"))
    figures = set(FIG.glob("*.tex"))
    assert sum(f.stat().st_size for f in chapters) >= 700000 and len(figures) == 5
    assert (CH/"ch11_8.tex").is_file()
    for figure, chapter in FIGURES.items():
        figure_path = ROOT/figure
        assert figure_path.is_file(), figure
        assert rf"\input{{{figure}}}" in (CH/chapter).read_text(
            encoding="utf-8"
        ), (figure, chapter)
        source = figure_path.read_text(encoding="utf-8")
        assert r"\begin{figure}" in source
        assert r"\end{figure}" in source
        assert r"\begin{tikzpicture}" in source
        assert r"\end{tikzpicture}" in source
    elliptic_caption = (FIG/"elliptic_types.tex").read_text(
        encoding="utf-8"
    )
    # ctexbook itself inserts "图 3.1"; never hardcode this a second time.
    assert r"\caption{图 3.1" not in elliptic_caption
    assert r"\caption{实数域上椭圆曲线的两类形状" in elliptic_caption

    source_graph = (ROOT/"qa/verify_complete_source.py").read_text(
        encoding="utf-8"
    )
    assert 'FIGURE_DIR = BOOK / "figures"' in source_graph
    assert "expected = all_chapter_tex | all_figure_tex" in source_graph
    assert "orphan_figures" in source_graph
    assert 'len(all_chapter_tex) + len(all_figure_tex)' not in source_graph
    # Unlike the former single-pool assertion, the revised auditor treats
    # the five real TikZ files as legitimate recursive sources.
    return len(figures)


def check_index_bibliography() -> int:
    master = (CH/"index_zh.tex").read_text(encoding="utf-8")
    assert r"\newcommand{\SGroup}[2]" in master
    assert r"\newcommand{\SIndex}[3]" in master
    assert "原著2020年版的印刷页码" in master
    assert "并非中文版页码" in master
    assert r"\hyperlink{chapter.#2}" in master

    parts = [
        "number", "crypto", "group_curve", "field_poly",
        "sharing", "code", "fingerprint", "compression", "appendix",
    ]
    groups = 0
    indices = 0
    for name in parts:
        path = CH/f"index_zh_{name}.tex"
        assert rf"\input{{chapters/index_zh_{name}.tex}}" in master
        for line in path.read_text(encoding="utf-8").splitlines():
            group = re.fullmatch(
                r"\\SGroup\{([^{}]+)\}\{(\d+)\}", line
            )
            if group:
                assert 1 <= int(group[2]) <= 10
                groups += 1
            elif line.startswith(r"\SIndex{"):
                assert line.count("{") == line.count("}")
                assert re.search(r"\}\{[0-9, \-]+\}$", line), line
                indices += 1
    assert groups == 11 and indices >= 305, (groups, indices)
    code = (CH/"index_zh_code.tex").read_text(encoding="utf-8")
    assert r"\SIndex{最近邻解码}{Nearest-neighbour decoding}{196}" in code
    refs = (CH/"ch11_references.tex").read_text(encoding="utf-8")
    assert refs.count(r"\item ") == 26
    return indices


def check_publishable_prose() -> None:
    touched = ("ch7_3_3.tex", "ch11_3_4_2.tex")
    ban = ("先前译稿", "此前译稿", "本轮", "本次修订", "本次将", "待重绘",
           "TODO", "FIXME", "草稿待补")
    for name in touched:
        source = from_chapters(ROOT, name)
        assert not any(term in source for term in ban), name
    fp = (CH/"ch7_3_3.tex").read_text(encoding="utf-8")
    assert "最近邻" in fp
    assert "不能在未指定信道模型时直接称作最大似然译码" in fp
    fig = (CH/"ch10_1.tex").read_text(encoding="utf-8")
    assert r"\label{fig:stirling-step-bounds}" in fig
    assert r"\ref{fig:stirling-step-bounds}" in fig
    assert "待重绘" not in fig


def main() -> None:
    count = check_glossary()
    headings = check_original_toc()
    figures = check_figures_and_includes()
    index = check_index_bibliography()
    check_publishable_prose()
    print(
        f"Slinko remediation 4/5 source QA PASS: {count} unique strict-CSV "
        f"terms; {headings} original-page TOC/source matches; "
        f"{figures} referenced TikZ figures; {index} bilingual index rows; "
        "26 literature entries and no touched-page draft narration."
    )
    print("NOTICE: XeLaTeX, real compiled PDF visual review and CI remain separate.")


if __name__ == "__main__":
    main()
