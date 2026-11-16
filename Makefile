VOLUMES := vol1 vol2 vol3
LECTURES := lectures-upper lectures-lower
LATEXMK = latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error

.PHONY: all $(VOLUMES) $(LECTURES) advanced
all: $(VOLUMES)

$(VOLUMES):
	TEXINPUTS="books/exercise-drills/:books/:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ books/exercise-drills/$@/main.tex

$(LECTURES): lectures-%:
	TEXINPUTS="books/:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ books/lecture-notes/$*/main.tex

advanced:
	cd books/advanced-analysis-1000 && latexmk -xelatex \
		-interaction=nonstopmode -halt-on-error -outdir=../../build/$@ main.tex
