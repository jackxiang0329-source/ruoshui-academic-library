#!/usr/bin/env python3
"""从五份独立源码生成两篇正文、双向题号导航及索引，并检查结构。"""
from pathlib import Path
from collections import Counter
import re
import argparse
import json

ROOT = Path(__file__).resolve().parent
SPECS = [
    ("01-fill.tex", "TK", [20,15,15,15,15,8,12], r"\\qitem\{(\d{3})\}", r"\\aitem\{(\d{3})\}"),
    ("02-choice.tex", "XZ", [20,15,20,12,13,8,12], r"\\subsection\*\{XZ(\d{3})\}", r"\\textbf\{XZ(\d{3})：[ABCD]\}"),
    ("03-judgment.tex", "PD", [20,16,24,8,15,7,10], r"\\textbf\{PD(\d{3})\}", r"\\textbf\{PD(\d{3})：(?:正确|错误)\}"),
    ("04-calculation.tex", "JS", [16,14,13,20,16,9,12], r"\\textbf\{JS(\d{3})\}", r"\\textbf\{JS(\d{3})\}"),
    ("05-proof.tex", "ZM", [20,12,32,5,21,5,5], r"\\textbf\{ZM(\d{3})\}", r"\\textbf\{ZM(\d{3})\}"),
]
GENERATED = tuple(Path("generated") / name for name in ("questions.tex", "answers.tex", "index.tex"))
EXPECTED_IDS = [f"{i:03d}" for i in range(1, 101)]
QUESTION_IDS = frozenset(prefix + num for _, prefix, *_ in SPECS for num in EXPECTED_IDS)
DIFFICULTY_QUOTA = {"压轴": 300, "较难综合": 200}


def answer_tags(body, prefix):
    if prefix == "TK":
        pattern = r"\\aitem\{(\d{3})\}\{([^{}]+)\}\{([^{}]+)\}"
    else:
        pattern = r"\\textbf\{" + prefix + r"(\d{3})(?:：[^{}]+)?\}\\quad (基础|中等综合|较难综合|压轴)\\quad\\textit\{([^{}]+)\}"
    return re.findall(pattern, body)


def require(ok, message):
    if not ok:
        raise ValueError(message)

def check_braces(s, name):
    depth = 0
    for c in re.sub(r"\\[{}$%]", "", s):
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            require(depth >= 0, f"{name}: 花括号提前闭合")
    require(depth == 0, f"{name}: 花括号不平衡")
    require(len(re.findall(r"(?<!\\)\$", s)) % 2 == 0, f"{name}: 数学模式边界异常")
    stack = []
    for kind, env in re.findall(r"\\(begin|end)\{([^{}]+)\}", s):
        if kind == "begin":
            stack.append(env)
        else:
            require(bool(stack) and stack.pop() == env, f"{name}: 环境不匹配 {env}")
    require(not stack, f"{name}: 存在未闭合环境")

def assemble():
    questions, answers, report = [], [], []
    index = {}
    levels = Counter()
    for filename, prefix, quotas, qpat, apat in SPECS:
        src = (ROOT / filename).read_text(encoding="utf-8")
        chapters = list(re.finditer(r"(?m)^\\chapter\{[^{}\n]+\}", src))
        require(len(chapters) == 2, f"{filename}: 需要两个正文章节")
        q = src[chapters[0].start():chapters[1].start()]
        a = src[chapters[1].start():src.index(r"\end{document}")]
        require(re.findall(qpat, q) == EXPECTED_IDS, f"{filename}: 试题编号异常")
        require(re.findall(apat, a) == EXPECTED_IDS, f"{filename}: 解析编号异常")
        qcounts = [len(re.findall(qpat, x)) for x in re.split(r"(?m)^\\section\{[^{}\n]+\}", q)[1:]]
        acounts = [len(re.findall(apat, x)) for x in re.split(r"(?m)^\\section\{[^{}\n]+\}", a)[1:]]
        require(qcounts == quotas == acounts, f"{filename}: 章节配额异常")
        check_braces(q, filename + " 试题")
        check_braces(a, filename + " 解析")
        record = {"file": filename, "questions": 100, "answers": 100, "chapters": qcounts}
        if prefix == "XZ":
            options = re.findall(r"\\begin\{enumerate\}(.*?)\\end\{enumerate\}", q, re.S)
            option_rows = [re.findall(r"(?m)^\\item (.+)$", x) for x in options]
            require(len(option_rows) == 100 and all(len(x) == 4 and len(set(x)) == 4 for x in option_rows), "选择题选项缺失或文字重复")
            sequence = re.findall(r"\\textbf\{XZ\d{3}：([ABCD])\}", a)
            require(not re.search(r"([ABCD])\1\1", "".join(sequence)), "选择题连续相同答案超过两道")
            offset = 0
            for size in quotas:
                counts = [sequence[offset:offset + size].count(k) for k in "ABCD"]
                require(max(counts) - min(counts) <= 1, "选择题章内答案分布异常")
                offset += size
            keys = Counter(sequence)
            require(keys == Counter(dict.fromkeys("ABCD", 25)), "选择题答案分布异常")
            record["keys"] = dict(keys)
            q = re.sub(r"\\subsection\*\{(XZ\d{3})\}\n", r"\\par\\medskip\\noindent\\textbf{\1}\\quad ", q)
        if prefix == "PD":
            sequence = re.findall(r"\\textbf\{PD\d{3}：(正确|错误)\}", a)
            offset = 0
            for size in quotas:
                part = sequence[offset:offset + size]
                require(abs(part.count("正确") - part.count("错误")) <= 1, "判断题章内正误分布异常")
                offset += size
            keys = Counter(sequence)
            require(keys == Counter({"正确": 50, "错误": 50}), "判断题正误分布异常")
            record["keys"] = dict(keys)
        sections = re.split(r"(?m)^\\section\{([^{}\n]+)\}", a)
        for chapter, body in zip(sections[1::2], sections[2::2]):
            items = answer_tags(body, prefix)
            require(len(items) == len(re.findall(apat, body)), f"{filename}: 难度或知识点缺失")
            for num, level, tag in items:
                require(level in {"基础", "中等综合", "较难综合", "压轴"}, f"{prefix}{num}: 难度错误")
                levels[level] += 1
                index.setdefault(chapter, {}).setdefault(tag, []).append(prefix + num)
        if prefix != "TK":
            q, nq = re.subn(r"\\noindent\\textbf\{(" + prefix + r"\d{3})\}",
                            lambda m: r"\par\Needspace{3\baselineskip}\noindent\QuestionID{" + m[1] + "}", q)
            a, na = re.subn(r"\\noindent\\textbf\{((" + prefix + r"\d{3})(?:：[^{}]+)?)\}\\quad ([^\n]+?)\\par\n",
                            lambda m: r"\par\Needspace{4\baselineskip}\noindent\AnswerID{" + m[2] + "}{" + m[1] + r"}\quad " + m[3] + r"\par\nopagebreak[3]" + "\n", a)
            require(nq == na == 100, f"{filename}: 题号导航生成数异常")
        if prefix == "XZ":
            q, nblocks = re.subn(
                r"(\\par\\medskip\\par\\Needspace\{3\\baselineskip\}\\noindent)(\\QuestionID\{XZ\d{3}\}[\s\S]*?\\end\{enumerate\})",
                lambda m: r"\par\medskip\noindent\begin{minipage}{\linewidth}" + "\n" + m[2] + "\n" + r"\end{minipage}\par", q)
            require(nblocks == 100, "选择题整题分页保护数量异常")
        if prefix == "XZ":
            def compact(m):
                opts = re.findall(r"(?m)^\\item (.+)$", m[0])
                require(len(opts) == 4, "选择题选项转换异常")
                return r"\ChoiceOptions" + "".join("{" + opt + "}" for opt in opts)
            q, nopts = re.subn(r"\\begin\{enumerate\}[^\n]*\n[\s\S]*?\\end\{enumerate\}", compact, q)
            require(nopts == 100, "选择题紧凑选项数异常")
        if prefix != "TK":
            def heading(m):
                id, label, level, tag = m.groups()
                key = label.split("：",1)[1] if "：" in label else ""
                answer = "答案：" + key if key else ""
                return r"\AnswerHeading{" + id + "}{" + answer + "}{" + level + "}{" + tag + "}\n" + r"\SolutionLead "
            a, nh = re.subn(r"\\par\\Needspace\{4\\baselineskip\}\\noindent\\AnswerID\{([^{}]+)\}\{([^{}]+)\}\\quad (基础|中等综合|较难综合|压轴)\\quad\\textit\{([^{}]+)\}\\par\\nopagebreak\[3\]\n", heading, a)
            require(nh == 100, "解析标题样式转换数异常")
        check_braces(q, filename + " 派生试题")
        check_braces(a, filename + " 派生解析")
        questions.append(q.rstrip())
        answers.append(a.rstrip())
        report.append(record)
    require(dict(levels) == DIFFICULTY_QUOTA, "正文章节的难度配额异常")
    require(len(index) == 7, "知识点索引模块数异常")
    indexed_ids = [num for tags in index.values() for ids in tags.values() for num in ids]
    require(len(indexed_ids) == len(QUESTION_IDS) and set(indexed_ids) == QUESTION_IDS, "知识点索引缺号或重号")
    lines = [r"\chapter*{知识点索引}", r"\markboth{知识点索引}{}", r"\addcontentsline{toc}{chapter}{知识点索引}",
             "题号对应试题篇及答案解析篇。知识点按七个教学模块归类。"]
    for chapter, tags in index.items():
        lines.append(r"\section*{" + chapter + "}")
        for tag, ids in tags.items():
            lines.append(r"\noindent\textbf{" + tag + "}\\quad " + "、".join(r"\IndexID{" + num + "}" for num in ids) + r"\par")
    titles = list(index)
    kind_names = ["填空题", "单项选择题", "判断题", "计算题", "证明题"]
    guides = [
        "极限运算、等价无穷小、数列收敛、连续性与间断点；注意参数和单侧极限。",
        "导数定义、复合及隐函数求导、高阶导数与微分；注意定义域与局部可导条件。",
        "中值定理、泰勒公式、单调性与极值、凹凸性及渐近线；重视定理条件和等号。",
        "凑微分、换元、分部积分、部分分式及三角积分；注意连通区间上的积分常数。",
        "牛顿—莱布尼茨公式、变限积分、对称性、积分估计与反常积分；截断后取极限。",
        "平面面积、旋转体体积、弧长与变力做功；先画出关系、明确积分限与微元。",
        "分离变量、线性方程、常系数方程与初值条件；核对常值解、解区间及积分常数。",
    ]
    def by_module(streams, is_question):
        modules = []
        for stream in streams:
            parts = re.split(r"(?m)^\\section\{([^{}\n]+)\}", stream)
            require(parts[1::2] == titles, "模块顺序异常")
            modules.append(parts[2::2])
        out = []
        for i, title in enumerate(titles):
            out.append(r"\chapter{" + title + "}")
            if is_question:
                out.append(r"\ChapterGuide{" + guides[i] + "}")
            for j, kind in enumerate(kind_names):
                out.append(r"\section{" + kind + "（" + str(SPECS[j][2][i]) + "题）}")
                out.append(modules[j][i].strip())
        result = "\n\n".join(out) + "\n"
        check_braces(result, "模块化正文")
        return result
    questions = [by_module(questions, True).rstrip()]
    answers = [by_module(answers, False).rstrip()]
    return {"questions.tex": "\n\n".join(questions) + "\n",
            "answers.tex": "\n\n".join(answers) + "\n",
            "index.tex": "\n".join(lines) + "\n"}, report, dict(levels)

def main(argv=None):
    from verify_topics import build_catalogue

    parser = argparse.ArgumentParser(description="合稿并同步考点登记的派生字段与相似度筛查")
    parser.add_argument("--check", action="store_true", help="只核对派生文件，不写入")
    args = parser.parse_args(argv)
    contents, report, levels = assemble()
    catalogue, topic_levels, candidates = build_catalogue()
    require(topic_levels == levels, "考点登记与正文难度计数不一致")
    outputs = {path: contents[path.name] for path in GENERATED}
    outputs.update(catalogue)
    for rel, data in outputs.items():
        path = ROOT / rel
        if args.check:
            require(path.exists() and path.read_text(encoding="utf-8") == data, f"{rel}: 派生文件已过期")
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(data, encoding="utf-8")
    print(f"考点登记及字符筛查：{candidates} 组初筛候选（非语义判定）。")
    print(json.dumps({"questions": len(QUESTION_IDS), "answers": len(QUESTION_IDS), "difficulty": levels, "files": report}, ensure_ascii=False, indent=2))
    print("结构质检通过；此结果不替代数学审校或 LaTeX 编译。")

if __name__ == "__main__":
    main()
