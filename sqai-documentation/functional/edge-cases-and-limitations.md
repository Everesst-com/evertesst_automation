# Edge Cases & Limitations

This document covers error states, boundary conditions, known limitations, and unusual scenarios identified in the Everesst automation suite.

---

## 1. Loading & Timing Edge Cases

### 1.1 Wage Calculation Polling Timeout

- **Default timeout:** 60 seconds
- **Polling interval:** 2 seconds
- **Stability check:** Two consecutive identical result sets required
- **Risk:** If the backend takes > 60 seconds to produce a calculation, the test will fail with a timeout
- **Implementation:** `WageProcessWorkflow.wait_for_new_calculation()` in `resources/actions/wages.py`
- **Mitigation:** Timeout is configurable via `timeout_seconds` parameter in `validate_wage_results()`

### 1.2 Pulsar Event Timing

- **Event read timeout:** `timeout_milliseconds=700` (per message), `timeout_seconds=2` (total)
- **Risk:** Events published after the timeout window will be missed
- **Pattern used:** `break_on_first_occurrence=True` for some events (e.g., `WageCalculationCalculatedPublicEvent`) to return immediately after finding the first match
- **Cleanup requirement:** `pulsar_cleanup` must run before tests to avoid reading stale events from a previous run
- **Limitation:** If Pulsar is unavailable or TLS certificates expire, all E2E Pulsar tests will fail

### 1.3 UI Browser Timeouts

- **Global browser timeout:** 10 seconds (set in `login.resource`)
- **Field visibility timeout:** 1 second for Keycloak login page
- **Element wait timeout:** 5–10 seconds per assertion
- **Risk:** Slow UI responses will cause test failures before the page fully loads
- **Headless mode:** Tests run with `headless=false` — a display must be available. CI environments may need a virtual display (Xvfb)

---

## 2. Empty States

### 2.1 No Wage Calculation Results

When `wage_validation.results` is empty:
- **Cause:** Backend has not yet produced a calculation after agreement creation
- **Detection:** `Should Not Be Empty ${result}[wage_validation][results]`
- **Impact:** The test fails immediately; downstream assertions are not reached
- **Resolution:** Increase `timeout_seconds` or check if the agreement was correctly created

### 2.2 Empty Entity Sidecar JSON

If `capture_created_data` is never called in a test and `report_created=1`:
- **Behavior:** `end_test` detects `_captured_entities` is empty and skips JSON writing
- **Impact:** No entity report is generated; TestRail comment shows "(none)" for created entities

### 2.3 No Matching Pulsar Events

When `pulsar_event_reader_for_ess_ref()` returns an empty list:
- **Cause 1:** Event not yet published (race condition between finalization and Pulsar consumption)
- **Cause 2:** Incorrect ESS reference used for filtering
- **Cause 3:** Cleanup drained the event but finalization occurred after cleanup ran
- **Detection:** `Should Be True ${length}>0 msg="No event found for company: ..."`

---

## 3. Error States

### 3.1 API 4xx Errors (Validation Failures)

The `assert_response()` utility (`resources/utils/assertions.py`) raises `ExecutionException` on unexpected status codes unless `raise_on_fail=False`.

For intentional error testing (the `*_errors.robot` suites):
- `BuilderFactory(validate_responses=False)` suppresses automatic assertion
- The test manually inspects the response status and error payload

### 3.2 API 409 Conflict (Idempotency)

When creating resources that already exist:
- Default behavior: Retry up to 3 times with exponential backoff
- If `skip_if_exists=True` on the builder: checks existence first and returns existing resource
- **Limitation:** The ESS reference uniqueness check relies on the API returning a predictable 409; if the API changes its error code, the skip logic breaks

### 3.3 API 503 Service Unavailable

- Automatic retry with backoff: up to 3 retries
- If all retries fail: `ExecutionException` is raised, test fails
- **Impact:** Transient environment issues cause test flakiness

### 3.4 Token Expiry During Long Tests

- Token expiry: typically 300 seconds (5 minutes)
- `AuthManager` refreshes proactively (30s buffer before expiry)
- **Risk:** If a test generates long pauses (e.g., waiting for Pulsar events with long timeouts), the token may expire
- **Mitigation:** The `AsyncLock` in `AuthManager` prevents concurrent refresh calls

### 3.5 ExceptionTracebackListener Error Logging

When a keyword fails:
- **Behavior:** `end_keyword()` is called with `result.status == "FAIL"`
- **Action:** Full Python traceback is retrieved via `get_error_details(full_traceback=True)`
- **Logged at:** Configurable level — `--listener "ExceptionTracebackListener;ERROR"`
- **Limitation:** Only logs the LAST failed keyword's traceback, not all failures in a test

---

## 4. Known Limitations and Gaps

### 4.1 Skipped Joint Committees

Three joint committees are explicitly skipped in `basic.robot`:

| Joint Committee | Tag | Skip Reason |
|----------------|-----|-------------|
| `341` | `C_7244` | "Joint committee 341 is currently not implemented in the wage calculator" |
| `336` | `C_7245` | "Joint committee 336 is currently not implemented in the wage calculator" |
| `315` | `C_7246` | "Joint committee 315 is currently not implemented in the wage calculator" |

### 4.2 Regression Coverage Gaps

The following areas have no automated tests (from `regression_scenarios.md`):
- Blue collar flexi signaling
- Bicycle allowances in API tests
- Commutes (defined but not in regression set)
- Fictitious seniority
- European vacation
- Termination reasons (full matrix)
- Joint committees (full matrix)
- WDOC: individual account, fiscal slip, vacation certificates (API-level), employment certificate
- DMFA: groups insurance
- Finprof: all scenarios
- Belcotax: all scenarios
- BC (business configuration): legal changes, most voucher types, all compensation types
- ASR: ZIMA002, all WECH manual/modifying/cancelling variants, WECH008 manual variants
- Employer Social Security: Mu Global

### 4.3 Mathematical Validation Limitations

From the Confluence specification (ID 266535118):
> "Verifying the mathematical correctness of wage calculations" is explicitly OUT OF SCOPE for the test automation suite.

The suite validates that:
- Wage calculations are produced and have non-empty values
- The right wage codes appear in results
- Fractions and ratios are correct (e.g., `worktimeFraction`)

But it does NOT verify that the calculated amounts (EUR values) are mathematically correct — that responsibility is with the payroll engine itself.

Exception: The **work bonus** (`workbonus.robot` + `WorkBonusCalculator`) is one case where the automation suite DOES independently recalculate and compare the expected bonus amount.

### 4.4 No Blue Collar Flexi Tests

The `basic.robot` test suite does not have a test case for blue collar flexi contracts. Only white collar flexi (`C_5783`) is covered.

### 4.5 Non-Headless Browser Limitation

UI tests require a real display (`headless=false`). On headless CI servers:
- A virtual framebuffer (Xvfb) must be configured
- Or the tests must be run on a machine with a display
- This limits where UI tests can run

### 4.6 No Parallel Test Execution

The test suite is not configured for parallel execution. Running tests in parallel would cause:
- Shared Pulsar topics receiving events from multiple tests simultaneously
- The cleanup step draining events belonging to another test
- Race conditions in ESS reference assignment

### 4.7 `report_created` Default is `0`

When running via `Makefile` (`make test`), `report_created` is not passed, defaulting to `0`. Entity sidecar JSONs are only written when using `invoke api` / `invoke ui` which pass `-v report_created:1`.

### 4.8 Static Establishment Unit Number

All agreements use the hardcoded establishment unit `2194823651`. This means:
- Tests always create agreements under the same establishment unit
- If this unit is deleted from the environment, all agreement creation will fail
- There is no mechanism to generate or fetch valid establishment unit numbers

### 4.9 TLS Certificate Expiry

The Pulsar TLS certificates in `resources/api/pulsar/` have finite validity:
- `my-role.cert.pem` (2040 bytes)
- `my-role.key-pk8.pem` (3292 bytes)
- When these expire, all Pulsar-related tests will fail with TLS handshake errors

### 4.10 Angular Material ID Dependencies

Several UI tests rely on Angular Material-generated element IDs:
- `id=mat-input-5`, `id=mat-input-8`, `id=mat-input-9`, `id=mat-select-value-0`
- These IDs are assigned sequentially by Angular Material and can change if:
  - New form fields are added before the target field
  - The component order changes
  - The form is refactored

This makes these tests brittle and sensitive to UI layout changes.

---

## 5. Boundary Conditions

### 5.1 Date Boundaries

`get_date()` in `resources/utils/date_helpers.py` accepts relative parameters:
- `months=-6`: 6 months in the past
- `day=31`: Uses last day of month when month has fewer days (end-of-month logic)
- `month=1, day=31`: January 31st of current year

**Edge case:** When `months` shifts to February, `day=31` resolves to February 28/29 (pandas end-of-month logic).

### 5.2 SSIN Generation

The SSIN (`ssin(year, month, day)`) checksum calculation:
- For years ≥ 2000: `97 - ((base + 2_000_000_000) % 97)`
- For years < 2000: `97 - (base % 97)`
- Counter range: 1–999 (random)
- If checksum result = 0: uses 97 (as per Belgian NSSO specification)

### 5.3 IBAN Generation

Belgian IBANs must satisfy:
- National check: `bankcode * 10^7 + account_number mod 97` ≠ 0 (uses 97 if it would be 0)
- IBAN check: `98 - (rearranged_numeric mod 97)` where country code BE = 11 14

### 5.4 Work Bonus Quarter Boundaries

The `WorkBonusCalculator` has hardcoded thresholds for quarters `20261`, `20262`, `20263`. For any quarter outside these (including future quarters), a default fallback is used. This means work bonus tests may become inaccurate as legal rates change.

### 5.5 Wage Period End Date Boundaries

`_generate_monthly_periods()` in `WageProcessWorkflow`:
- Generates months from `start_date` through `end_date`
- Each period ends on the last day of its month
- If `start_date` and `end_date` are in the same month, only one period is generated

---

## 6. Input Validation Boundaries

### 6.1 Validated Invalid Values in UI

| Field | Invalid Boundary | Valid Range |
|-------|-----------------|-------------|
| Seniority months | ≤ 0 | ≥ 1 |
| Calculation month (vakantiegeld) | > 12 | 1–12 |
| Forfaitair percentage | > 100 | 0–100 |
| Distance km | < 0 | ≥ 0 |
| Period start/end | end < start | end ≥ start |

### 6.2 Not Validated / Assumed Valid

- Extremely large basic wages (e.g., 999,999 EUR/month)
- Future start dates (far future)
- Past start dates older than 10 years
- Non-Belgian postal codes

---

## 7. Data Isolation Limitations

### 7.1 Shared Test Environment

All test runs share the same test environment (not isolated per run). This means:
- Data created in one test run persists and may appear in subsequent runs
- If tests search broadly (not by specific ESS reference), they may find data from previous runs
- Pulsar topics are shared; cleanup at test start drains messages from all concurrent runs

### 7.2 No Teardown / Cleanup

The suite has **no teardown** mechanism to delete created test data (companies, persons, agreements, etc.). Every test run permanently creates new entities in the test environment. Over time:
- The test environment accumulates large amounts of test data
- Queries that scan all agreements may become slower
- Storage costs for test environments increase

### 7.3 Finalization Group Collision

`finalization_group` is set to `FG_{random 1-9}`. Because there are only 9 possible values and each test creates a new group, tests may end up sharing finalization groups. Group finalization tests may pick up agreements from other tests if they share a finalization group.
