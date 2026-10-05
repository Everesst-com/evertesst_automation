# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Robot Framework test automation for the Everesst payroll platform: API tests in `tests/`, UI (Browser library) tests in `business-configuration/`. Python 3.13, dependencies via Poetry, tasks via PyInvoke (`tasks.py`).

## Commands

```sh
poetry install --no-root          # install deps
rfbrowser init                    # first time only, for UI tests
invoke api [-t TAG] [-e ENV]      # API tests: pabot, 4 processes, --testlevelsplit, results in results/
invoke ui  [-t TAG] [-e ENV]      # UI tests in business-configuration/, results in ui-results/
invoke collect                    # dry run (discovery only)
invoke sync [--env-name=ENV]      # fetch OpenAPI specs + regenerate resources/services/*.py
invoke ReportToTestRail           # push results/ to TestRail after a run
```

`-t` is a Robot include expression (`-t "Regression AND WhiteCollar"`, `-t C_6003`). `-e` selects an environment from `config/config.yaml` (`test`, `test2`, `test3`, `test4`; the tasks default to `test`).

Run a single test:

```sh
robot -P ./libraries -P ./resources -P ./ -P ./tests -d results -v ENV:test \
  --test "Exact test case name" ./tests
```

Always pass the `./tests` directory, not a single `.robot` file. `tests/__init__.robot` creates the global `${client}` in its Suite Setup, and every suite depends on it. To narrow to one file, add `--suite <SuiteName>`.

Credentials and URLs come from `.env` (gitignored). `config/config.yaml` refers to them as `${VAR}` placeholders, which `resources/config/loader.py` fills in.

## Architecture

**Layers (top to bottom):**

1. **`.robot` suites** (`tests/`): written as Gherkin-style keywords (`Given/When/Then`). Shared keywords live in `tests/resources/*.resource` (`wages.resource`, `pulsar.resource`, `career_breaks.resource`).
2. **Python keyword libraries**: `resources/test_helpers*.py` and the libraries in `libraries/`. Robot calls `async def` functions directly as keywords. Robot sees each function name as a keyword (`create_base_setup` → `Create Base Setup`).
3. **Builders** (`libraries/`): `BuilderFactory` (`libraries/factory.py`) creates and links `CompanyV2`, `PersonV2`, `AgreementV2`, `CompanyCarV2`, onboarding, performances and working-times builders with shared dates and finalization group. New test data should go through the factory. Pass `validate_responses=False` for negative/error tests.
4. **Workflows** (`resources/actions/`): `WageProcessWorkflow` (wage calculation/finalization) and `EventsWorkflow` (public events fetched through the services' test-support REST endpoints).
5. **Generated service clients** (`resources/services/*.py`): produced by `invoke sync` from OpenAPI specs in `resources/services/specs`. They are nested static classes that mirror the URL path, e.g. `TodoService.test_support.public_events.get(client)`. **Do not hand-edit these files**; regenerate them instead (generator: `resources/sync/generate.py`).
6. **HTTP client** (`resources/api/client.py`): async httpx with OAuth2 (`auth.py`) and an `ess_correlation_id` header. `resources/robot_client.py:init_client` builds it. A `MockAsyncClient` is also available.

**Public events (Pulsar):** events can be checked in two ways:
- **Pulsar reader** (`resources/test_helper_pulsar.py:read_pulsar_message`): reads `persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{topic}` from the earliest message and filters on `@type` and the ESS reference. The event → topic mapping is in `resources/api/pulsar/pulsar_events.py`; add new events there. Suites that use it set `Test Setup  Pulsar cleanup` (drains the topics through `pulsar_cleanup.py`) and `Test Teardown  Close Pulsar Client`. TLS certificates are in `resources/api/pulsar/`.
- **Test-support REST endpoints**, through `EventsWorkflow` / `resources/test_helpers_events.py`.

**Listeners:** `EndpointCoverageListener.py` records which API endpoints the run hit. `ExceptionTracebackListener.py` logs Python tracebacks. Both are wired in `tests/robot.toml` and the invoke tasks.

**Interactive tools (not tests):** `python -m cli` is a Pulsar message browser and cleaner. `invoke terminal` / `python terminal` is a menu-driven tool that creates companies, employees, agreements and wages on an environment.

## Conventions

- Every test case needs a TestRail case-id tag `C_<id>` (the case must exist in the TestRail "Automation" suite) plus functional tags such as `Regression`, `WhiteCollar`/`BlueCollar`, `PublicEvents` or `Pulsar`.
- `invoke api` runs tests in parallel at test level, so each test must create its own data and must not depend on another test.
- `sqai-documentation/` contains generated functional and testing documentation (feature inventory, coverage analysis, test-utilities reference). Use it for orientation, but it may lag behind the code.
- `.github/agents/` contains a Copilot agent definition for generating Browser-library UI tests in `business-configuration/`.
