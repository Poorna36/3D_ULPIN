PY ?= .venv/bin/python
export TMPDIR := $(CURDIR)/runs/.tmp

.PHONY: setup test test-backend test-site lint run
setup:
	test -x $(PY) || python3 -m venv .venv
	$(PY) -m pip install -q -e ".[dev,exchange]"
	cd frontend && npm ci --no-audit --no-fund

test: test-backend test-site

test-backend:
	mkdir -p $(TMPDIR)
	$(PY) -m pytest -q

test-site:
	cd frontend && npm test

lint:
	$(PY) -m ruff check src tests scripts
	$(PY) scripts/check_docs.py
	cd frontend && npm run lint

run:
	./run.sh
