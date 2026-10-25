# Steinerberger 中译进度

- 原版：*The Unreasonable Elegance of Mathematics*，Stefan Steinerberger，Springer，2025。
- 原版 PDF：239 个物理页；19 章。
- 唯一项目：`books/steinerberger-unreasonable-elegance-zh/`。
- 工作分支：`translation/steinerberger-elegance-zh`（第一次推送时创建）。
- 六批翻译：当前为 **第 1/6 批（文字初译完成至物理第 34 页；图片待补）**。

## 已录入的原文范围

| 原 PDF 物理页 | 原文部分 | 当前状态 |
|---|---|---|
| 1—5 | 封面、丛书、书名、ISBN/版权页 | 书目信息与版权声明录入，封面未照搬原图 |
| 6 | Anaximenes 致 Pythagoras 的引文 | 中文初译 |
| 7—8 | Preface（含两条脚注和致谢） | 中文初译 |
| 9—10 | Contents | 用 LaTeX 自动目录替代静态页码表；19 章章名尚待随正文逐章纳入 |
| 11—14 | Chapter 1, §§1.1—1.4（3 道练习） | 中文初译；图 1.1—1.3 图题已录入，原图未接入 |
| 15—26 | Chapter 2, §§2.1—2.7（11 道练习） | 中文初译；图 2.1 数字三角形重排，其余历史插图仅录入图题 |
| 27—34 | Chapter 3, §§3.1—3.6（8 道练习） | 中文初译；图 3.1—3.2 及章末漫画未接入；发现原书 10^100+1 位数笔误 |

## 下一真实断点

**原 PDF 物理第 35 页**，第 4 章 `4.1 People moving into houses` 起。第 1—3 章原版插图与卷首细节仍须专项复核，不把它们标记为通过。原著参考文献与索引需在后续批次补齐。

## 尚未完成

- 第 4—19 章、参考文献全条目、原书索引未译。
- 第 1—3 章的原版插图、历史文献照片、图 3.1—3.2 曲线及章末漫画尚未精确移植，现有正文只保留中文图题；图像审校阻塞。
- 公式、引文与历史术语尚需独立逐项终审。
- 尚无已核实的官方 XeLaTeX/PDF 成功构建与整书可复现验收。
- 此条状态只反映本轮有证据的范围，后续以上传实际 GitHub commit 为准。

## 远端构建核查（2026-10-25）

- PR：[#39（draft）](https://github.com/jackxiang0329-source/math_tran/pull/39)，对应工作分支，尚未合并主分支。
- 专属预览 Actions：[run 40201771517](https://github.com/jackxiang0329-source/math_tran/actions/runs/40201771517) 运行报告失败，两个 job 均无步骤/无可下载日志；没有形成可确认的 PDF 产物。
- 这不是数学终审成功或失败的证据；仍需复跑 catalog 检查及 XeLaTeX 编译。
