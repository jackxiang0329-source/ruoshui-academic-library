ROOT := $(abspath ../../..)
TEXINPUTS := .:$(ROOT)/templates/elegantbook//:$(TEXINPUTS)
.PHONY: qa pdf clean
qa:
	python3 qa/check_companion.py
pdf: qa
	TEXINPUTS="$(TEXINPUTS)" latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
clean:
	latexmk -C main.tex
