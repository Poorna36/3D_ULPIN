PY ?= code/.venv/bin/python

.PHONY: code check tables slides paper
# The code and the result files, from the main branch. Needed once.
code:
	test -d code || git worktree add code pro1
	$(MAKE) -C code setup

check:
	$(PY) tools/check.py

# After an experiment was repeated
tables:
	$(PY) -c "import matplotlib" 2>/dev/null || $(PY) -m pip install -q "matplotlib>=3.8"
	$(PY) tools/results_page.py
	$(PY) tools/figures.py
	$(PY) tools/check.py --paper

# Overwrites changes made in PowerPoint
slides:
	$(PY) -c "import pptx" 2>/dev/null || $(PY) -m pip install -q "python-pptx>=1.0"
	$(PY) tools/slides.py

# Needs LaTeX, see paper/README.md
paper:
	cd paper && latexmk -pdf main.tex
