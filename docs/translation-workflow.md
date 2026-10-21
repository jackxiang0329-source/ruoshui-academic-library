# ChatGPT / GitHub 增量翻译约定

项目仓库：https://github.com/jackxiang0329-source/math_tran

## 唯一基线

以仓库 `main` 分支对应书籍目录下的实际文件为准，开始修改前读取 `progress.md`、`quality-check.md` 和目标 TeX 章节。用 commit SHA 记录基线，避免跨对话或多轮质检出现回滚/覆盖。

## 每轮对话

1. 明确当前书籍目录和待处理章节；只读取、翻译、修改本轮需要的文件。
2. 翻译数学原文时校对全部公式、符号、解法、图像和文字；禁止编造无法读取的内容。
3. 仅更新变更的 `chapters/*.tex`、必要图片、进度和质检记录，提交一个可追溯的 Git commit。
4. 不再把全书 PDF 和源码 ZIP 作为常规聊天附件；GitHub Actions 负责 PDF。
5. 若仓库写入失败，明确报告失败并保留补丁，不得声称已完成同步。
6. 若构建失败，打开 Actions 日志修正错误，不能把失败的结果当作正式 PDF。
7. 最终交付时再生成一次完整源码包及核验后的 PDF。

## 重要限制

- GitHub 里的 private Release 需要授权，链接不是公开 CDN。
- 使用 Git 的增量提交保存源码历史，旧 commit 仍占据一定 Git 存储。
- 书籍二进制插图是必要资源，可能比较大；避免未经必要重复替换。
- 原书 PDF 本身可存放在单独的受控云盘，仅在需要时读取相关页。
