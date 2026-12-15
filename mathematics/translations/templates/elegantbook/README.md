# 官方 ElegantBook 4.7：中文数学书籍及原创 TikZ 封面

本文件夹使用**官方 ElegantBook 4.7（2026-05-01）**的 `elegantbook.cls`，**不是**用 `ctexbook` 冒充的同名类。类文件仅将 Linux 上不稳定的 `texgyreheros` 西文字体引用改为 `Liberation Sans`（见 `elegantbook.cls` 对应行），其余官方布局及定理定义保留。

## 中文与数学环境

- `main.tex` 明确设定 `lang=cn,chinesefont=nofont,scheme=chinese,device=normal`，采用 A4 / XeLaTeX。
- GitHub Actions 安装 Noto CJK 字体；本地存在 Noto 时使用 **Noto Serif CJK SC / Noto Sans CJK SC**；否则回退到 TeX Live **Fandol** 字体。
- `chapters/01-introduction.tex` 给出真正的中文正文、章节、定理、定义、证明、例题及习题，不能用无中文字的 PDF 冒充中文验收。
- 官方示例使用 `\begin{theorem}{标题}{标签}`，不应擅自重定义 `theorem`、`definition` 等环境，否则将与官方 4.7 冲突。

## 不统一的 TikZ 数学封面

`cover-design.tex` 直接绘制**全矢量**封面，不需要 `cover.jpg`、第三方图片或外链。

- `\newcommand{\CoverSeed}{...}` 指定每本书的专属整数种子；同一本书重复编译保持一致，不同书的颜色纹样及几何位置会变化。
- `\newcommand{\CoverStyle}{auto}` 从四种视觉路线中自动选择一种：`0` 星轨、`1` 晶格、`2` 波纹、`3` 星图。手动设为数字时固定为该设计。
- 四种封面各有不同底色、构图与文字位置，不是单纯换背景颜色。
- 定制 `\BookTitle`、`\BookSubtitle`、`\BookEnglishTitle`、`\BookAuthor` 即可替换封面文字。

## 新建书籍（推荐）

从仓库根目录执行：

```bash
python3 scripts/create_book_from_elegant.py my-book '数学新书' --subtitle '副标题' --english-title 'Mathematics' --author '原著作者'
```

脚本复制真实类文件和全部封面源码，按书籍 ID 稳定生成新的随机种子，不改变已有书籍。新书建档后仍须完善 `books/catalog.json` 并更新 `CATALOG.md`，遵守仓库现有目录质检流程。

## 编译

使用本地 TeX Live（需要支持 `elegantbook.cls` 相关依赖）：

```bash
cd templates/elegantbook
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

GitHub Actions 的 `ElegantBook 4.7 Chinese template and TikZ covers` 工作流会自动生成四种封面 PDF 作为编译回归样例，在 `Actions` 中下载 PDF Artifact。目录和交叉引用需要 XeLaTeX 至少两遍。**现有四本使用自制同名类的书籍尚需逐书迁移**，不能直接替换类文件，因为它们存在自定义定理和配色兼容依赖。

## 官方性与字体差异

原类定义以 `\ProvidesClass{elegantbook}[2026/05/01 v4.7 ElegantBook document class]` 标识，并遵守原版权及 LPPL 许可。原始示例可能使用 Windows 专有字体，Linux/Overleaf 上只能在安装相同且有合法授权的字体及相同 TeX Live 版本后做到逐字形一致。与官方示例保持的是布局逻辑、定理环境和章节样式。
