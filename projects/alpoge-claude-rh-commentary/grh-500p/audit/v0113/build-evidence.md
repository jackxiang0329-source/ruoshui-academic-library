# 独立附录实际构建证据

执行命令：
```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error uniform_bounds.tex
git hash-object uniform_bounds.tex
grep -nE '(^!|Undefined control sequence|undefined references|multiply-defined labels|Citation .* undefined|Reference .* undefined|Overfull|Missing character)' uniform_bounds.log
pdfinfo uniform_bounds.pdf
```
XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian)。
第一次运行退出0但有19.93608pt过宽行，已将阶乘恒等式改为独立陈列公式后重新编译。
最终实际结果（输出摘录）：
```text
EXIT=0
eafc592e3d469e5bf54a7468eb91e972f92d40e6
Running 'xdvipdfmx -E -o "uniform_bounds.pdf"  "uniform_bounds.xdv"'
uniform_bounds.xdv -> uniform_bounds.pdf
[1][2]
156700 bytes written
Latexmk: All targets (uniform_bounds.xdv uniform_bounds.pdf) are up-to-date
Pages:           2
```
上述 grep 无匹配；已渲染两页并目视检查。此处为原始构建结果摘录，不是完整日志。全文入口仍未编译验收。PDF 与完整日志未能通过当前 GitHub 文本接口直接归档。
