PYTHON=python
PROJECT_ROOT=$(shell pwd)

.PHONY: install
install:
	pip install -r requirements.txt

.PHONY: test
test:
	@PYTHONPATH=$(PROJECT_ROOT) pytest --env=dev --disable-warnings --ignore-glob=./tests/work_in_progress/* ./tests/*

.PHONY: collect
collect:
	@PYTHONPATH=$(PROJECT_ROOT) pytest -rAs --env=dev --collect-only --ignore-glob=./tests/work_in_progress/* ./tests/*

.PHONY: sync
sync:
	$(PYTHON) -m src.sync.fetch_and_generate --env=test --spec-dir=src/services/specs --service-dir=src/services