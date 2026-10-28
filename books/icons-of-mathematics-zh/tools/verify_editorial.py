#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《数学图标》面向读者的 TeX 正文出版语言/图号/结构静态核验。

覆盖前言、20章正文、20组挑战题、20组书末解答、插图目录、
原书页码索引及作者简介。仅处理TeX实际可见文字（剔除以%开头的注释）。
此检查不代替人工审译、数学证明核对或成品PDF逐页验收。
"""
from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "main.tex"
CHAPTERS = list((ROOT / "chapters").glob("ch*.tex"))
SOLUTIONS = list((ROOT / "solutions").glob("sol*.tex"))
SOURCES = [BOOK, ROOT / "chapters" / "preface.tex",
           ROOT / "chapters" / "icons-index.tex",
           *CHAPTERS, *SOLUTIONS,
           ROOT / "backmatter" / "source-index.tex",
           ROOT / "backmatter" / "about-authors.tex",
           ROOT / "backmatter" / "index-zh.tex"]
BANNED_PROCESS = [
    "目视校核", "本译稿", "后续质检", "尚待质检", "本轮质检", "待进一步翻译",
    "TODO", "FIXME", "占位文字", "稍后补充", "编译时替换", "本次修订",
    "草稿残留", "未审校", "暂不处理", "此处待", "需要复核后", "校对过程",
]
BANNED_TERM = ["阿贝洛斯形", "蒙特卡罗不等式"]
EXPECTED_CHAPTERS = ["新娘的椅子", "《周髀算经》", "加菲尔德梯形", "半圆",
    "相似图形", "塞瓦线", "直角三角形", "拿破仑三角形",
    "圆弧与角", "多边形与圆", "两圆", "韦恩图", "重叠图形", "阴与阳",
    "折线", "星形多边形", "自相似图形", "榻榻米", "直角双曲线", "平面铺砌"]
BODY_COUNTS = [24,7,9,23,28,20,17,16,22,22,34,19,15,14,20,34,22,16,12,13]
SOLUTION_COUNTS = [2,1,8,6,5,8,8,6,2,5,7,5,3,5,1,10,2,4,1,5]


def visible(src):
    # TeX注释按行剔除；保留用于版面或计算的反斜杠转义百分号。
    return "\n".join(re.split(r"(?<!\\)%", line, 1)[0]
                     for line in src.splitlines())


def scan():
    errors = []
    expected_files = [
        *(ROOT / "chapters" / f"ch{i:02d}.tex" for i in range(1, 21)),
        *(ROOT / "solutions" / f"sol{i:02d}.tex" for i in range(1, 21, 5))
    ]
    missing_files = [p for p in [*expected_files, *SOURCES] if not p.is_file()]
    if missing_files:
        errors.extend(f"文件缺失：{p}" for p in missing_files)
        return errors, 0
    actual = []
    for path in [*SOURCES, ROOT / "frontmatter" / "cover-tikz.tex"]:
        body = visible(path.read_text(encoding="utf-8"))
        actual.append(path)
        for marker in BANNED_PROCESS + BANNED_TERM:
            if marker in body:
                errors.append(f"{path.relative_to(ROOT)}: 面向读者的内容包含过程语或非规范术语《{marker}》")
        if "\ufffd" in body:
            errors.append(f"{path.relative_to(ROOT)}: 存在Unicode替换字符 U+FFFD")
        for bad in ("，。", "。。", "、、", "！！", "？？", "；。"):
            if bad in body:
                errors.append(f"{path.relative_to(ROOT)}: 非规范连续标点《{bad}》")
        # TeX环境必须按栈正确嵌套；忽略纯数学转义花括号。
        stack = []
        for m in re.finditer(r"\\(begin|end)\{([^{}]+)\}", body):
            if m.group(1) == "begin":
                stack.append(m.group(2))
            elif not stack or stack.pop() != m.group(2):
                errors.append(f"{path.relative_to(ROOT)}: TeX环境begin/end不配对: {m.group(0)}")
        if stack:
            errors.append(f"{path.relative_to(ROOT)}: TeX环境未关闭: {stack}")
    # A chapter and its original end-of-chapter challenges now live in one TeX file.
    for i in range(1, 21):
        body = visible((ROOT / "chapters" / f"ch{i:02d}.tex").read_text(encoding="utf-8"))
        if body.count(r"\section{挑战题}") != 1:
            errors.append(f"第{i}章的挑战题标题未保留或重复")
    for i, heading in enumerate(EXPECTED_CHAPTERS, 1):
        stem = f"ch{i:02d}"
        chapter = visible((ROOT / "chapters" / (stem + ".tex")).read_text(encoding="utf-8"))
        if not chapter.lstrip().startswith(r"\chapter{" + heading + "}"):
            errors.append(f"第{i}章标题不符合全书统一译名：{heading}")
    # 章节/解答图号必须各出现且仅出现一次，禁止因清理语言而丢图。
    chapter_refs = []
    solution_refs = []
    for path in CHAPTERS:
        chapter_refs.extend(re.findall(r"\\figfromsource\{(\d+\.\d+)\}", visible(path.read_text(encoding="utf-8"))))
    for path in SOLUTIONS:
        solution_refs.extend(re.findall(r"\\solfigfromsource\{(S\d+\.\d+)\}", visible(path.read_text(encoding="utf-8"))))
    body_expected = {f"{i}.{j}" for i, n in enumerate(BODY_COUNTS, 1) for j in range(1, n+1)}
    solution_expected = {f"S{i}.{j}" for i, n in enumerate(SOLUTION_COUNTS, 1) for j in range(1, n+1)}
    if set(chapter_refs) != body_expected or len(chapter_refs) != 387:
        errors.append(f"正文图片引用数量/ID异常：共{len(chapter_refs)}，唯一{len(set(chapter_refs))}")
    if set(solution_refs) != solution_expected or len(solution_refs) != 94:
        errors.append(f"解答图片引用数量/ID异常：共{len(solution_refs)}，唯一{len(set(solution_refs))}")
    main = visible(BOOK.read_text(encoding="utf-8"))
    if r"\input{frontmatter/cover-tikz}" not in main:
        errors.append("main.tex未启用完整TikZ独立封面")
    if main.count("Missing source image figures/fig-#1.png") != 2:
        errors.append("正文与解答必须都对缺失的PNG显式报错")
    if r"\documentclass[lang=cn,chinesefont=nofont,scheme=chinese" not in main:
        errors.append("缺少官方ElegantBook中文版文类选项")
    if "等轴双曲线" in visible((ROOT / "chapters" / "icons-index.tex").read_text(encoding="utf-8")):
        errors.append("20章图标目录的主译名应统一为直角双曲线")
    return errors, len(actual)


def main():
    errors, count = scan()
    if errors:
        raise SystemExit("《数学图标》出版语言/结构检查未通过：\n" + "\n".join(errors))
    print(f"PASS: {count}份主要TeX内容，20章正文+挑战题、20章解答，481图号一致；无明示草稿占位语。")
    print("注意：静态检查不能证明数学全部正确、语言无瑕疵或A4 PDF出版级终检通过。")


if __name__ == "__main__":
    main()
