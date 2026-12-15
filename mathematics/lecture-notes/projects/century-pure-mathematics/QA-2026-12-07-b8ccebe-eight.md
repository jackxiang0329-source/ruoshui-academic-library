# 2026-12-07 八章现代证明专项质检

基线 `b8ccebe719c0afde5faa6d975d551eef866833a7`。仅编者现代证明，不作原刊复原。

C046 诱导首返变换保测与遍历；C188 二进加权弱型充要检验；C061 Hardy 压缩乘积缺陷及 Hankel 能量；C054 条件方差预算下单侧指数最大界；C047 循环卷积逆折叠；C059 分数阶谱能量半群积分；C060 对称椭圆系数单调性；C078 连接的相对独立平方。

## 核查边界

- 定理假设与证明：编辑内部核对，重点为首返的可逆性、加权弱型截断、压缩算子方向、指数上鞅有限停止、折叠绝对收敛、分数阶端点、椭圆竞争函数及标准概率空间条件核。非独立专家审核。
- 符号与参数：新增八块花括号、行内数学定界和显示数学定界粗查；局部证明仅限明确假设。
- 书目、史实、引用追溯：无新引用键；正则条件概率、谱定理、迹判据及有限停止等外部输入精确原文定位待核；不升级书目或原刊证据。
- 中文术语：编辑内部复核。
- 实际编译：未运行 XeLaTeX/Biber；不声称通过。

## 实际静态审计

实际调用仓库 audit 函数；前后完整输出逐项相同、errors=[]；逆向删除新增块后逐字符恢复原稿。净增 5241 个 UTF-16 代码单元。摘要如下（省略逐章节数数组，complete 为七维完整项数量）：

```json
{
  "errors": [],
  "candidateIds": 336,
  "evidenceIds": 268,
  "chapterCount": 100,
  "uniqueChapterIds": 100,
  "registerRows": 100,
  "registerMatchesMain": true,
  "c336Trial": {
    "chapters": 1,
    "labels": [
      "C336"
    ],
    "sections": 14,
    "exercises": 15,
    "solutions": 15
  },
  "c177Trial": {
    "chapters": 1,
    "labels": [
      "C177"
    ],
    "sections": 14,
    "exercises": 15,
    "solutions": 15
  },
  "exercises": 1500,
  "solutions": 1500,
  "bibKeys": 136,
  "selectionIds": 140,
  "complete": 6,
  "partial": 100,
  "unscored": 34
}
```

正式入选0/100、正式候补0/50。原刊证据及独立复核仍为后续门槛。
