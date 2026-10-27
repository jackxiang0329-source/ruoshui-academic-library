# 数学译著合库：第一轮 LaTeX 依赖预检（2026-10-26）

> 范围仅限 Draft PR #40 的 consolidation/import-legacy-books-2026-10-26。这里的“已找到文件”是远端文件清单/源码层检查，**不等于 TeX 能成功编译、PDF 可阅读或具备出版许可**。旧仓库与其历史原封不动。

## 远端实际核验

1. 直接从 GitHub 读取了全部14本的 books/<id>/main.tex，每个主文件存在。除 Hernandez–Laszlo 已使用原来的完整主文件外，其余13本采用不改动原始正文的输入适配器；其引用的原始主 TeX 也全部存在。
2. 逐本读取14份原始主入口的实际 TeX 文本（Hernandez–Laszlo 的入口即 main.tex），以非注释行上的显式 input、include、includegraphics、bibliography、addbibresource、logo、cover 等命令检查 GitHub PR 文件路径。找到 **147/147处直接资源引用**，未在这一层发现明确缺失。这不涵盖所有下级章节的进一步依赖、TeX 动态宏、系统宏包或图片渲染。
3. **14/14** 迁入项目保留 .migration-pending，无法通过现有普通图书自动 PDF 发布选择器。
4. 入口使用的类大致分布：12本 elegantbook，1本 ctexbook（Aksoy），1本 article（Zorich）；Polya 的 elegantbook.cls 位于卷册子目录，主入口通过 input@path 配置查找路径，需要实际编译确认运行时解析。
5. Berkovich 的 Berkovich.tex 使用固定 Times New Roman 字体及西里尔字体命令；该字体在普通 GitHub Linux Runner 上不保证安装，**须在独立构建前提供可复现字体方案**。Aksoy 的 ctexbook 设置为170×240 mm而非默认A4，应与出版目标核对后再变更；不能为了形式一致批量改写历史TeX并破坏SHA证据。

## 入口层直接资源引用统计

| 规范图书 ID | 已找到/读取到的直接引用 |
| --- | ---: |
| zorich-analysis-solutions-zh | 0/0 |
| hernandez-laszlo-galois-theory-zh | 51/51 |
| garding-history-of-analysis-zh | 0/0 |
| goldbach-conjecture-essays-zh | 4/4 |
| aksoy-real-complex-analysis-zh | 63/63 |
| analysis-limits-series-integrals-zh | 1/1 |
| polya-problems-and-theorems-analysis-zh | 3/3 |
| biler-analysis-exercises-zh | 3/3 |
| rudin-principles-analysis-zh | 1/1 |
| unsolved-number-theory-problems-zh | 1/1 |
| unsolved-mathematical-problems-zh | 1/1 |
| unsolved-number-theory-geometry-zh | 1/1 |
| furdui-refine-analysis-zh | 2/2 |
| berkovich-math-olympiad-zh | 16/16 |
| **总计** | **147/147** |

## 第二轮：四本工程的全部 TeX 文件扫描

在远端 PR #40 中依据实际文件路径，对以下四本各自的全部已迁入 TeX 文件进行了逐件读取和静态命令检查（不只是主入口），与整合分支文件清单比对：

| 图书工程 | 已读取 TeX | 明确找到的直接静态引用 | 无法解析的动态引用 |
| --- | ---: | ---: | ---: |
| berkovich-math-olympiad-zh | 16/16 | 17/17 | 0 |
| biler-analysis-exercises-zh | 18/18 | 19/19 | 0 |
| goldbach-conjecture-essays-zh | 14/14 | 16/16 | 0 |
| rudin-principles-analysis-zh | 16/16 | 14/14 | 0 |
| **合计** | **64/64** | **66/66** | **0** |

本轮采用文字级命令识别，只覆盖显式 input/include/includegraphics/bibliography/addbibresource/logo/cover 等指令；无法解释条件分支、间接宏、TikZ 图形准确性或字体加载，也没有证明未迁入的历史 PDF/ZIP 是否必要。没有发现缺失的显式引用，并不意味着全书可复现编译。

## 可复用检查已提交

- scripts/audit_legacy_tex_dependencies.py：从14本的 main.tex 递归读取字面量 input/include/subfile 引用文件，扫描图片、参考文献和代码附件引用；支持简单 graphicspath、input@path，并分别记录缺件、动态引用、类、系统宏包及字体提示。
- scripts/test_legacy_tex_dependencies.py：针对递归查找、路径提示、注释、动态名称、缺失图像、发布门禁、目录逃逸等构建回归用例。
- .github/workflows/book-catalog.yml：补充单元测试、带 --strict 的依赖扫描与可下载 JSON 报告 Artifact。流程**只检查，不构建、不发布 PDF**。
- 推荐命令：python3 -m unittest discover -s scripts -p 'test_legacy_tex_dependencies.py'；python3 scripts/audit_legacy_tex_dependencies.py --output legacy-tex-dependency-report.json --strict。

## 不可绕过的剩余验收

- 全量递归扫描尚未从可用 Runner 取得成功记录；动态路径、LaTeX 条件分支、类文件内部引用、字体安装、TeX Live 宏包加载均可能带来后续问题。
- 逐书应先修复真实构建问题，再做数学证明与习题独立检查、术语和中文行文复审、图形对应原书/版权来源审查，以及实际PDF逐页审阅。
- 即使依赖扫描为零缺件，也**不能自动删除 .migration-pending**。PR #40 继续 Draft，14本旧译著的独立出版质量状态保持“待核验”。


## 第三轮：字体检查修复与零步骤CI故障定位

- 修复 `scripts/audit_legacy_tex_dependencies.py` 的 `\\newfontfamily` 参数识别：此前可能将命令名称而非字体家族名登记；新增 `Times New Roman`、`SimSun` 等专有系统字体的Linux可用性提示，提示**不是**编译失败判定。
- 增加自定义纸张规格（例如Aksoy的170×240毫米）的提示，同时保留原设计，不自动修改为A4；新增带数字点号的TeX源文件名匹配、确定性字体报告顺序和相应回归用例。
- 为隔离GitHub Actions运行问题，新增 `.github/workflows/runner-smoke.yml`，其唯一job不检出源码、不使用第三方Action、不接触译稿，只执行Linux和Python版本输出。
- **实测结论**：最小任务运行 [#40337699356](https://github.com/jackxiang0329-source/math_tran/actions/runs/40337699356) 与目录工作流运行 [#40337699334](https://github.com/jackxiang0329-source/math_tran/actions/runs/40337699334) 同时 `failure`，两者job均显示 `steps=null` 和 `logs_url=null`。此前对失败job的一次原生重试也未取得成功证据。
- 已创建 [Issue #41：Actions在任何步骤开始前失败](https://github.com/jackxiang0329-source/math_tran/issues/41)，列出运行编号和仓库设置、Actions权限、账单/Runner分配问题的逐项核验路径。**不能据此声称脚本已经运行通过，也不能将故障确定归因于某项设置**。
- PR #40继续保持 Draft，14本的 `.migration-pending` 门禁不解除，禁止自动发布PDF。

## 第四轮：14本全部TeX文件的独立远端静态普查

本轮从 [Draft PR #40](https://github.com/jackxiang0329-source/math_tran/pull/40) 的实际改动文件列表提取14个规范工程下所有 `.tex` 路径，再用已连接的 GitHub 读取动作**逐份完整读取原文**；按正文非注释行解析直接字面量命令 `input/include/subfile/includegraphics/includepdf/bibliography/addbibresource/logo/cover`，将引用目标与分支文件路径集合对照。这是与 GitHub Actions 独立的**执行过的连接器层校核**，不能代替仓库脚本自身的运行结果。

| 书籍范围 | 已读取TeX | 可识别静态引用 | 文件路径匹配 |
| --- | ---: | ---: | ---: |
| 首批四本：Berkovich、Biler、哥德巴赫、Rudin | 64/64 | 66 | 66 |
| 六本小型工程：Zorich、Gårding、分析专题、三部未解决问题 | 23/23 | 58 | 58 |
| Hernandez–Laszlo 伽罗瓦理论 | 52/52 | 51 | 51 |
| Furdui 数学分析 | 78/78 | 78 | 78 |
| Pólya 数学分析中的问题与定理 | 97/97 | 99 | 99 |
| Aksoy 实分析与复分析 | 118/118 | 117 | 117 |
| **14本合计** | **432/432** | **469** | **469** |

**检查结论：** 在这469处已识别的静态引用中未发现缺失文件路径；没有出现无法从 GitHub 读取的TeX文件。对所有迁入TeX的普查也覆盖了未被 `main.tex` 引用的旁支文件，但它并不确定所有文件都会在一次构建中执行。

**仍不属于验收通过的事项：** 其他宏展开生成的路径、`\graphicspath` 或 `\input@path` 对特殊相对目录的实际TeX解释、`\IfFileExists` 分支语义、类文件和系统包安装、字体授权与存在性、数学图形准确性、整书编译日志、逐页PDF视觉质量、公开发行授权。原仓库独有的18份历史PDF/ZIP依然保留原位置，未因本次路径检查而转移。

**特别说明：** 以上469/469来自读取GitHub文件并比对路径；`scripts/audit_legacy_tex_dependencies.py --strict` 本身目前未能获得GitHub Actions Runner上的成功执行证据。应继续保持两种证据分离，防止将源码静态匹配误报为已完成CI验收。

