#!/usr/bin/env python3
"""出版 PDF 结构预检；不代替人工校样或数学审查。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import fitz


def inspect(pdf, source):
    tex = source.read_text(encoding="utf-8")
    expected = len(re.findall(r"(?m)^\\entry\{\d{3}\}\{", tex))
    if expected == 0:
        raise ValueError("源稿没有专题编号")
    errors, warnings, topics, page_rows = [], [], [], []
    internal, external = 0, 0
    with fitz.open(pdf) as doc:
        total = len(doc)
        if not total or doc.needs_pass:
            raise ValueError("PDF 为空或需要密码")
        names = doc.resolve_names()
        for level, title, page, dest in doc.get_toc(simple=False):
            if not 1 <= page <= total:
                errors.append(f"书签目标无效：{title} -> {page}")
            if level == 2:
                # hyperref 默认书签标题无编号，使用真实的 section.N 命名目标。
                match = re.fullmatch(r"section\.(\d+)", dest.get("nameddest", ""))
                if match:
                    topics.append(int(match.group(1)))
                    if names.get(dest["nameddest"], {}).get("page") != page - 1:
                        errors.append(f"专题书签命名目标不一致：{title}")
        if topics != list(range(1, expected + 1)):
            errors.append(f"专题书签顺序错误：实际{topics}；应为1至{expected}")
        text_parts = []
        for page in doc:
            index = page.number + 1
            plain = page.get_text()
            text_parts.append(plain)
            w, h = page.rect.width, page.rect.height
            if abs(w - 595.28) > 2 or abs(h - 841.89) > 2:
                errors.append(f"第{index}页不是A4：{w:.2f}×{h:.2f}pt")
            if not plain.strip():
                warnings.append(f"第{index}页无可提取文字，须视觉核查")
            for link in page.get_links():
                kind = link.get("kind")
                if kind == fitz.LINK_GOTO:
                    internal += 1
                    if not isinstance(link.get("page"), int) or not 0 <= link["page"] < total:
                        errors.append(f"第{index}页内部链接目标无效：{link}")
                elif kind == fitz.LINK_NAMED:
                    name = link.get("nameddest")
                    target = names.get(name, {}).get("page")
                    if isinstance(target, int) and 0 <= target < total and link.get("page") == target:
                        internal += 1
                    else:
                        errors.append(f"第{index}页存在未解析命名链接：{link}")
                elif kind == fitz.LINK_URI:
                    external += 1
            page_rows.append({"page": index, "text_chars": len(plain.strip())})
        if not internal:
            errors.append("未发现可解析内部链接")
        all_text = re.sub(r"\s+", "", "".join(text_parts))
        for phrase in ("ABC", "三千弱水杂谈", "参考文献"):
            if phrase not in all_text:
                errors.append(f"缺少可提取文本：{phrase}")
    result = subprocess.run(["pdffonts", str(pdf)], check=True, text=True, capture_output=True)
    lines = [line for line in result.stdout.splitlines()[2:] if line.strip()]
    # Poppler 末五列为 emb、sub、uni、对象号、代号；不按可变字体名称切列。
    fonts = []
    for line in lines:
        parts = line.rsplit(maxsplit=5)
        if len(parts) != 6 or parts[1] not in ("yes", "no") or parts[3] not in ("yes", "no"):
            errors.append(f"无法解析字体记录：{line}")
            continue
        fonts.append({"description": parts[0], "embedded": parts[1], "subset": parts[2], "unicode": parts[3]})
        if parts[1] != "yes":
            errors.append(f"字体未嵌入：{parts[0]}")
        if parts[3] != "yes":
            warnings.append(f"字体无ToUnicode映射，需核查实际文本：{parts[0]}")
    if not fonts:
        errors.append("未检测到字体记录")
    return {"scope": "PDF结构预检；不代替逐页视觉与数学审查",
            "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "pages": total, "expected_topics": expected, "topic_bookmarks": len(topics),
            "internal_links": internal, "external_uri_links": external,
            "fonts": fonts, "page_text": page_rows, "warnings": warnings,
            "errors": errors, "status": "fail" if errors else "pass"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--source", type=Path, default=Path(__file__).with_name("main.tex"))
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    data = inspect(args.pdf, args.source)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PDF预检：{data['status']}；{data['pages']}页，{data['topic_bookmarks']}个专题书签，{data['internal_links']}个内部链接；{len(data['errors'])}项错误，{len(data['warnings'])}项待核警告")
    return int(bool(data["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
