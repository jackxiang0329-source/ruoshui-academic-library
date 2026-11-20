.DEFAULT_GOAL := all
LATEXMK = latexmk -xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode -file-line-error -outdir=build

.PHONY: all pdf hints check clean source-qa

all: pdf hints

pdf:
	$(LATEXMK) main.tex

hints:
	$(LATEXMK) hints.tex

source-qa:
	python3 tools/check_independent_proofs.py

check: source-qa all
	python3 tools/check.py build/main.pdf build/hints.pdf

clean:
	latexmk -C -outdir=build main.tex hints.tex
