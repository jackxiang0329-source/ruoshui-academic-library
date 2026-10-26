# Misiewicz 中文研读译稿｜GitHub Actions 真实构建与排障说明

记录日期：2026-10-26。**本说明不构成 XeLaTeX 已编译成功的证明。**

## 已证实的事实

目标私有仓库：jackxiang0329-source/math_tran；目标分支：main。
工作流：.github/workflows/build-misiewicz-probability-zh.yml。
通过仓库级 Actions REST 查询确实找到该工作流由 main 推送触发的运行。
连接器 fetch_commit_workflow_runs 仅返回 PR 触发记录，不能据其空结果称没有 push 构建。

| 工作流 | 运行ID | 结果 | runner_id | steps |
|---|---|---|---:|---:|
| Misiewicz | [40265896051](https://github.com/jackxiang0329-source/math_tran/actions/runs/40265896051) | failure | 0 | 0 |
| Misiewicz | [40265792211](https://github.com/jackxiang0329-source/math_tran/actions/runs/40265792211) | failure | 0 | 0 |
| 图书目录检查 | [40265792357](https://github.com/jackxiang0329-source/math_tran/actions/runs/40265792357) | failure | 0 | 0 |
| 通用数学书籍构建 | [40265792191](https://github.com/jackxiang0329-source/math_tran/actions/runs/40265792191) | discover failure；build skipped | 0 | 0 |
| Steinerberger译稿 | [40264636419](https://github.com/jackxiang0329-source/math_tran/actions/runs/40264636419) | failure | 0 | 0 |

另例如 run 40263929103 中作业 121382033419 的 runner_id=0、runner_name为空、
steps=[]，作业开始至完成约1秒；实际索取日志返回 BlobNotFound (404)。
这些事实表明没有确认的步骤执行证据，**不能**由此直接判断
是 TeX 源码、账户配额、GitHub Actions 策略还是其他原因。

## 2026-10-26 新增：检查运行中的注释（annotations）

从 GitHub commit check-runs 数据取得了比普通作业列表更具体的线索：
[Misiewicz build #40268434036](https://github.com/jackxiang0329-source/math_tran/actions/runs/40268434036)
对应检查运行 121395801242，其 output.annotations_count 为 2。

提交 ede7a9abcdc09f7544f2b8db5a31fef6a4480a65
触发的三项独立工作流，失败检查均记录了 **2条 annotations**：

- [Misiewicz 构建 / job 121402494719](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636415/job/121402494719)
- [图书目录 / job 121402494692](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636412/job/121402494692)
- [通用书籍发现 / job 121402494541](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636428/job/121402494541)

三者都没有可确认的已执行步骤。注释详情位于 GitHub check-runs
API 的 annotations 子资源，但是当前连接器不允许读取这个端点；
因此只确认注释数量，不能准确描述内容或失败根因。
更不能把这些注释解释为 TeX 语法错误，因为 XeLaTeX 并未实际执行。

**所有者下一步的最短路径：**
打开上述失败job的 GitHub 网页，在顶部 Annotations 或系统错误提示处
阅读并复制完整原文；优先打开 Misiewicz run #40270636415。
取得原文后，按真实错误决定是否需要调整runner、账户策略、
依赖或YAML；如果是账户级人工操作，书稿源码更改不能替代。

## 已更新的工作流

提交 SHA：6685733053134e94fd5eafa0ed0d50515db4065b。

- 保留 main 路径触发与 workflow_dispatch；独立 concurrency group 取消旧预览运行。
- 启动作业后报告实际 runner 的 OS、名称、commit SHA、run ID。
- 静态源码检查与 XeLaTeX 实际构建明确分开。
- XeLaTeX action 真正成功后，检查 main.pdf 的存在、非空大小、PDF头尾及SHA-256，再上传私有预览PDF。
- 即使编译失败也尝试保存 main.log、main.fls、main.fdb_latexmk 等诊断文件。
- **所有新增步骤都要求 job 先得到运行器**；若 steps=[]，它们均没有执行，也无权据此称PDF构建通过。

更新后 run 40265896051 仍为 failure、runner_id=0、steps=0，
因此工作流增强并未修复运行器/账户层面的未明阻断。

## 仓库所有者可在GitHub网页核实的事项

1. **Actions → 失败运行详情**：阅读作业上方的系统级失败横幅或注释；
   将其完整错误文字保存。该提示可能根本不会进入 job step 日志。
2. **Settings → Actions → General**：确认仓库允许所需 GitHub-hosted runners
   及 actions/checkout、actions/upload-artifact、xu-cheng/latex-action 等动作。
3. **Settings → Actions → Runners**：检查运行器状态和可用性。
4. **账户 Settings → Billing / Usage / Budgets**：检查私有仓库 Actions
   额度、使用限制、预算与计费提示。该页面名称随账户计划略有不同。
5. 若另有组织级策略，还应检查组织的 Actions/Runner 设置。

现有证据不能确认原因。不要在未查清前将账户付费/权限/仓库公开设置随意修改。

## 有效的“真实通过”验收标准

当所有者排除运行器阻断后，可以由 GitHub Actions 的
**Run workflow** 选择 main 手动触发一次，
或通过源文件提交自动触发。只在同一 commit SHA 满足以下各项，才记录为实际XeLaTeX构建通过：

1. runner_name非空、checkout/静态检查步骤真实执行；
2. XeLaTeX action 运行并 success，相关日志可核查；
3. 验证 main.pdf 的步骤成功；
4. 总工作流 conclusion=success，私有 misiewicz-probability-zh-preview artifact 可取得且文件可打开。

即使以上条件都满足，仍须按页审查公式、字体、插图、
中文断行、目录、书签、参考文献、索引等，才有资格称
**PDF排版视觉终验通过**。
私有预览不等于取得译著的公开传播/出版授权。

**当前状态**：没有新版成功的 XeLaTeX 日志、可查验PDF和视觉终验；
系统级阻断的具体原因仍不明。最关键的是取得失败运行详情中的GitHub原始诊断消息。
