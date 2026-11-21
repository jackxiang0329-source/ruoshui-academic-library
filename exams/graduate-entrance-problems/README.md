# 考研数学分析与高等代数真题及解析

[ElegantBook 主稿](main.tex) · [排版 PDF](solutions.pdf) · [录入进度](PROGRESS.md) · [原书勘误](ERRATA.md)

## 最新批次：2745条原书编号题（2026-11-21）

本轮从已能读取的博士家园938页合订PDF第531—542页，补入**华中师范大学2008—2013年六份数学分析原卷，每卷8个大题号，新增48道**。六份完整原题及所有小问的独立LaTeX解析已直接推送GitHub，且均已纳入[ElegantBook主稿](main.tex)。

| 年份 | 原卷大题 | 原始PDF页码 | LaTeX题解 |
|---|---:|---|---|
| 2008 | 8 | 531–532 | [2008原卷](forum-ccnu-2008-analysis-01-08.tex) |
| 2009 | 8 | 533–534 | [2009原卷](forum-ccnu-2009-analysis-01-08.tex) |
| 2010 | 8 | 535–536 | [2010原卷](forum-ccnu-2010-analysis-01-08.tex) |
| 2011 | 8 | 537–538 | [2011原卷](forum-ccnu-2011-analysis-01-08.tex) |
| 2012 | 8 | 539–540 | [2012原卷](forum-ccnu-2012-analysis-01-08.tex) |
| 2013 | 8 | 541–542 | [2013原卷](forum-ccnu-2013-analysis-01-08.tex) |

**跨年同题审计：**2010第三题与2009第三题同为$\int_0^\infty xe^{-xy}\,\mathrm dy$的一致收敛讨论；2010第四题与2003第二题同为三点共线推出二阶导数有零点；2013第三题与2012第三题同为严格中值导数估计。它们因来源与原卷题号不同分别保留，但不冒充新增题型。

**原印异常审计：**2008第八题热方程能量递减需区分零边界与“全域恒零”的扫描文字；2009第一题缺$\alpha,\beta$取值域及第1题第三小问曲线与中心的内外关系；2011第二题仅有$\alpha\ne\beta$不能推出逆向收敛结论，取$\alpha=-\beta\ne0$有反例；2012第八题是“上半圆弧”，若误写成闭圆则结论失效。源文件保留原题、列出正确解释和严格证明。

**最新分类：**《考点解析》1417、中科院专卷149、博士家园其他院校**637**、刘博雷伊平数学分析246、高等代数296，正式合计**2745个原书大题号**（历史2697+本批48）。博士家园两部分合计786。本轮没有重新取得另外两本独立原始PDF，故没有假报该两本的新题数。

**结构与编译边界：**[独立批次结构检查](../../scripts/check_graduate_entrance_20261121_2745.py)已加入GitHub Actions。LaTeX源码成功推送不代表XeLaTeX编译成功；PDF只以Actions实际成功日志和新版文件提交为准。

**续录断点：**第543页开始是已录试卷参考解，继续清查合订本其他院校/年份未录卷，及中科院三处缺题可靠异本。

---

## 历史批次：2697条原书编号题（2026-11-21）

根据用户提供的博士家园各院校938页合订PDF第520–530页，
将尚未入库的**华中师范大学2002–2007年六份《数学分析》试卷**按原有大题号补齐，
本轮直接提交 **47道原卷大题及全部小问的独立LaTeX解析**，
6份源码均由 [ElegantBook主稿](main.tex) 正式引用。

| 原卷 | 原书编号 | 新增 | PDF页 | TeX源码 |
| --- | --- | ---: | --- | --- |
| 华中师大2002数分 | 一—八 | 8 | 520–521 | [原卷与解析](forum-ccnu-2002-analysis-01-08.tex) |
| 华中师大2003数分综合卷 | 1—5 | 5 | 522 | [原卷与解析](forum-ccnu-2003-analysis-01-05.tex) |
| 华中师大2004数分 | 一—八 | 8 | 523–524 | [原卷与解析](forum-ccnu-2004-analysis-01-08.tex) |
| 华中师大2005数分 | 一—九 | 9 | 525–526 | [原卷与解析](forum-ccnu-2005-analysis-01-09.tex) |
| 华中师大2006数分 | 1—9 | 9 | 527–528 | [原卷与解析](forum-ccnu-2006-analysis-01-09.tex) |
| 华中师大2007数分 | 1—8 | 8 | 529–530 | [原卷与解析](forum-ccnu-2007-analysis-01-08.tex) |

**原卷命题校勘：**2005年第一大题第3小问原印根号外$+1$，正确极限$7/6$（参考解误为$1/6$）；第4小问原印为$e^3$，故$f''(0)=4$（参考解误列$2$）。2002年第4题仅有两个零点不能推出三阶导数有零点；
2003年第3题在$(0,1)$全区间并非一致收敛；
2005年第7题缺系数增长控制、第8题允许$f=0$而无法定义对数；
2007年第6题的余弦级数在$alpha=0$与$alpha>0$须分别处理。
上述均保留原卷题号，给出明确反例和正确修订版，不将错误原题改写成虚构的真命题。

**累计分源：**《考点解析》1417、中科院149、博士家园其他院校**589**、
刘博雷伊平数学分析246、高等代数296，总计**2697**个原书大题号
（历史2650+新录47）。其中博士家园两大分类合计**738**。
本轮新增源于“华中师大”而非“华中科技大学”，且不是中科院专卷。
本书之外的两份原始PDF当前尚未重新读取，故其分类不增加数量。

**构建状态：**源码、编号台账和主稿已推送；结构质检与XeLaTeX成功编译是
独立关卡。以GitHub Actions真实成功日志判断PDF是否刷新，暂不声称已编译新版成品。

**下一断点：**继续核对华中师大2008年及之后的独立卷、
合订本其他学校未录入年份，再回查中科院已知三处缺印题的可靠异本。

---

## 历史批次：2650条原书编号题（2026-11-21）

在此前 **2636** 条基础上，本次继续核对用户提供的博士家园938页合订PDF，新增 **14个真实收录题号，逐题独立LaTeX解析**，均已提交GitHub并由 [ElegantBook主稿](main.tex) 引入：

- **中国科学技术大学2014年数学分析**：由合订PDF第794–802页《2014年中科大数学分析的解答》整理 [第一至十题，共10个大题号](forum-ustc-2014-analysis-01-10.tex)。原文是题解汇编，并非已验证的官方试卷原件。
- **中国科学技术大学2013年《线性代数与解析几何》**：合订PDF第934–938页《部分试题解答》含第8、10、11大题，新增 [3题及完整证明](forum-ustc-2013-algebra-partial-08-10-11.tex)；其余原卷题号未知，不声称全卷完整。
- **中国科学技术大学2015年数学分析**：合订PDF第805页可辨第4题半球面第二型曲面积分，补入 [第4题及Gauss散度定理解法](forum-ustc-2015-analysis-04.tex)；此前2015回忆文稿称此题遗忘，现仅依据合订本另一清晰版本补缺，保留来源差异说明。

**当前按原书编号统计**：考点解析1417、博士家园中科院149、博士家园其他院校**542**、刘博雷伊平数分246及高代296，**合计2650**。这14条不计作《考点解析》或中科院专卷新题。数学证明已独立拟写，自动化结构检查与整卷数学同行审阅、XeLaTeX完整编译是不同层级；PDF更新须以GitHub Actions成功记录为准。

### 后续续录断点

《考点解析》与刘博雷、伊平本在目前仓库记录中已推进至可辨原书末题，本次没有额外可访问的这两份PDF，不能重复计题或假装完成新扫描。博士家园合订本继续核对第805页以后的历史试题来源、未注明学校试卷的归属，优先确认缺题异本；中科院原扫描2005数分3、2007高代2、2008数分5仍无可靠题面。

---

## 当前最新结果：2636条原书编号题（2026-11-21）

本轮以三份已上传原PDF为依据做来源复核，
真正新增来自博士家园各院校合订PDF第709—713、784—785及792—793页。
从前批2603条，新增 **33个真实书内大题号及全部小问的详细LaTeX解析**，
最新累计 **2636条**。全部11份新TeX直接推送GitHub，
已纳入[ElegantBook主稿](main.tex)。

### 本轮三组实际新增

**大连理工大学2006《数学分析》完整原卷：9个大题号。**
- [第一大题共10小问](forum-dlut-2006-analysis-01.tex)，完整解析；
- [第二至第五大题](forum-dlut-2006-analysis-02-05.tex)，含第五题源书假命题反例；
- [第六至第九大题](forum-dlut-2006-analysis-06-09.tex)，含参数一致收敛、Gauss公式、局部极小与一致收敛证明。

**中国科学技术大学2015年回忆题：12条可辨题面。**
- [线性代数证明题1、2、5](forum-ustc-2015-linear-algebra-01-02-05.tex)；
- [数学分析题1—3](forum-ustc-2015-analysis-01-03.tex)、
  [5—7](forum-ustc-2015-analysis-05-07.tex)、
  [8—10](forum-ustc-2015-analysis-08-10.tex)。
- 线代回忆原稿的整组填空、第3—4题和数分第4题
  明确缺失数据或注明忘记题目；未臆造题面。
  中科大属于其他院校，**不算作中国科学院专卷**。

**2005年高等代数（A）卷：12个大题号（学校未注明）。**
- [第一至二大题：10道选择与5道综合小问](forum-unattributed-2005-algebra-a-01-02.tex)；
- [第三至六大题](forum-unattributed-2005-algebra-a-03-06.tex)；
- [第七至九大题](forum-unattributed-2005-algebra-a-07-09.tex)；
- [第十至十二大题](forum-unattributed-2005-algebra-a-10-12.tex)。
  原扫描明确印2005年份和高等代数（A），
  **没有明确院校名称**，故保持“院校未注明”，
  不能仅凭前后章节推断学校。

### 现行分源合计

- 《考点解析与真题详解·数学分析》：**1417条**；
- 博士家园中科院专卷：**149条**；
- 博士家园其他院校（含院校未注明独立卷）：**528条**；
- 刘博雷、伊平数学分析：**246条**；
- 刘博雷、伊平高等代数：**296条**。
- **合计2636条**（原2603+新增33）。

本批[原书勘误](ERRATA.md)已明确：
大连理工2006数分第五大题以$f=2x$反驳不成立不等式；
2015中科大线代第一题缺少矩阵满行秩条件；
2015中科大回忆稿中漏掉的具体矩阵题仍待完整异本；
同式的正八面体曲面积分标注为不同题源而非不同题型。

已新设[33大题原号/答案配对/跨文件编号质检脚本](../../scripts/check_graduate_entrance_20261121_2636.py)，
并在[GitHub Actions](../../.github/workflows/graduate-entrance-problems.yml)中挂载到XeLaTeX之前。
从GitHub回读确认33个不同编号、33份对应解析、11份主稿引用，
环境与花括号配对正常；
**这不等于全部数学证明的独立同行审查或最新版PDF成功编译。**

**继续推进位置：**博士家园合订本PDF第793页以后尚未覆盖的独立院校/年份，
以及中科院2005数分第三题、2007高代第二题、2008数分第五题的缺印异本；
《考点解析》与刘博雷伊平扫描本当前识别的原题号已录至末尾，
不靠已有题改名重复增加题量。

## 历史批次：2603条原书编号题（2026-11-21）

本轮从已有**2567道**继续，直接核对上传的
《考点解析与真题详解·数学分析》PDF第371—386页，
新增**36道原书编号题及独立LaTeX解析**，
以8份TeX直接推送GitHub并纳入[ElegantBook主稿](main.tex)。

**分类非常重要：本批8道是有明确院校年份的原考题；
另外28道属于原书第20章的三套自编模拟试题，
不是28道院校历史真题。**
因此正式累计2603表示原书编号题源条目总数，
而非声称2603道内容完全互不雷同的历史院校真题。

- **第19章最后8题**：
  [19-2-54—56](fecit-ch19-point02-54-56.tex)、
  [19-2-57—61](fecit-ch19-point02-57-61.tex)。
  第19章考点2现已从第1题录至第61题末题。
- **模拟试题一9题**：
  [1—5](fecit-ch20-mock01-01-05.tex)、
  [6—9](fecit-ch20-mock01-06-09.tex)。
- **模拟试题二9题**：
  [1—4](fecit-ch20-mock02-01-04.tex)、
  [5—9](fecit-ch20-mock02-05-09.tex)。
- **模拟试题三10题**：
  [1—5](fecit-ch20-mock03-01-05.tex)、
  [6—10](fecit-ch20-mock03-06-10.tex)。

最新分源累计：《考点解析》**1417**、
博士家园中科院**149**、博士家园其他院校**495**、
刘博雷伊平数学分析**246**和高等代数**296**，
合计**2603道**。

[严格原书勘误](ERRATA.md)新增三点：
19-2-54球壳径向界限错误，正确值
$3\pi(273-124\sqrt2)/20$；
19-2-55原条件不足以保证通常通量绝对可积，
形式值16π须说明附加条件；
19-2-56边缘单点虽奇异，其曲面积分可经严格奇偶
及可积性证明，原参考值$-6\pi/5$成立。

已新增[36题结构审查脚本](../../scripts/check_graduate_entrance_20261121_2603.py)
并接入[GitHub Actions](../../.github/workflows/graduate-entrance-problems.yml)。
已回读验证36个唯一题号、36份解析、8份主稿引用、
环境闭合及花括号配对。
此为结构检查，**不代表全库数学独立审稿或PDF已成功编译**。

**下一步：**本扫描已到第20章模拟三末题，
优先对博士家园尚未收录的其他年份与院校、
中科院三处原卷缺印、刘博雷伊平的书内重复与遗漏进行回溯核验，
并检查XeLaTeX最新CI构建结果。

## 历史批次：2567条原书题（2026-11-21）

本轮使用本地真实上传的《考点解析与真题详解·数学分析》原PDF
第353–371页，继续录入 **57道原书题及各自完整LaTeX解析**。
所有新增9份TeX均已直接推送GitHub并接入[ElegantBook主稿](main.tex)。
前批2510条，最新**累计2567条**。

- **第19章考点1剩余4道**：[19-1-11—14](fecit-ch19-point01-11-14.tex)。
  本考点已录至末题14。
- **第19章考点2（53道）**：
  [1—8](fecit-ch19-point02-01-08.tex) ·
  [9—16](fecit-ch19-point02-09-16.tex) ·
  [17—23](fecit-ch19-point02-17-23.tex) ·
  [24—31](fecit-ch19-point02-24-31.tex) ·
  [32—39](fecit-ch19-point02-32-39.tex) ·
  [40—46](fecit-ch19-point02-40-46.tex) ·
  [47—52](fecit-ch19-point02-47-52.tex) ·
  [53](fecit-ch19-point02-53.tex)。

正式分源累计：《考点解析》**1381**、
博士家园中科院**149**、其他院校**495**、
刘博雷伊平数分**246**和高代**296**；
合计**2567道**。本批中科院和其他书目没有可靠新增题号。
博士家园PDF722–725页北大2005数学分析卷已有对应源码，
复查后没有重复计数。

原书[勘误](ERRATA.md)：确认19-2-17球坐标Jacobian遗漏，
19-2-28外向/内向符号颠倒，
19-2-31椭球缩放漏$c^2$，以及
19-2-48柱坐标面积元漏$r$。
19-1-11原参考答案经数值复核正确，不计入勘误。

已新建[本批57题结构审查](../../scripts/check_graduate_entrance_20261121_2567.py)，
并加入[GitHub Actions工作流](../../.github/workflows/graduate-entrance-problems.yml)。
确认57个独立题号、57份解析与9份主稿引用配对，
但**结构检查不等于证明已全部独立同行复审，更不意味着XeLaTeX编译成功**。

**下一断点：《考点解析》第19章考点2第54题（PDF371页起）**。
该题包含$f(y/x)$等需逐符号核对的项；中科院三处缺印题继续待核，
不得靠推测题面虚增数量。

## 历史批次：2510条原书题（2026-11-21）

基于已上传的《考点解析与真题详解·数学分析》原扫描PDF第341—353页，
以及博士家园合订PDF第714—715页，
本轮直接向GitHub新增 **53道原书题及对应完整LaTeX解析**，
从2457条推进至**2510条**。
11份TeX新源码均已接入[ElegantBook主稿](main.tex)。

- **第18章考点2剩余36题**：[23—27](fecit-ch18-point02-23-27.tex) · [28—31](fecit-ch18-point02-28-31.tex) · [32—36](fecit-ch18-point02-32-36.tex) · [37—40](fecit-ch18-point02-37-40.tex) · [41—44](fecit-ch18-point02-41-44.tex) · [45—48](fecit-ch18-point02-45-48.tex) · [49—52](fecit-ch18-point02-49-52.tex) · [53—58](fecit-ch18-point02-53-58.tex)。**该考点原题编号已录至末题。**
- **第19章第一型曲面积分10题**：[19-1-1—5](fecit-ch19-point01-01-05.tex) · [19-1-6—10](fecit-ch19-point01-06-10.tex)。
- **博士家园云南大学2004年高代A卷7题**：[高等代数A卷一—七](forum-yunnan-2004-algebra-a-01-07.tex)，包括可交换矩阵半群、Vandermonde行列式、二次型规范形及原印半正定命题的反例与修订。

现行累计分类：《考点解析》**1324**、博士家园中科院**149**、
博士家园其他院校**495**、刘博雷伊平数学分析**246**、
刘博雷伊平高等代数**296**，合计**2510条**。

本批独立新设[53题原号/环境/跨文件碰撞质检脚本](../../scripts/check_graduate_entrance_20261121_2510.py)，
并接入[GitHub Actions工作流](../../.github/workflows/graduate-entrance-problems.yml)。
结构回读结果：53个独立题号、53份对应解析、11份源码每份主稿仅引用一次，
花括号及环境配对正常。**该检查不等于PDF编译成功，也不等于全部证明已完成独立数学审稿。**

重要[原书勘误](ERRATA.md)：18-2-32按“从原点进入第一卦限”方向是 $-4\pi$，
原参考解的 $+4\pi$ 是逆向结果；18-2-35保守力作功不该出现额外分母；
18-2-49原印圆与端点不相容；云南大学2004年高代A卷第七题“对任意实数ε正定”
本身为假，源码保留反例与准确条件。

**下一断点：《考点解析》第19章考点1第11题（PDF353页起）**，
以及博士家园未收录的其他年份/院校原卷；
中科院三处旧印缺题仍等待可信原卷，绝不凭猜测补题。

## 历史批次：2457条原书题（2026-11-21）

基于已经上传的《考点解析与真题详解·数学分析》扫描 PDF第319–340页，
本轮新增**87道完整原书题及独立 LaTeX 解析**；
上一轮2370，当前正式累计**2457道**。
新建的14份TeX均已直接推送GitHub并接入[ElegantBook主稿](main.tex)。

- **第17章考点1（19道）**：[22—29](fecit-ch17-point01-22-29.tex) · [30—35](fecit-ch17-point01-30-35.tex) · [36—40](fecit-ch17-point01-36-40-point02-01-02.tex)。
- **第17章考点2（24道）**：[1—2](fecit-ch17-point01-36-40-point02-01-02.tex) · [3—12](fecit-ch17-point02-03-12.tex) · [13—18](fecit-ch17-point02-13-18.tex) · [19—24](fecit-ch17-point02-19-24.tex)。
- **第17章考点3（16道）**：[1—6](fecit-ch17-point03-01-06.tex) · [7—12](fecit-ch17-point03-07-12.tex) · [13—16](fecit-ch17-point03-13-16.tex)。**第17章已录至末题。**
- **第18章考点1（6道）**：[1—6](fecit-ch18-point01-01-06.tex)。
- **第18章考点2（22道）**：[1—5](fecit-ch18-point02-01-05.tex) · [6—10](fecit-ch18-point02-06-10.tex) · [11—17](fecit-ch18-point02-11-17.tex) · [18—22](fecit-ch18-point02-18-22.tex)。

正式分源台账：《考点解析》1278、博士家园中科院149、
博士家园其他院校488、刘博雷伊平数学分析246及高等代数296，合计2457条。
本轮博士家园无可靠新增原书题；中科院历史3处缺印题仍待清晰异本。

已增设[本批87题严格编号结构检查](../../scripts/check_graduate_entrance_20261121_2457.py)，
并接入[GitHub Actions工作流](../../.github/workflows/graduate-entrance-problems.yml)。
重要[原书勘误](ERRATA.md)包括17-1-25换元积分漏乘因子（参考值高九倍）、
17-2-3原书正积分写成负数、17-2-18第一卦限积分误判零、
18-1-5三角形漏算两边以及18-2-1题面终点与曲线不一致。

**下一断点：《考点解析》第18章考点2第23题（PDF341页）**；
博士家园云南大学2004年高等代数A卷及未录院校年份继续核验。
源代码和结构核验不等于全部数学证明独立审稿完成，
也不等于最新版PDF已成功构建；请以[Actions](../../.github/workflows/graduate-entrance-problems.yml)的实际结果为准。

## 历史批次：2370条原书题（2026-11-21）

已逐页查阅三份原PDF，本轮将《考点解析》推进至第17章考点1第21题，
新增其原书**67道**；首次新纳入博士家园**云南大学2003年数分高代合卷9题**
和**2004年数学分析卷10题**，总计**86道原书题及完整LaTeX解析**，
上一轮2284道，现**累计2370道**。

- **第15章考点3（11）**：[29—39](fecit-ch15-point03-29-39.tex)，第15章完成。
- **第16章（35）**：[16-1-1—6](fecit-ch16-point01-01-06.tex) · [16-2-1—8](fecit-ch16-point02-01-08.tex) · [16-2-9—16](fecit-ch16-point02-09-16.tex) · [16-2-17—26](fecit-ch16-point02-17-26.tex) · [16-2-27—28及16-3-1](fecit-ch16-point02-27-28-point03-01.tex)，第16章完成。
- **第17章考点1（21）**：[1—10](fecit-ch17-point01-01-10.tex) · [11—21](fecit-ch17-point01-11-21.tex)。
- **博士家园云南大学（19）**：[2003年数学分析与高等代数合卷1—9](forum-yunnan-2003-mathanalysis-algebra-01-09.tex) · [2004年数学分析卷1—10](forum-yunnan-2004-analysis-01-10.tex)。

本轮十个TeX文件已直接推送至GitHub并接入[ElegantBook主稿](main.tex)，
新设[86题结构检查脚本](../../scripts/check_graduate_entrance_20261121_2370.py)，
并接入[GitHub Actions](../../.github/workflows/graduate-entrance-problems.yml)。
本轮原书源头总数：《考点解析》1191、中科院149、其他院校488、
刘博雷伊平数学分析246与高代296，合计2370。

数学与扫描校勘包括15-3-37非对称矩阵的特征向量断言、
16-1-2在 $x=0$ 的二阶导数漏判、17-1-19第三象限区域遗漏、
云南大学2003年第二题条件不足及第三题的二阶导印式歧义；
在[ERRATA](ERRATA.md)及各题解中分别保留字面版与解释。

**下一断点：《考点解析》17-1-22（原书PDF第319页）；博士家园云南大学2004年高等代数A卷（合订PDF第714页起）**。
中科院三个缺印题不臆造。关于PDF是否成功编译，请以[Actions运行记录](../../.github/workflows/graduate-entrance-problems.yml)为准，
源码结构校验不等于已对2370道题完成独立数学审稿。

## 历史批次：2284条原书题（2026-11-21）

本轮继续使用已上传的《考点解析与真题详解·数学分析》扫描 PDF 第282–297页，
在此前2231条基础上，新增 **53道原书题及独立 LaTeX 解析**，
现累计 **2284条**。全部八份新增 `.tex` 文件已直接推送至GitHub，并接入[ElegantBook主稿](main.tex)。

- **第15章考点1（17道）**：[13—19题](fecit-ch15-point01-13-19.tex) · [20—26题](fecit-ch15-point01-20-26.tex) · [27—29题](fecit-ch15-point01-27-29-point02-01-05.tex)。
- **第15章考点2（8道）**：[1—5题](fecit-ch15-point01-27-29-point02-01-05.tex) · [6—8题](fecit-ch15-point02-06-08.tex)。
- **第15章考点3（28道）**：[1—6题](fecit-ch15-point03-01-06.tex) · [7—16题](fecit-ch15-point03-07-16.tex) · [17—24题](fecit-ch15-point03-17-24.tex) · [25—28题](fecit-ch15-point03-25-28.tex)。
- **博士家园及刘博雷伊平原书本轮无新增**：先前已录内容仍保留；中科院三处缺印题没有可靠题面，不凭猜测入库。

现行累计分类：《考点解析》1124、博士家园中科院149、其他院校469、
刘博雷伊平数学分析246、高等代数296，共2284条。

本批新设[53题结构质检脚本](../../scripts/check_graduate_entrance_20261121_2284.py)，
并纳入[GitHub Actions](../../.github/workflows/graduate-entrance-problems.yml)。
特别勘误：15-3-18平面距离分母应为$\sqrt{21}$；15-3-21遗漏了3个极小点；
15-3-26因约束为开区间仅有上确界，具体见[ERRATA.md](ERRATA.md)。

**下一断点：《考点解析》第15章考点3第29题（扫描PDF第298页起）。**
详情参阅[最新进度](PROGRESS.md)。
尚未取得有效的XeLaTeX工作流成功记录前，不声称新版PDF已更新；结构检查也不代表整书完整数学审阅通过。

## 历史批次：2231条原书题（2026-11-21）

承接原有2158条，本轮重新检查原扫描PDF第259–282页，新增**73道原书数学题和严谨LaTeX解析**，累计**2231条**。七份源码文件已在[ElegantBook主稿](main.tex)中登记。

- **第14章考点1（30道）**：[1—10](fecit-ch14-point01-01-10.tex) · [11—20](fecit-ch14-point01-11-20.tex) · [21—30](fecit-ch14-point01-21-30.tex)。
- **第14章考点2（12道）**：[复合函数求导1—12](fecit-ch14-point02-01-12.tex)。
- **第14章考点3（19道）**：[Taylor与极值1—13](fecit-ch14-point03-01-13.tex) · [14—19](fecit-ch14-point03-14-19.tex)。
- **第15章考点1（12道）**：[隐函数定理1—12](fecit-ch15-point01-01-12.tex)。
- **博士家园中科院与其他院校：本轮0道新题。**中科院已知缺印的2005数分3、2007高代2、2008数分5仍无可验证的新异本，未编造题面或增量。

当前分类累计：《考点解析》1071、博士家园中科院149、其他院校469、刘博雷伊平数学分析246与高等代数296。
已新增[本批73题源码结构检查](../../scripts/check_graduate_entrance_20261121_2231.py)，
接入[自动质检和XeLaTeX流程](../../.github/workflows/graduate-entrance-problems.yml)。
原书参考解及原印式的歧义见[勘误](ERRATA.md)，其中14-1-24、14-2-1、14-2-10、14-3-7、15-1-4等不能直接照抄。

**下一断点：《考点解析》第15章考点1第13题（扫描PDF第282页起）**，并继续博士家园其他院校年份及中科院缺印题异本检索。
注意：源码已提交与结构检查不等于完成全量数学独立审稿，更不等于PDF已经成功构建。以[CI实际运行](../../.github/workflows/graduate-entrance-problems.yml)及PDF版本为准。

## 历史批次：2158条原书题（2026-11-21）

已打开并逐页核对三份原始PDF，本轮承接2102条，新增**56道原书大题及LaTeX解析**，正式累计**2158道**。原书大题内多个小问只计一条。

- **《考点解析》新增46道：**[12-1-1—7](fecit-ch12-point01-01-07.tex) · [12-2-1—7](fecit-ch12-point02-01-07.tex) · [12-2-8—14](fecit-ch12-point02-08-14.tex) · [12-2-15](fecit-ch12-point02-15.tex) · [13-1-1及13-2-1—7](fecit-ch13-point01-01-point02-01-07.tex) · [13-2-8—13及13-3-1—3](fecit-ch13-point02-08-13-point03-01-03.tex) · [13-3-4—10](fecit-ch13-point03-04-10.tex)。原书PDF第243–258页。
- **博士家园其他院校新增10道：**[浙江大学2004年数学分析第1—5题](forum-zju-2004-analysis-01-05.tex) · [第6—10题](forum-zju-2004-analysis-06-10.tex)。合订PDF第704–705页。
- **中科院149道、刘博雷伊平两科原书题本轮不变：**仅有印刷缺题和无可靠异本，不强行虚增。

九个新TeX文件均已接入 [ElegantBook主稿](main.tex)，新增[56题结构质检脚本](../../scripts/check_graduate_entrance_20261121_2158.py)并接入[CI工作流](../../.github/workflows/graduate-entrance-problems.yml)。
原书12-2-11正弦系数符号、13-2-12二元极限、浙江大学2004年第10题距离平方等错误，均已在[勘误](ERRATA.md)与对应题解中标注。
注意：源码提交、结构核验、数学全面复查、XeLaTeX编译成功是不同环节。PDF更新应以Actions构建实际结果为准。

最新续录断点：《考点解析》**第14章考点1第1题（扫描PDF第259页）**；博士家园继续未覆盖院校年份。详见[台账](PROGRESS.md)。

## 历史批次：2102条原书题（2026-11-21）

承接上一轮2034条，本轮据三份已上传PDF的原扫描继续录入**68道原书大题及解析**，累计**2102条**。

- 《考点解析》共66道：[11-1-1—13](fecit-ch11-point01-01-13.tex) · [11-1-14—26](fecit-ch11-point01-14-26.tex) · [11-1-27—41](fecit-ch11-point01-27-41.tex) · [11-1-42—45](fecit-ch11-point01-42-45.tex) · [11-2-1—9](fecit-ch11-point02-01-09.tex) · [11-2-10—21](fecit-ch11-point02-10-21.tex)。
- 博士家园浙江大学2003数学分析补完第6、8大题，共2道：[完整题解和 $0^s$ 定义域校勘](forum-zju-2003-analysis-6-8-reviewed.tex)。此前第1–5、7题已录，现该卷8道大题均有解答。
- 中科院专卷及刘博雷、伊平扫描本本轮无新增：保持原书题源数量不变，缺印题未擅自补造。

七份新增TeX均已接入[ElegantBook主稿](main.tex)，并加入[68题结构检查](../../scripts/check_graduate_entrance_20261121_2102.py)和[CI工作流](../../.github/workflows/graduate-entrance-problems.yml)。
重点勘误包括11-1-16、11-1-25、11-2-1、11-2-2、浙江大学2003数分第6题，详见[ERRATA](ERRATA.md)。
自动结构校验、完整数学质检和 PDF 编译成功是不同状态；后两者不可仅凭源码入库推断。

当前下一断点：《考点解析》第12章考点1第1题（原PDF第243页）、博士家园浙江大学2004年后续卷、武汉大学2015数分待核第二大题。
查看[完整进度台账](PROGRESS.md)。

## 历史批次：2034条原书题（2026-11-21）

基于用户本地已上传的三份 PDF，本轮直接核对扫描图页新增**60道题及完整解析**，
由上次累计**1974条**增长到**2034条**。本页更早的2030、1974、1911、1904、1857、1783均为历史阶段。

- **《考点解析》第10章共54道**：[考点1第30–38题](fecit-ch10-point01-30-38.tex) · [第39–43题](fecit-ch10-point01-39-43.tex) · [考点2第1–10题](fecit-ch10-point02-01-10.tex) · [第11–21题](fecit-ch10-point02-11-21.tex) · [第22–31题](fecit-ch10-point02-22-31.tex) · [第32–36题](fecit-ch10-point02-32-36.tex) · [第37–40题](fecit-ch10-point02-37-40.tex)。
- **博士家园其他院校卷6道**：[浙江大学2003数学分析第1–5、7大题](forum-zju-2003-analysis-verified-1-5-7.tex)。
- **中科院专卷、刘博雷伊平本本轮无新增**：前者仍有原印缺题需异本核对；后者已录至本扫描件最后习题小节，继续回溯质检，不用原创题冒充原书题。

八个新增TeX文件均已经接入[ElegantBook主稿](main.tex)，并添加[本批结构检查脚本](../../scripts/check_graduate_entrance_20261121_2030.py)。
已在[勘误文件](ERRATA.md)中更正10-2-4的错误一致收敛结论、10-1-37的错误总变差论证、10-2-24的起始下标和10-2-37的缩短区间积分错误；
博士家园浙江大学2003年第6、8题保持待核，**不计入2034条**。

最新详细账目见[PROGRESS.md](PROGRESS.md)；PDF是否真正编译完成请查看[GitHub Actions工作流](../../.github/workflows/graduate-entrance-problems.yml)的运行状态。

## 历史批次：1974条原书题（2026-11-21）

本轮追加 **63 道**（含每道全部小问的独立解析），使原书条目数由 1911 变为 **1974**。此段是最新状态，正文后面的 1783、1857、1904、1911 均是历史时点。

- 《考点解析》：[第 9 章考点 3 第 5–13 题](fecit-ch09-point03-05-13.tex) · [第 14–26 题](fecit-ch09-point03-14-26.tex) · [第 10 章考点 1 第 1–8 题](fecit-ch10-point01-01-08.tex) · [第 9–17 题](fecit-ch10-point01-09-17.tex) · [第 18–29 题](fecit-ch10-point01-18-29.tex)，共 **51 道**。
- 博士家园各院校专卷：[武汉大学 2015 数学分析第 1、3、4、5、6 大题](forum-whu-2015-analysis-verified-except-ii.tex)，共 **5 大题**。原卷第 2 大题印式疑似缺变量，不计入已核题量，等待不同异本。
- 刘博雷、伊平：[§16.2.1 第 23 题及 §16.2.2 第 1–6 题](liu-yi-ch16-bilinear-23-and-01-06.tex)，共 **7 道**，已到本 PDF 高等代数最后小节末题。

全部七份新 `.tex` 已通过 [主稿](main.tex) 接入 ElegantBook，并在 [CI 配置](../../.github/workflows/graduate-entrance-problems.yml) 添加结构检查。构建成功与 PDF 是否同步须以 GitHub Actions 的实际结果为准。

更多信息见[录入进度](PROGRESS.md)、[原书勘误](ERRATA.md)。

按三份上传资料的题号、院校和年份整理。PDF 页从文件第一页起按 1 计数，书页按原书印刷页码。题面以数学内容为准重述，解析独立撰写。相同题面若见于不同年份或不同题号，保留各自出处并在需要时互相链接。

| 题源 | 源码 |
| --- | --- |
| 《研究生入学考试考点解析与真题详解·数学分析》 | [数列极限考点 1](fecit-ch01.tex) · [考点 2](fecit-ch01-point02.tex) · [考点 3](fecit-ch01-point03.tex) · [考点 4](fecit-ch01-point04.tex) · [函数极限考点 1–3](fecit-ch02.tex) · [函数极限考点 4](fecit-ch02-point04.tex) · [连续性概念](fecit-ch03-point01.tex) · [连续函数的性质](fecit-ch03-point02.tex) · [导数概念](fecit-ch04-point01.tex) · [求导法则及高阶导数](fecit-ch04-point02.tex) · [相关变化率](fecit-ch04-point03.tex) · [微分中值定理](fecit-ch05-point01.tex) · [Taylor 公式](fecit-ch05-point02.tex) · [微分学应用](fecit-ch05-point03.tex) · [实数完备性的基本定理](fecit-ch06-point01.tex) · [上极限与下极限](fecit-ch06-point02.tex) · [不定积分](fecit-ch07-point01.tex) · [定积分第 1–32 题](fecit-ch07-point02.tex) · [定积分第 33–60 题](fecit-ch07-point02-continued.tex) · [定积分第 61–79 题及引申](fecit-ch07-point02-tail.tex) · [定积分第 80–132 题及引申](fecit-ch07-point02-final.tex) · [定积分的应用](fecit-ch07-point03.tex) · [无穷积分第 1–22 题及引申](fecit-ch08-point01.tex) · [第 23–26 题](fecit-ch08-point01-continued.tex) |
| 博士家园《数学分析与高等代数考研真题详解》（含增补） | [中科院 2000 年两科](forum-cas-2000.tex) · [2001 年](forum-cas-2001.tex) · [2002 年](forum-cas-2002.tex) · [2003 年](forum-cas-2003.tex) · [2004 年](forum-cas-2004.tex) · [2005 年](forum-cas-2005.tex) · [2006 年](forum-cas-2006.tex) · [2007 年](forum-cas-2007.tex) · [2008 年数分](forum-cas-2008.tex) · [2009 年高代](forum-cas-2009.tex) · [2010 年高代](forum-cas-2010-algebra.tex) · [2010 年数分](forum-cas-2010-analysis.tex) · [中科院复试](forum-cas-interview.tex) · [2015 年高代增补](forum-cas-2015-algebra.tex) · [北大 2001 年高代](forum-pku-2001-algebra.tex) · [北大 2002 年高代节录](forum-pku-2002-algebra.tex) · [北大 2005 年高代与解几](forum-pku-2005-algebra.tex) · [北大 2005 年数分](forum-pku-2005-analysis.tex) · [北大 2006 年高代与解几](forum-pku-2006-algebra.tex) · [北大 2006 年数分](forum-pku-2006-analysis.tex) · [北大 2007 年数分](forum-pku-2007-analysis.tex) · [北大 2007 年高代与解几](forum-pku-2007-algebra.tex) · [北大 2008 年数分](forum-pku-2008-analysis.tex) · [北大 2008 年高代与解几](forum-pku-2008-algebra.tex) · [北大 2008 年概率统计复试](forum-pku-2008-probability-interview.tex) · [北大 2009 年高代与解几](forum-pku-2009-algebra.tex) · [北大 2009 年数分](forum-pku-2009-analysis.tex) · [北大 2010 年高代与解几](forum-pku-2010-algebra.tex) · [北大 2010 年数分](forum-pku-2010-analysis.tex) · [北大 2012 年高代与解几](forum-pku-2012-algebra.tex) · [北大 2015 年数分](forum-pku-2015-analysis.tex) · [南京大学 2000 年数分](forum-nju-2000-analysis.tex) · [南京大学 2001 年数分](forum-nju-2001-analysis.tex) · [南京大学 2002 年数分](forum-nju-2002-analysis.tex) · [南京大学 2003 年数分](forum-nju-2003-analysis.tex) · [南京大学 2005 年高代](forum-nju-2005-algebra.tex) · [南京大学 2007 年高代](forum-nju-2007-algebra.tex) · [南京大学 2008 年高代](forum-nju-2008-algebra.tex) · [南京大学 2008 年数分](forum-nju-2008-analysis.tex) · [南京大学 2009 年数分](forum-nju-2009-analysis.tex) · [南京大学 2010 年数分](forum-nju-2010-analysis.tex) · [武汉大学 2002 年数分](forum-whu-2002-analysis.tex) · [武汉大学 2002 年高代](forum-whu-2002-algebra.tex) · [武汉大学 2003 年高代](forum-whu-2003-algebra.tex) · [武汉大学 2004 年数分](forum-whu-2004-analysis.tex) · [武汉大学 2004 年高代](forum-whu-2004-algebra.tex) · [武汉大学 2005 年高代](forum-whu-2005-algebra.tex) · [武汉大学 2005 年数分](forum-whu-2005-analysis.tex) · [2006 年数分](forum-whu-2006-analysis.tex) · [2007 年复试](forum-whu-2007-interview.tex) · [2008 年数分](forum-whu-2008-analysis.tex) · [2008 年线代](forum-whu-2008-algebra.tex) · [2009 年复试](forum-whu-2009-interview.tex) · [1992 年数分](forum-whu-1992-analysis.tex) · [1994 年数分](forum-whu-1994-analysis.tex) · [1995 年数分](forum-whu-1995-analysis.tex) · [1996 年数分](forum-whu-1996-analysis.tex) · [1997 年数分](forum-whu-1997-analysis.tex) · [1998 年数分](forum-whu-1998-analysis.tex) · [1999 年数分](forum-whu-1999-analysis.tex) · [2000 年数分](forum-whu-2000-analysis.tex) · [2001 年数分](forum-whu-2001-analysis.tex) · [2003 年数分](forum-whu-2003-analysis.tex) · [2009 年数分 A 卷](forum-whu-2009-analysis.tex) · [2010 年数分](forum-whu-2010-analysis.tex) · [2011 年数分](forum-whu-2011-analysis.tex) |
| 刘博雷、伊平《数学分析与高等代数考研要点与真题精解》 | [极限](liu-yi-ch01.tex) · [极限续录](liu-yi-ch01-continued.tex) · [连续性](liu-yi-ch02.tex) · [连续性续录](liu-yi-ch02-continuity-continued.tex) · [一致连续性](liu-yi-ch02-uniform.tex) · [导数与微分](liu-yi-ch03-derivatives.tex) · [微分学基本定理与导数应用](liu-yi-ch03-applications.tex) · [不定积分](liu-yi-ch04-antiderivatives.tex) · [函数的可积性与定积分性质](liu-yi-ch04-riemann.tex) · [可积性与定积分性质续录](liu-yi-ch04-riemann-continued.tex) · [定积分计算及应用](liu-yi-ch04-definite.tex) · [数项级数与反常积分](liu-yi-ch05-numerical-series.tex) · [函数项级数、幂级数、傅里叶级数](liu-yi-ch05-function-series.tex) · [多元函数的极限、连续和全微分](liu-yi-ch06-differentiation.tex) · [隐函数与偏导数应用](liu-yi-ch06-implicit.tex) · [含参变量积分与重积分第 1–13 题](liu-yi-ch07-integrals.tex) · [含参变量积分与重积分第 14–15 题](liu-yi-ch07-integrals-continued.tex) · [曲线积分与曲面积分第 1–9 题及引申](liu-yi-ch07-line-surface.tex) · [曲线积分与曲面积分第 10–12 题](liu-yi-ch07-line-surface-tail.tex) · [带余除法与整除](liu-yi-ch08.tex) · [最大公因式](liu-yi-ch08-gcd.tex) · [重因式与根](liu-yi-ch08-roots.tex) · [因式分解](liu-yi-ch08-factorization.tex) · [对称多项式](liu-yi-ch08-symmetric.tex) · [行列式计算](liu-yi-ch09-determinants.tex) · [代数余子式与 Cramer 法则](liu-yi-ch09-cofactors.tex) · [向量与矩阵的秩](liu-yi-ch10-rank.tex) · [向量与矩阵的秩续录](liu-yi-ch10-rank-continued.tex) · [线性方程组的解](liu-yi-ch10-systems.tex) · [矩阵运算及矩阵的逆](liu-yi-ch11-matrix-operations.tex) · [矩阵的秩、初等矩阵和分块](liu-yi-ch11-rank-and-blocks.tex) · [二次型标准形和规范形](liu-yi-ch12-quadratic-forms.tex) · [实二次型的正负定性](liu-yi-ch12-definiteness.tex) · [基、维数和过渡矩阵](liu-yi-ch13-bases.tex) · [子空间、直和及同构第 1–14 题](liu-yi-ch13-subspaces.tex) · [子空间、直和及同构第 15–21 题](liu-yi-ch13-subspaces-continued.tex) · [线性变换、矩阵及特征向量第 1–20 题](liu-yi-ch14-transformations.tex) · [第 21 题](liu-yi-ch14-transformations-tail.tex) · [对角化、值域、核与不变子空间](liu-yi-ch14-invariant-subspaces.tex) · [若尔当标准形第 1–2 题及引申](liu-yi-ch15-jordan.tex) |

## 独立编写的拓展训练（不计入原书题量）

本轮另录入 **24 道原创题及完整证明**：
[反常积分与参数积分 A01–A12](original-supplement-2026-11-21-analysis.tex) ·
[高等代数与 Jordan 理论 B01–B12](original-supplement-2026-11-21-algebra.tex)。
两份 LaTeX 均已纳入主稿，但**不冒充任何书本或学校原题**；
三份原始资料的当前已核条数为 **1974**，待核断点见 [PROGRESS.md](PROGRESS.md)。

在仓库根目录运行 `make graduate-entrance-problems`，生成 `build/graduate-entrance-problems/main.pdf`。编译依赖见[全仓库构建说明](../../docs/build.md)。

## 本次三份扫描 PDF 续录（2026-11-21）

原书正式条目已从 **1783** 新增 **74** 至 **1857**；历史原创训练和待核候选不计入。

- 《考点解析》：[8-1-27 至 8-2-7](fecit-ch08-point01-27-33-point02-1-7.tex) · [8-2-8 至 9-1-9](fecit-ch08-point02-8-10-ch09-point01-1-9.tex)。
- 博士家园：[武汉大学 2012 年数分](forum-whu-2012-analysis.tex) · [武汉大学 2014 年数分第 2–7 大题](forum-whu-2014-analysis-2-7.tex)。
- 刘博雷、伊平：[§15.2.1 第 3–14 题](liu-yi-ch15-jordan-03-14.tex) · [第 15–26 题](liu-yi-ch15-jordan-15-26.tex) · [§16.2.1 第 1–9 题](liu-yi-ch16-euclidean-01-09.tex)。

参见[进度与待核断点](PROGRESS.md)及[勘误](ERRATA.md)。

## 2026-11-21 最新续录（47 道）

上传的三份 PDF 已直接用于题面与书页核验。此前累计 1857，本批新增 47，当前累计 **1904 条**（不含原创练习和待核转写）。

- 《考点解析》：[9-1-10—9-2-9](fecit-ch09-point01-10-13-point02-1-9.tex) · [9-2-10—15](fecit-ch09-point02-10-15.tex) · [9-2-16—22](fecit-ch09-point02-16-22.tex)。
- 博士家园各院校专卷：[武汉大学 2015 年高等代数原卷 8 道](forum-whu-2015-algebra.tex)。
- 刘博雷、伊平：[§16.2.1 第 10—19 题](liu-yi-ch16-euclidean-10-19.tex) · [第 20—22 题](liu-yi-ch16-euclidean-20-22.tex)。

参见 [PROGRESS](PROGRESS.md) 的最新续录断点和 [ERRATA](ERRATA.md) 中两项已核原书命题错误。

## 最新续录更新：1911 条原书题（2026-11-21）

在前述 1904 条基础上，再从原书扫描 PDF 第 190–192 页录入
[《考点解析》9-2-23 至 9-2-25、9-3-1 至 9-3-4 共7题及解析](fecit-ch09-point02-23-25-point03-1-4.tex)。
当前本轮新增 **54**，累计 **1911** 条；本文件此前的 1857 和 1904 均为历史进度节点。
全部新增题已接入 [ElegantBook 主稿](main.tex)，请以 [GitHub Actions](../../.github/workflows/graduate-entrance-problems.yml) 实际构建结果判断 PDF 是否更新。
