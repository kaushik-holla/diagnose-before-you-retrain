PYTHON ?= python
PIP ?= $(PYTHON) -m pip
PYTEST ?= PYTHONPATH=src $(PYTHON) -m pytest
RUN_PY ?= PYTHONPATH=src $(PYTHON)

.PHONY: install data sim figures notebooks test paper all

install:
	$(PIP) install --no-build-isolation --no-deps -e .

data:
	$(RUN_PY) -m dbyr.public.acs --download

sim:
	$(RUN_PY) -m dbyr.cli sim

figures:
	$(RUN_PY) -m dbyr.cli figures

notebooks:
	$(RUN_PY) -m dbyr.cli notebooks

test:
	$(PYTEST) tests/

paper:
	$(RUN_PY) -m dbyr.cli paper

all: data sim figures notebooks test
