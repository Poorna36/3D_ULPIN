PY ?= .venv/bin/python
export TMPDIR := $(CURDIR)/runs/.tmp

.PHONY: setup setup-nvidia setup-intel test test-backend test-site lint run demo demo-check data models experiments reproduce
setup:
	test -x $(PY) || python3 -m venv .venv
	$(PY) -m pip install -q -e ".[dev]"
	cd frontend && npm ci --no-audit --no-fund

# The builds of ONNX Runtime replace each other; only one can be installed.
setup-nvidia: setup
	$(PY) backend/scripts/nvidia_runtime.py
	$(PY) -m pip uninstall -q -y onnxruntime onnxruntime-openvino
	$(PY) -m pip install -q "$$($(PY) backend/scripts/nvidia_runtime.py)"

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
	$(PY) -m ruff check backend ml .github/scripts
	$(PY) .github/scripts/check_docs.py
	$(PY) ml/check_claims.py
	cd frontend && npm run lint

run:
	./run.sh

# For showing the project live: a finished build and an empty registry
demo:
	./run.sh --demo

# In a second terminal, while `make demo` runs. OFFLINE=1 cuts the internet off.
demo-check:
	$(PY) -c "import playwright" 2>/dev/null || ($(PY) -m pip install -q -e ".[demo]" && $(PY) -m playwright install chromium)
	$(PY) backend/scripts/demo_check.py $(if $(OFFLINE),--offline --wait 5)

# --- Repeating the experiments. Pages, figures and slides are made from the results on the branch papers-and-docs ---
# COMPUTE=high runs E8 and E11 on an NVIDIA card and writes to ml/results/high/.
COMPUTE ?= normal
OPEN := ml/data
RUN := $(PY) -W ignore ml/experiments

data:
	$(PY) ml/experiments/fetch.py

models:
	test -f ml/models/photo/flair-tiny.onnx -a -f ml/models/photo/flair-large.onnx || $(PY) -m pip install -q -e ".[convert]"
	test -f ml/models/photo/flair-tiny.onnx || $(PY) -m ulpin3d.compute.fetch fetch flair-tiny
	test -f ml/models/photo/flair-large.onnx || $(PY) -m ulpin3d.compute.fetch fetch flair-large

experiments: data models
	mkdir -p $(TMPDIR)
	$(PY) -m pip install -q -e ".[experiments]"
	$(RUN)/E01_check_character/run.py
	$(RUN)/E02_keys/prepare.py $(OPEN)/swiss-dwellings-v3.0.0.zip $(OPEN)/swiss_flats.pkl
	$(RUN)/E02_keys/run.py $(OPEN)/swiss_flats.pkl
	$(RUN)/E03_defects/run.py
	$(RUN)/E04_provable/run.py
	$(RUN)/E05_floors/run.py $(OPEN)/nyc
	$(RUN)/E06_india/run.py $(OPEN)/osm/india_heights.csv
	$(RUN)/E07_units/prepare.py $(OPEN)/swiss-dwellings-v3.0.0.zip $(OPEN)/swiss_rooms.pkl
	ULPIN_THREADS=1 $(RUN)/E07_units/run.py $(OPEN)/swiss_rooms.pkl
	$(RUN)/E08_buildings/run.py $(OPEN)/nl --mode $(COMPUTE)
	$(RUN)/E09_ranking/run.py
	$(RUN)/E10_speed/run.py
	$(RUN)/E11_modes/run.py --mode $(COMPUTE)
	$(RUN)/E12_measured_heights/run.py $(OPEN)/osm/satellite_heights.csv

reproduce: experiments
	$(PY) ml/check_claims.py
