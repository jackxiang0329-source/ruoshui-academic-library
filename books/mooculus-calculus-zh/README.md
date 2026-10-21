# MOOCULUS: Calculus — 中文 A4 校订本

此目录保存 2014 年版 **MOOCULUS: Calculus** 的中文 LaTeX 排版工程，采用 **ElegantBook v4.7（字体适配）**。原著 Jim Fowler、Bart Snapp；原书与改编遵守 CC BY-NC-SA 3.0，保留署名、许可与修改历史。

## 进度

- 基线：官方 ElegantBook 适配排版 **144 页 A4**。
- 严格成品质检分六轮，以第一次的 **144 页 PDF 页码**为固定锚点。
- 已完成 **第 1/6 轮：基线页 1–24**。图 1.5 裁切、偶次根极限边界、图号和个别答案方向等已更正；详情见 `第1轮严格质检报告.md`。
- 第 2/6 轮检查基线页 25–48；其余范围 49–72、73–96、97–120、121–144。
- 中文项目此前对照的 2014 年原版有 41 个习题节、612 道编号题；题数一致不等于每道已彻底验证。

## 构建

在目录中执行 `bash build.sh`，或 Windows 双击 `build.bat`。依赖 XeLaTeX、常用 TeX Live 包与可用中文字体；会进行 3 次编译以稳定目录。入口：`main.tex`。

GitHub Actions 每次改动源码自动编译，生成 PDF 作为可下载的 **workflow artifact**；不在 Git 历史中反复提交全书 PDF，以免仓库膨胀。

- `chapters/`：16 章中文正文、答案、勘误、索引。
- `figures/`：可复编所需的原图/重绘图。
- `elegantbook.cls`：基于官方 ElegantBook 的环境字体适配文件；`elegantbook_upstream_original.cls`：未修改的官方类原件。
- `qa_math_round1.py`：首轮独立数学检查（不是所有题的形式证明）。
- `第1轮严格质检报告.md`：检查证据、修订项、质量边界。

## 后续维护约定

一次质检只修改必要章节/插图，不重复提交整本 PDF ZIP；每轮使用独立 Git commit、对应 QA 报告，并由 CI 输出 PDF 构建成品。发现无法确认的问题记录为待核验而非直接改动正确结论。

## 许可

原教材源码：https://github.com/ASCTech/mooculus/tree/master/public/textbook；许可：https://creativecommons.org/licenses/by-nc-sa/3.0/ 。

## 严格质检第 2/6 轮（原版 PDF 第 25—48 页）
- 第 2.3 节：介值定理与振荡函数插图改为可编辑 TikZ，避免图形裁切。
- 第 3.2 节：幂函数求导的定义域与 n=0 特殊情形；第 4 章：费马定理内点条件及端点检查。
- 82 项专项数学检查通过，上一轮检查持续保留。
- 代码化图形：figures/fig2_8_oscillate.tikz.tex、figures/fig2_9_ivt.tikz.tex。直接用 XeLaTeX 即可构建，无需额外生成图片。

## 严格质检第 3/6 轮（原版 PDF 第 49—72 页）
- 第 5—8 章局部范围：链式法则、对数、反三角函数与洛必达法则相关的域条件和端点可导性复核。
- 修复 6.1 节嵌套根式例题零点导数、7.1 节弧度制错误示例，补充多个习题的原始定义域。
- 删除第 8 章图 8.1—8.4 在 PDF 中重复出现的“图 8.x”标题前缀。
- 临时验证工程独立运行 81 项检查、前三轮历史检查回归通过，XeLaTeX 两遍产出稳定 144 页 A4；GitHub Actions 负责远程成品 PDF Artifact。
- 第 3 轮记录见 `第3轮严格质检报告.md`，可运行 `python3 qa_math_round3.py` 检验核心公式子集；下轮继续原版第 73—96 页。

### CI 字体兼容（第3轮）
GitHub Actions 由于缺少 `newtx` 附带的 TeXGyreTermesX 字形，曾出现 fontspec 字体找不到的错误；已把字体适配版 `elegantbook.cls` 的西文主字体设置为 `Liberation Serif`，无衬线字体为 `Liberation Sans`。CI 预装步骤安装 `fonts-liberation`；官方未改动类文件继续保留。本地临时复编 144 页 A4，等待 Actions 重新确认。

### 完整官方模板字体符号依赖（第3轮 CI 修订）
远程 XeLaTeX 在字体适配后继续检测到 `bbding.sty` 缺失；官方 ElegantBook 还引用 `adforn`。GitHub workflow 已增加 `texlive-fonts-extra`，提供这类字体与装饰宏包；官方未改动类文件和数学源码仍保持原状。CI 通过状态应以 GitHub Actions 日志为准。

## 严格质检第 4/6 轮（原始成品 PDF 第 73—96 页）
- 第 8.3、9.2、10.2、10.3 节四幅插图改为可编辑中文 TikZ，去除英文残留；第 9 章图题移除重复旧图号，并校正圆柱半径示意。
- 中值定理应用补充连续性、可导性假设；第 11.2 节欧拉迭代题逐步舍入的正确值为 **2.31**，原书完整精度计算为 **2.30**。
- 可复核脚本：`python3 qa_math_round4.py`；逐项说明：`第4轮严格质检报告.md`。
- 因段落与图形重排，当前合订稿为 **143 页 A4**（原本单独占据一页的第 10.3 节最后一道题已回流）。**第 5、6 轮仍以最初 144 页 PDF 的固定页码为锚点。**
- 所有修改只在 GitHub 保存可编辑源码，PDF 由 GitHub Actions 作为构建 Artifact 提供，不重复提交压缩包或 PDF。
