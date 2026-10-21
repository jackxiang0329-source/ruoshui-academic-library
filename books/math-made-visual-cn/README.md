# Math Made Visual · 数学可视化（中文译稿）

原著 Claudi Alsina、Roger B. Nelsen（MAA，2006）。采用 **A4 / XeLaTeX / ElegantBook 风格**，按八轮增量翻译和质检。

## 进度
- [x] 轮次 1—5：引言、第一部分 20 章
- [x] 轮次 6：第二部分（课堂中的可视化）
- [x] 轮次 7：第三部分（挑战题提示与解答）
- [ ] 轮次 8：参考文献、索引、作者资料、合卷终检

## 源码同步原则
本仓库按书分目录；只提交逐章 `.tex`、模板、提取脚本、编译脚本、质检记录的**增量**，不提交原书 PDF、整书 PDF、历次 ZIP、`.aux` 等生成文件。原书仍受版权保护，保留私人校订用途。

翻译工程此前保存在 ChatGPT 会话产出的第七轮完整源码 ZIP 中。当前此目录仅为 GitHub 项目登记和逐轮同步入口；**尚未包含全部章节和插图文件，不能直接编译**。下载该源码 ZIP 后可运行仓库内 `sync_from_archive.py` 导入，再执行 `xelatex main.tex`。插图文件来自所提供原著 PDF 的矢量裁切，发布时须确认权利。

## 使用
项目目录：`books/math-made-visual-cn/`；正式独立构建需要 `main.tex`、`elegantbook.cls`、`chapters/*.tex`、`figures/*.pdf`。请勿把原书扫描件提交到 Git。

该目录将随最后一轮更新；除非源码与插图齐全，暂不把 CI 编译结果标记为成功。
