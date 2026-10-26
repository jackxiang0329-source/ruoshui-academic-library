# Misiewicz 中文译稿｜出版前交叉引用与 CI 诊断专项 08

记录日期：2026-10-26。仓库：jackxiang0329-source/math_tran，main 分支。此次为六轮复校、六次数学专项二审和预检07之后的**工程质检**，非新的数学原文逐式核验，不得扩大为书稿全部数学证明已终验。

## 1. 按流程先行读取

已从 main 读取 qa/round-1.md 至 round-6.md、
qa/post-round-6-math-01.md 至 math-06.md、
qa/publication-preflight-07.md、
qa/github-actions-build-runbook.md、
quality-check.md、progress.md、main.tex、
chapters/book-index.tex、tools/check_translation.py
以及 .github/workflows/build-misiewicz-probability-zh.yml。
同时通过GitHub Tree取得书内86份TeX，并分批直接读取所有86份，
抽取标签、显式反向引用和引用命令。
本次未声称重新完成英文原著210页PDF的逐页数学对照；
原著数学对照证据见既有分章节报告。

## 2. 静态引用链核对

- main.tex 正文引用包含全部主要章节，上一轮预检已证82个直接输入文件存在且没有重复，86份TeX基本定界符扫描未发现简单配对问题。
- 这次从所有86份TeX中抽取 \label 与
  \ref、\eqref、\pageref、\autoref：
  仅发现两个显式ref族调用，分别为图fig:buffon与图fig:copula-frame；
  两者均有实际的匹配 \label。未发现本次抽取范围内的悬空引用。
- 大量原著定理引用直接在散文中手写“定理6.21”等编号，
  并非LaTeX动态ref；该类跨章编号不能仅靠静态引用检测保证准确。
  进一步抽样验证 ch06-4.tex 定理6.21、
  ch07-2.tex 定理7.12、ch08-3.tex 定理8.16 均为
  手写加粗标题后紧跟label，未调用相应定理计数器的refstepcounter。
  因此这些label的\ref引用值不宜直接作为对应手写定理编号的证据；
  正式出版前应统一成真正的定理环境/书签锚点，或保留人工编号并逐一核对。
- chapters/book-index.tex目前明确标明是“原著印刷页码索引”；
  尚非跟随中文版PDF自动分页生成的MakeIndex动态索引。
  不得称中文版动态页码索引已通过。

## 3. 已落实源码修改

### A. 交叉引用源级静态检查

在 tools/check_translation.py 中添加对显式
ref/eqref/pageref/autoref目标的集合核对，
从现有 \label 列表中查找未定义项，并报告具体键名。
该脚本仍是**静态源码检查**，不验证定理手写编号、
数学内容、排版溢出或真实TeX宏展开。

- 提交 SHA：ede7a9abcdc09f7544f2b8db5a31fef6a4480a65。
- 已从 GitHub main 回读新增代码；
  脚本**仍未获得runner上的实际执行成功日志**。

### B. 升级 GitHub Actions 排障手册

更新 qa/github-actions-build-runbook.md，
加入 check-runs中的注释数量证据、
可直接点击的失败job URL与所有者获取原始错误文字的路径。

- 提交 SHA：3faa9317525238ee21e3fd0bd00d93378709ca77。
- 本轮没有修改任何收费、账户权限或仓库可见性设置。

## 4. CI 最新实证与真实编译结果

通过仓库级 GitHub API 的按commit check-runs 记录，
发现以下**三个独立失败job各含2条检查annotations**：

- Misiewicz build [run 40270636415, job 121402494719](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636415/job/121402494719)
- 图书目录 [run 40270636412, job 121402494692](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636412/job/121402494692)
- 通用书籍发现 [run 40270636428, job 121402494541](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636428/job/121402494541)

三者对应提交SHA
ede7a9abcdc09f7544f2b8db5a31fef6a4480a65，
且均无可确认的runner或实际执行步骤。
旧 Misiewicz [run 40268434036](https://github.com/jackxiang0329-source/math_tran/actions/runs/40268434036)
的build job 121395801242 也有2条annotations。
API返回注释数量和注释URL，但当前接入的GitHub工具对
check-runs/{id}/annotations 资源拒绝访问，
故**尚不能知道注释原文或定位唯一原因**。
由于目录检查也同样无步骤失败，不能断言此类错误由TeX公式造成。

上游 xu-cheng/latex-action v4 的公开 action.yml 与 README
已再次核实：工作流所用 root_file、working_directory、
latexmk_use_xelatex、extra_system_packages、os均为v4实际支持的输入。
这排除了“字段名本身不存在”的猜测，但不能证明依赖、字库、构建成功。

**当前必须维持：XeLaTeX真实编译未验证通过、PDF artifact不存在、逐页视觉验收未完成。**
GitHub触发了运行不等于分配runner，源级静态检查也不等于PDF编译。
此次没有在本地生成交付物。

## 5. 尚待解决的准确阻断

1. **P0**：仓库所有者通过GitHub网页打开上述失败job的Annotations/系统级错误消息，取得两条注释的完整文字。确认根因后才能针对性修复runner、权限或账户限制。不要把可能性写成确定事实。
2. **P0**：同一版本SHA取得真实XeLaTeX success、输出PDF与可读取的编译日志；随后逐页视觉验收公式、图形、目录、字体和断行。
3. **P1**：文字手写的定理编号未全部由动态LaTeX计数器管理，正式出版前需专项交叉核验；英文页码索引尚需转换为中文版动态索引。
4. **P1**：原著第7章例7.4特殊无理旋转缩小目标断言尚待独立数论证明/反例，全书375题未全部独立求解。
5. **P0**：正式公开翻译出版与传播授权未核实；继续限定私人研读用途。

**结论**：完成86份TeX的显式引用目标静态核查，
并把此项能力写入仓库检查脚本；找到三个独立工作流各有2条失败注释的新线索，
更新排障手册。编译与出版排版仍未通过验收。
