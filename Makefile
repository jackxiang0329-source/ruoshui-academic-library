# 统一构建入口
.DEFAULT_GOAL := all
LATEXMK ?= latexmk
LATEXFLAGS = -xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode -file-line-error
ROOT := $(CURDIR)
BUILD := $(ROOT)/build
COLLECTION := books/linear-algebra-1000
export TEXINPUTS := $(ROOT)/templates:$(ROOT):$(TEXINPUTS)

.PHONY: all pdf hints check clean book books list zhang-source-check zhang zhang-check
all: pdf hints

pdf:
	cd "$(COLLECTION)" && $(LATEXMK) $(LATEXFLAGS) -outdir="$(BUILD)" main.tex

hints:
	cd "$(COLLECTION)" && $(LATEXMK) $(LATEXFLAGS) -outdir="$(BUILD)" hints.tex

check: all
	python3 tools/check.py build/main.pdf build/hints.pdf

list:
	@for file in books/*/main.tex; do dirname "$$file" | sed 's|^books/||'; done

book:
	@test -n "$(BOOK)" && test -f "books/$(BOOK)/main.tex" || { echo "用法：make book BOOK=书籍目录名" >&2; exit 1; }
	@mkdir -p "$(BUILD)/$(BOOK)"
	cd "books/$(BOOK)" && $(LATEXMK) $(LATEXFLAGS) -outdir="$(BUILD)/$(BOOK)" main.tex

books:
	@set -e; for file in books/*/main.tex; do dir=$$(dirname "$$file"); $(MAKE) book BOOK="$$(basename "$$dir")"; done

clean:
	@rm -rf "$(BUILD)"

zhang-source-check:
	python3 tools/check.py --zhang

zhang: zhang-source-check
	@mkdir -p "$(BUILD)"
	cd books/zhang-challenging-problems && $(LATEXMK) $(LATEXFLAGS) -jobname=zhang-challenging-problems -outdir="$(BUILD)" main.tex

zhang-check: zhang
	python3 tools/check.py --zhang --zhang-pdf build/zhang-challenging-problems.pdf

.PHONY: audit
audit:
	python3 tools/check.py --audit-all
