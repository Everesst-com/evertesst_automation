# Running Tests

This document covers all commands, environment setup, CI pipeline integration, and debugging techniques for the Everesst test automation suite.

---

## 1. Prerequisites

### 1.1 Python Version

Python ≥ 3.13 is required (specified in `pyproject.toml`):
```toml
requires-python = ">=3.13,<4.0"
```

Check your version:
```sh
python --version  # Must be 3.13.x or higher
```

### 1.2 Poetry

Install Poetry:
```sh
pip install poetry
```

### 1.3 Install Dependencies

```sh
poetry install --no-root
```

This installs all dependencies from `poetry.lock` into a virtual environment.

### 1.4 Activate Virtual Environment

**PowerShell (Windows):**
```powershell
poetry env activate
```

If execution policy blocks scripts:
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Unrestricted
```

**Linux/macOS:**
```sh
eval $(poetry env activate)
```

### 1.5 Initialize Browser Automation (First Time, UI Tests Only)

```sh
rfbrowser init
```

This downloads Playwright browser binaries. Required only once per environment.

### 1.6 Create `.env` File

Create `.env` at the project root (see `README.md` template):

```env
OAUTH_CLIENT_ID=your_client_id
OAUTH_CLIENT_SECRET=your_client_secret
OAUTH_USERNAME=your_username
OAUTH_PASSWORD=your_password

TEST_URL=https://test.everesst.example.com
TEST2_URL=https://test2.everesst.example.com
TEST3_URL=https://test3.everesst.example.com
TEST4_URL=https://test4.everesst.example.com
TOKEN_URL=https://auth.everesst.example.com/openid-connect/token

TESTRAIL_URL=https://everesst.testrail.io
TESTRAIL_USER=your.email@example.com
TESTRAIL_API_TOKEN=your_testrail_api_token
```

---

## 2. Task Commands (`invoke`)

The project uses [PyInvoke](https://www.pyinvoke.org/) for cross-platform task automation.

### 2.1 List All Tasks

```sh
invoke --list
```

Output:
```
Available tasks:

  api               Run Robot Framework tests located in the tests/ directory.
  collect           Collect and display all tests without running them
  install           Install project dependencies from requirements.txt
  ReportToTestRail  Read Robot Framework output and report results to TestRail
  sync              Fetch and generate service specifications
  terminal          Open an interactive terminal session with the project environment
  ui                Run Robot Framework tests located in the business-configuration/ directory.
```

### 2.2 Install Dependencies

```sh
invoke install
# or: poetry install
```

---

## 3. Running API Tests

### 3.1 Run All API Tests

```sh
invoke api
```

Equivalent to:
```sh
robot -P ./libraries -P ./resources -P ./ -P ./tests \
  -d results -x junit-report.xml -T \
  -v ENV:test -v report_created:1 \
  --listener EndpointCoverageListener \
  ./tests
```

### 3.2 Run with Tag Filter

```sh
invoke api --tag-name=Regression
invoke api -t WhiteCollar
invoke api -t "Regression AND WhiteCollar"
invoke api -t "ASR"
invoke api -t "C_5332"
```

The `-i` (include) flag is passed to Robot Framework.

### 3.3 Run Against Specific Environment

```sh
invoke api --env-name=test2
invoke api -e test3
invoke api -e test4
```

### 3.4 Combining Options

```sh
invoke api -t Regression -e test2
invoke api --tag-name=ASR --env-name=test4
```

---

## 4. Running UI Tests

### 4.1 Run All UI Tests

```sh
invoke ui
```

Equivalent to:
```sh
robot -P ./libraries -P ./resources -P ./ -P ./business-configuration \
  -d ui-results -x junit-report.xml -T \
  -v ENV:test -v report_created:1 \
  --listener EndpointCoverageListener \
  ./business-configuration
```

### 4.2 Run with Tag Filter

```sh
invoke ui --tag-name=UI
invoke ui -t C_7791
```

### 4.3 Run Against Specific Environment

```sh
invoke ui --env-name=test2
invoke ui -e test2
```

### 4.4 Display Requirements for UI Tests

UI tests run with `headless=false`. Ensure a display is available:

**Linux with Xvfb:**
```sh
export DISPLAY=:99
Xvfb :99 -screen 0 1920x1080x24 &
invoke ui
```

---

## 5. Collect Mode (Dry Run)

Lists all available tests without executing them:

```sh
invoke collect
```

Equivalent to:
```sh
robot -P ./libraries -P ./resources -P ./ -P ./tests -d results --dryrun ./
```

Useful for:
- Verifying test discovery
- Inspecting test organization
- Debugging import errors without running tests

---

## 6. Sync API Specifications

Fetches the latest OpenAPI specs and regenerates service client files:

```sh
invoke sync
# or: invoke sync --env-name=test2
```

**Note:** Run this after Everesst's API changes. Do NOT edit the generated files in `resources/services/` manually.

---

## 7. Report to TestRail

After running tests (API or UI), report results:

```sh
invoke ReportToTestRail
```

The script prompts:
```
Enter the amount of days to go back [0]:
```

- `0` = today's results
- `1` = yesterday's results
- etc.

**Requirements:**
- Must have run `invoke api` and/or `invoke ui` first (these set `report_created=1`)
- `results/output-{YYYYMMDD}-*.xml` or `ui-results/output-{YYYYMMDD}-*.xml` must exist
- `.env` must have valid `TESTRAIL_URL`, `TESTRAIL_USER`, `TESTRAIL_API_TOKEN`

---

## 8. Makefile Commands (Alternative)

The `Makefile` provides platform-native commands (primarily for Linux CI):

| Command | Description |
|---------|-------------|
| `make install` | `poetry install --no-root` |
| `make test` | Full API test run (without `report_created`) |
| `make collect` | Dry run to collect tests |
| `make sync` | Sync API specs for test environment |

**Note:** `make test` does NOT pass `-v report_created:1`, so entity sidecar JSONs are not written. Use `invoke api` for full reporting.

---

## 9. Running Individual Test Files

To run a specific test file directly with Robot Framework:

```sh
# Activate the poetry environment first
poetry env activate

# Run a specific suite
robot -P ./libraries -P ./resources -P ./ -P ./tests \
  -d results \
  -v ENV:test \
  --listener EndpointCoverageListener \
  tests/basic.robot

# Run a specific test case by name
robot -P ./libraries -P ./resources -P ./ -P ./tests \
  -d results \
  -v ENV:test \
  --test "Verify that the wages calculation for Basic White Collar Employee with Company Car is happening" \
  ./tests
```

---

## 10. Running with the Interactive Terminal

The CLI terminal allows manual API exploration:

```sh
invoke terminal
# or: python terminal
```

Provides menu-driven access to:
- Clean all Pulsar messages (drain topics)
- Read and browse Pulsar events by event type

---

## 11. Output Files

After running tests, the following files are produced:

### 11.1 API Tests (in `results/`)

| File | Description |
|------|-------------|
| `output-{YYYYMMDD-HHMMSS}.xml` | Robot Framework output XML (for TestRail reporting) |
| `report.html` | Human-readable summary report |
| `log.html` | Detailed keyword-level execution log |
| `junit-report.xml` | JUnit-compatible XML for CI systems |
| `endpoint_coverage_{YYYYMMDD-HHMMSS}.html` | API endpoint coverage report |
| `entity-reports-{YYYYMMDD}/{TestName}.json` | Per-test entity sidecar (if `report_created=1`) |

### 11.2 UI Tests (in `ui-results/`)

Same structure as API tests but in the `ui-results/` directory.

### 11.3 Log Files (CLI Terminal)

```
logs/cli_{YYYYMMDD_HHMMSS}.log
```

---

## 12. Environment Variable Debugging

To verify configuration is loaded correctly:

```sh
python -c "
from resources.config.loader import ConfigLoader
config = ConfigLoader().load('test')
print(config)
"
```

This will show the resolved configuration for the `test` environment with all env vars substituted.

---

## 13. CI Pipeline Integration

### 13.1 Recommended CI Steps

```yaml
steps:
  - name: Install Python 3.13
    uses: actions/setup-python@v4
    with:
      python-version: '3.13'

  - name: Install Poetry
    run: pip install poetry

  - name: Install dependencies
    run: poetry install --no-root

  - name: Setup display (for UI tests)
    run: |
      Xvfb :99 -screen 0 1920x1080x24 &
      export DISPLAY=:99
    # Only needed for UI tests

  - name: Run API tests
    env:
      TEST_URL: ${{ secrets.TEST_URL }}
      TOKEN_URL: ${{ secrets.TOKEN_URL }}
      OAUTH_CLIENT_ID: ${{ secrets.OAUTH_CLIENT_ID }}
      OAUTH_CLIENT_SECRET: ${{ secrets.OAUTH_CLIENT_SECRET }}
      OAUTH_USERNAME: ${{ secrets.OAUTH_USERNAME }}
      OAUTH_PASSWORD: ${{ secrets.OAUTH_PASSWORD }}
    run: invoke api -t Regression

  - name: Upload test results
    uses: actions/upload-artifact@v3
    if: always()
    with:
      name: test-results
      path: results/

  - name: Report to TestRail
    run: |
      TESTRAIL_URL=${{ secrets.TESTRAIL_URL }}
      TESTRAIL_USER=${{ secrets.TESTRAIL_USER }}
      TESTRAIL_API_TOKEN=${{ secrets.TESTRAIL_API_TOKEN }}
      echo "0" | invoke ReportToTestRail
    if: success()
```

### 13.2 JUnit XML Integration

The `junit-report.xml` file (in `results/`) is compatible with:
- GitHub Actions test reports
- Jenkins JUnit plugin
- GitLab CI test reporting

### 13.3 GitHub Copilot Agent

The `.github/agents/robotframwork test generator.agent.md` file (13,124 bytes) contains an AI agent configuration for generating Robot Framework test files using GitHub Copilot. This assists developers in creating new tests following the suite's patterns.

---

## 14. Debugging Failed Tests

### 14.1 Reading the Log

Open `results/log.html` in a browser. This provides:
- Full keyword execution tree
- Input/output of every keyword call
- Error messages at the point of failure
- Timestamps for performance analysis

### 14.2 Entity Sidecar JSON

When a test fails and `report_created=1` was set, check:
```
results/entity-reports-{YYYYMMDD}/{TestName}.json
```

This file shows exactly which company, person, and agreement were created. You can use these IDs to manually inspect the test environment.

### 14.3 ExceptionTracebackListener Output

When `--listener "ExceptionTracebackListener;ERROR"` is active, failed keyword details are logged at ERROR level. In `log.html`, filter by level `ERROR` to see:
- Which keyword failed
- The full Python traceback

### 14.4 Endpoint Coverage Report

Open `results/endpoint_coverage_{timestamp}.html` to see:
- Which APIs were hit during the failing test run
- Which endpoints had failures (red rows)
- How many times each endpoint was called

### 14.5 Running a Single Failing Test

```sh
robot -P ./libraries -P ./resources -P ./ -P ./tests \
  -d results \
  -v ENV:test \
  -v report_created:1 \
  --listener "ExceptionTracebackListener;DEBUG" \
  --test "Verify that the WECH002 and WECH005 are triggered correctly for a force majeure" \
  tests/ASR_WECH002_005.robot
```

Using `DEBUG` level gives maximum traceback detail.

### 14.6 PYTHONPATH Issues

If imports fail:
```sh
# Ensure PYTHONPATH includes all library directories
export PYTHONPATH=$(pwd):$(pwd)/libraries:$(pwd)/resources:$(pwd)/tests
```

Or use the `invoke` commands which set PYTHONPATH automatically.

### 14.7 Poetry Environment Issues

```sh
# Check which Python is being used
poetry env info

# Recreate the environment
poetry env remove python
poetry install --no-root
```

### 14.8 Pulsar Connection Issues

If Pulsar tests fail with TLS errors:
1. Check certificate expiry: `openssl x509 -in resources/api/pulsar/my-role.cert.pem -noout -dates`
2. Verify the Pulsar URL is reachable: `curl -k https://pulsar-tst02-sni.everesst.cegeka.com:443`
3. Check if the role has permission for the tested topics

### 14.9 Token/Auth Issues

If tests fail with 401 Unauthorized:
1. Verify `.env` credentials are correct
2. Check token URL is reachable
3. Verify OAuth client is configured for ROPC grant

```sh
# Test token acquisition manually
curl -X POST "${TOKEN_URL}" \
  -d "grant_type=password&client_id=${OAUTH_CLIENT_ID}&client_secret=${OAUTH_CLIENT_SECRET}&username=${OAUTH_USERNAME}&password=${OAUTH_PASSWORD}"
```

### 14.10 Config Loading Debug

```sh
python -c "
from resources.config.loader import ConfigLoader
import os
# Check env vars
print('TEST_URL:', os.getenv('TEST_URL'))
print('TOKEN_URL:', os.getenv('TOKEN_URL'))
# Load config
config = ConfigLoader().load('test')
print('Loaded config:', {k: v[:20]+'...' if isinstance(v, str) and len(v) > 20 else v for k, v in config.items()})
"
```

---

## 15. Test Data Recovery

If a test fails midway and leaves partial data in the environment:

1. Use the entity sidecar JSON to find created entity IDs
2. Use the interactive terminal (`invoke terminal`) to inspect or clean up data
3. Or use the CLI (`cli/__main__.py`) to interact with the environment manually

**Note:** There is no automated cleanup — manual inspection is required for failed test data.
