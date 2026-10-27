# 原书插图台账：PDF 物理页 1—22（第 1/6 批）

原书照片、手稿和构造图截至此批均未正式接入主稿；原 PDF 物理第 6 页的无编号数学域塔关系图已通过本次复核发现并重绘为 TikZ，故第一批的 Q3 插图审校状态为**阻塞**。严禁用文字占位当成已经恢复原始图像。若后续使用 TikZ 重绘数学图，必须对照真实原书图的几何关系、标签及尺寸；史料图片须核实署名与授权。

| PDF 物理页 | 图号/内容 | 类型 | 待办 |
|---|---|---|---|
| 6（书名前置页） | 无编号：分圆域 $\Q(\zeta_m)$、$\Q(\zeta_n)$、交域与复合域的包含关系及各相对次数 | 数学域塔图 | **本次通过页面图发现；旧稿误记为空白。** 已在 `frontmatter/publication.tex` 用 TikZ 重绘；仍须 XeLaTeX 实际编译、检查标签位置与原图的视觉一致性（不涉及史料肖像版权） |
| 8（前言 viii） | 图 1：Grothendieck（1928—2014） | 肖像 | Paul R. Halmos / Dolph Briscoe Center 来源及授权 |
| 10（序幕 xi） | 图 2：Galois（1811—1832） | 肖像 | Wikimedia Commons 来源 |
| 11（序幕 xii） | 图 3：伽罗瓦致 Chevalier 的信札摹本 | 手稿 | Iyanaga 1999 / Springer-Tokyo 署名与许可 |
| 17（正文 2） | 图 1.1：乘积、倒数、平方根尺规作图 | 数学作图 | 精确 TikZ 重绘 |
| 18（正文 3） | 图 1.2：高斯肖像 | 肖像 | ETH-Bibliothek 图片来源 |
| 18（正文 3） | 图 1.3：欧拉肖像 | 肖像 | ETH-Bibliothek 图片来源 |
| 19（正文 4） | 图 1.4：正五边形构造 | 数学作图 | 对照原图重绘 TikZ |
| 20（正文 5） | 图 1.5：托勒密肖像 | 肖像 | ETH-Bibliothek 图片来源 |
| 20（正文 5） | 图 1.6：正十七边形构造 | 数学作图 | 核查 Wikimedia/Richmond 图源或精确 TikZ 重绘 |
| 21（正文 6） | 图 1.7：Cardano 肖像 | 肖像 | Wikimedia Commons 来源 |
| 21（正文 6） | 图 1.8：Tartaglia 肖像 | 肖像 | Wikimedia Commons 来源 |

正文引用仅表示原书有相应图；**目前不存在经过验证的中文版图片**。全书第 2—13 章的图像待对应翻译批次逐项建档。


## 第 2/6 批：PDF 物理 23—52 页

- **第 2 章（物理23—37页）**：无正式编号的原书图片；公式、置换和正合序列示意均以 TeX 数学表达式录入。
- **第 3 章（物理38—52页）**：第 3.4 节商的泛性质有两幅三角图。中文源码 `chapters/ch03-a.tex` 已用 TikZ 构造完整因子分解交换图；第一幅不含诱导箭头的示意尚待决定如何保留并对照原图版式。**未进行 XeLaTeX 实际编译和逐图成品比对。**
- **原书图 3.1，印刷第 39 页，PDF 物理第 52 页**：Georg Ferdinand Frobenius（1848—1917）肖像。摄影 Carl Günther；来源 ETH-Bibliothek Zürich, Bildarchiv, Portr 12004，DOI https://doi.org/10.3932/ethz-a-000046508。尚未取得或核实原图复用授权，因此未接入中文版图像；当前译文保留来源题注文本。

Q3：截至第二批，原图/复刻最终验收仍**阻塞**，不能声称图片齐全。


## 第 3/6 批原书插图（PDF物理53—82页，印刷41—70页）

| 原 PDF 物理页 / 印刷页 | 原书图号 | 图像内容与原版署名 | 处理状态 |
|---|---|---|---|
| 58 / 46 | 图4.1 | Charles Hermite（1822—1901）肖像；原印标 Cliché Pirou、Héliog Dujardin、Imp Ch. Whittmann；出自 1905 年 *Correspondance d'Hermite et de Stieltjes*，巴黎 Gauthier-Villars | 源图/许可/版式未复核，未接入 |
| 59 / 47 | 图4.2 | Ferdinand von Lindemann（1852—1935）肖像；原书标 Wikimedia Commons、St Andrews 数学史图片来源 | 未接入，待核署名与许可 |
| 63 / 51 | 图4.3 | David Hilbert（1862—1943）肖像；原书标 ETH-Bibliothek Zürich, Bildarchiv, Dia 326-326 | 未接入，待核授权 |
| 64 / 52 | 图4.4 | Joseph Liouville（1809—1882）肖像；原书标 Wikimedia Commons / Wikipedia，Joseph_Liouville.jpg | 未接入，待核授权 |
| 66 / 54 | 图4.5 | Ernst Steinitz（1871—1928）肖像；原书标 P. Roquette 档案、Mathematisches Forschungsinstitut Oberwolfach | 未接入，待核授权 |
| 73 / 61 | 图5.1 | Joseph Louis Lagrange（1736—1813）肖像；原书标 ETH-Bibliothek Zürich, Bildarchiv, Dia 326-409 | 未接入，待核授权 |

第 4 章其他主要数学表达式为纯公式，无须凭空绘制图像；本批尚无可在真实 PDF 中确认的“所有原图均已通过”结论。六张史料肖像的原始画面与授权条件必须逐项核对。原图若不符合直接嵌入条件，出版稿至少应如实保留来源说明，不得生成冒充原著的肖像。

**Q3结论：第3批涉及的6张原书编号图片均尚未入正式中文排版，阻塞。** 先前第1、2批未完成插图也继续阻塞。


## 第4/6批插图台账（原PDF物理83—123页）

| 原PDF页 | 原著图号 | 内容及署名 | 当前状态 |
|---|---|---|---|
| 89（印刷79） | 图6.1 | Emil Artin (1898—1962)，Konrad Jacobs / Mathematisches Forschungsinstitut Oberwolfach，© Konrad Jacobs | 尚未正式接入；需核实来源、许可与题注 |
| 113（印刷104） | 图9.1 | Niels Henrik Abel (1802—1829)，ETH-Bibliothek Zürich, Bildarchiv, Fel 045631-RE，DOI 10.3932/ethz-a-000161553 | 未接入；待核实复用条件 |
| 118（印刷109） | 图9.2 | Ernst Kummer (1810—1893)，Wikimedia Commons | 未接入；待核实图像署名和许可 |
| 119（印刷110） | 图9.3 | Leopold Kronecker (1823—1891)，Wikimedia Commons | 未接入；待核实许可 |
| 120（印刷111） | 图9.4 | Heinrich Martin Weber (1842—1913)，ETH-Bibliothek Zürich, Bildarchiv, Dia 326-741 | 未接入；待核实授权 |
| 120（印刷111） | 图9.5 | Robert Langlands (1936—)，© Dan Komoda / Institute for Advanced Study | 未接入；版权方授权须另行核实 |
| 107—108（印刷97—98） | 非编号域塔示意 | 分圆域复合/交的包含关系 | 需对照原书页图，TikZ重新绘制与核对 |

第7章无原印人物图。本批仅保存译文和图像来源信息，不以没有验证的图像替代史料。Q3 插图门槛仍阻塞。


## 第5/6批人物插图和图示台账（原PDF物理124—165页）

| PDF物理页 | 图号 | 原书内容与署名 | 当前状态 |
|---|---|---|---|
| 125（印刷116） | 图10.1 | Elwyn Berlekamp (1940—)，摄影 George M. Bergman，© George M. Bergman | 未接入，须核实许可；作者生卒年以原书印刷为准 |
| 134（印刷125） | 图10.2 | Nikolai Grigorievich Chebotarev (1894—1947)，原书标“Author unknown”，Wikimedia Commons | 未接入，待核授权 |
| 136（印刷128） | 图11.1 | Max Zorn (1906—1993)，Paul R. Halmos摄影集 / The Dolph Briscoe Center, University of Texas at Austin | 未接入，待核授权 |
| 145（印刷137） | 图11.2 | Andrew Wiles (1953—)，摄影 C. J. Mozzochi，Wikimedia Commons | 未接入，待核授权 |
| 148（印刷140） | 图11.3 | Igor Shafarevich (1923—2017)，摄影 Konrad Jacobs / Oberwolfach，© MFO | 未接入，待核授权 |
| 148（印刷140） | 图11.4 | Walter Feit (1930—2004)，原书标作者不详，Yale University Mathematics Department | 未接入，待核授权 |
| 148（印刷140） | 图11.5 | John Griggs Thompson (1932—)，摄影 Renate Schmid，Oberwolfach，© MFO | 未接入，待核授权 |
| 150（印刷142） | 图11.6 | Jean-Pierre Serre (1926—)，摄影 Patrick Imbert，Collège de France，© Patrick Imbert / Collège de France | 未接入，待核授权 |

附加图示：第10.5节 (10.5.1) 分解群、剩余域伽罗瓦群与 \(S_n\) 的交换图已在 ch10-b.tex 用TikZ 初步重绘，仍需对照原版PDF图及编译后的版面；第11.2节复合扩张的两个域塔示意图尚未重绘，需保存各域及同构箭头。第12章范围内无原书编号照片。

原PDF未上传Git；上述人物图均无已核实复用许可，不能声明图片已经恢复。Q3 当前**阻塞**。


## 第6/6批书末图表检查及整书封存

原PDF物理166—195页（第13章习题解答）无新的编号肖像或编号几何作图；参考文献196页、索引197—199页也无新增编号插图。本批内容均可作为文本/公式录入；原著书末索引保留了英文印刷页码且已用中文注明该页码的性质。

**全书Q3状态仍为阻塞。** 此前各批已登记但尚未嵌入的原著肖像、手稿、数学作图及域塔关系图不会因全文翻译初稿完成而自动解决。图号、来源/作者及版权信息仍须逐项核验；经授权图片才能入版面，TikZ示意图须与源图及最终PDF视觉比对。

**PDF质量另行核查：**所有新增书末文本尚未真实运行XeLaTeX，无法确认参考文献换行、索引版心溢出、自动目录页码或跨页数学公式的实际观感。

## 第二次六批全书复审 II-2/6（原 PDF 物理 34—66 页）

这里的页界属于第二次逐页复审，不替代上文第一次六轮的旧页界。已对照英文原PDF页面图片核实以下图示：

| PDF物理页 | 内容 | 中文 TeX 核查及许可状态 |
|---|---|---|
| 42、43 | §3.4 商环的两个三角形示意：未加入诱导同态前的 A→B / A→A/I，以及加入唯一诱导同态后的交换图 | `chapters/ch03-a.tex` 此前只含后一个图；本次新增第一个原理图的独立 TikZ 重绘。尚未 XeLaTeX 编译或视觉确认两个三角形尺寸、箭头间距 |
| 52 | 图3.1，Georg Ferdinand Frobenius 肖像，摄影者 Carl Günther，ETH-Bibliothek Zürich Bildarchiv，Portr 12004 | `chapters/ch03-c.tex` 保留准确来源文字，但未接入图像；肖像授权未验证 |
| 58 | 图4.1，Charles Hermite 肖像，原书署名 Cliché Pirou / Dujardin / Wittmann 等 | `chapters/ch04-b.tex` 保留正文引用；未接入肖像，复用授权未完成 |
| 59 | 图4.2，Ferdinand von Lindemann 肖像，原书标注 Wikimedia / St Andrews 来源 | 尚未嵌入，核实具体图片来源和可复用条款 |
| 63 | 图4.3，David Hilbert 肖像，ETH-Bibliothek Zürich Dia 326-326 | 尚未嵌入，核实肖像版权、题注及署名 |
| 64 | 图4.4，Joseph Liouville 肖像，原书标 Wikimedia Commons | 尚未嵌入；原稿在源页边栏配图，中文版版式未验 |
| 66 | 图4.5，Ernst Steinitz 肖像，P. Roquette 档案 / Oberwolfach | 尚未嵌入；历史照片版权与题注授权未确认 |

**II-2 Q3 图片结论**：本段两幅逻辑三角形已有 TikZ 源码，六张原书人物肖像均待授权和排版；不存在真实编译、PDF图像逐页回归。因此此次**不能宣布图片/版权通过**。

## 第二次六批复审 II-3/6：原 PDF 物理第67—99页

2026-10-26 本批逐页查看第67—99页的页面图；出版社章节页装饰标志不计为原著数学图或人物肖像。

| 原PDF物理页（印刷页） | 图号 / 图片 | 本批核验结果、处理及风险 |
|---|---|---|
| 69（57） | 原书无编号的代数闭包唯一性三角交换图 $K_1\xrightarrow{\sigma}K_2\xrightarrow{\tau}K_1$ 与斜线恒等箭头 | 先前中文版 `chapters/ch04-c.tex` 只有 $\tau\circ\sigma=\mathrm{Id}$ 的文字/公式，遗漏整幅图；本次直接核对源图并用 TikZ 重绘。**未进行 XeLaTeX 编译或中文 PDF 视觉校样** |
| 72（61） | 图5.1，Joseph Louis Lagrange 肖像；原著标 Author unknown、ETH-Bibliothek Zürich Bildarchiv Dia 326-409 | 源页与图题已核；未取得复用许可，也未嵌入中文版，不可把正文引用算作图像恢复 |
| 89（79） | 图6.1，Emil Artin 肖像；原著标 © Konrad Jacobs / Mathematisches Forschungsinstitut Oberwolfach | 来源与姓名对应；复用许可没有证明，未嵌入中文版 |

**II-3 插图结论：**本页段已恢复一幅数学证明图的源码，涉及的两张肖像仍受版权/未接入阻塞。数学图也必须通过正式 XeLaTeX 和中文 PDF 逐页视觉比对，不能仅凭静态 TikZ 存在判定排版合格。

## 第二次六批复审 II-4/6：原 PDF 物理第100—132页

本节根据原英文PDF页面图与实际图片对象核对。不能将中文保留图号、肖像文字描述当作已有图像。此批**六幅人物肖像**全部因权限、接入和版式未终验而标记阻塞。

| 物理页（原书印刷页） | 原书图及来源 | 中文源码处理及未完成 |
|---|---|---|
| 107（97） | §8.4无编号五节点分圆域交/复合/扩张次数域塔图 | 以前 ch08-c.tex 只有“待TikZ重绘”占位。本次按源图重新绘制五个域和七条带φ相对次数的连线；仍须实际编译后核查布局。数学图由代码重绘，未嵌入原图。 |
| 113（104） | 图9.1 Niels Henrik Abel肖像；原书署名 unknown / ETH-Bibliothek Zürich Bildarchiv Fel 045631-RE | 尚未纳入中文版；需核验对应图片的授权及译版题注。 |
| 118（109） | 图9.2 Ernst Kummer肖像；原书列有历史肖像 | 尚未纳入中文版，具体图源与复用许可待核。 |
| 119（110） | 图9.3 Leopold Kronecker肖像；原书署名 unknown / Wikimedia Commons | 尚未纳入中文版，需核实确切Commons文件及许可证。 |
| 120（111） | 图9.4 Heinrich Martin Weber肖像；原书署名 unknown / ETH-Bibliothek Zürich Dia 326-741 | 尚未纳入中文版，核实复用许可。 |
| 120（111） | 图9.5 Robert Langlands肖像；原书署名 © Dan Komoda / Institute for Advanced Study | 尚未纳入，有明确第三方版权，未经许可不可搬用。 |
| 125（116） | 图10.1 Elwyn Berlekamp肖像；原书署名 © George M. Bergman | 尚未纳入，有明确第三方版权，未经许可不可搬用。 |
| 130（121） | §10.5.5分解群D、Gal(Pbar,Fp)、Sn的无编号交换图 | ch10-b.tex 已有TikZ源码，映射方向已对照源页；尚未进行XeLaTeX/PDF视觉验收。 |

**II-4/6 图像结论：**两幅数学图中，分圆域塔刚用TikZ恢复、分解群图此前已有代码；六幅人物肖像仍未正式接入、不能认为版权过关。原英文PDF的图片未向GitHub上传。

## 第二次六批复审 II-5/6：原英文PDF物理133—165页（2026-10-26）

逐页浏览33页原始页面（包括原书第11章整段与第12章复习习题），发现**三幅书中数学关系图（物理137页一幅、139页两幅）和七幅人物肖像**。与源文件对应后的状态如下：

| 物理页（印刷页） | 图像、图号与来源 | 中文排版/版权状态 |
|---|---|---|
| 134（125） | 图10.2 Nikolai Chebotarev 肖像；原著写 Author unknown / Wikimedia Commons | 未嵌入中文稿；核实确切图片文件及许可，不能仅凭Commons站名认定授权 |
| 136（128） | 图11.1 Max Zorn 肖像；Paul R. Halmos拍摄，Halmos photograph collection / University of Texas at Austin | 未嵌入；摄影著作权、图片复用许可未终验 |
| 137（129） | 无编号菱形域塔：KL、K、L、k及相应伽罗瓦群标注 | 此前ch11-a.tex仅有“正式版需与原书图示对应”的占位，本次恢复第一幅TikZ域塔；未实际编译或视觉检查 |
| 139（131） | 无编号两幅菱形/群纤维积关系示意图 | ch11-a.tex原来只有段落说明，本次用明确的群限制映射交换图恢复其数学内容；不是原PDF的逐像素复制。原书两幅图的具体视觉布局仍须正式成品比对 |
| 145（137） | 图11.2 Andrew Wiles 肖像；原著署名 C. J. Mozzochi / Wikimedia Commons | 未嵌入；需定位来源文件、许可和题注 |
| 148（140） | 图11.3 Igor Shafarevich；Konrad Jacobs / Oberwolfach，© MFO | 未嵌入；摄影版权阻塞 |
| 148（140） | 图11.4 Walter Feit；作者不详，Yale Mathematics | 未嵌入；授权情况不明 |
| 148（140） | 图11.5 John G. Thompson；Renate Schmid / Oberwolfach，© MFO | 未嵌入；摄影版权阻塞 |
| 150（142） | 图11.6 Jean-Pierre Serre；Patrick Imbert / Collège de France，© Patrick Imbert | 未嵌入；摄影版权阻塞 |

**II-5图像结论：**本页段含七张人物肖像、原书数学关系示意三幅。中文新纳入两处TikZ构图（域塔以及等价的群限制映射交换图），但第二处原著有两种视觉布局，因此尚有完整视觉复原任务。人物照片全部未纳入、无合法复用许可的完成证明。未向GitHub上传英文原著PDF或原图。

**II-5局部图形编译补记（2026-10-26）：**已经将ch11-a.tex中新绘的两幅TikZ图放入临时最小LaTeX测试环境，实际运行XeLaTeX成功，测试PDF页图可阅读、未发现彼此重叠或越界。**这不等于ElegantBook整书正式XeLaTeX编译或中文成品视觉/版权验收。**

## 第二次六批复审 II-6/6：英文原PDF物理第166—199页

本批33个解答/文献页和三页英文索引的实际源PDF页面图均已查看。第13章第166页的章首出版社标志属版面装饰，未将其复制到中文版。第175、176、178页包含原著正文的无编号数学图，其余页未发现另需嵌入的人物肖像。

| 原PDF物理页（印刷页） | 原书图示 | 中文处理及实际验收级别 |
|---|---|---|
| 175（168） | 习题12.4(7)中两幅 $G\to\{\pm1\}$ 经由 $G/H$ 分解的三角交换图 | `chapters/ch13-b.tex` 已重绘两幅独立TikZ图。用于确认置换符号与勒让德符号两种同态相等；没有复制原图像 |
| 176（169） | 习题12.4(11)中模素数约化的环同态图；第(12)问分解群/剩余域伽罗瓦群作用于根集的方图 | `chapters/ch13-b.tex` 已用标准交换方图重绘这两幅示意，分别以模素数商映射及根集约化同构为核心 |
| 178（171） | 习题12.6(10)中的分圆域、正弦生成域菱形域塔及边的扩张次数 | `chapters/ch13-c.tex` 已恢复由四个域节点组成的菱形域塔：上层Q(ζ_n,i)，左右Q(sin(2π/n))与Q(ζ_n)，底Q，以及度数2和φ(n) |

五幅数学图已在临时最小CTeX/XeLaTeX测试文件中实际编译（引擎退出码0，单页PDF，无Overfull/Underfull提示），并渲染检查清晰度、基本布局，无明显遮挡或裁切。**未完成整本ElegantBook编译，也未将测试PDF作为交付物；正式中文版成品的分页、公式拥挤和索引仍待验收。**

本页段图示不存在可直接搬用的新增人物肖像。前五批已确认未授权的史料肖像仍然阻塞全书传播，未因最后一批图片较少而视为已获许可。
