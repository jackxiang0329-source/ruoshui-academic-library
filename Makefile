VOLUMES := vol1 vol2 vol3

.PHONY: all $(VOLUMES) lectures-upper lectures-lower
all: $(VOLUMES)

$(VOLUMES):
	latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error \
		-outdir=build/$@ $@/main.tex

lectures-upper lectures-lower: lectures-%:
	latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error \
		-outdir=build/$@ lecture-notes/$*/main.tex
