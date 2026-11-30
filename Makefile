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

.PHONY: atlas-calculus atlas-complex
atlas-calculus:
	cd topics/tongji-calculus-tikz && python3 scripts/check_atlas.py
	cd topics/tongji-calculus-tikz && TEXINPUTS=".:../../templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=../../build/$@ main.tex

atlas-complex:
	cd topics/complex-analysis-tikz && python3 scripts/check_atlas.py
	cd topics/complex-analysis-tikz && TEXINPUTS=".:../../templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=../../build/$@ main.tex

.PHONY: problem-solving-guide
problem-solving-guide:
	TEXINPUTS="books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ books/problem-solving-guide/main.tex

.PHONY: problem-solving-essence
problem-solving-essence:
	TEXINPUTS="books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) -bibtex \
		-outdir=build/$@ books/problem-solving-essence/main.tex

.PHONY: typical-problems-methods
typical-problems-methods:
	TEXINPUTS="books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) -bibtex \
		-outdir=build/$@ books/typical-problems-methods/main.tex

.PHONY: liang-math-analysis-exam-solutions
liang-math-analysis-exam-solutions:
	TEXINPUTS="exams/:books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ exams/liang-math-analysis-exam-solutions/main.tex

.PHONY: graduate-entrance-problems graduate-entrance-analysis graduate-entrance-algebra
graduate-entrance-problems: graduate-entrance-analysis graduate-entrance-algebra

graduate-entrance-analysis:
	TEXINPUTS="exams/:books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ exams/graduate-entrance-problems/analysis.tex

graduate-entrance-algebra:
	TEXINPUTS="exams/:books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ exams/graduate-entrance-problems/algebra.tex

.PHONY: selected-exercises-upper selected-exercises-lower
selected-exercises-upper selected-exercises-lower: selected-exercises-%:
	TEXINPUTS="books/:templates/elegantbook//:$$TEXINPUTS:" $(LATEXMK) \
		-outdir=build/$@ books/selected-exercises-solutions/$*/main.tex

.PHONY: selected-exercises-check selected-exercises-verify
selected-exercises-check:
	python3 books/selected-exercises-solutions/qa/check_source.py

selected-exercises-verify: selected-exercises-check
	$(MAKE) selected-exercises-upper
	$(MAKE) selected-exercises-lower
