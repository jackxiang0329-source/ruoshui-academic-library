# 质量记录

## V21.0

- 基线 `20424c48bdce0f3d9e40217e798bbc5227f7118a`，V20.0 正式 PDF 200页、351项整书回归通过，SHA-256 `b197d981d3a3be8f5bc7c1387f89c4bf687406a00dfb1a7abcc3dcb5f0855549`。原始构建 ZIP 内 PDF 哈希一致；200个 A4 页面均可提取文本、160个书签、0个 Unicode 替换字符。实际渲染第193页确认级数速查表与傅里叶系数在同页，V20 附录孤立公式尾页问题已改善。
- 第3章以反正切双边估计、根式三阶相消及四次函数的凹性分析替换3个重复例题，以对数 Lipschitz 估计替换重复训练；明确教材凹凸术语与现代凸分析术语、参数曲率非零速度条件。例题478、附解训练169，净增均为零。保留12章82节、12张知识框架图、ElegantBook 4.7及原水印。
- 针对 V20 第84、111、125页的解答尾页与跨页末句，第5、7章自测与参考解答前增加局部分页空间控制，第8章调整两题解答的段落边界。未改变字号及删除解答；V21 正式模板分页效果尚待核验。
- `verify_v21.py` 本地实际执行12/12 PASS；修订数学片段重新以独立 ctexart/XeLaTeX 编译1页，全文解析通过，实际渲染检查无 Overfull、缺字或编译错误。既有351项及新增12项已在本次整书 CI 全部重跑通过。全书独立数学终审及逐页精细视觉终审尚未完成。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，200页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49775184357。PDF SHA-256：ee9a6d87c93276fee68ba4871be38404c723fadaf4fd724b5486cb044a1f3756。尚未逐页视觉终审或独立数学终审。

## V20.0

- 基线 `7412f2107b46b492746fcf508de878e045e19576`，V19.0 正式 PDF 200页、336项整书回归通过，SHA-256 `317cc00429e9c2ab6f7b0bf80b57ff271ff70ce7cbd50b389f2ac92fa61815fa`。保持12章82节、12张知识框架图、ElegantBook 4.7 与原水印。
- 第1章明确周期 $T>0$ 与定义域平移不变条件；第2章保留原二次隐函数例题，将两处重复题换为指数隐函数和对数隐函数；替换一处重复尖点例题为可单值化的参数奇点，替换重复的莱布尼茨训练。例题模块478、附解训练169，净增均为零。
- 公式附录明确一周期可积及分段光滑这一傅里叶收敛充分条件；针对 V18 第193页傅里叶公式孤立尾页，在无穷级数表前预留阅读空间，不改变正文字号或删除内容。V18 第84、111、125页为章末解答尾页，仍需审校。V20 正式模板分页效果待整书核验。
- `verify_v20.py` 本地实际执行15/15 PASS；修订例题独立 ctexart/XeLaTeX 编译1页，公式附录模拟编译2页，已渲染检查例题页及模拟公式块第2页，日志无 Overfull、缺字或编译错误。既有336项及新增15项已在本次整书 CI 全部重跑通过。全书独立数学终审和逐页精细视觉终审尚未完成。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，200页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49773111868。PDF SHA-256：b197d981d3a3be8f5bc7c1387f89c4bf687406a00dfb1a7abcc3dcb5f0855549。尚未逐页视觉终审或独立数学终审。

## V19.0

- 基线 `1be67b794b4dcb3bbb32fb76187b1b8facfdc118`，V18.0 正式 PDF 200页，317项整书回归通过，SHA-256 `0e044c1cd5d497db09809bd55d0b01375f696be4583367c1bcca40b6a994a5a5`。V18.0 正式200页 PDF 已由 [发布任务](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49770081276) 成功入库，发布提交 `1be67b794b4dcb3bbb32fb76187b1b8facfdc118`，与原始构建产物的 SHA-256 完全一致。V19.0 移除一次性产物复用步骤，保留公共模板链接解析、源码索引与并发发布保护，恢复常规全量编译。
- 第8章补全两球面交集判别（含球心重合情形）与公共圆公式，增加内切边界例题；删除 `advanced/ch08.tex` 中仅改变常数的公垂线例题，保留原正文及非平行直线距离证明，更新辨析框的引用。第12章补全正弦、余弦级数在整个开区间不一致收敛的一致柯西反例。净例题数不变，478个例题模块、169道附解训练；保持12章82节、12张框架图与原模板水印。
- `verify_v19.py` 本地实际运行19/19 PASS（14项符号恒等式、5项数值见证）；日志一致。独立 ctexart 测试载体实际 XeLaTeX 编译1页，无 Overfull、缺字或编译错误。既有317项及新增19项已在本次整书 CI 全部重跑通过。新增证明经复核，尚无全书独立数学终审。
- V18 原始 PDF 已核对200个A4页面、160个书签、200页可提取文本、0个 Unicode 替换字符；第84、111、125、193页为低文本量候选页，实际渲染第125页确认章末解答占页少。删除重复例题后的分页效果未核验，禁止称为已修复；全书逐页精细视觉终审仍未完成。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，200页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49771410216。PDF SHA-256：317cc00429e9c2ab6f7b0bf80b57ff271ff70ce7cbd50b389f2ac92fa61815fa。尚未逐页视觉终审或独立数学终审。

## V18.0

- 基线 `8521a68db188653fc984470013f2fa59a4864a20`（V17.0 正式 PDF 已发布，198页，293项整书回归通过）。保留82节、12张知识框架图、ElegantBook 4.7 及原水印；第5章新增积分型柯西不等式及等号条件、加权常数逼近（1个理论框、2个新例题、1道训练及解答、1个辨析框）。第9章补全 Hessian 判别式为负且 A=0 时的鞍点证明；第12章以矩形脉冲与周期指数函数替换2个重复锯齿波例题，保留原专题锯齿波讲解；明确辛普森公式对次数不超过三的多项式精确。累计478个例题模块、169道训练题。
- `sections/v18.tex` SHA-256：`060f316fbd4cfd0cb2a878be6ee84bb3c2da907cbc51e8486a432234a17bd76a`。独立 ctexart/tcolorbox 测试载体实际 XeLaTeX 编译成功，2页代表性校样，全文解析通过，日志无 Overfull、缺字或编译错误；2页渲染检查。此前版本的源码哈希为相应历史提交的记录，当前修改文件以 SHA256SUMS 为准。不是正式整书验收。
- `verify_v18.py` 实际执行 24/24 PASS；初次符号比较未将 sinh 与指数表达式统一化简，修订后全通过。既有293项及新增24项已在本次整书 CI 全部重跑通过。新增证明和条件经编写复核，尚无独立数学终审。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，200页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49768319785。PDF SHA-256：0e044c1cd5d497db09809bd55d0b01375f696be4583367c1bcca40b6a994a5a5。尚未逐页视觉终审或独立数学终审。

### V18.0 构建后补记

V18.0 实际整书构建已通过（200页，317项计算回归）；因公共 ElegantBook 类迁移为符号链接，旧发布保护跳过入库。[原始构建产物](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49768319785)。公共模板内容 Git 哈希与旧类一致；修正隔离构建的链接解析及 Git 对象索引。仅当所有排版输入及测试脚本与已验证提交一致、PDF 与两份日志 SHA-256 完全匹配时，才允许复用该产物发布。200页原始产物已独立核验页数、160个书签及12张章节框架图。

## V17.0

- 基线 `f68b14100376c20c2643c7467019dbdc6d7f5289`（V16.0 正式 PDF 已发布，195页，264项整书回归通过）。保留82节、12张知识框架图、ElegantBook 4.7 及原水印；在第5、7、10、12章深化专题中新增4组模块，包括4个理论框、8个新例题、4道训练及解答、4个辨析框，另替换第1、2章两个跨专题重复例题。累计476个例题模块及168道训练题。
- `sections/v17.tex` SHA-256：`85c95da837f2242220e1697a6da42fbf23267136cb0842aa8530a6ff9c0f54dc`。独立 ctexart/tcolorbox 测试载体实际 XeLaTeX 编译成功，4页及1页替换例题校样，全文解析通过，日志无 Overfull、缺字或编译错误；5页渲染检查，修正初版孤立小标题。不是正式整书验收。
- `verify_v17.py` 实际执行 29/29 PASS；既有264项及新增29项已在本次整书 CI 全部重跑通过。新增证明和条件经编写复核，尚无独立数学终审。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，198页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49766853356。PDF SHA-256：91ad9ba28ad741b528525fa61ee0909ee8421db90e21f485baa1627d1ca2a824。尚未逐页视觉终审或独立数学终审。

## V16.0

- 基线 `f43f7aa6af2d05fd2b931fef1237bd0175eb0a23`（V15.0 正式 PDF 已发布，189页，238项整书回归通过）。保留82节、12张知识框架图、ElegantBook 4.7 及原水印；在第1、3、5、8、11、12章深化专题中新增6组模块，包括6个理论框、18个例题、12道训练及解答、6个辨析框，累计468个例题模块及164道训练题。
- `sections/v16.tex` SHA-256：`5e49c038e604d19b8e3c0864097db32170407acd9e9fe516a8a41bc0baee8ef1`。独立 ctexart/tcolorbox 测试载体实际 XeLaTeX 编译成功，6页，全文解析通过，日志无 Overfull、缺字或编译错误；全部6页渲染检查。不是正式整书验收。
- `verify_v16.py` 实际执行 26/26 PASS；既有238项及新增26项已在本次整书 CI 全部重跑通过。新增证明和条件经编写复核，尚无独立数学终审。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，195页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49765186425。PDF SHA-256：907d3da08f00cba1b6c43315e37d4de10791777fd49dcffbfecf87c0b17bc266。尚未逐页视觉终审或独立数学终审。

## V15.0

- 基线 `8ac4cf9462ea6fcea7dd642d95bfe30f0cb1fccd`（V14.0 正式 PDF 已发布，184页，204项整书回归通过）。保留82节、12张知识框架图、ElegantBook 4.7 及原水印；在第2、4、6、7、9、10章深化专题中新增6组模块，包括6个理论框、12个例题、12道训练及解答、6个辨析框，累计450个例题模块及152道训练题。
- `sections/v15.tex` SHA-256：`3adc9a7ad0a6db07c94904e48ed88914d0090b213f9310f436a801b789bd99b0`。独立 ctexart/tcolorbox 测试载体实际 XeLaTeX 编译成功，5页，全文解析通过，日志无 Overfull、缺字或编译错误；全部5页渲染检查。不是正式整书验收。
- `verify_v15.py` 实际执行 34/34 PASS；另外直接求解两条隐式曲线并复核一、二阶导数，独立复算旋转体体积。既有204项及新增34项已在本次整书 CI 全部重跑通过。新增证明经编写复核，尚无独立数学终审。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，189页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49764031230。PDF SHA-256：95ac769e394f302d41608b9d0af5202e5def2ebc8bfc30e609f7a12289455661。尚未逐页视觉终审或独立数学终审。

## V14.0

- 基线 `aaffb0015cf69c093f93ba8c73551e4e5c2ada2b`。根据新指令将目标改为200页，保留82节及12张知识框架图、ElegantBook 4.7 和原水印。新增8组综合训练：8个理论框、8个例题、8道训练及解答、1个总辨析框。累计438个例题模块及140道训练题。
- `advanced/v14.tex` SHA-256：`931eec326069f26ba3b9c49f6d00ae4be055b1f731c4e8b6cd1d879b3e2720f7`。独立 ctexart/tcolorbox 测试载体实际 XeLaTeX 编译成功，4页，全文解析通过，日志无 Overfull、缺字或编译错误；抽查第2页。该校样并非正式整书。
- `verify_v14.py` 实际执行 23/23 PASS；既有181项及新增23项已在本次整书 CI 全部重跑通过。符号计算不代替独立证明终审。
- V12.0 整书构建通过（174页，152项回归），因后续源码变更跳过发布；V13.0 构建取消。分别见 https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49593833295 与 https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49595087328 。
- 整书 XeLaTeX/Biber/xdvipdfmx 实际编译通过，184页；目录、书签稳定，全文解析通过。构建：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49762553625。PDF SHA-256：e9869ab42a3f2272e75f914a4605c7659ca340cd3beafd2594f370a3b26555a5。尚未逐页视觉终审或独立数学终审。

## V13.0（源码；整书未复编）

- 基线 `454ba8d76a9ee03cd378dfae194d40013fd135fd`。补齐 02.02、03.02、03.05、03.06、04.05、05.03、08.01、08.02，新增8个深化模块（8个理论框、16个例题、8个辨析框），删除2个重复例题；82节全部专项深化，例题模块累计430。保留12章82节、12张知识框架图、ElegantBook 与水印。
- `sections/v13.tex` SHA-256：`eac03eae4e8518d884528d58f18e8f1c9505a115bd286a940cd47b116e6709b5`。独立 ctexart/tcolorbox 测试载体实际 XeLaTeX 编译成功，7页，全文解析通过，日志无 Overfull、缺字或编译错误，抽查第4页。独立校样不等于 ElegantBook 整书验收。
- `verify_v13.py` 实际执行 29/29 PASS；既有152项本轮未重新执行。推理和条件经编写时复核，未独立终审。
- 本轮保留上一正式 PDF V10.0（169页）及其 BUILD.log，V13.0 全书页数未知。

## V12.0（源码；整书未复编）

- 基线 `040a62897a7da9987485614707353172a7de2bbc`。第1章 01.07–01.09 与第12章 12.01、12.04、12.05、12.08 新增7个深化模块：7个理论框、14个例题、7个辨析框，去除2个重复例题并以完整平坦函数证明替换旧摘要。累计74节、416个例题模块；保留12章82节、12张框架图、ElegantBook 与水印。
- `sections/v12.tex` SHA-256：`af1a8d5ea9fb164e7fd4634533e88c336b27c23111dd16f1ca88b6f4602949ca`。独立 ctexart/tcolorbox 测试载体首次编译发现例题环境边界错误，修正后实际 XeLaTeX 编译成功，7页，全文解析通过，末次日志无 Overfull、缺字或编译错误，抽查第5页排版正常。独立校样不等于 ElegantBook 整书验收。
- `verify_v12.py` 实际执行 22/22 PASS；旧130项已在 V11.0 整书 CI 重跑通过，本轮未重新执行。新增推理与条件经编写时检查，未独立终审。
- V11.0 整书构建成功：170页，产物已上传，发布步骤因并行提交触发保护而跳过。构建记录：https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49591964430。本轮保留上一正式 PDF V10.0（169页）及其 BUILD.log，V12.0 全书页数未知。

## V11.0（源码；整书未复编）

- 基线 `604948255e946bf94bce5d809075d56ac1d32d23`。在 07.01、07.03、07.04、07.07、07.08、07.09 中用6个独立深化模块替换7个旧例题模块，其中6个明显重复；新增6个理论框、12个例题模块、6个辨析框，例题模块净增5。保留12章82节、12张知识框架图、ElegantBook 4.7及原水印。
- 新增源码 SHA-256：`9fd6d6bc89231db9c84b5aa434e01a462d68772675dacef6e349bf105c28280d`。独立 ctexart + tcolorbox 测试载体实际 XeLaTeX 编译成功，6页，PDF 全文解析通过，日志无 Overfull、缺字或编译错误；抽查第一页。测试载体不是正式模板，不能证明整书通过。
- 实际运行 `python verify_v11.py`：22/22 PASS；既有108项未重新执行。证明及条件已在编写时复核，符号计算不代替独立数学终审。
- 正式 PDF 与 BUILD.log 保持 V10.0；169页仍为最近一次已记录的整书页数，本轮整书页数未知。GitHub Actions 整书验收及新 PDF 发布未完成。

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
