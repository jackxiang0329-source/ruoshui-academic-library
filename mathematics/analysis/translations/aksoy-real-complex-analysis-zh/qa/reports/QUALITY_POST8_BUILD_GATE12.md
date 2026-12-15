# Aksoy 八轮后构建专项 M-12：114份TeX递归预检与XeLaTeX环境冒烟测试

日期：2026-10-25。操作对象：仓库主分支 `jackxiang0329-source/math-book-translations`，目录 `图书翻译/实分析与复分析基础【Aksoy】/`。本阶段聚焦构建门禁 C，而非再次累计原书402页阅读R或泛泛重复数学抽样。

## 1. 本轮新发现的构建证据

- 利用GitHub受权连接读取仓库递归Git树，共720个树项目，其中Aksoy目录有207个条目、**114份TeX源码**（约959,511个UTF-8字节）。分批实际读取全部114份TeX，对每份的显式 `\\input{...}` 目标存在性及本文件内的 `\\begin{...}` / `\\end{...}` 堆栈配对逐项核查，未发现缺失显式输入或明显环境失配。此为静态源码层检查；TeX条件展开、数学定界符与编译级宏错误仍须真实引擎验收。
- 仓库已经存在 `.github/workflows/aksoy-xelatex.yml`，使用GitHub Actions的 `workflow_dispatch` 手动构建。历史Actions记录至少10次失败；随机检查最近两次：运行40097411282及40097294762都显示失败，并且作业`compile`的执行步骤数量为**0**。无法据此判断正文TeX是否成功编译：作业没有给出真实latexmk日志。不得把这类启动/执行前失败当作LaTeX正文错误。
- 本地容器有XeLaTeX 2025-dev、`ctexbook.cls`、数学与TikZ宏包、Noto Serif/Sans CJK和Liberation Serif。对照主稿所需的核心字体、宏包及 `\\ctexset`，使用独立1页示例实运行 `xelatex -interaction=nonstopmode -halt-on-error -file-line-error` 成功（退出码0）；`pdfinfo` 返回A4、一页、29,042字节，并已由`pdftoppm`实际渲染成图片。**该实编译仅是环境冒烟测试，不是整部书源码构建，也不证明114份TeX无语法错误。**
- 当前执行容器尝试访问github.com / api.github.com时DNS解析失败，无法通过git克隆最新整仓并在本机直接三轮完整复编。经授权连接读回GitHub文本是可行的，但不能将这些分批静态回读冒充完整主稿的本地XeLaTeX结果。

## 2. 实际提交的修订

### C12-001 递归源码质量门

新增 `../scripts/qa_post8_build_gate12.js`：Node无第三方依赖的只读预检。功能包括：从目录遍历所有TeX、正确忽略常见输出和git目录、过滤非转义TeX注释、跟踪并核验嵌套`\\input/\\include`依赖、检测输入引用环路、检查TeX环境的局部配对、检查静态`\\includegraphics`文件的存在性并对动态图片路径发出警告，输出可解析JSON、错误时返回非零退出码。独立Node v22.16.0曾在两文件模拟工程运行：有效`\\input`和枚举环境返回`ok:true`；刻意添加不存在的`\\input{missing_chapter}`后真实返回退出码1并报告`missing-input`。上传最终脚本3861字符，UTF-16 FNV-1a校验码`cee986d2`；本地验证版同字符数和校验码。**未在完整114份源码的本地克隆上执行该脚本**，因源码下载受DNS环境限制；114份的GitHub分批静态审查是另一个独立步骤。

### C12-002 GitHub Actions构建链前置预检

更新仓库现有 `.github/workflows/aksoy-xelatex.yml`：Checkout之后且真正运行`xu-cheng/latex-action@v4`之前新增`node qa/scripts/qa_post8_build_gate12.js | tee gate12-preflight.json`。无论编译成功与否，Artifacts路径都收集该JSON，并保留原PDF、log、fls的上传配置。仍保留**仅手动`workflow_dispatch`**，不擅自恢复旧时一提交就触发的高频CI，因为之前作业已在启动阶段多次失败。对更新后的工作流**尚无可用的成功远程运行日志**。

### C12-003 三轮本地构建脚本同步

更新`../../build_aksoy.sh`：在原61个主文件输入的Python检查及三轮XeLaTeX前，若系统有Node，运行新递归预检，并将JSON写入`build/gate12-preflight.json`；若Node缺失则显式提示回退到旧Python主文件检查。保留原脚本对`xelatex`返回码、PDF非空、pdfinfo和排版警告的检查。

## 3. 验收门禁和后续工作

- R：原PDF402/402物理页八轮读取已完成，本轮不计新增页。
- M：前11轮局部数学严格补证已保留；整本剩余数学逐式审定仍开放。
- T：逐句英汉终校开放。
- F：123幅插图最终中文版视觉比对开放。
- G：本轮源码、Actions预检和报告推送GitHub，须回读保存。
- C：**114份TeX静态逐文件依赖/环境初筛通过，核心XeLaTeX字体宏包1页冒烟测试通过；但整书XeLaTeX三轮、PDF分页、数学交叉引用和逐页视觉终验仍未完成。**

当GitHub Actions runner恢复可执行作业步骤后，可以在Actions中手动启动现有`Aksoy Chinese XeLaTeX Quality Gate`，再根据真实`aksoy_main.log`修复编译报错。严禁在尚无真实运行日志时宣称全书已编译成功。
