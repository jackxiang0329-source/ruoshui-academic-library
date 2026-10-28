#!/usr/bin/env python3
"""Structural publication QA for Slinko second-edition Chinese bilingual index.

The English source's four index pages use ORIGINAL print pagination 1–364.
This Chinese edition must not misrepresent those references as translated PDF
page numbers. The index is deliberately subject-grouped and each group links
to the translated chapter start (not to a falsely inferred exact page).
"""
from pathlib import Path
from merged_tex import from_chapters
import re

BOOK = Path(__file__).resolve().parents[1]
CHAPTERS = BOOK / "chapters"
PARTS = (
    "number", "crypto", "group_curve", "field_poly", "sharing",
    "code", "fingerprint", "compression", "appendix"
)
HEADINGS = (
    "整数、数论与算法",
    "密码学与信息安全",
    "群论、置换与椭圆曲线",
    "域、向量空间与多项式",
    "多项式与有限域运算",
    "秘密共享与门限密码学",
    "编码理论与纠错码",
    "数字指纹与防串通编码",
    "压缩、信息与前缀编码",
    "附录中的计算工具与交叉索引",
    "附录 B：辅助定理与算法",
)
KEY_ENGLISH = (
    "Access structure", "Chinese remainder theorem", "Extended Euclidean algorithm",
    "AES", "RSA", "Elliptic curve", "Diffie--Hellman", "Square and Multiply",
    "Rabin--Miller", "Shamir", "Minimal annihilating polynomial",
    "Syndrome", "Hadamard", "BCH", "Reed--Solomon",
    "Nearest-neighbour decoding",
    "Fitingof", "Kraft", "Huffman", "Descendant",
    "Frameproof", "Primitive element", "Vandermonde", "Zero divisor",
    "Wilson", "Stirling", "Parity-check", "Lagrange", "Carmichael",
)

def verify():
    master = (CHAPTERS/"index_zh.tex").read_text(encoding="utf-8")
    main = (BOOK/"main.tex").read_text(encoding="utf-8")
    assert r"\usepackage{multicol}" in main
    assert main.index(r"\input{chapters/ch11_references.tex}") < main.index(
        r"\input{chapters/index_zh.tex}")
    assert main.count(r"\input{chapters/index_zh.tex}") == 1
    assert r"\begin{multicols}{2}" in master
    assert r"\end{multicols}" in master
    assert "原著2020年版的印刷页码" in master
    assert "并非中文版页码" in master
    assert r"\hyperlink{chapter.#2}" in master
    assert r"\newcommand{\SIndex}[3]" in master

    grouped = []
    item_count = 0
    groups = 0
    min_page, max_page = 10000, 0
    for part in PARTS:
        name = f"index_zh_{part}.tex"
        assert f"% --- BEGIN ORIGINAL {name} ---" in master
        assert f"% --- END ORIGINAL {name} ---" in master
        assert rf"\input{{chapters/{name}}}" not in master
        text = from_chapters(BOOK, name)
        assert r"\chapter" not in text, name
        depth = 0
        for ch in text:
            depth += (ch == "{") - (ch == "}")
            assert depth >= 0, name
        assert depth == 0, name
        for line in text.splitlines():
            line = line.strip()
            if line.startswith(r"\SGroup{"):
                m = re.fullmatch(r"\\SGroup\{([^{}]+)\}\{(\d+)\}", line)
                assert m, (name,line)
                assert 1 <= int(m.group(2)) <= 10
                assert m.group(1) in HEADINGS
                groups += 1
            elif line.startswith(r"\SIndex{"):
                # All item fields on one source line, with nested TeX allowed
                assert line.endswith("}"), (name,line)
                assert line.count("{") == line.count("}"), (name,line)
                match = re.search(r"\}\{([0-9 ,\-]+)\}$", line)
                assert match, (name,line)
                pages = [int(n) for n in re.findall(r"\d+",match.group(1))]
                assert pages and min(pages)>=1 and max(pages)<=364,(name,line)
                min_page = min(min_page,*pages)
                max_page = max(max_page,*pages)
                item_count += 1
                grouped.append(line)
    assert groups == len(HEADINGS), (groups,len(HEADINGS))
    # After fixing the decoding terminology, the bilingual index has 305 rows.
    assert item_count >= 305, item_count
    text = "\n".join(grouped)
    assert all(token in text for token in KEY_ENGLISH), [
        t for t in KEY_ENGLISH if t not in text]
    assert min_page == 1 and max_page >= 278, (min_page,max_page)
    assert len(set(grouped)) >= 285
    assert "原印" not in text and "中文页" not in text
    print(f"Slinko Chinese bilingual index: {item_count} bilingual rows, "
          f"{groups} linked groups, original print pages {min_page}–{max_page}: passed")

if __name__ == "__main__":
    verify()
