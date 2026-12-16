#!/usr/bin/env python3
"""Validate books/catalog.json and regenerate CATALOG.md. Standard library only."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "books" / "catalog.json"
OUTPUT = ROOT / "CATALOG.md"
REQUIRED = ("id", "title_zh", "title_en", "authors", "subject", "summary",
            "status", "qa", "progress_path", "qa_path", "notes")


def validate(data):
    if data.get("schema_version") != 1 or not isinstance(data.get("books"), list):
        raise ValueError("catalog.json must have schema_version=1 and a books array")
    if not isinstance(data.get("last_checked"), str) or not data["last_checked"].strip():
        raise ValueError("last_checked must be a nonempty ISO date string")
    book_root = ROOT / "books"
    ids = set()
    required_text = ("title_zh", "title_en", "subject", "summary", "status", "qa", "notes")
    for b in data["books"]:
        if not isinstance(b, dict):
            raise ValueError("Each book entry must be an object")
        missing = [k for k in REQUIRED if k not in b]
        if missing:
            raise ValueError(f"Missing {missing} in book entry {b.get('id')}")
        book_id = b["id"]
        if (not isinstance(book_id, str) or not book_id
                or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-_" for c in book_id)):
            raise ValueError(f"Invalid stable book-id: {book_id}")
        if book_id in ids:
            raise ValueError(f"Duplicate book-id: {book_id}")
        ids.add(book_id)
        project = book_root / book_id
        if not (project / "main.tex").is_file():
            raise ValueError(f"Book project/main.tex missing: {book_id}")
        if not isinstance(b["authors"], list) or not b["authors"] or any(
            not isinstance(author, str) or not author.strip() for author in b["authors"]
        ):
            raise ValueError(f"Authors missing for {book_id}")
        for field in required_text:
            if not isinstance(b[field], str) or not b[field].strip():
                raise ValueError(f"Missing/empty {field} for {book_id}")
        for path in (f"books/{book_id}/README.md", b["progress_path"], b["qa_path"]):
            if not isinstance(path, str) or not path:
                raise ValueError(f"Invalid path for {book_id}: {path}")
            full_path = (ROOT / path).resolve()
            if not full_path.is_relative_to(project.resolve()) or not full_path.is_file():
                raise ValueError(f"Missing/invalid project link: {path}")
    # Check ALL immediate book directories, not only those already containing main.tex.
    # This catches newly created projects before their TeX entrypoint is added.
    unlisted = sorted(
        p.name for p in book_root.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name not in ids
        and not (p / ".moved-to-math-analysis").is_file()
    )
    if unlisted:
        raise ValueError(f"Book projects missing from index: {', '.join(unlisted)}")


def esc(value):
    return str(value).replace("|", r"\|").replace("\n", " ")


def render(data):
    books = data["books"]
    date = data["last_checked"]
    lines = [
        "# 三千弱水 · 数学译著总目录 / Mathematics Translation Catalog",
        "",
        f"> 最后核对：{date}。本目录列出仍在此仓库维护的图书工程。数学分析译著见[数学分析仓库](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/translations)。表格所列翻译或质检进度来自书籍台账；**未合并 PR 与 main 分支、源码录入与完整数学质检、Release 与最新工作稿，均不可混为一谈**。",
        "",
        f"**当前收录：{len(books)} 本**。按 `Ctrl+F` 可搜索中文书名、英文原名、作者或学科。所有英文项目目录名保持不变，以免影响旧链接与自动构建。",
        "",
        "## 一、图书速查",
        "",
        "| 中文书名（点击进入工程） | 英文原名 | 原著作者 | 领域 | 当前阶段 |",
        "|---|---|---|---|---|",
    ]
    for b in books:
        lines.append(
            f"| [《{esc(b['title_zh'])}》](books/{b['id']}/) | "
            f"*{esc(b['title_en'])}* | {esc('、'.join(b['authors']))} | "
            f"{esc(b['subject'])} | {esc(b['status'])} |"
        )
    lines.extend(["", "## 二、逐书介绍与资源", ""])
    for number, b in enumerate(books, 1):
        year = f"（{b['year']}）" if b.get("year") else ""
        lines.extend([
            f"### {number}. 《{b['title_zh']}》",
            "",
            f"**英文原名：** *{b['title_en']}*{year}  ",
            f"**原著作者：** {'、'.join(b['authors'])}  ",
            f"**学科方向：** {b['subject']}",
            "",
            f"**内容简介：** {b['summary']}",
            "",
            f"**翻译进度：** {b['status']}",
            "",
            f"**质检说明：** {b['qa']}",
            "",
            f"**源文件：** [本书工程](books/{b['id']}/) · [进度台账]({b['progress_path']}) · [质检记录]({b['qa_path']})",
        ])
        if b.get("release_url"):
            lines.append(f"**PDF：** [已发布版本（私有仓库，需有访问权限）]({b['release_url']})")
        else:
            lines.append("**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。")
        if b.get("work_pr"):
            lines.append(f"**尚未合并的续译：** [工作 PR]({b['work_pr']})")
        lines.extend([f"**说明：** {b['notes']}", ""])
    lines.extend([
        "## 三、后续新增图书的维护方法",
        "",
        "1. 每本新书继续使用 `books/<book-id>/`，英文短目录名不必改成中文。保存 `README.md`、`main.tex`、`progress.md` 和 `quality-check.md`。",
        "2. 在 [`books/catalog.json`](books/catalog.json) 的 `books` 数组新增一条记录，填写中文名、英文原名、原著作者、学科、内容简介、进度及可信的文件链接；未核实的出版年、PDF 和 PR 填 `null`，**不要臆测**。",
        "3. 运行 `python3 scripts/update_book_catalog.py` 重新生成本页；运行 `python3 scripts/update_book_catalog.py --check` 检查有无遗漏、重复书目和过期目录。",
        "4. 更新每本书自己的进度台账后，及时同步索引中的 `status`、`qa`；本目录仅为索引，**以对应项目最新 `progress.md`、`quality-check.md` 和 GitHub Actions 为准**。",
        "",
        "**版权提醒：** 这个目录仅索引私有仓库内源码与已授权可访问的构建产物，不表示译稿或原书已经取得对外公开出版、转载或商业使用的许可。",
        "",
    ])
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="Validate catalog and check generated Markdown")
    args = ap.parse_args()
    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
        validate(data)
        content = render(data)
        if args.check:
            if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != content:
                raise ValueError("CATALOG.md is stale; run python3 scripts/update_book_catalog.py")
            print(f"Catalog OK: {len(data['books'])} books")
        else:
            OUTPUT.write_text(content, encoding="utf-8")
            print(f"Updated CATALOG.md: {len(data['books'])} books")
    except (OSError, ValueError, KeyError) as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
