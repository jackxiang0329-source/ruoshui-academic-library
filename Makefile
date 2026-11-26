.DEFAULT_GOAL := all
LATEXMK = latexmk -xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode -file-line-error -outdir=build

.PHONY: all pdf hints check clean zhang-source-check zhang zhang-check

all: pdf hints

pdf:
	$(LATEXMK) main.tex

hints:
	$(LATEXMK) hints.tex

check: all
	python3 tools/check.py build/main.pdf build/hints.pdf

clean:
	latexmk -C -outdir=build main.tex hints.tex

# Zhang 教材独立编译，不改变原有默认目标。
zhang-source-check:
	python3 tools/check.py --zhang

zhang: zhang-source-check
	@kpsewhich elegantbook.cls >/dev/null || { echo '缺少官方 elegantbook.cls，请先安装 ElegantBook 模板。' >&2; exit 1; }
	$(LATEXMK) books/zhang-challenging-problems.tex

zhang-check: zhang
	python3 tools/check.py --zhang --zhang-pdf build/zhang-challenging-problems.pdf
