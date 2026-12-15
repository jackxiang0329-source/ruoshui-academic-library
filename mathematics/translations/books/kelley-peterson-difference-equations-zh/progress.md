# 差分方程：导论与应用（第二版）· 翻译进度

- 目标原著：Walter G. Kelley、Allan C. Peterson，*Difference Equations: An Introduction with Applications*, second edition；上传的是 `Difference Equations An Introduction with Applications(2nd Edition).djvu`。
- 工程地址：`books/kelley-peterson-difference-equations-zh/main.tex`（独立ElegantBook/A4/XeLaTeX入口）；只保存了工程、术语和质量记录，并无可靠正文译文。
- 本轮再次检测：`file` 确认为“DjVu multiple page document”；PyMuPDF打开失败；未发现 `djvutxt`、`ddjvu`、`djvused` 等解码程序或可用的DjVu图像解码库，ImageMagick与LibreOffice无法成功转换。不能从DjVu字节串猜测原书公式、定理或页码。
- 当前可核实的原著正文范围：**0页**。译文正文、定理、习题和图片均未录入；不把另一版次或其他网站文本冒充用户上传原书。
- **下一断点**：将上传同一版次的可读PDF（最好保留文字层）后，先校核扉页、目录和前言，再从原书第一页逐页严格翻译并按旧书模板入库。
- 构建、Q1—Q6数学终审：未验收。

## 分批记录

| 日期 | 范围 | 状态 |
|---|---|---|
| 2026-11-22 | 用户DjVu文件级格式复核 | 解码阻塞，没有原书文字可核验 |

| 2026-11-22 | DjVu源文件复查 | 原件确已在会话中找到：DjVu多页文件；PyMuPDF打不开，ImageMagick无DJVU解码代理，文件阅读服务也返回“No readable content was found”。尚未取得可验证原页，正文新增0页，不以其他版次顶替。 |


## 第十二轮独立工程验收（不计入正文翻译页数）

- 已核对当前Github本书目录9个正式工程骨架文件：有main.tex、cover-design.tex、elegantbook.cls及书目和质量台账，**无真实可对校章节正文**。历史上传DjVu格式识别不等于本次可实际读取，README已修订过时叙述。
- 直接GitHub源码按15个独立结构约束进行数学书籍模板静态审核，**15/15 JS检查实际通过**：包括字体回退、封面seed、四种TikZ样式、作者与版次、编译前后文层次、主稿唯一input、无伪造译文。
- 新增scripts/test_kelley_second_ed_scaffold.py（15项可执行Python标准库方法定义）及独立GitHub Actions工作流；由于此前Runner在步骤执行前失败的记录，**不得称本书15/15 Python远端通过**，也无从完整Github源码执行XeLaTeX/PDF整书成功记录。
- 原第二版仍需可靠可读的权威页，故Q1原页核验**0页**、Q2数学**0题**、Q3原版插图**0张**，Q4仅术语骨架，Q5/Q6未验收。与Raffoul第十二轮分账。

## 2026-11-22 第21轮：第二版权威来源定位，不虚增数学页

独立找到Elsevier/Academic Press第二版出版社书目（含ISBN-10 012403330X、ISBN-13 9780124033306、2000年发行相关日期）以及本书合作者Allan C. Peterson在美国内布拉斯加大学林肯分校个人主页对2001年第二版的独立列目。该索引明确提供作者Errata、important Correction、Additional Exercises and Answers以及第二版样章入口（含前言、目录、第一章/Bibliography的发布入口）。这些是**书目与资源入口确证**，不是原勘误文件已读取或同版正文数学审稿。详见qa/2026-11-22-official-second-ed-sources-round21.md。

本轮新录scripts/test_kelley_second_ed_official_sources.py 12个书目/证据边界的Python unittest方法定义，并加入独立.github/workflows/kelley-second-ed-scaffold-qa.yml；此前15个仍为模板工程，合计**27个非数学内容方法定义**，无真实27/27 Runner成功记录。Q1真正可读同版数学正文0页、Q2数学原题0道、Q3原图0张；无法擅自开始全书译稿。下一阶段必须取得作者更正/样章**实际内容**或可读的第二版同版PDF/DjVu，先核扉页目录与原页，再逐题数学二审。出版社所列2000年出版日期与作者书目所写2001年不是现阶段凭空可判的内容版次矛盾，最终以用户同版原件版权页为准。

## 2026-11-22 第22轮：来源日期与错误书籍勘误防混入

继续第21轮权威索引复核。已将Elsevier第二版产品页真实标注的May 5, 2000（2000-05-05）改正前轮错误登记的2000-06-16；作者书目/Google Books的2001不据此臆测为另一数学内容版次。发现同作者Kelley与Peterson另一著作The Theory of Differential Equations的2016年勘误PDF，明确加入**排除名单**，不能误当本书Difference Equations第二版的勘误。官方sample_kp.html的索引提供书名、第二版目录和样章入口，但无法实际读取其PDF，故Q1原正文仍0页。详情见qa/2026-11-22-official-second-ed-sources-round21.md追加记录。

独立脚本scripts/test_kelley_second_ed_official_sources.py现20个来源方法定义，加此前模板15项，共**35个工程/书目检查定义**、数学题质检Q2=0；没有真实远端35/35 Runner通过和出版级XeLaTeX/PDF终验。下一阶段仍先取得真正正确书名的原作者更正和第二版可读原件，不以同作者另一书代替。

## 2026-11-22 第23轮：继续真实原文来源质检，避免跨书混录

已重新对用户Library及连接Google Drive按Kelley/Peterson/差分方程英文中文检索，唯一宽泛Difference Equations匹配的Drive文件非本书；没有可确认同版扉页、原目录、正文且能可靠读取的PDF/DjVu。官网作者样章目录、第二版Errata/important Correction/Additional Exercises入口可由搜索引擎索引读到书目描述，直接打开作者HTML仍超时，文件本体没有读取。继续保持数学Q1=0原页、Q2=0原题、Q3=0原图，不构造猜测翻译章节。完整Q0报告见qa/2026-11-22-strict-qa-round23.md。

本轮本书数学内容测试新增0，原15个模板工程加20个来源真实性方法定义=35个非数学测试方法定义；未取得真实35/35 Runner成功或整书XeLaTeX/PDF出版终验。第24轮优先取得正确书名的作者原勘误或样章PDF实际字节；源到位后先验版权页与目录版次再按原页做Q1和数学Q2，不能用另一差分方程书/同作者不同书代替。

## 2026-11-22 第24轮：实际查看作者sample_book.pdf首页并排除错误书

经公开PDF真实首张页视觉检查，发现作者官网sample_book.pdf实为Bohner与Peterson所著Dynamic Equations on Time Scales（2001-05-04预备终稿），绝不是本书Kelley与Peterson合著Difference Equations第二版，已写入独立来源黑名单，详情见qa/2026-11-22-strict-qa-round24.md。该书可读PDF的出现不改变目标书Q1真实数学原页0、Q2原题0、Q3原图0。作者sample_kp.html及本书勘误真实附件仍不可读取，不能猜测第二版章节数学正文。

新增6项非数学来源回归方法；作者/出版社来源脚本现26项，加ElegantBook骨架15项，合计**41项工程/书目方法定义**，不混入Raffoul 971项。真实41/41Runner日志与完整同版数学译稿PDF终验均未完成。下一轮必须优先获得目标书的可验证版次、扉页目录以及数学原页，再开始Q1逐页与Q2数学审校。


## 2026-11-22 第25轮：第二版原数学来源仍未验证，新增CI防伪造准入

出版社与作者官方索引仍只能提供准确第二版书目信息（ISBN9780124033306），直接作者HTML与真实样章/勘误正文仍不可读；原PDF/DjVu未恢复。仓库创建qa/kelley-second-ed-source-provenance.json和scripts/audit_kelley_second_ed_source_provenance.py，在本书独立Actions中显式警告数学原页未认证、限制错误同作者书籍导入。真实数学Q1=0原页、Q2=0原题、Q3=0原图，未新增数学正文。既有15项工程+26项来源检测共41项非数学定义不变，也无真实Runner全部成功或XeLaTeX/PDF完整终验。第26轮必须先找到正确作者/书名/版次的源页后才能启动逐页数学质检。

