# ABC 猜想的等价形式

ElegantBook 中文讲义，署名及水印沿用“三千弱水杂谈”。目前100个专题、112个编号辅助结论、62个书目键。逻辑分类：1基准、44双向等价判据（含同族及外引）、39条件推论、16其他专题。**本项目不宣称证明 ABC 猜想，尚未出版定稿。**

## 六文件维护结构

| 文件 | 用途 |
| --- | --- |
| [main.tex](main.tex) | 全书正文、封面、前言、目录及证明 |
| [references.bib](references.bib) | 独立 BibLaTeX 书目 |
| README.md | 使用说明、验收状态与历史索引 |
| [build.sh](build.sh) | XeLaTeX/Biber 实际构建、字体、书目和日志检查 |
| [audit.sh](audit.sh) | 全部数学及结构审计的兼容入口 |
| [audit_pdf.py](audit_pdf.py) | 统一审计程序，内嵌原有 Python、GP、章节布局及证明依赖数据；隔离执行，保留原 CI 文件名 |

不再跟踪重复便携稿、分轮审校文档及独立审计模块。历史完整目录保存在[第19批固定提交](https://github.com/jackxiang0329-source/ruoshui-math-notes/tree/4e1dd5bd2e6668cbe13103e9c47b9f3ece3ce52a/projects/abc-conjecture-equivalents/)，可逐文件回查；[历史 README](https://github.com/jackxiang0329-source/ruoshui-math-notes/blob/4e1dd5bd2e6668cbe13103e9c47b9f3ece3ce52a/projects/abc-conjecture-equivalents/README.md)、[历史验收清单](https://github.com/jackxiang0329-source/ruoshui-math-notes/blob/4e1dd5bd2e6668cbe13103e9c47b9f3ece3ce52a/projects/abc-conjecture-equivalents/acceptance-checklist.md)、[历史依赖矩阵](https://github.com/jackxiang0329-source/ruoshui-math-notes/blob/4e1dd5bd2e6668cbe13103e9c47b9f3ece3ce52a/projects/abc-conjecture-equivalents/proof-dependency-matrix.md)。源文件精简不等同删减正文；模板仍复用仓库的 templates/elegantbook。构建及审计生成物不计入6个受版本控制的文件。

## 构建与质检

在本项目目录运行：

```bash
python3 audit_pdf.py --check-bundle
bash audit.sh
bash build.sh --compile-only
python3 audit_pdf.py main.pdf --report build-diagnostics/pdf-preflight.json
python3 audit_pdf.py --portable
```

全量审计需 SymPy 1.14.0、PARI/GP；编译需 XeLaTeX、Biber、latexmk、中文字体及 Poppler；PDF检查需 PyMuPDF 1.26.7。默认 bash build.sh 先执行全量审计再编译。便携源码按需生成至 build-diagnostics/abc-portable.tex，并从当前正文、书目和仓库模板计算 Git blob 指纹。原 CI 入口及 PDF 命令保持兼容。临时模块在项目同级隔离目录展开，退出时清理；日志留在 build-diagnostics。生成的便携稿一致性核对不代表独立验证历史便携稿。

## 第20批：混合高度矩精确负幂区域

在第100专题追加无条件结果：对 s<0,t>0，F(s,t)=∑c^s/R^t 收敛当且仅当 3t>s+2。核心是对 u>2/3 的有限高度截断根基加权和使用最小根基数对及 Euler 乘积引理，得到任意 θ>0 的 O(X^θ) 上界，再作二进高度分层。另用 (1,2^n−1,2^n) 证明正高度幂 t≤s 时无条件发散；合并原计数下界，s≥0 时 t≤max(s,(s+2)/3) 发散，而 ABC 条件下 t>s+2/3 收敛。未声称正幂全部临界区域已解决。保持原专题及书目，不新增未经核验的外部输入。

## 当前验收状态

第19批数学代码对应[工作流48554267812](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48554267812)失败；当前重构后仍需实际完整 Python/PARI、XeLaTeX/Biber、PDF逐页视觉检查与独立专家复核。静态及有限回归不能替代数学证明；历史成功编译的 PDF 不自动适用于当前稿。

## 长篇前言（2026年12月10日）

参照同仓库《黎曼猜想的100个等价形式》的历史分期、核心公式、当代进展与编者寄语结构，将前言扩写为九节，共5800个汉字字符（不含标点、公式与LaTeX命令中的非汉字），从整数加法和乘法结构、费马方程、Mason–Stothers定理、1985年猜想提出、Frey曲线与Szpiro、Belyi与Vojta、有效界与动力系统，到IUT争议、2026年例外集及Pasten新界、12月7日Alpöge公告。对IUT正式发表与争议、Lean命题声明与完整证明严格区分；原始参考文献25个既有书目键，另以正文超链接指向出版社、作者资料和公开说明。未新增文件或书目条目，正文自“记号与阅读约定”起逐字保持不变。源码环境及引文键检查通过；未通过当前版完整编译或人工PDF校样。见[前言提交](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/12edfaeb1db795a092a09d8508ac9870d2d0d4d4)。

## 上传源码后的全书实编译验收（2026年12月10日）

使用用户上传的六文件项目及共享模板实际运行 XeLaTeX/Biber，修复统一审计程序便携源码百分号转义错误、系数三元组段落8.9942pt溢出，并采用Fandol独立简体中文字体避免TTC误选日文字形。完整构建退出码0，175页A4，62条书目实际生成，100个专题书签、635个内部链接、98个外部URI链接通过结构预检；日志0硬错误、0溢出、3项Underfull警告；PDF预检0错误、8项字体ToUnicode警告。实际抽取中文可读、175页均含署名或水印，未发现U+FFFD替换字符。175页缩略图全览及封面、前言抽样放大检查通过，非逐字高倍率终审。全量审计6阶段中便携源码、整数回归、证明依赖、有理映射、局部椭圆曲线5阶段通过；PARI/GP未安装，完整导子交叉验证未执行，故全量审计退出码1。独立专家数学审查仍待完成。当前本地实编译通过不等于远端GitHub Actions恢复。
