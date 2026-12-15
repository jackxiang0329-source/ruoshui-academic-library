#!/usr/bin/env python3
"""生成分类总目录；只做文件导航，不判定数学或编译质量。"""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = [
  [
    "中文习题与解题书稿",
    "books",
    {
      "advanced-analysis-1000": "数学分析习题集：中高难度1000例",
      "exercise-drills": "周民强《数学分析习题演练》（三册）",
      "problem-solving-essence": "钱吉林等《数学分析题解精粹》",
      "problem-solving-guide": "林源渠、方企勤《数学分析解题指南》",
      "selected-exercises-solutions": "薛春华、徐森林《数学分析精选习题全解》（上下册）",
      "typical-problems-methods": "裴礼文《数学分析中的典型问题与方法》",
      "calculus-reference-exercises": "高等数学补充练习"
    }
  ],
  [
    "中文教材及待重构原件",
    "books",
    {
      "math-analysis-exercise-collections": "数学分析习题集七册",
      "math-analysis-problem-solving-collections": "数学分析解题六册",
      "tongji-fichtenholz-calculus-collections": "同济高等数学与菲赫金哥尔茨微积分学教程（五册）"
    }
  ],
  [
    "考研与高校真题",
    "exams",
    {
      "graduate-entrance-problems": "考研数学分析与高等代数真题及解析",
      "fudan-calculus-midterm-2026": "复旦大学微积分 A I（2026期中）",
      "pku-thu-calculus": "高校微积分与数学分析试卷",
      "pku-thu-coursework": "高等数学与微积分课程作业"
    }
  ],
  [
    "专题、图谱与竞赛",
    "topics",
    {
      "sequence-limsup-liminf": "数列上下极限",
      "tongji-calculus-tikz": "同济高等数学 TikZ 百图",
      "complex-analysis-tikz": "复变函数 TikZ 百图",
      "open-analysis-and-number-theory": "未解决的数学分析和数论问题",
      "undergraduate-contest": "大学生数学竞赛辅导"
    }
  ],
  [
    "外文译著：分析教材与理论",
    "translations",
    {
      "aksoy-real-complex-analysis-zh": "Aksoy 实分析与复分析基础",
      "rudin-principles-analysis-zh": "Rudin 数学分析原理",
      "garding-history-of-analysis-zh": "Gärding 分析学中的若干问题及其历史",
      "zorich-analysis-solutions-zh": "卓里奇数学分析习题解答",
      "mooculus-calculus-zh": "通俗易懂的高等数学",
      "gourdon-analyse-zh": "Gourdon 数学分析",
      "gourdon-algebre-probabilites-zh": "Gourdon 代数与概率论",
      "balac-sturm-algebre-analyse-zh": "Balac–Sturm 代数与分析",
      "balac-chupin-analyse-algebre-zh": "Balac–Chupin 分析与代数",
      "arnaudies-fraysse-cours-mathematiques-zh": "Arnaudiès–Fraysse 数学教程（四卷）"
    }
  ],
  [
    "外文译著：习题、解题与口试",
    "translations",
    {
      "analysis-limits-series-integrals-zh": "数学分析中的极限、级数、连分数与积分",
      "biler-analysis-exercises-zh": "Biler–Witkowski 数学分析习题集",
      "furdui-refine-analysis-zh": "精进数学分析能力",
      "polya-problems-and-theorems-analysis-zh": "Pólya–Szegő 数学分析中的问题与定理",
      "kaczor-nowak-analysis-problems-zh": "Kaczor–Nowak 数学分析中的问题（三卷）",
      "francinou-gianella-nicolas-oraux-x-ens-zh": "X–ENS 数学口试习题集（五卷）",
      "moisotte-1850-exercices-zh": "Moisotte 1850 道数学口试习题",
      "delaunay-exercices-analyse-zh": "Delaunay 数学分析习题集",
      "franchini-jacquens-agregation-interne-zh": "数学高级教资内部竞考教程",
      "agregation-lecons-oral-zh": "数学高级教资口试专题讲义"
    }
  ],
  [
    "外文原件与工具书（后续重构）",
    "translations",
    {
      "edwards-integral-calculus-zh": "Edwards 积分学专论（两卷）",
      "gradshteyn-ryzhik-integral-tables-zh": "Gradshteyn–Ryzhik 积分学大典及勘误",
      "english-integral-textbooks-01": "积分学英文教材合订01",
      "english-integral-textbooks-02": "积分学英文教材合订02",
      "english-problem-solving-books-01": "英文解题书籍合订01",
      "english-problem-solving-books-02": "英文解题书籍合订02",
      "english-problem-solving-books-03": "解题书籍合订03（混合语言）",
      "english-analysis-textbooks-01": "分析学英文教材合订（六卷）"
    }
  ],
  [
    "讲义（单列）",
    "books",
    {
      "lecture-notes": "谢惠民等《数学分析习题课讲义》（上下册）"
    }
  ]
]
PREFIX = [
  "# 数学分析项目总目录",
  "",
  "[首页](../README.md) · [当前推进与断点](CONTINUE.md) · [维护约定](repository-organization.md) · [编译](build.md)",
  "",
  "按资料性质分类，同一工程只列一次；文件数包含源码、原件、图形及质检记录，不是书册数。主稿存在、PDF存在或迁移标记均不等于数学复审和实际编译验收通过。",
  "",
  "## 分类概览",
  "",
  "| 类别 | 工程数 | 跟踪文件数 |",
  "| --- | ---: | ---: |"
]
FOOTER = [
  "",
  "## 公共资料与仓库维护",
  "",
  "- [PDF 与 ZIP](../resources/README.md) · [共享素材](../books/common/) · [模板](../templates/)",
  "- [编译与运行](build.md) · [质量标准](math-book-quality-standard.md) · [跨项目质检](qa/)",
  "- [续审断点](CONTINUE.md) · [历史目录整理记录](repository-organization.md)",
  ""
]

def render(paths):
    paths = sorted(set(p for p in paths if p))
    projects = {"/".join(p.split("/")[:2]) for p in paths
                if re.match(r"^(books|exams|topics|translations)/[^/]+/.+", p)}
    projects.discard("books/common")
    assigned = [g + "/" + n for _, g, names in CATEGORIES for n in names]
    if len(assigned) != len(set(assigned)) or set(assigned) != projects:
        raise SystemExit("分类待更新：未分类=" + str(sorted(projects-set(assigned)))
                         + "；已失效=" + str(sorted(set(assigned)-projects)))
    stats, sections = [], []
    for title, group, names in CATEGORIES:
        sections += ["", "## " + title, "", "| 项目 | 阅读与源码 | 进度、勘误、质检 | 文件数 |",
                     "| --- | --- | --- | ---: |"]
        count = 0
        for name in sorted(names):
            base = group + "/" + name
            own = [p[len(base)+1:] for p in paths if p.startswith(base+"/")]
            count += len(own)
            def link(path, label):
                return f"[{label}](../{base}/{path})"
            links = [link("README.md", "书目说明")] if "README.md" in own else []
            for p in own:
                if p == "main.tex" or re.fullmatch(r"[^/]+/main\.tex", p) or (
                    name == "graduate-entrance-problems" and p in ("analysis.tex", "algebra.tex")):
                    label = "主稿" if p == "main.tex" else re.sub(r"/main\.tex$", "", p)
                    links.append(link(p, label))
            links += [link(p, "PDF") for p in own if "/" not in p and p.endswith(".pdf")]
            source = sorted({p.split("/")[0] for p in own if "/" in p
                             and re.match(r"^source(?:-|$)", p.split("/")[0])})
            links += [link(s+"/", "原件："+s) for s in source]
            maintain = [link(p, p) for p in ("PROGRESS.md", "progress.md", "ERRATA.md",
                        "quality-check.md", "QC-ACCEPTANCE.md") if p in own]
            if any(p.startswith("qa/") for p in own):
                maintain.append(link("qa/", "质检档案"))
            if ".migration-pending" in own:
                maintain.append("迁移待核")
            sections.append(f"| [{names[name]}](../{base}/) | "
                            + (" · ".join(links) or "工程目录") + " | "
                            + (" · ".join(maintain) or "见书目说明；未独立核验")
                            + f" | {len(own)} |")
        stats.append(f"| {title} | {len(names)} | {count} |")
    return "\n".join(PREFIX + stats + sections + FOOTER)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--tracked-paths", type=Path)
    args = parser.parse_args()
    paths = (json.loads(args.tracked_paths.read_text(encoding="utf-8")) if args.tracked_paths
             else subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").split("\0"))
    output = render(paths)
    dest = ROOT / "docs/CATALOG.md"
    if args.check:
        if dest.read_text(encoding="utf-8") != output:
            raise SystemExit("FAIL: 分类目录过期，请重新生成。")
        print("PASS: 所有工程唯一分类，目录与跟踪文件一致（仅导航检查）。")
    else:
        dest.write_text(output, encoding="utf-8")

if __name__ == "__main__":
    main()
