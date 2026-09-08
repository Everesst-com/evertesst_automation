# Test Suite Inventory

This document provides a complete inventory of every test file, its purpose, and all test cases within it.

---

## 1. API Test Suites (`/tests/`)

Suite-level setup is defined in `tests/__init__.robot`:
- Initializes `AsyncClient` for the target environment
- Generates a per-session `correlation_id` UUID
- Sets `${ENV}`, `${report_created}`, `${client}` as global variables
- Records suite metadata: Environment name and base URL

---

### 1.1 `basic.robot` — Basic Wage Calculation

**Purpose:** Validates that wage calculations execute correctly for all supported employee/agreement types and joint committees.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| White Collar Employee + Company Car | C_5332 | WhiteCollar, CompanyCar, Regression |
| Blue Collar Employee (no car) | C_5333 | BlueCollar, Regression |
| Student White Collar | C_5779 | Student, WhiteCollar, Regression |
| Student Blue Collar | C_5780 | Student, BlueCollar, Regression |
| Managing Director + Company Car | C_5781 | ManagingDirector, Regression |
| White Collar + Wage Scale (PC200) | C_5782 | WageScale, Regression |
| Flexi Contract | C_5783 | Flexi, Regression |
| Joint Committee 341 | C_7244 | JC341 (**SKIPPED**) |
| Joint Committee 336 | C_7245 | JC336 (**SKIPPED**) |
| Joint Committee 315 | C_7246 | JC315 (**SKIPPED**) |
| Joint Committee 313 | C_7247 | JC313, Regression |
| Joint Committee 307 (WC) | C_7248 | JC307, Regression |
| Joint Committee 307 (BC) | C_9315 | JC307, BlueCollar, Regression |
| Joint Committee 306 (WC) | C_9094 | JC306, Regression |
| Joint Committee 306 (BC) | C_9119 | JC306, BlueCollar |
| Joint Committee 306 (Flexi) | C_9122 | JC306, Flexi |
| Joint Committee 310 (WC) | C_9123 | JC310, Regression |
| Joint Committee 310 (BC) | C_9124 | JC310, BlueCollar |
| Joint Committee 310 (Flexi) | C_9125 | JC310, Flexi |

---

### 1.2 `wage_workflow.robot` — Wage Lifecycle

**Purpose:** Tests the complete wage calculation and finalization lifecycle.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

Key test scenarios (exact cases from file):
- Initial wage calculation
- New trigger from performances
- New trigger from working times
- Cancel and re-validate
- Individual finalization
- Group finalization
- Group finalization with exclusions

---

### 1.3 `E2E.robot` — End-to-End Public Events

**Purpose:** Validates complete Pulsar event publication across the full payroll lifecycle.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `event_catalog.py`, `json_helpers.py`, `ExceptionTracebackListener.py`

**Resources:** `tests/resources/pulsar.resource`

**Test Setup:** `Pulsar cleanup` (drains all Pulsar topics)  
**Teardown:** `Close Pulsar Client ${pulsar_client}`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| White Collar employee — all public events after finalization | C_6003 | WhiteCollar, PublicEvents, Regression, Pulsar |
| White Collar + Company Car — all public events | — | WhiteCollar, CompanyCar, PublicEvents |
| White Collar + Debts — all public events | — | WhiteCollar, Debt, PublicEvents |
| Blue Collar — all public events | — | BlueCollar, PublicEvents |
| Flexi — all public events | — | Flexi, PublicEvents |
| Managing Director — all public events | — | ManagingDirector, PublicEvents |

---

### 1.4 `ASR_WECH002_005.robot` — Force Majeure / Economic Unemployment

**Purpose:** Tests WECH002/005 ASR declaration scenarios.

**Libraries:** `test_helpers_asr.py`, `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`, `Collections`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| WECH002/005 for force majeure | C_5770 | ASR, WECH002, WECH005, WhiteCollar, ForceMajeure, Regression |
| WECH002/005 for economic unemployment (WC) | C_5771 | ASR, WECH002, WECH005, WhiteCollar, EconomicUnemployment |
| WECH002/005 for economic unemployment (BC) | C_5772 | ASR, WECH002, WECH005, BlueCollar, EconomicUnemployment, Regression |
| WECH002 not triggered (previous exists) | C_12197 | ASR, PYP-1142 |
| WECH002 triggered (previous + full-time credit leave) | C_12198 | ASR, PYP-1142 |

---

### 1.5 `ASR_WECH003_006.robot` — Involuntary Part-Time

**Purpose:** Tests WECH003/006 ASR declaration scenarios.

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| WECH003/006 triggered (guaranteed income + hours change) | C_5773 | ASR, WECH003, WECH006, WhiteCollar, ForceMajeure |
| WECH003 not triggered (previous IPT period) | C_12199 | ASR, PYP-1142 |

---

### 1.6 `ASR_WECH008.robot` — Activation Allowance

**Purpose:** Tests WECH008 ASR declaration for Brussels activation allowances.

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| WECH008 for ACTIVA_BRUSSELS | C_5774 | ASR, WECH008, WhiteCollar, ACTIVA_Brussels, Regression |
| WECH008 for ACTIVA_BRUSSELS_PLUS | C_5775 | ASR, WECH008, WhiteCollar, ACTIVA_Brussels_Plus |
| WECH008 for ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY | C_5776 | ASR, WECH008, WhiteCollar, ACTIVA_Brussels_Reduced_Work_Ability |

---

### 1.7 `ASR_WECH009_010.robot` — Youth/Senior Reduction

**Purpose:** Tests WECH009/010 declarations for age-related employment reductions.

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| WECH009/010 for youth employee (≤25) + calendar 0462 | — | ASR, WECH009, WECH010 |
| (Additional cases from file) | — | — |

---

### 1.8 `ASR_ZIMA001.robot` — Illness Declarations

**Purpose:** Tests ZIMA001 ASR scenario for illness/accident declarations.

**Libraries:** `test_helpers_asr.py`, `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.9 `ASR_ZIMA002_006.robot` — Illness + Progressive Work Resumption

**Purpose:** Tests ZIMA002 with progressive work resumption scenarios.

---

### 1.10 `calculation_events.robot` — Wage Calculation Domain Events

**Purpose:** Tests that the correct domain events are emitted during wage calculation.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `test_helpers_events.py`, `ExceptionTracebackListener.py`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| WageCalculationCalculatedPublicEvent emitted (valid) | — | WhiteCollar |
| Invalid wage calculation event emitted | — | WhiteCollar |
| WageCalculationFinalizedPublicEvent emitted | — | WhiteCollar |

Key assertions: `calculationTimestamp`, `agreementType`, `companyEssReference` present in events.

---

### 1.11 `career_break.robot` — Career Break Scenarios

**Purpose:** Tests career break configurations (illness, progressive work resumption, time credit).

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

**Resources:** `tests/resources/career_breaks.resource`

---

### 1.12 `commutes.robot` — Commute Allowances

**Purpose:** Tests transport allowance configurations for various commute types.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.13 `company_car_errors.robot` — Company Car Validation

**Purpose:** Tests validation errors when company cars are incorrectly configured.

**Libraries:** `test_helpers_todos.py`, `test_helpers.py`, `ExceptionTracebackListener.py`

Key scenarios:
- Incorrect car usage type
- Incorrect usage for managing director
- Flexi worker + company car (not allowed)

---

### 1.14 `company_errors.robot` — Company Validation

**Purpose:** Tests validation errors during company creation.

**Libraries:** `test_helpers_todos.py`, `test_helpers.py`, `ExceptionTracebackListener.py`

Key scenarios:
- Incorrect company number
- Invalid country code
- Invalid company name
- Invalid language code

---

### 1.15 `debts.robot` — Debt Withholding

**Purpose:** Tests creation and recovery of employee debts from wages.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.16 `EmployerSocialSecurityPublicEvent.robot` — Employer SS Events

**Purpose:** Tests employer social security public events published after wage finalization.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.17 `Financial Allocation.robot` — Financial Allocation

**Purpose:** Tests cost allocation, accounting division assignment, and pre-invoicing integration.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `test_helpers_events.py`, `ExceptionTracebackListener.py`

---

### 1.18 `managing_director_errors.robot` — Managing Director Validation

**Purpose:** Tests validation errors for managing director agreements.

**Libraries:** `test_helpers_todos.py`, `test_helpers.py`, `ExceptionTracebackListener.py`

Key scenarios:
- Incorrect imposed gross wage
- Incorrect paid expenses
- Incorrect stock options and values
- Incorrect seniority date

---

### 1.19 `new_endpoints.robot` — New API Endpoint Tests

**Purpose:** Catch-all for newly added API endpoints. Tests are added here as new endpoints are introduced.

**Libraries:** `test_helpers.py`, `ExceptionTracebackListener.py`

---

### 1.20 `occasional_employee_agreement_errors.robot` — Flexi Agreement Validation

**Purpose:** Tests validation errors for occasional (flexi) employee agreements.

**Libraries:** `test_helpers_todos.py`, `test_helpers.py`, `ExceptionTracebackListener.py`

Key scenarios:
- Incorrect termination reason
- Incorrect joint committee
- Invalid period configuration

---

### 1.21 `payment_slip.robot` — Payslip Generation

**Purpose:** Tests payslip creation and verification after wage finalization.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.22 `person_errors.robot` — Person Validation

**Purpose:** Tests validation errors for person creation.

**Libraries:** `test_helpers_todos.py`, `test_helpers.py`, `ExceptionTracebackListener.py`

Key scenarios:
- Invalid address (non-Belgian postal code)
- Invalid civil state
- Invalid involuntary part-time
- Invalid fiscal volunteerism amount
- Invalid region
- Multiple errors simultaneously

---

### 1.23 `public_events_pulsar.robot` — Pulsar Smoke Test

**Purpose:** Smoke test for Pulsar connectivity and basic event reading.

**Resources:** `tests/resources/pulsar.resource`

---

### 1.24 `Reimbursements.robot` — Wage Reimbursements

**Purpose:** Tests all reimbursement wage code types.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

Codes covered (from `resources/wage_codes.py`):
- 510: `CONTRIBUTION_SOCIAL_FUND_REIMBURSEMENT`
- 511: `TRADE_UNION_MEMBERSHIP_FEES_REIMBURSEMENT`
- 516: `WITHHOLDING_PERSONNEL_UNION_REIMBURSEMENT`
- 519: `BAIL_REIMBURSEMENT`
- 520: `GUARANTEE_REIMBURSEMENT`
- 523: `DEDUCTION_WORK_CLOTHES_REIMBURSEMENT`
- 567: `PERSONAL_CONTRIBUTION_FOR_SUPPLEMENTARY_PENSION_REIMBURSEMENT`
- 595: `DEBT_REIMBURSEMENT`
- 5099: `PERSONAL_CONTRIBUTION_HOSPITAL_INSURANCE_FAMILY_REIMBURSEMENT`

---

### 1.25 `Remuneration slip.robot` — Remuneration Slip (Managing Director)

**Purpose:** Tests remuneration slip generation and Pulsar event publication for managing directors.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.26 `structural_employee_agreement_errors.robot` — Structural Agreement Validation

**Purpose:** The most comprehensive error test suite. Tests all validation TODO scenarios for structural employee agreements.

**Libraries:** `test_helpers_todos.py`, `test_helpers.py`, `ExceptionTracebackListener.py`

Scenarios include:
- Incorrect basic wage
- Incorrect working times
- Incorrect payment information
- Incorrect imposed wage elements
- Incorrect stock options
- Incorrect tax withholding
- Incorrect extended wage calculation end
- Incorrect seniority date
- Incorrect allowance type
- And many more (20+ test cases)

---

### 1.27 `vacation_certificates.robot` — Vacation Certificates

**Purpose:** Tests vacation certificate generation for current and previous service years.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.28 `wage_advances.robot` — Wage Advances

**Purpose:** Tests wage advance settlement — all-or-nothing and best-effort modes.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `ExceptionTracebackListener.py`

---

### 1.29 `workbonus.robot` — Work Bonus Calculation

**Purpose:** Tests automatic work bonus calculation using independent mathematical verification.

**Libraries:** `test_helpers.py`, `test_helpers_wages.py`, `utils/workbonus_calculator.py`, `ExceptionTracebackListener.py`

Key assertion: `calculate_work_bonus_and_compare(basic_wage, calculation_date, type_of_employment, wageElements)` compares system output against independent calculation.

---

### 1.30 `robot.toml` — Suite Configuration

Minimal Robot Framework configuration file at `tests/robot.toml`. Sets suite-level defaults.

---

## 2. Shared API Test Resources (`tests/resources/`)

### 2.1 `career_breaks.resource`

**Purpose:** Shared Robot keywords for career break setup used by `career_break.robot` and `ASR_WECH002_005.robot`.

Key keywords:
- `Create Day` — builds a day object with optional career break and work suspension
- `Create Working Time` — builds a working time entry from days array
- `Add Working Times With Schedule` — posts a working time schedule to an agreement

### 2.2 `pulsar.resource`

**Purpose:** Shared Robot keywords for Pulsar event reading used by `E2E.robot` and `public_events_pulsar.robot`.

Key keywords:
- `Pulsar cleanup` — opens Pulsar client and drains all topics
- `Close Pulsar Client` — closes the Pulsar connection
- `Pulsar Event Reader For Ess Ref` — reads events from a topic matching an ESS reference
- `Pulsar Event Reader For Ess Ref With Retry` — with retry logic

---

## 3. UI Test Suites (`/business-configuration/`)

Suite-level setup is defined in `business-configuration/__init__.robot`:
- Opens browser and logs in
- Initializes API client for test data creation
- Sets suite metadata

---

### 3.1 `business_analyst.robot` — BUSINESS_ANALYST Role Tests

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| BUSINESS_ANALYST cannot view wage concepts | C_7801 | UI |

---

### 3.2 `wagecodecard.robot` — Wage Code Card

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| OPERATOR can view wage code card | C_7794 | UI |
| OPERATOR can edit wage code description | C_7791 | UI |
| CONFIGURATOR cannot edit wage code | C_7790 | UI |
| CONFIGURATOR can view wage code card | C_7793 | UI |
| PAYROLL_OFFICER cannot edit wage code | C_7789 | UI |
| PAYROLL_OFFICER can view wage code card | C_7792 | UI |
| DEV can edit wage code description | C_11091 | UI |

---

### 3.3 `wageconcepts.robot` — Wage Concepts (Loonbegrip)

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| OPERATOR can view Basisloon | C_7800 | UI |
| OPERATOR can change Wage concepts (JC level) | C_7788 | UI |
| CONFIGURATOR can view Basisloon | C_7799 | UI |
| CONFIGURATOR can change Wage concepts (JC level) | C_7787 | UI |
| PAYROLL_OFFICER can view Basisloon | C_7798 | UI |
| PAYROLL_OFFICER cannot change Wage concepts | C_7786 | UI |

---

### 3.4 `wageconceptbasisloon.robot` — Basisloon Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken unavailable for Basisloon (dev, PC200) | C_6497 | UI |

---

### 3.5 `wageconceptecocheque.robot` — Ecocheque Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken unavailable for Ecocheque (dev, PC200) | C_6492 | UI |

---

### 3.6 `wageconcepteindejaarspremie.robot` — Year-End Premium Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken cannot save negative anciënniteit | C_6498 | UI |
| Afwijken cannot save zero anciënniteit | C_6499 | UI |
| Afwijken cannot save negative anciënniteit reden uit | C_6489 | UI |
| Afwijken cannot save zero anciënniteit reden uit dienst | C_6488 | UI |

---

### 3.7 `wageconceptmaaltijdcheque.robot` — Meal Voucher Toggle

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Toggle Automatisch bereken for Maaltijdcheque | C_10503 | UI |

---

### 3.8 `wageconceptonkosten.robot` — Expenses Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken cannot save invalid period | C_6493 | UI |

---

### 3.9 `wageconceptsectoralepremie.robot` — Sectoral Bonus Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken cannot save negative anciënniteit | C_6500 | UI |
| Afwijken cannot save negative minimumanciënniteit | C_11088 | UI |
| Afwijken cannot save zero minimumanciënniteit | C_10505 | UI |
| LEAVE_COMPELLING_REASONS visible under 'niet gelijkgesteld' | C_10494 | UI |

---

### 3.10 `wageconcepttransportvergoeding.robot` — Transport Allowance Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken cannot save negative minimum aantal km | C_6494 | UI |
| Afwijken cannot save negative maximum dagelijkse afstand | C_6495 | UI |

---

### 3.11 `wageconceptvakantiegeld.robot` — Holiday Pay Validation

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| Afwijken cannot save invalid berekeningsmaand | C_6496 | UI |
| Afwijken cannot save invalid forfaitair percentage | C_10504 | UI |

---

### 3.12 `referentietabel.robot` — Reference Tables

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| OPERATOR can view BENEFIT_IN_KIND reference table | C_7797 | UI |
| CONFIGURATOR can view BENEFIT_IN_KIND reference table | C_7796 | UI |
| PAYROLL_OFFICER can view BENEFIT_IN_KIND reference table | C_7795 | UI |

---

### 3.13 `download.robot` — Download Functionality

**Suite Setup:** `I create a company and an agreement`

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| CONFIGURATOR can download Basisloon configuration | C_11084 | UI |
| PAYROLL_OFFICER can download Basisloon configuration | C_11085 | UI |
| OPERATOR can download Basisloon configuration | C_11086 | UI |

---

### 3.14 `ecocheque.robot` — EcoCheque Configuration

| Test Case | TestRail ID | Tags |
|-----------|------------|------|
| CONFIGURATOR can change EcoCheque company settings | C_7799 | UI |

---

## 4. Summary Statistics

| Category | Count |
|---------|-------|
| Total API test files | 30 |
| Total UI test files | 19 |
| Total API test cases (approx.) | ~130 |
| Total UI test cases (approx.) | ~38 |
| Total TestRail case IDs linked | ~100+ |
| Skipped tests | 3 (JC341, JC336, JC315) |
| Tests tagged `Regression` | ~20 |
| Tests tagged `UI` | ~38 |
