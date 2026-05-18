PYTHON=python
PROJECT_ROOT=$(shell pwd)

.PHONY: install
install:
	poetry install --no-root

.PHONY: test
test:
	@PYTHONPATH=$(PROJECT_ROOT) robot -P ./libraries -P ./resources -P ./ -P ./tests -d results -x junit-report.xml -T -v ENV:test --listener EndpointCoverageListener --listener "ExceptionTracebackListener;ERROR" ./tests

.PHONY: collect
collect:
	@PYTHONPATH=$(PROJECT_ROOT) robot -P ./libraries -P ./resources -P ./ -P ./tests -d results --dryrun ./tests

.PHONY: sync
sync:
	$(PYTHON) resources.sync.fetch_and_generate --env=test --spec-dir=resources/services/specs --service-dir=resources/services