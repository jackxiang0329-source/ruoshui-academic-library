# 第147轮：047—052鞋匠刀形、面积及等角中线主图精修

## 基线
读取第146轮README、质检规范、最新报告、目录、依赖索引、出版检查表、正文及共享图样式。正文8552b394168f922aa7e176546c13dbf8a91beb86、目录df40aa009693bb5aad24308046b8b11c20ace2c3、依赖b38f98712ba797e833fa91eaefa0f8af2198c7b0、共享样式fa41999ee2cb2dabe7006e95721bbe1a7c8a0331保持不变。六幅原图及共享样式本地git hash-object与远端逐一匹配。

|编号|处理|最终blob|
|---|---|---|
|047|新增两个圆心、相等半径t和底边两段尺寸|c85f67e9995cbf270763a5a2b4b83fe350a27bf7|
|048|等面积圆直径h双向尺寸线、端点与底边尺寸|c974e086dbb519bad1aabb1a41ece462c1236798|
|049|焦点与切点白底标注|43894f6c3e16514c97423fa0cd6c502fecc770c1|
|050|补U点并直接标注分割后两块面积4、5，白底标签|f5cf3202d2935366c90736c80316e96036974cb4|
|051|补三个垂足及直角标记|faed9ef9d16b52d62f6a03038451b66087ea574a|
|052|用虚线、点划线分别表示中线和角平分线|f929df75a33b5605efcff5c9aed362fff16230d3|

六幅修改已提交main，返回blob与本地最终实编译版本一致，随后再次读取六幅远端图源进行构型回归。

## 实际验收
- 本地两次运行bash compile.sh twins arbelos pappusellipse pappusarea viviani symmedian，分别编译原图和最终图。standalone临时包装、原共享样式、tikz、amsmath、amssymb、ctex(fontset=none)、Noto Serif CJK SC；xelatex -interaction=nonstopmode -halt-on-error，pdftoppm -png -r 180 -singlefile。六幅最终均为单页，尺寸见figure-audit-round147.json。实际目视初版彩色联系表、最终彩色及灰度联系表。最终日志 grep -En 'Warning|Overfull|Underfull|Missing character|Undefined' 无匹配；临时包装指定fontset=none，避免此前xeCJK字体重定义警告。仅此六图独立包装，不追认整书零警告。
- 实际调用audit_round147.js同一audit函数，90项断言通过（15/8/12/24/17/14），最大归一化残差2.6645352591003757e-15，容差2e-7。解析数字、分数及sqrt坐标，部分圆弧参数、动态点及投影独立重算；非全部TikZ指令形式验证，未单独运行Node入口，不替代一般数学证明。脚本提交7123e2244ca18b61442264c2951283cdd8c61c61。
- git ls-remote本轮实际失败（Could not resolve host: github.com）。第146轮CI 49131401183的build、audit、publication-figures、figure-render均失败，根因仍未定位。完整工作树未取得，未整书复编、未运行历史全量回归及完整结构审计。第125轮282页及115脚本仅为历史证据。
- 第141—147轮001—052连续52幅具备新视觉证据，不重算历次全书覆盖率；第124—139轮内部数学复核300/300保持，非独立专家终审，本轮未提高文献核验等级。

## 下一轮
续接053—060号主图，优先恢复工作树及CI，继续严格实测、逐页排版、历史全量回归、独立数学终审、语义去重及原始文献核验。
