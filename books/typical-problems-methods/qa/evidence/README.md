# 数学分析中的典型问题与方法 · 逐题来源与质检数据

原目录有 **76 个 CSV/JSON 文件**，现已无损归并为 [BUNDLE.json](BUNDLE.json)，其中每条均含：

- `text`：原始 UTF-8 数据正文，包括各题号、页码和审校结果
- `sha`：合并前原文件的 Git Blob SHA-1
- `bytes`：合并前的原始字节数

现行 [check_structure.py](../../check_structure.py) 在内存中从 JSON 读取，并以 Git Blob SHA-1 和字节数校验对应原记录，继续进行原来的数学题号、来源页和结构核验。**合并不增加任何一次数学审校的证据，也不意味 PDF 成功编译。**

如果需要单独下载原 CSV/JSON，可在 [精简前 GitHub 备份](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-deep-simplify-2026-11-22/books/typical-problems-methods/qa/evidence/) 中按原文件名访问。
如需用 Python 提取某个记录（命令在本目录执行）：

```sh
python3 -c 'import json,sys; print(json.load(open("BUNDLE.json",encoding="utf-8"))["files"][sys.argv[1]]["text"],end="")' scan-audit-appendix.csv
```

注意：上述示例文件名是《题解精粹》的样例；另一本书可换成其目录中的实际文件名。
