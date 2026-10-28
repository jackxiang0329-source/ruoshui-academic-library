# GitHub Actions 运行环境故障合订

> 本文件为历史质检与工程资料的**原文合订归档**，按下列原文件顺序保存全部内容。每节均标明原始文件名；原文件独立版本仍可由 Git 历史恢复。各项状态仍以记录当时的检查范围为准，**不表示整书数学、XeLaTeX 或 PDF 终审通过**。


---

## ci-diagnostics

<!-- source: ci-diagnostics.md -->

# 《数学小品》GitHub Actions 构建阻塞：可复现诊断

日期：2026-10-24。仓库：`jackxiang0329-source/math_tran`，默认分支 `main`。本文件只记录**服务器真实反馈**，不把未运行的单测或XeLaTeX任务称为失败于内容错误。

## 目前可独立确认的异常

仓库的两条工作流：

- `.github/workflows/book-catalog.yml`：`Check book catalog`，第一作业名 `catalog`；
- `.github/workflows/build-pdf.yml`：`Build changed math books`，第一作业名 `discover`，后续 `build` 因依赖失败而跳过。

近期多次作业即使是两种不同的工作流，也都在**尚未执行第一个GitHub Actions步骤**时直接结束为 `failure`。Github作业详情返回空步骤，下载日志立即出现 `404 BlobNotFound`。这与`actions/checkout`失败后产生可读日志、Python单测断言失败、编译错误等普通工作流错误不同。

### 实际操作复测（不可把“重试API成功”写成“工作流通过”）

1. 原始书目工作流：[run 40061557438](https://github.com/jackxiang0329-source/math_tran/actions/runs/40061557438)，首次作业 `catalog` ID：`120775973109`，报告 `failure`，缺失正常步骤。
2. **实际请求了针对该失败作业的单作业重试**；GitHub 返回 `success: true`，这仅表示GitHub接受重试操作，不表示任何脚本已执行成功。
3. 查询同一工作流，`run_attempt=2`，重试后仍报告 `completed/failure`。
4. 第二次作业 `catalog` ID：`120776094948`；获取作业步骤返回 `steps: []`。从日志端点下载得到 HTTP 404、Azure Blob 代码 `BlobNotFound`，服务端时间为 `2026-10-24T04:15:19Z`。
5. 其他 `Build changed math books` 的 `discover` 作业也有同样的`steps: []`现象，`build` 未能进入编译。

**严格结论：** 证据支持“作业在仓库代码检出/单元测试之前就失败”。因此本次不能凭CI红色标记断言`books/catalog.json`错了、数学回归不通过或XeLaTeX代码存在致命错误。**准确的运行器调度、账户配额或平台内部日志故障根因尚未得到GitHub后台证实。**

## 本书侧已经可以真实运行的本地检查

- `qa/verify_124_188_219.py`：先前已做局部数学回归。
- `qa/verify_221_222.py`：2026-10-24在本地Python标准库环境运行通过，核查梯度下降与一致有界原理的关键数值/有理数恒等式。
- 本轮临时片段于本地实跑两轮XeLaTeX，Noto Serif CJK SC＋DejaVu Serif，PDF为A4 1页，无Overfull/Underfull/缺字日志。**这不是使用全部66份实际章节文件、官方ElegantBook工程进行的整书复编。**
- 远端 `main.tex` 中的所有直接章节 `\input` 所指目标经GitHub读取存在；本轮新增221与222两份完整原解答均已由对应题号输入；主要公式编号与TeX环境静态检查正常。
- `books/catalog.json` 和 `CATALOG.md` 同步修改后需要最终生成器实际校验；CI因前置无步骤失败并未执行这项验证。

## 需要仓库维护者/账户权限的下一步

1. 在 GitHub 仓库 **Actions** 界面打开上面失败的 run，检查页面是否有与runner分配、订阅、使用量、账户验证相关的警告或注释。
2. 检查仓库 **Settings → Actions → General**，确认 Actions 被允许、GitHub-hosted runners可用；再检查账户/组织 **Billing and licensing / Actions usage and spending**，确认私有仓库可用额度和支出限额并未阻止新runner。上述账户信息不能从目前的仓库内容API确认，不应自行认定已耗尽。
3. 若条件均正常，向 **GitHub Support** 提供 run ID `40061557438`、重试job ID `120776094948`、`steps: []` 和日志端点 `404 BlobNotFound`，请求查看作业调度/运行器分配阶段后台记录。
4. 平台侧恢复后，只重跑书目检查及**定向`mathematical-tapas-zh`**构建，执行两个数学回归、三轮XeLaTeX、页面图文视觉检查和独立复编。未有真实产物前，Q5/Q6继续标“阻塞”。

**禁止的权宜手段：**修改CI显示`continue-on-error`、禁用数学测试、捏造成功日志、跳过数据覆盖检查；这些操作并不能修复作业启动前失败。

## 2026-10-24 本轮新增源码后的最新 Actions 故障证据

本轮确实更改了 .github/workflows/build-pdf.yml：加入210—212题标准库数学检查、修复205题脚本被重复调用，并为mathematical-tapas-zh新增Noto CJK字体安装条件。但更新后GitHub仍然未启动工作流任何实际步骤：

- 书目检查 run 40081006522（https://github.com/jackxiang0329-source/math_tran/actions/runs/40081006522），失败job catalog ID 120834384887，获取步骤的服务器响应是 steps=[]。
- 书籍构建 run 40081001514（https://github.com/jackxiang0329-source/math_tran/actions/runs/40081001514），失败job discover ID 120834370520，服务器同样返回 steps=[]；下游build因前置作业失败而 skipped。

因此数学Python测试、新安装的字体、XeLaTeX源码甚至actions/checkout都尚未被服务器运行。这是**明确的作业启动前阻塞**，不能据此推断某份LaTeX或QA Python实际运行失败。排障建议仍是检查GitHub私有仓库Actions权限、账单用量和GitHub-hosted runner初始化日志；若继续无步骤失败，向GitHub支持提供上述run和job ID。用户目前无需重复执行同样失败的普通CI重试。

**本地可复验的替代证据**：本轮 qa/verify_210_212.py 通过、SymPy符号求导完成、qa/smoke_210_212.tex双遍XeLaTeX生成1页A4；都仅是局部数学/排版检查，不替代整书 ElegantBook 终验收。


## 2026-10-24 213—218题更新后的动作运行器仍未启动

在本轮213—218题源文、数学回归与目录更新后，仓库还有其他书籍的并发提交。取当前最新完成的两次Actions运行检查：
- Check book catalog：run 40082906520，失败job ID 120839935258。通过GitHub接口读取作业步骤得到空数组（0步）；状态failure。
- Build changed math books：run 40082906493，失败job discover ID 120839935065，步骤也为0；build因上游失败而跳过。

两次运行都**尚未执行actions/checkout**，因此无法认定新增213—218或218分段对合Python脚本已在远端成功或失败，更无法认定主稿XeLaTeX出错。下一步排障应集中于该私有仓库Actions runner启动、权限和账单配额；若持续无步骤失败，可带run/job ID联系GitHub支持。本地两份数学脚本、关键公式单页A4排版确实运行通过，但完整书籍Q5/Q6仍未验收。


---

## actions-prestart-investigation-2026-10-24

<!-- source: qa/actions-prestart-investigation-2026-10-24.md -->

# GitHub Actions 运行器启动前失败排查报告（2026-10-24）

## 已确认的故障位置

根据 GitHub REST API 实际记录，本仓库当前的 Actions 故障发生在作业的任何步骤运行之前，不能误报为数学测试、XeLaTeX或目录脚本执行失败。

- [构建 run 40104700169](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104700169)：discover 作业120903859524失败，runner_id=0，runner_name为空，steps=[]，约2秒即结束。后续 build 作业被跳过。
- [目录 run 40104706136](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104706136)：catalog 作业120903876385失败，runner_id=0、steps=[]，约2秒结束。
- 独立核对最近各5次 build 与 catalog，均为同类无Runner、零步骤故障。
- check-run接口显示失败的catalog作业包含2条Annotations，但当前connector禁止访问该annotations子接口。因此平台具体报错尚未取得，不能擅自断言是额度、支付还是运行器策略。
- 对照[2026-10-22成功的目录检查 run 39777045904](https://github.com/jackxiang0329-source/math_tran/actions/runs/39777045904)：当时runner_id=1000001323，有6步实际执行，并成功完成。
- 在GitHub最近100条Actions运行中均观察到failure；2026-10-22早期运行中存在成功任务。账户/仓库配置问题仍待平台界面确认。

## 源码侧实际排查

1. 变更选择器 scripts/select_changed_books.py 把本书qa下的Python文件识别为构建相关输入。
2. 图书目录包含9个已登记工程；REST目录清单与books/catalog.json的9个ID完全一致，所有项目的main.tex、README和已登记进度/质量路径存在。
3. 依据scripts/update_book_catalog.py的渲染规则，独立逐字符复算CATALOG.md：期待与实际均为11037字符且完全相等。因此当前源码没有证据支持“目录生成文件过期”这一解释。
4. 本地容器能执行第317题及第318—319题独立数学计算，但不能等同GitHub上的运行成功。
5. 构建及目录工作流的paths过滤器已修订：排除纯书籍Markdown报告更新所造成的无意义构建，仍保留TeX、测试、图形、数据、目录及新书README的必要触发。该优化无法单独解决Runner未启动。

## 后续实际处置条件

仓库管理员须打开：
- [discover失败作业](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104700169/job/120903859524)
- [catalog失败作业](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104706136/job/120903876385)

查看GitHub注解的完整错误文案，并检查 Settings → Actions → General 的运行策略以及 Billing & licensing 中Actions额度和消费限制是否存在阻断。这些只是应检查的方向，不是本报告已证实的根因。

恢复后须观察到实际分配Runner、非零执行步骤和各作业最终通过，再据实核验数学回归、XeLaTeX三轮及PDF成品。尚未取得前一律标为未验收。
