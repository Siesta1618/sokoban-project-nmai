TEX      = main.tex
SECTIONS = $(wildcard sections/*.tex)
FIGS     = figures/hust-logo.pdf figures/ket-qua.png

all: main.pdf

main.pdf: $(TEX) $(SECTIONS) $(FIGS)
	tectonic -X compile $(TEX)

clean:
	rm -f main.pdf main.aux main.log main.out main.toc

.PHONY: all clean
