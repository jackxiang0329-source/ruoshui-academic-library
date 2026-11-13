VOLUMES := vol1 vol2 vol3

.PHONY: all $(VOLUMES)
all: $(VOLUMES)

$(VOLUMES):
	latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error \
		-outdir=build/$@ $@/main.tex
