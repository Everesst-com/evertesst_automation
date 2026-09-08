# Coverage Analysis

This document analyzes what is covered, what is not, and the rationale for intentional gaps in the Everesst test automation suite.

---

## 1. Coverage Measurement Approach

The suite uses two mechanisms to track coverage:

### 1.1 Endpoint Coverage (Automated)

The `EndpointCoverageListener` tracks every REST API endpoint called during a test run:
- **When generated:** After every `invoke api` or `invoke ui` execution
- **Output:** `results/endpoint_coverage_{YYYYMMDD-HHMMSS}.html`
- **What it shows:** Endpoint path (normalized), call count, PASS/FAIL ratio
- **URL normalization:** Dynamic path segments (UUIDs, ESS references) are replaced with `{reference}` before tracking

### 1.2 Regression Scenario Tracking (Manual)

`regression_scenarios.md` manually tracks which business scenarios are covered:
- Checkbox format: `[x]` = covered, `[ ]` = not covered
- Updated manually as new tests are added

### 1.3 TestRail (External)

TestRail case IDs (`C_XXXX` tags) link automation to the test management system where coverage is reported after each run.

---

## 2. API Test Coverage — Detailed Analysis

### 2.1 Wage Calculation — Covered

| Scenario | Coverage | Notes |
|---------|----------|-------|
| White Collar basic calculation | ✅ Full | `C_5332` — with electric company car |
| Blue Collar basic calculation | ✅ Full | `C_5333` — no company car |
| WC Student | ✅ Full | `C_5779` — NSSO code 840 |
| BC Student | ✅ Full | `C_5780` — NSSO code 841 |
| Managing Director | ✅ Full | `C_5781` — with car |
| WC with Wage Scale (PC200) | ✅ Full | `C_5782` — `wage_category_name` |
| Flexi contract | ✅ Full | `C_5783` — occasional employee |
| JC313 | ✅ Full | `C_7247` — employer codes 135/235/335 |
| JC307 WC | ✅ Full | `C_7248` — employer code 530 |
| JC307 BC | ✅ Full | `C_9315` — employer code 530 |
| JC306 WC | ✅ Full | `C_9094` — employer code 130 |
| JC306 BC | ✅ Partial | `C_9119` — no Regression tag |
| JC306 Flexi | ✅ Partial | `C_9122` — no Regression tag |
| JC310 WC | ✅ Full | `C_9123` — employer code 030 |
| JC310 BC | ✅ Partial | `C_9124` — no Regression tag |
| JC310 Flexi | ✅ Partial | `C_9125` — no Regression tag |
| JC341 | ❌ Not covered | Skipped — not implemented |
| JC336 | ❌ Not covered | Skipped — not implemented |
| JC315 | ❌ Not covered | Skipped — not implemented |
| JC100 | ❌ Not covered | No test cases |
| JC109 | ❌ Not covered | No test cases |
| JC110 | ❌ Not covered | No test cases |
| JC120 | ❌ Not covered | No test cases |
| JC227 | ❌ Not covered | No test cases |

### 2.2 Wage Workflow — Covered

| Scenario | Coverage |
|---------|----------|
| Initial calculation | ✅ Full |
| New trigger from performances | ✅ Full |
| New trigger from working times | ✅ Full |
| Cancel validation | ✅ Full |
| Individual finalization | ✅ Full |
| Group finalization | ✅ Full |
| Group finalization with exclusions | ✅ Full |
| Managing Director finalization | ✅ Covered (basic.robot + `finalize_md_wages`) |

### 2.3 ASR Declarations — Partial Coverage

| Scenario | Coverage | Notes |
|---------|----------|-------|
| ZIMA001 — Illness/Accident | ✅ Automatic | `ASR_ZIMA001.robot` |
| ZIMA002 — Illness + PWR | ✅ Automatic | `ASR_ZIMA002_006.robot` |
| WECH002/005 — Force Majeure (WC) | ✅ Automatic | `C_5770` |
| WECH002/005 — Economic Unemployment (BC) | ✅ Automatic | `C_5772` |
| WECH002/005 — Economic Unemployment (WC) | ✅ Partial | `C_5771` — no Regression tag |
| WECH002 Idempotency — no previous | ✅ Full | `C_12197` |
| WECH002 Idempotency — with credit leave | ✅ Full | `C_12198` |
| WECH003/006 — IPT (WC) | ✅ Automatic | `C_5773` |
| WECH003 Idempotency | ✅ Full | `C_12199` |
| WECH008 — ACTIVA_BRUSSELS | ✅ Automatic | `C_5774` |
| WECH008 — ACTIVA_BRUSSELS_PLUS | ✅ Automatic | `C_5775` |
| WECH008 — ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY | ✅ Automatic | `C_5776` |
| WECH009/010 — Youth/Senior | ✅ Automatic | `ASR_WECH009_010.robot` |
| WECH002/005 Manual | ❌ Not covered | Out of scope |
| WECH002/005 Modifying | ❌ Not covered | Out of scope |
| WECH002/005 Cancelling | ❌ Not covered | Out of scope |
| WECH003/006 Manual | ❌ Not covered | Out of scope |
| WECH003/006 Modifying/Cancelling | ❌ Not covered | Out of scope |
| WECH008 Manual/Modifying/Cancelling | ❌ Not covered | Out of scope |
| WECH009/010 Manual/Modifying/Cancelling | ❌ Not covered | Out of scope |
| Blue Collar IPT | ❌ Not covered | Gap in WECH003 suite |

### 2.4 Document Generation

| Document | Coverage | Notes |
|---------|----------|-------|
| Payslip (employees) | ✅ Full | `payment_slip.robot`, E2E events |
| Remuneration slip (managing directors) | ✅ Full | `Remuneration slip.robot`, E2E events |
| Vacation certificate (current year) | ✅ Covered | `vacation_certificates.robot` |
| Vacation certificate (previous year) | ✅ Covered | `vacation_certificates.robot` |
| Individual account | ✅ Triggered | `E2E.robot` triggers it; specific content not validated |
| Employment certificate | ❌ Not covered | Tracked as out-of-scope |
| Fiscal slip | ❌ Not covered | Tracked as out-of-scope |
| Payment file | ❌ Not covered | Tracked as out-of-scope |

### 2.5 Public Events (Pulsar)

Covered in `E2E.robot` and `calculation_events.robot`:

| Event | Covered |
|-------|---------|
| `CompanyOnboardingApprovedPublicEvent` | ✅ |
| `ContractValidatedPublicEvent` | ✅ |
| `CompanyOnboardingCompletedWithoutTodosPublicEvent` | ✅ |
| `StructuralEmployeeAgreementValidatedPublicEvent` | ✅ |
| `WageCalculationCalculatedPublicEvent` | ✅ |
| `PersonValidatedPublicEvent` | ✅ |
| `BasicWagesValidatedPublicEvent` | ✅ |
| `ImposedGrossWageElementsValidatedPublicEvent` | ✅ |
| `WageCalculationFinalizedPublicEvent` | ✅ |
| `EmployerSocialSecurityCalculationFinalizedPublicEvent` | ✅ |
| `FinprofDeclarationIdentifiedPublicEvent` | ✅ |
| `WageFinalizationInvoiceabilityCreatedPublicEvent` | ✅ |
| `CalendarPrioritizedPublicEvent` | ✅ |
| `PayslipCreatedPublicEvent` | ✅ |
| `RemunerationSlipCreatedPublicEvent` | ✅ |
| `WageCalculationInvalidatedPublicEvent` | ✅ (via `calculation_events.robot`) |
| `EmployerSocialSecurityCalculatedPublicEvent` | ✅ (`EmployerSocialSecurityPublicEvent.robot`) |
| `IndividualAccountCreatedPublicEvent` | ✅ (triggered; not deeply validated) |
| All other 75+ events | ❌ Not covered |

### 2.6 Validation / Error TODOs

| Entity | Coverage |
|--------|----------|
| Company errors (4 types) | ✅ Full |
| Person errors (5 types) | ✅ Full |
| Structural agreement errors (20+ types) | ✅ Full |
| Occasional agreement errors | ✅ Full |
| Company car errors (3 types) | ✅ Full |
| Managing director errors (4+ types) | ✅ Full |

### 2.7 Financial / Settlement

| Area | Coverage | Notes |
|------|----------|-------|
| Debts | ✅ Covered | `debts.robot` |
| Reimbursements | ✅ Covered | All 9 wage codes tested |
| Wage advances (all-or-nothing) | ✅ Covered | `wage_advances.robot` |
| Wage advances (best-effort) | ✅ Covered | `wage_advances.robot` |
| Financial allocation (cost center) | ✅ Covered | `Financial Allocation.robot` |
| Financial allocation (accounting division) | ✅ Covered | `Financial Allocation.robot` |
| Work bonus | ✅ Full | `workbonus.robot` with mathematical verification |
| Pre-invoicing | ✅ Partial | Events tested; not full lifecycle |
| Settlement recovery amounts | ✅ Partial | Via `settlement_service` |
| DMFA declaration | ✅ Partial | Basic declaration |
| DMFA groups insurance | ❌ Not covered | Out of scope |
| Finprof / Belcotax | ❌ Not covered | Out of scope |
| Employer Social Security (Mu Global) | ❌ Not covered | Out of scope |

### 2.8 Commutes and Benefits

| Area | Coverage | Notes |
|------|----------|-------|
| Commutes (private transport) | ✅ Covered | `commutes.robot` |
| Bicycle allowances | ✅ Covered | `commutes.robot` |
| Public transport | ✅ Covered | `commutes.robot` |
| Career breaks | ✅ Covered | `career_break.robot` |
| Progressive work resumption | ✅ Covered | `career_break.robot` |
| Company car (basic) | ✅ Covered | `basic.robot` (electric fuel) |
| Company car (multiple fuel types) | ✅ Partial | Only ELECTRIC in main tests |

---

## 3. UI Test Coverage — Detailed Analysis

### 3.1 Role Coverage Matrix

| Role | Wage Code Card | Wage Concepts | Reference Tables | Download | Auth Denial |
|------|:-:|:-:|:-:|:-:|:-:|
| PAYROLL_OFFICER | ✅ | ✅ | ✅ | ✅ | N/A |
| OPERATOR | ✅ | ✅ | ✅ | ✅ | N/A |
| CONFIGURATOR | ✅ | ✅ | ✅ | ✅ | N/A |
| BUSINESS_ANALYST | ❌ (tested — denied) | ❌ (tested — denied) | N/A | N/A | ✅ |
| dev (dev1) | ✅ | ✅ | N/A | N/A | N/A |

### 3.2 Wage Concept Validation Coverage

| Wage Concept | Validated Rules | Not Covered |
|-------------|----------------|-------------|
| Basisloon | Afwijken disabled | Edit scenarios |
| Ecocheque | Afwijken disabled | Edit scenarios |
| Eindejaarspremie | Negative/zero seniority (2 fields) | Maximum values, successful saves |
| Maaltijdcheque | Automatisch bereken toggle | All other fields |
| Onkosten | Invalid period (start > end) | Other validations |
| Sectorale premie | Negative/zero seniority (2 fields), LEAVE_COMPELLING_REASONS visibility | Other fields |
| Transportvergoeding | Negative min km, negative max daily distance | Positive cases |
| Vakantiegeld | Invalid month (>12), percentage (>100) | Other fields |
| Transportvergoeding (Loonbegrip) | Can adjust amount per km | Other fields |

### 3.3 Reference Tables Coverage

| Data Type | Covered |
|-----------|---------|
| `BENEFIT_IN_KIND` | ✅ All 3 roles |
| All other data types | ❌ Not covered |

---

## 4. Service Endpoint Coverage

Based on the auto-generated service clients in `resources/services/`, the following services are exercised:

| Service | Tested | Notes |
|---------|--------|-------|
| `employer_employee_service.py` | ✅ Extensively | Primary service — company/person/agreement CRUD |
| `wage_finalization_component.py` | ✅ Extensively | Every finalization test |
| `wage_determination_testsupport_component.py` | ✅ Extensively | Wage results querying |
| `social_risk_declaration_service.py` | ✅ Full | All ASR tests |
| `gross_component.py` | ✅ Partial | Reference tables in UI tests via API |
| `settlement_service.py` | ✅ Partial | Debt and advance tests |
| `todo_service.py` | ✅ Full | All error/validation tests |
| `employer_social_security_integration_event_publishing_component.py` | ✅ Partial | ESS events |
| `employer_social_security_public_event_publishing_component.py` | ✅ Partial | ESS public events |
| `wage_document_component.py` | ✅ Partial | Payslip/remuneration tests |
| `financial_allocation_service.py` | ✅ Partial | Financial allocation tests |
| `fiscal_declaration_service.py` | ✅ Minimal | Finprof events only |
| `dmfa_declaration_component.py` | ✅ Minimal | Basic DMFA test |
| `payment_file_service.py` | ❌ Not tested | Out of scope |
| `incoming_social_security_messages_service.py` | ✅ Partial | ZIMA tests |
| `pre_invoicing_service.py` | ✅ Partial | IPA and financial allocation |
| `contributions_deductions_component.py` | ✅ Implicit | Used by company creation |
| `vouchers_component.py` | ❌ Not tested | Voucher management not covered |
| `debt_component.py` | ✅ Covered | `debts.robot` |
| `employee_social_security_component.py` | ✅ Minimal | Via finalization |
| `employee_tax_withholding_component.py` | ✅ Minimal | Via finalization |
| `performances_component.py` | ✅ Full | ASR and career break tests |
| `wage_cycle_testsupport_component.py` | ✅ Full | Calculation polling |
| `fas_pulsar_integration_event_consumer_component.py` | ❌ Not tested | Blocked messages |
| All clock components | ❌ Not used in tests | Available but not exercised |

---

## 5. Intentional Gaps and Rationale

### 5.1 Mathematical Wage Correctness

**Gap:** Exact EUR amounts in wage calculations are not verified.

**Rationale (from Confluence 266535118):** "Verifying the mathematical correctness of wage calculations" is explicitly OUT OF SCOPE. The Belgian payroll calculation engine has its own test suite. The automation suite focuses on integration correctness, not mathematical precision.

**Exception:** Work bonus is independently verified because it uses a simple, well-defined formula.

### 5.2 Manual ASR Variants (WECH002/005/003/006/008/009/010)

**Gap:** Only "automatic" ASR triggering is tested. Manual/modifying/cancelling variants are not covered.

**Rationale:** Manual variants require user action in a separate UI or API workflow that has not been automated. The automatic triggering covers the primary regression path.

### 5.3 Payment Files and SFTP

**Gap:** `payment_file_service.py` is not tested.

**Rationale:** Payment file generation depends on external SFTP infrastructure and specific company configurations. Validating the actual payment file content requires domain expertise in Belgian payment standards (SEPA/PAIN) beyond the scope of this automation project.

### 5.4 Finprof and Belcotax

**Gap:** Annual fiscal declarations are not tested.

**Rationale:** These declarations are annual processes (once per year), making them difficult to test in isolation without setting up a full year's worth of data. Coverage will be added when the testing infrastructure for annual scenarios is established.

### 5.5 Clock Component Tests

**Gap:** The time-manipulation APIs (`/clock/`) are not directly tested.

**Rationale:** Clock components are infrastructure tools. They are used indirectly when wage calculations depend on time-based rules, but explicit clock manipulation is not currently needed in the test scenarios implemented.

### 5.6 Blue Collar Flexi

**Gap:** No test case for BC flexi agreements.

**Rationale:** This combination is less common in practice. It exists in `regression_scenarios.md` as a gap to be addressed.

### 5.7 Joint Committees 341, 336, 315

**Gap:** Three joint committee tests are explicitly skipped.

**Rationale:** These joint committees are not yet implemented in the Everesst wage calculator. Tests exist but are skipped with explicit `Skip msg="...is currently not implemented"`.

---

## 6. Coverage Improvement Priorities

Based on `regression_scenarios.md` gaps and test suite analysis:

| Priority | Area | Estimated Impact |
|---------|------|-----------------|
| High | Blue collar flexi | Core agreement type not covered in regression |
| High | Vacation certificates (API validation) | Document currently only event-checked |
| High | WDOC — individual account content | Triggered but not validated |
| Medium | ASR manual variants | Key business workflow |
| Medium | DMFA groups insurance | Regulatory requirement |
| Medium | Remaining JC variants (109, 110, 120, 227) | Sector-specific coverage |
| Medium | Transport allowance (commutes) regression tag | Tests exist but not in regression |
| Low | Finprof / Belcotax | Annual process |
| Low | Employer Social Security Mu Global | Not yet scoped |
| Low | Payment file | Infrastructure dependency |

---

## 7. Test Count Statistics

| Category | Count |
|---------|-------|
| Total `.robot` test files | 49 |
| API test files (`tests/`) | 30 |
| UI test files (`business-configuration/`) | 19 |
| Estimated API test cases | ~130 |
| Estimated UI test cases | ~38 |
| Estimated total test cases | ~168 |
| Tests with `Regression` tag | ~20 |
| Tests with `UI` tag | ~38 |
| Tests explicitly skipped | 3 |
| Unique TestRail case IDs | ~100 |
| Python helper files | ~20 |
| Auto-generated service clients | 35+ |
| Pulsar event types tracked | 95+ |
