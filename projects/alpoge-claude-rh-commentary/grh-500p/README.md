# 广义黎曼猜想：约 500 页中文严格证明重构

**工作稿 · 第四批 · 2026-11-23 · GitHub 直接编写。**

此工程和本仓库已有的 [QC17 译注](../README.md)、[100 页证明思路](../compact/README.md) **并行、独立**，不要把它们当作同一份累计稿。

## 本次实际新增

- `main.tex`：中文 XeLaTeX 独立入口，章节计数从第十九章开始
- `chapters/19_local_parameters.tex`：局部 Weil--Deligne 参数、温和诱导与单值算子
- `chapters/20_frobenius_compatibility.tex`：Newton 恒等式、Čebotarev/Brauer--Nesbitt 唯一性及同一 Frobenius
- `chapters/21_satake_global_matching.tex`：Satake、强重数一、全局基变换与 Theta 谱分量
- `chapters/22_dependency_audit.tex`：七项输入、共同量词、上同调长窗与待证明事项
- `STATUS.md`：审查范围与未闭合问题
- `build.sh`：云端或本地可重复运行的 XeLaTeX 脚本
- GitHub Actions：上传后可在 Actions 中手动运行或由相关文件修改触发云端编译

**前 1--18 章的准确 LaTeX 源文件尚未迁入本目录。** 此工程当前独立编译的是第四批，不应把这份 PDF 称为“累计 74 页加第四批”的成品。原先用户对话中的 74 页是另一份稿件的历史进度；待获取准确源码并核对章节后才可合订。

## 编译（云端优先）

GitHub 仓库页面进入 **Actions → GRH 500p XeLaTeX → Run workflow**。运行成功后从本次 workflow 的 **Artifacts** 下载 PDF；不向仓库提交大体积的编译缓存或 PDF。该流程使用 GitHub 托管环境，用户电脑不必生成或保存文件。

同样也可在任意装有 XeLaTeX、latexmk、Noto CJK 字体的环境运行：

`bash build.sh`

输出路径是工程内的 `build/main.pdf`。该命令仅作复现说明，不要求用户本机执行。

## 学术准则

1. 由本文完整证明、正确引用经典定理、依赖前提的条件式、待证明输入四类必须严格区分。
2. 任何「给定局部数据即可构造同一全局对象」或「分别存在七项即可共同成立」都不能无证使用。
3. 目前并**没有**完成 GRH 的人工独立证明。正式论文的终局标准是全部深层输入及其相容性通过逐项复核，而非页数。
4. 只研究 **Dirichlet $L$ 函数的 GRH**，不擅自推广到所有自守 $L$ 函数。

来源：用户提供的 2178 页数学重构稿和 29 页版式样板。正文定位参考原稿第 103、125--147、260--283、314--319、1227 节与文末主链进度。引用经典定理的准确书目页码、原 Lean 文件到论文命题的逐行对应仍须核验。

**本目录创建后不触碰同仓库的原有 QC17 与 compact 历史版本。**
