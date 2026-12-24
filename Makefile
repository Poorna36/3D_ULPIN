PY ?= .venv/bin/python
export TMPDIR := $(CURDIR)/runs/.tmp

.PHONY: setup setup-nvidia setup-intel test test-backend test-site lint run
setup:
	test -x $(PY) || python3 -m venv .venv
	$(PY) -m pip install -q -e ".[dev,exchange]"
	cd frontend && npm ci --no-audit --no-fund

# The builds of ONNX Runtime replace each other; only one can be installed.
setup-nvidia: setup
	$(PY) -m pip uninstall -q -y onnxruntime onnxruntime-openvino
	$(PY) -m pip install -q onnxruntime-gpu

setup-intel: setup
	$(PY) -m pip uninstall -q -y onnxruntime onnxruntime-gpu
	$(PY) -m pip install -q onnxruntime-openvino

test: test-backend test-site

test-backend:
	mkdir -p $(TMPDIR)
	$(PY) -m pytest -q

test-site:
	cd frontend && npm test

lint:
	$(PY) -m ruff check src tests scripts experiments
	$(PY) scripts/check_docs.py
	cd frontend && npm run lint

run:
	./run.sh
