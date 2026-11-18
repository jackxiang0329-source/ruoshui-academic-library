.DEFAULT_GOAL := pdf

.PHONY: pdf check clean

pdf:
	latexmk -xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode -file-line-error -outdir=build main.tex

check: pdf
	python3 tools/check.py build/main.pdf

clean:
	latexmk -C -outdir=build main.tex
