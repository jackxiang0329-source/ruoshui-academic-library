"""Validate the exercise, family, and hint mappings, and optionally both PDFs."""

import argparse
import csv
import re
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTION = ROOT / "books" / "linear-algebra-1000"
EXERCISE = re.compile(
    r"\\begin\{(bookexercise|supplementexercise)\}\{(\d+)\}"
    r"(?:% (\d\d-\d\d) n=(\d+))?\n(.*?)\n\\end\{\1\}",
    re.DOTALL,
)
PDF_NUMBER = re.compile(r"^[^\S\n]*第[^\S\n]*(\d+)[^\S\n]*题(?:\s|$)", re.MULTILINE)
CHAPTER = re.compile(r"\\topic\{([^{}]+)\}\{(\d+)\}\{(\d+)\}")
GUIDE = re.compile(r"\\guidechapter\{(\d+)\}\{([^{}]+)\}\{([^{}]+)\}")
HINT = re.compile(
    r"^\\guideitem\{([^{}]+)\}\{(证明|计算|构造|反例)\}\{([123])\}\{\n(.+?)\n\}",
    re.MULTILINE | re.DOTALL,
)


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(name):
    with (COLLECTION / "docs" / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))[1:]


def check_sources():
    expected_files = [f"{i:02}.tex" for i in range(1, 21)]
    def load_chapters(name):
        source = (COLLECTION / name).read_text(encoding="utf-8")
        parts = re.split(r"^% SOURCE-CHAPTER (\d\d)\n", source, flags=re.MULTILINE)
        ensure(not parts[0].strip(), f"Unexpected text before first chapter in {name}.")
        ensure(parts[1::2] == [f"{i:02}" for i in range(1, 21)],
               f"Expected exactly chapters 01–20 in {name}.")
        return parts[2::2]
    exercise_sources = load_chapters("exercises.tex")
    guide_sources = load_chapters("solutions.tex")
    contents = (COLLECTION / "contents.tex").read_text(encoding="utf-8")
    all_prompts = set()
    questions = []
    hint_groups = []
    topics = []
    family_rows = []
    times = {"1": "15–25 分钟", "2": "25–40 分钟", "3": "40 分钟以上"}

    for chapter, filename in enumerate(expected_files, start=1):
        source = exercise_sources[chapter - 1]
        guide = guide_sources[chapter - 1]
        heading = CHAPTER.match(source)
        start = 50 * (chapter - 1) + 1
        end = start + 49
        ensure(heading and heading.groups()[1:] == (str(start), str(end)), f"Wrong chapter header in {filename}.")
        title = heading[1]
        guide_heading = GUIDE.match(guide)
        ensure(guide_heading and guide_heading.groups()[:2] == (str(chapter), title), f"Wrong guide header in {filename}.")
        prerequisite = guide_heading[3]
        row = rf"\contentsrow{{{chapter:02}}}{{{title}}}{{{start}–{end}}}{{chap:{chapter}}}"
        ensure(row in contents, f"Missing or incorrect contents row for {filename}.")
        topics.append((title, start, end))
        exercises = EXERCISE.findall(source)
        hints = HINT.findall(guide)
        ensure(len(hints) == 20 and all(hint[3].strip() for hint in hints), f"Expected 20 complete hints in {filename}.")
        ensure([int(ex[1]) for ex in exercises] == list(range(start, end + 1)), f"Incorrect numbering in {filename}.")

        families = defaultdict(list)
        supplemental = []
        for offset, (kind, number, family, parameter, prompt) in enumerate(exercises):
            is_family = offset < 40
            slot = offset % 10 if is_family else offset - 30
            expected_kind = "bookexercise" if is_family else "supplementexercise"
            ensure(kind == expected_kind, f"Incorrect environment for {number}.")
            normalized = " ".join(prompt.split())
            ensure(normalized and normalized not in all_prompts and "@" not in prompt, f"Empty, repeated, or unresolved exercise {number}.")
            all_prompts.add(normalized)
            title_for_item, category, difficulty, _ = hints[slot]
            hint_id = f"{chapter:02}-{slot+1:02}"
            if is_family:
                ensure(family == hint_id and parameter, f"Incorrect family or parameter for {number}.")
                families[family].append((int(number), int(parameter)))
            else:
                ensure(not family and not parameter, f"Unexpected family for supplement {number}.")
                supplemental.append([int(number)])
            questions.append([number, f"{chapter:02}", title_for_item, category, difficulty,
                              times[difficulty], prerequisite, family, parameter, hint_id])

        for i, (family, entries) in enumerate(sorted(families.items())):
            numbers, params = map(list, zip(*entries))
            ensure(len(entries) == 4 and params == list(range(params[0], params[0] + 4)),
                   f"Expected four consecutive, increasing parameters in {family}.")
            hint_groups.append(numbers)
            family_rows.append([family, hints[i][0], ",".join(map(str, numbers)), ",".join(map(str, params))])
        hint_groups.extend(supplemental)

    ensure(questions == read_csv("exercises.csv"), "Question/guide index and the TeX sources disagree.")
    declared = read_csv("families.csv")
    ensure(family_rows == [r[:4] for r in declared] and all(r[4] for r in declared), "Family index and TeX sources disagree.")
    return topics, hint_groups


def extract(pdf):
    text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], encoding="utf-8")
    ensure(not re.search(r"[\x00-\x08\x0b\x0e-\x1f\ufffd]", text),
           f"Control characters or missing Unicode characters in extracted {pdf.name}.")
    log = pdf.with_suffix(".log").read_text(encoding="utf-8")
    ensure(not re.search(r"Missing character:|undefined references|multiply defined|Overfull \\[hv]box", log, re.IGNORECASE),
           f"Unresolved references, missing glyphs, or overfull boxes in {pdf.name}.")
    return text


def check_navigation(pdf_path, extracted, topics):
    import fitz

    with fitz.open(pdf_path) as pdf:
        directory = next(
            (i for i, text in enumerate(extracted.split("\f")) if text.lstrip().startswith("目录")),
            None,
        )
        ensure(directory is not None, f"Missing printed contents in {pdf_path.name}.")
        entries = {title.split("（")[0]: page for _, title, page in pdf.get_toc()}
        links = {link["page"] + 1 for link in pdf[directory].get_links() if link.get("page", -1) >= 0}
        for title, start, end in topics:
            part = f"{start}–{end}"
            row = next((ln for ln in extracted.split("\f")[directory].splitlines() if part in ln), "")
            page = entries.get(title)
            ensure(row and page and page in links, f"Missing contents or bookmark to {title} in {pdf_path.name}.")
            label = pdf[page - 1].get_label()
            ensure(label and row.split()[-1] == label, f"Printed page {row} does not match destination {label}.")
        return len(pdf)


def check_book(pdf, topics):
    text = extract(pdf)
    numbers = PDF_NUMBER.findall(text)
    ensure(list(map(int, numbers)) == list(range(1, 1001)), f"PDF numbering failed ({len(numbers)} labels found).")
    ensure("⪰" in text and "↦" in text and "7→" not in text, "Expected searchable inequality and mapping symbols.")
    ensure(text.count("公众号") == 1, "The imprint should appear exactly once.")
    pages = check_navigation(pdf, text, topics)
    check_index_links(pdf, text)
    return pages


def check_index_links(path, text):
    import fitz

    pages_by_number = {
        int(number): i
        for i, page in enumerate(text.split("\f"))
        for number in PDF_NUMBER.findall(page)
    }
    with fitz.open(path) as pdf:
        start = next((page-1 for _, title, page in pdf.get_toc() if title == "专题与符号索引"), None)
        ensure(start is not None, "Missing topic index bookmark.")
        named = pdf.resolve_names()
        for number, page in pages_by_number.items():
            ensure(named.get(f"bookexercise.{number}", {}).get("page") == page,
                   f"Exercise {number} has no anchor on its printed page.")
        link_count = sum(len(page.get_links()) for page in pdf[start:])
        ensure(link_count >= len(pages_by_number), "Some topic index exercise links are missing.")


def check_guide(pdf, topics, groups):
    text = extract(pdf)
    rows = re.findall(r"题号[^\S\n]*(\d+(?:[^\S\n]+\d+){0,3})[^\S\n]*$", text, re.MULTILINE)
    actual = [list(map(int, row.split())) for row in rows]
    ensure(actual == groups, f"PDF guide mapping failed ({len(actual)} entries found).")
    return check_navigation(pdf, text, topics)



def check_zhang_sources():
    """检查独立教材的题答序列、交叉引用与环境嵌套。"""
    source = (ROOT / "books" / "zhang-challenging-problems" / "main.tex").read_text(encoding="utf-8")
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    expected = [f"{chapter}.{number}" for chapter, count in enumerate((51, 91, 112, 128, 51), 1)
                for number in range(1, count + 1)]
    entries = list(re.finditer(r"\\z(Prob|Ans)\{(\d+\.\d+)\}", source))
    for kind in ("Prob", "Ans"):
        actual = [m[2] for m in entries if m[1] == kind]
        ensure(actual == expected, f"Zhang: {kind} 题号存在缺失、重复或错序。")
    for index, entry in enumerate(entries):
        end = entries[index + 1].start() if index + 1 < len(entries) else len(source)
        body = source[entry.end():end].strip()
        ensure(body and not body.startswith(r"\chapter"), f"Zhang: 空题答 {entry[1]} {entry[2]}")
    refs = re.findall(r"\\zRef\{(\d+\.\d+)\}", source)
    ensure(set(refs) <= set(expected), "Zhang: 存在无法解析的题号引用。")
    ensure(re.search(r"\\documentclass(?:\[[^\]]*\])?\{elegantbook\}", source),
           "Zhang: 未采用 ElegantBook 类。")
    stack = []
    for action, name in re.findall(r"\\(begin|end)\{([^{}]+)\}", source):
        if action == "begin":
            stack.append(name)
        else:
            ensure(stack and stack[-1] == name, f"Zhang: 环境不匹配：{name}")
            stack.pop()
    ensure(not stack, "Zhang: 存在未闭合环境。")
    print(f"Zhang: 433 组题答、{len(refs)} 处显式单题引用、环境配对通过源码检查。")
    return expected


def check_zhang_pdf(path, expected):
    """检查生成物的可检索文本、编译日志、命名锚点和页面跳转。"""
    import fitz
    from collections import Counter

    extracted = extract(path)
    ensure("向量空间" in extracted and "内积空间" in extracted,
           "Zhang: PDF 中文正文检索失败。")
    with fitz.open(path) as pdf:
        named = pdf.resolve_names()
        required = {f"zhang-{kind}-{number}" for kind in ("prob", "ans") for number in expected}
        missing = required - set(named)
        ensure(not missing, f"Zhang: 缺少命名锚点：{sorted(missing)[:10]}")
        pairs = Counter()
        for number in expected:
            p = named[f"zhang-prob-{number}"].get("page", -1)
            a = named[f"zhang-ans-{number}"].get("page", -1)
            ensure(0 <= p < len(pdf) and 0 <= a < len(pdf) and p < a,
                   f"Zhang: 题答锚点页面异常：{number}")
            pairs[(p, a)] += 1
            pairs[(a, p)] += 1
        actual = Counter((i, link["page"]) for i, page in enumerate(pdf)
                         for link in page.get_links()
                         if isinstance(link.get("page"), int) and link["page"] >= 0)
        ensure(all(actual[pair] >= count for pair, count in pairs.items()),
               "Zhang: 题答双向页面链接数量不足。")
        print(f"Zhang: {len(pdf)} 页、866 个题答锚点及页面级双向链接检查通过。")
        print("页面级检查不能替代逐题点击或人工版面验收。")



def audit_all_sources():
    """全库结构及题号审计；不把计数或正则扫描当作数学终审。"""
    from collections import Counter

    books = ROOT / "books"
    entries = sorted(books.glob("*/main.tex"))
    ensure(entries, "没有找到教材主文件")
    flags = re.compile(r"原文待核|待原件核对|题面待核|题面缺失|原题缺失|原页待核|无法恢复|缺原题面")
    issues = []
    for path in entries:
        source = path.read_text(encoding="utf-8")
        if source.count(r"\begin{document}") != 1 or source.count(r"\end{document}") != 1:
            issues.append(f"{path.parent.name}: document 环境数量异常")
        stack = []
        for action, name in re.findall(r"\\(begin|end)\{([^{}]+)\}", source):
            if action == "begin":
                stack.append(name)
            elif not stack or stack.pop() != name:
                issues.append(f"{path.parent.name}: 环境不匹配 {name}")
                break
        if stack:
            issues.append(f"{path.parent.name}: 环境未闭合 {stack[-3:]}")
        if "\ufffd" in source:
            issues.append(f"{path.parent.name}: Unicode 替换字符")
        count = sum(bool(flags.search(line)) for line in source.splitlines())
        print(f"{path.parent.name}: 待核关键词所在行={count}（线索，非问题总数）")

    def numbers(source, pattern):
        return [int(x) for x in re.findall(pattern, source)]

    def exact_sequence(values, end, label):
        missing = sorted(set(range(1, end + 1)) - set(values))
        repeated = sorted(k for k, v in Counter(values).items() if v > 1)
        outside = sorted(set(values) - set(range(1, end + 1)))
        ensure(not (missing or repeated or outside),
               f"{label}: 缺号={missing[:20]}，重号={repeated[:20]}，越界={outside[:20]}")
        ensure(values == list(range(1, end + 1)), f"{label}: 题号顺序异常")

    proof = (books / "linear-algebra-proof-600/main.tex").read_text(encoding="utf-8")
    exact_sequence(numbers(proof, r"\\myproblem\{(\d+)\}"), 646, "六百证明题题号")
    exact_sequence(numbers(proof, r"\\mysolution\{(\d+)\}"), 646, "六百证明题答案")
    reconstructed = re.findall(r"\\myproblem\{(\d+)\}\{[^\n]*原文待核", proof)
    print("六百证明题原文待核编号:", reconstructed)

    pro = (books / "proskuryakov-linear-algebra/main.tex").read_text(encoding="utf-8")
    exact_sequence(numbers(pro, r"\\q\{(\d+)\*?\}"), 1938, "普罗斯库烈柯夫题号")
    answer_ids = []
    for first, last in re.findall(r"\\ans\{(\d+)(?:--(\d+))?\}", pro):
        answer_ids.extend(range(int(first), int(last or first) + 1))
    exact_sequence(answer_ids, 1938, "普罗斯库烈柯夫答案区间展开")

    hu = (books / "hu-liu-theorems-problems-methods/main.tex").read_text(encoding="utf-8")
    ids = re.findall(r"\\qa\{(\d+[ab]?)\}", hu)
    ensure(len(ids) == len(set(ids)), "胡刘教辅题号重复")
    missing = sorted(set(range(1, 801)) - {int(re.match(r"\d+", x)[0]) for x in ids})
    print("胡刘教辅原编号缺号（另有待核占位时仍列出）:", missing)
    print("胡刘教辅细分编号:", [x for x in ids if x.endswith(("a", "b"))])

    check_sources()
    check_zhang_sources()
    md = sorted((books / "li-shangzhi-linear-algebra").glob("*.md"))
    for path in md:
        source = path.read_text(encoding="utf-8")
        ensure("\ufffd" not in source, f"{path.name}: Unicode 替换字符")
        print(f"李尚志 {path.name}: 已读取 {len(source)} 字符；数学逐题验收另计")
    ensure(not issues, "\n".join(issues))
    print(f"结构审计通过：{len(entries)} 个 TeX 主入口，{len(md)} 份 Markdown。")
    print("警告：疑难题、数学推导、来源完整性、正式编译与 PDF 视觉验收均不能由本检查证明通过。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", nargs="?", type=Path)
    parser.add_argument("hints", nargs="?", type=Path)
    parser.add_argument("--zhang", action="store_true", help="检查 Zhang 独立教材")
    parser.add_argument("--zhang-pdf", type=Path, help="另行验收 Zhang 教材的 PDF")
    parser.add_argument("--audit-all", action="store_true", help="全库结构及题号审计")
    args = parser.parse_args()
    if args.audit_all:
        if args.pdf or args.hints or args.zhang or args.zhang_pdf:
            parser.error("--audit-all 不与专项 PDF 参数混用")
        audit_all_sources()
        return
    if args.zhang or args.zhang_pdf:
        if args.pdf or args.hints:
            parser.error("Zhang 独立教材检查不能混用千题册的 PDF 参数")
        expected = check_zhang_sources()
        if args.zhang_pdf:
            check_zhang_pdf(args.zhang_pdf, expected)
        return
    topics, groups = check_sources()
    if args.pdf:
        print(f"Exercise volume: {check_book(args.pdf, topics)} pages.")
    if args.hints:
        print(f"Guide: {check_guide(args.hints, topics, groups)} pages.")
    print("Validated 1,000 exercises, 200 parameter families, 200 supplements, and 400 hint mappings.")


if __name__ == "__main__":
    main()
