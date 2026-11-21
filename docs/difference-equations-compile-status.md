# 两本差分方程译稿：ElegantBook 编译与交付状态（2026-11-21）

## 源码状态

- Elaydi：《差分方程导论》（第三版），`books/elaydi-difference-equations-zh/main.tex`；原书 702 条主题索引现已完成中文标注首轮，最后 17 个生僻人名仍标记“暂译”。
- Mickens：《差分方程：理论、应用与进阶专题》（第三版），`books/mickens-difference-equations-zh/main.tex`；原著图表目录、章节目次、参考书目已入稿。
- 双书共 205 条书末参考文献已附中文题名用于检索。简化版为工作译名；数学正文、原著版面及所有习题答案尚未被独立全量终审。
- 第32批在独立本地 Python 环境运行 `scripts/test_difference_math_batch32.py -v`，**9 组测试全部通过**；测试只覆盖选定公式，并非整书证明完成。

## 完整 PDF 的实际阻塞

截至本记录，新增正式 ElegantBook 完整 PDF **没有成功产生或推送**，不能把第27批 ctexbook 增量预览视作累积书稿。

- GitHub Actions 专用编译工作流第32批最新运行：[44843794841](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44843794841) — `failure`。
- 在前一个提交的运行 [44843592141](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44843592141) 重试了第 2 次；结果仍 `failure`。
- `fetch_workflow_run_jobs` 返回两项 `compile` 作业 `steps=null`（或空步骤）。仓库内其他独立的目录、缩进检查亦在数秒内失败。这与账户/平台级 Runner 尚未启动的表现一致，但**没有拿到 GitHub 拒绝执行的原始注解文字，不能断定确切原因为账单、额度或具体 TeX 错误**。
- `xu-cheng/latex-action@v4` 的 `latexmk_use_xelatex`、`working_directory` 等配置与官方公开使用说明一致；此项不证明真实工作流曾进入容器。

## GitHub 仓库所有者需检查

1. 打开最新 [Actions 失败作业](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44843794841)，检查 Job annotation / `Explain error`，保存原始拒绝执行原因。
2. 若提示支付或预算阻断，核实个人账户 **Settings → Billing & licensing → Actions 使用量、预算或支出限制及支付状态**；勿在未确认原因时盲目修改额度。
3. 若没有计费问题，检查仓库 **Settings → Actions → General** 的运行权限、Runner 可用性；如仍数秒内失败，把运行 URL 提交 GitHub Support。
4. 恢复 Runner 后，在专用工作流中完成两书实际 XeLaTeX 编译、A4 PDF 元数据与 SHA-256 验收，并由工作流将编译结果存为 GitHub Artifacts / Releases。正式版本必须能实际打开 PDF 验证页码、图片、数学公式及目录。
5. 若不依赖 GitHub-hosted Runner，可在有完整 TeX Live 的设备从干净的 `main` 分支运行 `python scripts/build_difference_books.py --push`。该脚本只有在编译并验证两份整书 PDF 后才提交 `builds/full-elegantbook.pdf` 和校验和；不会凭空生成成品。

## 继续质检断点

- Elaydi：索引 17 条标为“暂译”的姓名应按权威中文引用与原著页码复核；参考书目剩余未逐一检查权威题录。
- Mickens：图表需要逐幅与原著核对；参考书目全文需终审。
- 两书：累积 ElegantBook PDF 首次实际编译后，处理真正 TeX 错误、警告和未定义引用，再逐页视觉验收、校勘数学内容、重新发布。

## 第33批：独立环境实编通过（2026-11-21）

本轮使用仓库原版 `elegantbook.cls`，修正了标准 TeX Live 中不存在的 `TeXGyreTermesX-*.otf` 字体文件名，改为 TeX Gyre Termes 正式 OTF 文件名；补齐 TeX Live XeLaTeX、中文字体、`biblatex`、`bbding`、`latexmk`。并修正之前的双语文献检查器对 `\\item` 的转义错误。

经严格执行 `python3 scripts/verify_difference_books.py` 与 `python3 scripts/test_difference_math_batch32.py -v`：

- Elaydi 可追踪 109 个 TeX 输入；Mickens 可追踪 112 个。
- Elaydi 702 条中英对照主题索引；Mickens 54 条图目录、9 条表目录。
- 两书 205 条书末参考文献均有中文检索译名配对。
- 9 组数学公式回归检查通过。

独立 XeLaTeX（latexmk 多遍）**实际成功**输出：

| 书 | 页面 | 页面大小 | 文件字节数 | SHA-256 |
| --- | ---: | --- | ---: | --- |
| Elaydi 第三版 | 270 | A4（595.28 × 841.89 pt） | 2049104 | `543aa9c7c6b136a8e8846a903b54da75c0e9cf5c9e95f73fea27dc5b30b1ee18` |
| Mickens 第三版 | 325 | A4（595.28 × 841.89 pt） | 1797586 | `de2a121e4a765e4a6f85cde3eafb5fb20b384f8c6cd429ef06ae1260dfef8024` |

- 两书均由 xdvipdfmx 产生 PDF 1.7，正文中文与西文字体已嵌入。
- 最终 `main.log` 未出现未定义的交叉引用；Elaydi 仍有 3 处 `Overfull`、Mickens 5 处，需继续逐页视觉验收。
- PDF 已在独立沙箱实际构建并验证。但当时 GitHub Actions Runner 仍在作业步骤开始前失败，**该独立沙箱的 PDF 原始二进制尚未进入 GitHub 仓库**；绝不能把仅有源码或哈希清单冒充为已推送 PDF。
- 此后专用工作流新增 `publish-to-repository` 作业：只有当两书编译都成功时，才把真正生成的二进制 PDF 和 SHA-256 自动提交至 `books/*/builds/full-elegantbook.pdf`。GitHub Actions Runner 恢复后可通过 `workflow_dispatch` 手动启动。该机制不能代替当前的直接交付。

此次编译是出版前的技术构建验证，不代表每张图表与每道习题的数学内容已完成终审。

### 第33批补充：逐页 A4 尺寸与可检索文本验证

- 用 PyPDF 在独立沙箱中遍历 **Elaydi 270 页**、**Mickens 325 页**，**全部 595 页**的 `MediaBox` 均为 **595.28 × 841.89 pt（A4 纵向）**；未发现页面纸型漂移。
- 封面、目录、正文抽查页、最后两页均有可提取文本（例如 Elaydi 1、2、3、26、51、100、269、270 页；Mickens 1、2、3、26、51、100、324、325 页），均非空白图像占位。
- 最终版 `main.log` 中对 `Reference ... undefined` 的检查结果为两书 **0 条**。首轮编译中的交叉引用警告已由后续 latexmk 多遍更新消解，不能混同于最终 PDF。
- Elaydi 最终日志约 3 条 overfull hbox；Mickens 约 5 条 overfull hbox/vbox，尚需逐页视觉排版检查；字体 `TeX Gyre Termes` 和中文 `Noto Serif CJK` 经 `pdffonts` 检查已嵌入。
- 本条属于编译与格式层面的实证校核，不是全书数学证明终审；**完整二进制 PDF 仍未进入 GitHub**，仓库里的哈希用于验真，不等于仓库已有该成品。


## 第34批工作树精简（2026-11-21）

- 仅针对两本差分方程译稿，删除第 27 批临时 `ctexbook` 预览 PDF 与源文件、第 31 批独立书目校阅入口，以及两份仅介绍已删除预览的 `builds/README.md`，共 **8 个过时文件**。所有历史文件可在提交 `d75050e0b5fab3e861ad55b9c4e5962559f7bea6` 中查看和恢复；相关参考文献已经编入正式 `main.tex`。
- Git 工作树中的两处 `books/*difference-equations-zh/builds/` 目录因此自然消失（Git 不追踪空目录）。正式编译脚本 `scripts/build_difference_books.py` 创建目录；GitHub Actions `publish-to-repository` 作业也增加 `mkdir -p` 创建目标目录，不影响未来完整 PDF 发布。
- 两本 `README.md` 合并重复的历史发布链接与每批预览说明，仅保留唯一构建入口、主体结构、译校状态和最新 PDF 验收记录；逐批详录仍在 `progress.md` 与 `quality-check.md`。原始数学正文、插图、封面、ElegantBook 类、术语表和 QA 均保留。
- 发现两份独立但目前未被 `main.tex` 直接引入的章节片段：Elaydi `chapters/06-transform-table.tex` 与 Mickens `chapters/03-sturm-liouville.tex`；两者含实质译文，**保留，不当作冗余删除**。后续专项比对原书章节是否应纳入总稿。
