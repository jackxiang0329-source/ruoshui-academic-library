# 质量记录

## V10.0

- 远程基线：`42002a4871bf7928ecfc1108f81308d904b1dd13`，讲义仍为 V8.0。合并本地 V9.0 源码的8个专题、12个例题及21项校验，并在12个未专项深化的小节内新增10个理论框、24个例题、8个辨析框。保留12章82节、12张框架图、原始 ElegantBook 4.7 和水印。新增内容按教材章节独立编写，不是教材原题转录。
- 初次整体构建超时；在隔离目录分轮完成 XeLaTeX -no-pdf、Biber、两轮 XeLaTeX、目录及书签比较、xdvipdfmx、pdfinfo 与 pdftotext，最终169页。末轮日志三处 Underfull hbox，无 Overfull、缺字或编译错误。抽查物理页107、110、111、124、139、141，水印及正文正常；未逐页视觉终审。
- 实际执行 verify_math.py、verify_v8.py、verify_v9.py、verify_v10.py：41+20+21+26=108项符号计算检查通过。新增证明的条件和推理经过编写时人工复核，但符号计算不替代证明审校。历史重复例题尚未系统清理。
- PDF SHA-256: deee41a2466cf4a273582a122bbdb216ba9ccce442fc058dff80756f0f419c12
- PDF Git blob SHA-1: 5a9886dee8e1aad727c5c3a4206b7afc247b8c1b
- GitHub Actions 未执行；全书独立数学终审、教材逐页校勘仍待完成。

## V9.0

- 基线 `3e510520de9d6dc2851178c92fa0aa9966dd4cdd`；新增8个编号小节的6个理论框、12个例题模块、6个辨析框。保留12章82节及12张知识框架图。
- 初次隔离构建超时，分轮执行 XeLaTeX -no-pdf、Biber、两轮 XeLaTeX、目录及书签比较、xdvipdfmx 和全文解析成功。163页。末轮3处 Underfull，无 Overfull、缺字或编译错误。
- 新增21项 SymPy 校验通过，旧61项再次通过；抽查物理页45、100。未完成独立数学终审与教材逐页校勘。
- PDF SHA-256: e3df26f4621c285cd024c991783c15b1cb026f2666d435dafaa875165165f763
- PDF Git blob SHA-1: 2a9f0dce223033911aba389b73e220f6461f9ef9
- GitHub Actions 未运行。

## V8.0

- 基线：`d9c9f978cb24565f864f7403d020d09695a30c89`，本地原稿与主分支 Git blob 核对一致。新增12个编号小节的9个理论框、14个例题模块、9个辨析框；保留12章82节和12张章节框架图。
- 实际执行 `bash build.sh` 成功，目录与书签一致性检查通过；XeLaTeX/Biber/xdvipdfmx 生成162页，Poppler全文解析通过。末轮日志三处 Underfull hbox，无缺字、Overfull、编译错误或其他警告。
- SymPy 新增20项检查通过，既有41项检查也通过。渲染抽查物理页14、113；不等于全书逐页视觉终审。
- 旧稿仍有重复例题，尚未系统清理；全书独立数学审校、教材逐页校勘及 GitHub Actions 编译未完成。
- PDF SHA-256: a7333a5f7b05c1568613e5a23c1a18c2dce1c13c721607c4187010240d0538a8
- PDF Git blob SHA-1: fba31175ad95d6d10fd05221ee211cec25a63178

## V7.0

- 基线：`ca4d38a69735e9d6d0216eb5714c420886acd89e`（V6.0）。29个编号小节内的拓展论证与例题为按教材组织的独立编写内容；修订了原稿全微分误差界表述，检查新增内容的计算、符号和条件，替换部分与原稿重复的例题。没有将教材原题来源或逐页校勘状态虚构为已完成。
- 新增40个例题模块，15个理论框，9个易错辨析框，5张 TikZ 图。原12章82节与12张章节框架图保留。41项 SymPy 符号计算检查实际通过，测试脚本及输出保留；该检查不替代证明与条件的人工审查。
- 初始编译的 PDF 未通过 xref 检查，弃用该产物。隔离目录内运行 XeLaTeX -no-pdf、Biber 及多轮复编译，目录文件和书签文件最终稳定；xdvipdfmx 转换成功。最终 PDF 156页，Poppler 全文提取通过；末轮日志无编译错误、Overfull、缺字、LaTeX/Package Warning，仍有三处 Underfull hbox 行填充提示。
- 渲染抽查物理页11、70、94、106、117、127、142：新增5张图及典型理论框、水印正常显示；未逐页终审。`build.sh` 更新为隔离构建及产物验证后替换，避免中断覆盖有效 PDF（本轮编译流程手工执行；新版脚本需单独执行验证）。
- PDF SHA-256: 46f7d2149875d5be4fd5db688310e3708f6977211f80fc467e6e148e9e923521
- PDF Git blob SHA-1: 69c6a05e2c680e702b2b273968ac8b4b80b80e7d
- GitHub Actions 尚未执行；全书逐页教材校勘、独立数学终审仍待完成。

## V6.0（历史记录）

- 12个深化专题独立编写，新增例题结论进行了手工验算，未完成全书独立审校。
- 本地 XeLaTeX/Biber 多轮成功，142页，Poppler 全文解析成功，三处 Underfull hbox，抽查第18、111页；一次早期复编译因超时中断，重编成功。
- PDF SHA-256: 15eaa62ab8c68478446ba3d4a656778e4fbdbe50c1231d7f4dea7840cefe4044
- PDF Git blob SHA-1: 10eca0b635106c51b3d89d14c486508cb024d1ae
- GitHub Actions 未执行。
