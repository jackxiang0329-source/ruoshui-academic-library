# 差分方程双书：编译与交付状态

> 更新：2026-11-21。统一记录 `Elaydi` 与 `Mickens` 两书，历史完整说明可从 [精简前版本](https://github.com/jackxiang0329-source/ruoshui_math_tran/blob/bcba2f47d6ed8b20ab309b7d91cbad7879bafb54/docs/difference-equations-compile-status.md) 查阅。

## 当前正式交付状态

**源码已在 GitHub；两个完整 PDF 曾经在独立 XeLaTeX 沙箱实编通过，但完整 PDF 二进制尚未推送至 GitHub。** 两书均使用独立 `main.tex` + `elegantbook.cls`（ElegantBook 4.7），A4 纵向。

| 书 | 实编页数 | 文件大小 | SHA-256 |
| --- | ---: | ---: | --- |
| Elaydi 第三版 | 270 | 2,049,104 B | `543aa9c7c6b136a8e8846a903b54da75c0e9cf5c9e95f73fea27dc5b30b1ee18` |
| Mickens 第三版 | 325 | 1,797,586 B | `de2a121e4a765e4a6f85cde3eafb5fb20b384f8c6cd429ef06ae1260dfef8024` |

2026-11-21 的编译沙箱使用 `latexmk`、XeLaTeX 和 xdvipdfmx，字体 `TeX Gyre Termes`、`Noto Serif CJK` 已嵌入。逐页检验的 595 页均为 A4（595.28 × 841.89 pt），最终主日志未出现未定义交叉引用；仍有 Elaydi 约 3 处、Mickens 约 5 处 `Overfull` 警告待视觉复核。以上 SHA-256 指向**已验证但当前不在 GitHub 工作树的历史沙箱成品**，不是现成仓库下载文件。

## 源码及数学质检

- Elaydi：109 个递归可达 TeX 文件、61 个原著节名对照、702 个英汉主题索引条目，17 个专名保留“暂译”。
- Mickens：112 个递归可达 TeX 文件、71 个原著节名对照、54 图、9 表的原著目录。
- 两书共 205 个英文书目条目配有中文检索译名；数学回归脚本的 9 组测试已通过。完整原著忠实度与证明正确性**尚未逐页终审**。
- `chapters/06-transform-table.tex`（Elaydi）与 `chapters/03-sturm-liouville.tex`（Mickens）均为**章节内部递归引用的正式译文**，并非孤立冗余，不可删除。

## 唯一编译流程

在仓库根目录运行：

```bash
python3 scripts/verify_difference_books.py
python3 scripts/test_difference_math_batch32.py -v
python3 scripts/build_difference_books.py
```

须预装完整 TeX Live、XeLaTeX、`latexmk`、中文字体、ElegantBook 所需宏包与 `pdfinfo` 或 `pypdf`。脚本生成两书各自的 `builds/full-elegantbook.pdf` 与 `.sha256`；只有在干净 `main` 且确实验收成功时，才可通过 `python3 scripts/build_difference_books.py --push` 提交实际文件。

仓库专用 [Actions 构建工作流](../.github/workflows/build-difference-books.yml) 在两本书编译与验证均通过时自动发布 Artifacts、Releases，并把二进制 PDF 提交工作树。至本记录最新观察，GitHub Actions 仍在作业执行前失败，例如 [第 34 批构建](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44849689772)。具体 Runner 拒绝原因未取得，不应猜测是额度、账单或 TeX 错误。

## 精简与保留原则

- 第 34 批删除两书共 8 个过时的短版 PDF、预览入口及其说明（对应 2 个空目录）；历史见 [清理前 Git 提交](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/d75050e0b5fab3e861ad55b9c4e5962559f7bea6)。
- 第 35 批只合并重复的版本 SHA 台账及过时的构建状态文字；**保留源码、原著页码映射、插图、两书自包含的 ElegantBook 模板、书末参考文献、完整质检档案**。相同模板 Git blob 本已去重，不为省少量工作区空间引入跨书软链接。
- 后续重点：修复 Runner 或用有完整 TeX Live 的环境直接提交真实 PDF；逐页视觉排版、核对数学内容、确认原版书目译名。
