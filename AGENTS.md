# 中文书稿维护规范

1. 工作前阅读 `STATUS.md`、`docs/editorial-guide.md`、`docs/errata.md`；版权和用户当前指令优先。
2. 正式入口为 `main.tex`，统一使用 `book-style.tex`、ElegantBook 4.7、A4双面及XeLaTeX。
3. 保留四章350道习题及350份解答、272个不同的原作者答案题号、29条书目和8张图；不得为减少文件数丢失内容。
4. 读者正文不要出现“草稿、本轮、旧稿、待录、待核、下一断点”等项目语言。数学纠错须用中性“校勘说明”区分作者原印与独立更正。
5. 术语与中文语序遵循 `docs/editorial-guide.md`；不得以未经验证的全局替换改变数学含义。
6. 图示用TikZ并核对原书；提交后回读远端，做题号、数学环境和实际XeLaTeX/PDF校样检查。
7. 更新 `STATUS.md` 中的真实验收状态；详细逐页校勘保留在 `docs/eight-round-page-qa.md`。
8. 未获版权授权不得公开发行，未有成功构建日志不得宣称PDF达到出版要求。