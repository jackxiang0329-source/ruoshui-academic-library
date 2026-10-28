#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""中文数学专著发行前静态一致性检查。

覆盖正文、挑战题、解答、前后附文和主文件；仅报告/阻断明确的
编辑草稿残留、禁用术语、漏图静默跳过、出版设置及文件缺失。
数学正确性、作者真实引文、PDF排版及配图版权需要另行人工审查。
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TEACHING_FILES = sorted((ROOT / "chapters").glob("*.tex"))
TEACHING_FILES += sorted((ROOT / "solutions").glob("sol*.tex"))
TEACHING_FILES += sorted((ROOT / "backmatter").glob("*.tex"))
TEACHING_FILES += sorted((ROOT / "frontmatter").glob("*.tex"))
TEACHING_FILES.append(ROOT / "main.tex")
ERRORS = []
DRAFT_COMMENTS = re.compile(
    r"(文字初译|译文初稿|待复核|待终校|待补全|TODO|FIXME|PLACEHOLDER|"
    r"机器翻译未校|本轮已校|后续修正|占位文字|仍需逐图复核)",
    re.IGNORECASE,
)
DRAFT_BODY = re.compile(
    r"(?:TODO|FIXME|PLACEHOLDER|待补充译文|待翻译此段|此处暂缺|此处待补|"
    r"下轮再译|本段尚未翻译|AI生成内容)", re.IGNORECASE
)
FORBIDDEN_TERMS = (
    (re.compile(r"门格尔海绵"), "全书首选术语为门格海绵"),
    (re.compile(r"舍尔宾斯基"), "全书首选谢尔宾斯基"),
    (re.compile(r"西尔宾斯基"), "全书首选谢尔宾斯基"),
    (re.compile(r"等轴双曲线"), "正文首选直角双曲线；首次定义时允许括注等轴双曲线"),
)


def is_escaped(source, i):
    return (len(source[:i]) - len(source[:i].rstrip("\\"))) % 2 == 1


def split_tex_comment(line):
    for i, c in enumerate(line):
        if c == "%" and not is_escaped(line, i):
            return line[:i], line[i + 1:]
    return line, ""


def check_sources():
    for p in TEACHING_FILES:
        if not p.is_file():
            ERRORS.append(f"缺失文件：{p.relative_to(ROOT)}")
            continue
        src = p.read_text(encoding="utf-8")
        for n, line in enumerate(src.splitlines(), 1):
            body, note = split_tex_comment(line)
            # 过程性声明不应混在将来交给出版社的LaTeX发行源码。
            if DRAFT_COMMENTS.search(note):
                ERRORS.append(f"{p.relative_to(ROOT)}:{n} 草稿注释 {note[:95]!r}")
            if DRAFT_BODY.search(body):
                ERRORS.append(f"{p.relative_to(ROOT)}:{n} 草稿正文 {body[:95]!r}")
            # 保留原作者引用、英文史料与术语释义，且定义处可括注同义词。
            for pat, msg in FORBIDDEN_TERMS[:3]:
                if pat.search(body):
                    ERRORS.append(f"{p.relative_to(ROOT)}:{n} {msg}")
            if p.name != "ch19.tex" and p.name != "terminology.md":
                if FORBIDDEN_TERMS[3][0].search(body):
                    ERRORS.append(f"{p.relative_to(ROOT)}:{n} {FORBIDDEN_TERMS[3][1]}")
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    classfile = (ROOT / "elegantbook.cls").read_text(encoding="utf-8")
    cover = (ROOT / "frontmatter" / "cover-tikz.tex").read_text(encoding="utf-8")
    checks = {
        "A4版芯": r"\geometry{a4paper" in main,
        "官方4.7": r"\ProvidesClass{elegantbook}[2026/05/01 v4.7" in classfile,
        "封面为纯TikZ": r"\begin{tikzpicture}" in cover and
            not re.search(r"\\includegraphics|\\inputminted", cover),
        "图像缺失硬报错": main.count(r"\PackageError{icons-of-mathematics}{Missing source image") == 2,
        "中文字体配置": "Noto Serif CJK SC" in main and "Noto Sans CJK SC" in main,
        "双字段缩进": r"\parindent}{2\ccwd}" in main,
        "目录": r"\tableofcontents" in main,
        "解答合订分册": all(fr"\input{{solutions/sol{i:02}}}" in main for i in range(1, 21, 5)),
        "正文章节": all(fr"\input{{chapters/ch{i:02}}}" in main for i in range(1, 21)),
        "中文图片来源完整": (ROOT / "tools" / "verify_figures.py").is_file()
    }
    ERRORS.extend(f"出版配置不满足：{k}" for k, ok in checks.items() if not ok)
    return checks


def main():
    checks = check_sources()
    print(f"已检 {len(TEACHING_FILES)} 个TeX源文件、{len(checks)} 项排版规则")
    if ERRORS:
        print("\n".join(ERRORS), file=sys.stderr)
        raise SystemExit(f"FAIL：{len(ERRORS)} 条中文出版源码规则不通过")
    print("PASS：未检出所列草稿占位语、禁用译名；封面/A4/缺图阻断规则具备")
    print("注意：静态PASS不等于数学证明、译文、PDF成品、版权或印刷出版终检合格。")


if __name__ == "__main__":
    main()
