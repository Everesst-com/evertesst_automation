# Testing Strategy

This document describes the overall testing philosophy, test pyramid structure, and coverage goals for the Everesst automation suite.

---

## 1. Testing Philosophy

### 1.1 BDD (Behaviour-Driven Development) Style

All Robot Framework tests use BDD-style keywords with Given/When/Then structure:

```robot
Given I have a company, a contract and an agreement in place
And I add a performance with code 0471
When I recalculate the wage
Then I finalize the wages for the employee
And The Social risk declaration should contain both WECH002 and WECH005 with the risk SUB_RISK_004
```

This approach ensures:
- Tests are readable by non-technical stakeholders (payroll experts, business analysts)
- Test intent is clear without reading the implementation
- Tests serve as executable specifications

### 1.2 End-to-End First

The suite is deliberately end-to-end focused:
- Tests create real data in real test environments (no mocks for the primary test path)
- Each test exercises the full request-response cycle through the actual Everesst services
- The system validates real JSON payloads returned by live microservices

This is aligned with the Confluence specification: "End-to-end API testing with thorough validation."

### 1.3 Black Box API Testing

Tests interact with Everesst exclusively through its public and internal APIs. The suite does not:
- Access databases directly
- Mock internal service behavior (except the `MockAsyncClient` available for development)
- Inspect internal state not exposed via API

### 1.4 Explicit Exclusion of Mathematical Validation

From the Confluence specification (ID: 266535118):
> "Verifying the mathematical correctness of wage calculations" is OUT OF SCOPE.

The suite validates:
- ✅ Wage calculations are produced
- ✅ Correct wage codes appear in results
- ✅ Correct fractions and ratios (e.g., `worktimeFraction = 160/184`)
- ✅ Non-empty amounts exist
- ✅ Correct events are published to Pulsar
- ✅ Correct ASR scenarios and sub-risks are generated

The suite does NOT validate:
- ❌ That 2500 EUR base wage produces exactly X EUR net pay
- ❌ Exact social security contribution amounts

**Exception:** The work bonus (`workbonus.robot`) uses `WorkBonusCalculator` to independently recalculate and compare the expected work bonus against the system's output.

---

## 2. Testing Pyramid

```
                        ┌─────────┐
                        │  E2E /  │  ← Pulsar events, full payroll lifecycle
                        │ Pulsar  │     (E2E.robot)
                        └─────────┘
                    ┌───────────────────┐
                    │   API Integration │  ← Full API workflows
                    │     Tests         │     (basic, wage_workflow, ASR, etc.)
                    └───────────────────┘
                ┌───────────────────────────┐
                │     UI / Browser Tests    │  ← Business Configuration UI
                │   (business-config/*.robot) │
                └───────────────────────────┘
```

Note: This pyramid is inverted from the typical model. The Everesst suite prioritizes end-to-end API testing over isolated unit or integration tests because:
1. The business value is in validating complete payroll flows
2. The system is a distributed microservices platform; testing individual services in isolation does not capture cross-service integration failures
3. The Belgian payroll domain has complex rules that only manifest correctly when all services cooperate

---

## 3. Test Categories and Tags

### 3.1 Standard Tags

| Tag | Meaning |
|-----|---------|
| `Regression` | Core regression suite — must pass on every release |
| `WhiteCollar` | Tests involving white collar employees |
| `BlueCollar` | Tests involving blue collar employees |
| `ManagingDirector` | Tests for managing director agreements |
| `Student` | Student employment scenarios |
| `Flexi` | Flexi/occasional employment scenarios |
| `CompanyCar` | Tests involving company cars |
| `ASR` | Automatic social risk declaration tests |
| `PublicEvents` | Tests verifying Pulsar event publication |
| `Pulsar` | Direct Pulsar connectivity tests |
| `UI` | Browser-based Business Configuration UI tests |
| `WECH002`, `WECH003`, etc. | Specific ASR scenario type |
| `ZIMA001`, `ZIMA002` | Specific ASR illness scenario |
| `JC313`, `JC307`, etc. | Joint committee-specific tests |
| `ForceMajeure` | Force majeure unemployment tests |
| `EconomicUnemployment` | Economic unemployment tests |
| `C_XXXX` | TestRail case ID — used for result reporting |
| `PYP-XXXX` | JIRA ticket reference |

### 3.2 Environment Tags

No environment-specific tags exist — environment is controlled via `-e` flag, not test tags.

---

## 4. Coverage Goals

### 4.1 API Test Coverage Goals

| Area | Coverage Goal | Current Status |
|------|--------------|----------------|
| Basic wage calculation (all agreement types) | ✅ All types covered | ~80% |
| Wage workflow (finalization, group ops) | ✅ All scenarios covered | ~90% |
| ASR declarations (WECH, ZIMA) | Partial | ~40% |
| Payroll documents (payslips, remuneration slips) | Partial | ~30% |
| Pulsar public events | ✅ Core events covered | ~70% |
| Error/validation scenarios | ✅ Comprehensive | ~85% |
| Financial allocation | Partial | ~50% |
| Fiscal declarations (DMFA) | Partial | ~20% |
| Settlement and debts | Partial | ~40% |
| Work bonus | ✅ Covered | ~90% |
| Commutes and bicycle allowances | Partial | ~30% |

### 4.2 UI Test Coverage Goals

| Feature | Coverage Goal | Current Status |
|---------|--------------|----------------|
| Role-based access (PAYROLL_OFFICER, OPERATOR, CONFIGURATOR, BUSINESS_ANALYST) | ✅ All 4 roles tested | ~90% |
| Wage code card (view/edit) | ✅ Covered | ~90% |
| Wage concepts (Loonbegrip) | Partial | ~60% |
| Reference tables | Partial | ~30% |
| Download functionality | ✅ Covered | ~80% |
| Validation rules (min/max boundaries) | ✅ Covered for key concepts | ~70% |

### 4.3 Regression Suite (`-t Regression`)

The `Regression` tag marks the core set of tests that must always pass. As of 2026-08-28, the tagged tests cover:

**API Regression:**
- White Collar basic calculation + company car (`C_5332`)
- Blue Collar basic calculation (`C_5333`)
- WC + WC student + BC + BC student wage calculations (`C_5779`, `C_5780`)
- Managing Director calculation (`C_5781`)
- Wage scale calculation (`C_5782`)
- Flexi calculation (`C_5783`)
- JC313, JC307, JC310, JC306 calculations
- WECH002/005 (force majeure, economic unemployment BC) (`C_5770`, `C_5772`)
- WECH008 ACTIVA_BRUSSELS (`C_5774`)
- Public events for white collar employee after finalization (`C_6003`)

**UI Regression:**
- No UI tests currently have the `Regression` tag (all are tagged `UI`)

---

## 5. Test Data Strategy

### 5.1 Fresh Data Per Test

Each test creates new, unique entities with randomly generated ESS references (using UUID). This ensures:
- Tests are independent of each other
- Tests can run in any order
- No shared state between tests

**Implementation:** `random_reference(prefix)` generates `{prefix}-{uuid4}`.

### 5.2 Date-Relative Test Data

Test dates are computed relative to "now" using `get_date()`:

```python
# Agreement starting 6 months ago
start_date = get_date(months=-6, day=1)

# Wage period ending 4 months ago
wage_period_end_date = get_date(months=-4, day=31)
```

This ensures tests remain valid over time without hardcoded dates that expire.

**Exception:** Some ASR tests (WECH002/005 idempotency, `PYP-1142`) use specific hardcoded dates (e.g., `day=1, month=1` for current year, `day=1, month=10, year=2025` for past dates) because the business logic is time-sensitive.

### 5.3 BuilderFactory Pattern

All test data setup goes through `BuilderFactory` in `libraries/factory.py`, which:
- Tracks all created resources for easy reference
- Provides `create_full_setup()` for standard scenarios
- Supports fine-grained control for complex scenarios
- Allows `validate_responses=False` for negative testing

### 5.4 No Test Teardown

The suite has no teardown mechanism. Created test data persists in the test environment. This is a deliberate design choice:
- Simplifies test implementation (no cleanup code)
- Allows manual inspection of test data after failures
- Accepts the tradeoff of accumulating data over time

---

## 6. Test Isolation Strategy

### 6.1 API Test Isolation

- Each test creates its own company, person, agreement, and car
- ESS references are globally unique (UUID-based)
- Wage finalization is scoped to specific agreement/finalization group

### 6.2 Pulsar Event Isolation

- `Test Setup: Pulsar cleanup` drains ALL topics before each E2E test
- After cleanup, only events from the current test's entities are expected
- **Risk:** Parallel test execution would break isolation (not supported)

### 6.3 UI Test Isolation

- Each UI test opens a fresh browser instance (`New Browser`)
- Creates a new browser context per test (`New Context`)
- Company and agreement are created in `Suite Setup` (shared within a suite, not across suites)
- Login state is established fresh per test case

---

## 7. Continuous Integration Considerations

The suite is designed for CI/CD integration:

**Output artifacts:**
- `results/output-{YYYYMMDD-HHMMSS}.xml` — parseable by Robot Framework and JUnit consumers
- `results/junit-report.xml` — JUnit-compatible XML for CI systems
- `results/report.html` + `results/log.html` — human-readable artifacts
- `results/endpoint_coverage_{timestamp}.html` — API coverage report

**CI-specific concerns:**
- UI tests require a display (Xvfb or similar)
- Pulsar TLS certificates must be present and valid
- `.env` file or environment variables must be configured
- Poetry virtual environment must be activated

**See also:** [running-tests.md](./running-tests.md) for specific commands.

---

## 8. Test Naming Conventions

### 8.1 Test File Naming

| Pattern | Convention |
|---------|-----------|
| Feature tests | `{feature_name}.robot` (e.g., `basic.robot`, `commutes.robot`) |
| ASR tests | `ASR_{scenario}.robot` (e.g., `ASR_WECH002_005.robot`) |
| Error tests | `{entity}_errors.robot` (e.g., `structural_employee_agreement_errors.robot`) |
| UI tests | Descriptive Dutch names (e.g., `wagecodecard.robot`, `wageconceptvakantiegeld.robot`) |

### 8.2 Test Case Naming

Robot Framework test case names follow the pattern:
```
Verify that {subject} {action} {expected result}
```

Examples:
- `Verify that the wages calculation for Basic White Collar Employee with Company Car is happening`
- `Verify that the WECH002 and WECH005 are triggered correctly for a force majeure`
- `Verify that OPERATOR can view wage code card`

### 8.3 Keyword Naming

BDD-style keywords use plain English:
- Given: `I have a company, a contract and an agreement in place`
- When: `I recalculate the wage`
- Then: `The Social risk declaration should contain both WECH002 and WECH005`
- And: `I finalize the wages for the employee`
