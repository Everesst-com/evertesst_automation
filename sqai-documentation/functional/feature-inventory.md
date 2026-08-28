# Feature Inventory

This document catalogs every user-facing screen, API-driven feature, and system component in the Everesst automation suite.

---

## 1. API Test Suite (`/tests/`)

The API test suite validates Everesst's backend APIs end-to-end. Each `.robot` file is a self-contained test suite. All suites share the `__init__.robot` setup which initializes a global API client for the environment.

### 1.1 Wage Calculation — Basic (`basic.robot`)

**Purpose:** Validates that wage calculations execute correctly for every supported employee and agreement type.

| Test Case | Tag(s) | Description |
|-----------|--------|-------------|
| Wages for Basic White Collar + Company Car | `C_5332`, `WhiteCollar`, `CompanyCar`, `Regression` | Creates WC employee with electric company car; asserts calculation has company contributions, SS contributions, gross total, net amount, taxable amount |
| Wages for Basic Blue Collar (no car) | `C_5333`, `BlueCollar`, `Regression` | Creates BC employee; same assertions |
| Wages for Student White Collar | `C_5779`, `Student`, `WhiteCollar`, `Regression` | Student WC agreement with NSSO code 840 |
| Wages for Student Blue Collar | `C_5780`, `Student`, `BlueCollar`, `Regression` | Student BC agreement with NSSO code 841 |
| Wages for Managing Director + Car | `C_5781`, `ManagingDirector`, `Regression` | Managing director agreement type; asserts MD-specific elements |
| Wages for WC + Wage Scale | `C_5782`, `WageScale`, `Regression` | Employee with `wage_category_name` (PC200 scale) |
| Wages for Flexi Contract | `C_5783`, `Flexi`, `Regression` | Occasional employee agreement (flexi) |
| Joint Committee 313 | `C_7247`, `JC313`, `Regression` | PC 313, employer class codes 135/235/335 |
| Joint Committee 307 WC | `C_7248`, `JC307`, `Regression` | PC 307, nsso_employer_class_code 530 |
| Joint Committee 307 BC | `C_9315`, `JC307`, `BlueCollar`, `Regression` | Blue collar under PC 307 |
| Joint Committee 306 WC | `C_9094`, `JC306`, `Regression` | PC 306, nsso_employer_class_code 130 |
| Joint Committee 306 BC | `C_9119`, `JC306` | Blue collar under PC 306 |
| Joint Committee 306 Flexi | `C_9122`, `JC306`, `Flexi` | Flexi contract under PC 306 |
| Joint Committee 310 WC | `C_9123`, `JC310`, `Regression` | PC 310, nsso_employer_class_code 030 |
| Joint Committee 310 BC | `C_9124`, `JC310` | Blue collar under PC 310 |
| Joint Committee 310 Flexi | `C_9125`, `JC310`, `Flexi` | Flexi contract under PC 310 |
| Joint Committee 341 | `C_7244`, `JC341` | **Skipped** — not yet implemented |
| Joint Committee 336 | `C_7245`, `JC336` | **Skipped** — not yet implemented |
| Joint Committee 315 | `C_7246`, `JC315` | **Skipped** — not yet implemented |

**Key assertions checked:**
- `companyContributionsForPerson` is not empty
- `companySocialSecurityContributionsAndDeductionsForGovernment` is not empty
- `grossTotal` is not empty
- `netCalculatedAmount` is not empty
- `taxableAmount` is not empty

---

### 1.2 Wage Workflow (`wage_workflow.robot`)

**Purpose:** Tests the complete wage lifecycle from initial calculation through finalization, including group operations and cancellation.

Key flows tested:
- Initial wage calculation triggered and validated
- New trigger from performances change
- New trigger from working time change
- Cancel and re-validate wage calculation
- Individual finalization of wages
- Group finalization of wages
- Group finalization with exclusions

---

### 1.3 End-to-End Public Events (`E2E.robot`)

**Purpose:** Validates that Pulsar public events are emitted correctly at every stage of the payroll lifecycle.

| Test Case | Tags | Events Verified |
|-----------|------|-----------------|
| White Collar employee public events | `C_6003`, `WhiteCollar`, `PublicEvents`, `Regression`, `Pulsar` | `CompanyOnboardingApprovedPublicEvent`, `ContractValidatedPublicEvent`, `CompanyOnboardingCompletedWithoutTodosPublicEvent`, `StructuralEmployeeAgreementValidatedPublicEvent`, `WageCalculationCalculatedPublicEvent`, `PersonValidatedPublicEvent`, `BasicWagesValidatedPublicEvent`, `ImposedGrossWageElementsValidatedPublicEvent`, `WageCalculationFinalizedPublicEvent`, `EmployerSocialSecurityCalculationFinalizedPublicEvent`, `FinprofDeclarationIdentifiedPublicEvent`, `WageFinalizationInvoiceabilityCreatedPublicEvent`, `CalendarPrioritizedPublicEvent`, `PayslipCreatedPublicEvent` |
| White Collar + Company Car | `WhiteCollar`, `CompanyCar`, `PublicEvents` | All above + company car events |
| White Collar + Debts | `WhiteCollar`, `Debt`, `PublicEvents` | Includes debt-related events |
| Blue Collar | `BlueCollar`, `PublicEvents` | BC-specific events |
| Flexi | `Flexi`, `PublicEvents` | Flexi-specific events |
| Managing Director | `ManagingDirector`, `PublicEvents` | `RemunerationSlipCreatedPublicEvent` instead of `PayslipCreatedPublicEvent` |

Each test uses Pulsar cleanup (`Test Setup: Pulsar cleanup`) to drain all queued messages before running.

---

### 1.4 ASR (Automatic Social Risk) Tests

#### 1.4.1 WECH002/005 — Unemployment Force Majeure & Economic (`ASR_WECH002_005.robot`)

Tests Belgian social risk declarations for unemployment scenarios:

| Test Case | Tags | Scenario |
|-----------|------|----------|
| WECH002/005 for force majeure | `C_5770`, `WhiteCollar`, `ForceMajeure`, `Regression` | Performance code 0471 → UNEMPLOYMENT_FORCE_MAJEURE → WECH002+WECH005 with SUB_RISK_004 |
| WECH002/005 for economic unemployment (WC) | `C_5771`, `WhiteCollar`, `EconomicUnemployment` | Performance code 0371 → UNEMPLOYMENT_ECONOMIC_REASONS → WECH002+WECH005 with SUB_RISK_011 |
| WECH002/005 for economic unemployment (BC) | `C_5772`, `BlueCollar`, `EconomicUnemployment`, `Regression` | BC-specific: validates `performanceUnits` and `UNEMPLOYMENT_ECONOMIC_REASONS` at 40 hours |
| WECH002 not triggered when previous exists | `PYP-1142`, `C_12197` | Transfers previous social risk dates and record; verifies no new WECH002 is triggered |
| WECH002 triggered with full-time credit leave | `PYP-1142`, `C_12198` | Career break `FULL_TIME_TIME_CREDIT` + performance 0471 in February → WECH002+WECH005 still triggered |

#### 1.4.2 WECH003/006 — Involuntary Part-Time (`ASR_WECH003_006.robot`)

| Test Case | Tags | Scenario |
|-----------|------|----------|
| WECH003/006 triggered | `C_5773`, `WhiteCollar`, `ForceMajeure` | Guaranteed income + changed working hours → WECH003+WECH006 with SUB_RISK_001 |
| WECH003 not triggered with previous IPT | `PYP-1142`, `C_12199` | Previous IPT period + fraction change + transferred wages → no WECH003 |

#### 1.4.3 WECH008 — Activation Allowance (`ASR_WECH008.robot`)

| Test Case | Tags | Allowance Type | Expected Sub-Risk |
|-----------|------|----------------|-------------------|
| ACTIVA_BRUSSELS | `C_5774`, `ACTIVA_Brussels`, `Regression` | `ACTIVA_BRUSSELS` | `SUB_RISK_020` |
| ACTIVA_BRUSSELS_PLUS | `C_5775`, `ACTIVA_Brussels_Plus` | `ACTIVA_BRUSSELS_PLUS` | `SUB_RISK_020` |
| ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY | `C_5776`, `ACTIVA_Brussels_Reduced_Work_Ability` | `ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY` | `SUB_RISK_021` |

All three require employee to be in BRUSSELS_CAPITAL_REGION, wage code 9400 in calculation, then WECH008 in ASR declaration.

#### 1.4.4 WECH009/010 — Youth/Senior Reduction (`ASR_WECH009_010.robot`)

Tests activation allowance reductions for youth (≤25) and senior (≥50) employees.

#### 1.4.5 ZIMA001 — Illness/Private Accident/Professional Illness/Professional Accident (`ASR_ZIMA001.robot`)

Tests NSSO ZIMA messages for illness-related ASR declarations.

#### 1.4.6 ZIMA002/006 — Illness + Progressive Work Resumption (`ASR_ZIMA002_006.robot`)

Tests ZIMA scenario with permission and work schedule for progressive work resumption.

---

### 1.5 Document Generation

#### 1.5.1 Payment Slip / Payslip (`payment_slip.robot`)

Tests payslip generation for employees after finalization, verifying Pulsar `PayslipCreatedPublicEvent` and wage document service responses.

#### 1.5.2 Remuneration Slip (`Remuneration slip.robot`)

Tests remuneration slip (`RemunerationSlipCreatedPublicEvent`) for managing directors.

#### 1.5.3 Vacation Certificates (`vacation_certificates.robot`)

Tests vacation certificate generation for both current and previous service years.

---

### 1.6 Wage Components

#### 1.6.1 Career Break (`career_break.robot`)

Tests career break types including illness, progressive work resumption, and formal career break arrangements. Uses `tests/resources/career_breaks.resource` for shared keywords.

#### 1.6.2 Reimbursements (`Reimbursements.robot`)

Tests reimbursement wage codes:
- `CONTRIBUTION_SOCIAL_FUND_REIMBURSEMENT` (510)
- `TRADE_UNION_MEMBERSHIP_FEES_REIMBURSEMENT` (511)
- `WITHHOLDING_PERSONNEL_UNION_REIMBURSEMENT` (516)
- `BAIL_REIMBURSEMENT` (519)
- `GUARANTEE_REIMBURSEMENT` (520)
- `DEDUCTION_WORK_CLOTHES_REIMBURSEMENT` (523)
- `PERSONAL_CONTRIBUTION_FOR_SUPPLEMENTARY_PENSION_REIMBURSEMENT` (567)
- `DEBT_REIMBURSEMENT` (595)
- `PERSONAL_CONTRIBUTION_HOSPITAL_INSURANCE_FAMILY_REIMBURSEMENT` (5099)

#### 1.6.3 Debts (`debts.robot`)

Tests debt withholding from wages, including setup, calculation validation, and recovery amounts.

#### 1.6.4 Wage Advances (`wage_advances.robot`)

Tests wage advance settlements — both all-or-nothing (`all_wage_calculations`) and best-effort (`all_possible_wage_calculations`) settlement modes.

#### 1.6.5 Work Bonus (`workbonus.robot`)

Tests automatic work bonus calculation using the `WorkBonusCalculator` utility. Validates calculated bonus against expected values using `calculate_work_bonus_and_compare`.

#### 1.6.6 Commutes (`commutes.robot`)

Tests commute transport allowances including:
- Private transport
- Bicycle allowances
- Public transport
- Distance-based calculations

#### 1.6.7 Financial Allocation (`Financial Allocation.robot`)

Tests financial allocation service including:
- Cost center allocation
- Accounting division assignment
- IPA (Individual Profit Allocation) enabling
- Pre-invoicing integration events

---

### 1.7 Employer Social Security

#### 1.7.1 ESS Public Events (`EmployerSocialSecurityPublicEvent.robot`)

Tests employer social security public events published after wage finalization.

---

### 1.8 Calculation Events (`calculation_events.robot`)

Tests domain events emitted during wage calculation:
- `WageCalculationCalculatedPublicEvent` (valid calculation)
- Invalid wage calculation event
- `WageCalculationFinalizedPublicEvent`

Validates event fields: `calculationTimestamp`, `agreementType`, `companyEssReference`.

---

### 1.9 Error/Validation Tests

#### 1.9.1 Structural Employee Agreement Errors (`structural_employee_agreement_errors.robot`)

Tests all client-side and server-side validation errors for structural (long-term) employee agreements, covering:
- Incorrect basic wage
- Incorrect working times
- Incorrect payment information
- Incorrect reimbursement configuration
- Incorrect imposed wage elements
- Incorrect stock options
- Incorrect tax withholding
- Incorrect extended wage calculation end date

#### 1.9.2 Occasional Employee Agreement Errors (`occasional_employee_agreement_errors.robot`)

Tests validation errors for flexi/occasional employee agreements:
- Incorrect termination reason
- Incorrect joint committee
- Invalid period dates

#### 1.9.3 Company Errors (`company_errors.robot`)

Tests company creation validation:
- Incorrect company number
- Incorrect country code
- Incorrect company name
- Incorrect language

#### 1.9.4 Person Errors (`person_errors.robot`)

Tests person creation validation:
- Incorrect address
- Incorrect civil state
- Incorrect involuntary part-time status
- Incorrect fiscal volunteerism amount
- Incorrect region

#### 1.9.5 Company Car Errors (`company_car_errors.robot`)

Tests company car assignment validation:
- Incorrect car usage
- Incorrect car usage for managing director
- Assignment of car to flexi worker (not allowed)

#### 1.9.6 Managing Director Errors (`managing_director_errors.robot`)

Tests managing director agreement validation:
- Incorrect imposed gross wage
- Incorrect paid expenses
- Incorrect stock options and values
- Incorrect seniority date

---

### 1.10 New Endpoints (`new_endpoints.robot`)

Tests newly added API endpoints as they are introduced. Serves as a catch-all for endpoints not yet covered by dedicated suites.

---

### 1.11 Pulsar Public Events (`public_events_pulsar.robot`)

Smoke test for Pulsar connectivity and basic event reading. Uses `tests/resources/pulsar.resource`.

---

## 2. Business Configuration UI Test Suite (`/business-configuration/`)

The UI test suite uses `robotframework-browser` (Playwright) to drive the Everesst Business Configuration web application at:
```
https://{env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui
```

### 2.1 Login Screen (`login.resource`)

**What it does:** Authenticates users into the Business Configuration UI using role-based credentials.

**Supported roles:**

| Role | Username | Password |
|------|----------|----------|
| `PAYROLL_OFFICER` | `payroll_officer` | `payroll_officer` |
| `OPERATOR` | `operator` | `operator` |
| `BUSINESS_ANALYST` | `business_analyst` | `operator` |
| `CONFIGURATOR` | `configurator` | `operator` |

**Interaction flow:**
1. Open Chromium browser (non-headless)
2. Navigate to the business-configuration-ui URL for the given environment
3. Fill in username field (`role=textbox[name="username"]`)
4. Fill in password field (`role=textbox[name="password"]`)
5. Click submit (`id=kc-login`) — Keycloak-based authentication

**Timeout:** 1 second for field visibility (Keycloak login page must load within 1s).

---

### 2.2 Looncodekaart (Wage Code Card) (`wagecodecard.robot`)

**Purpose:** Manages the wage code card — a reference table mapping wage codes to descriptions per company.

**URL navigation:** Clicks `role=link[name="Looncodekaart"]`

**Tests and role behavior:**

| Test | Role | Expected Behavior |
|------|------|-------------------|
| View wage code card | `OPERATOR` | Can view; code/definition/description columns visible |
| Edit wage code description | `OPERATOR` | Can click edit button, change description, confirm |
| Cannot edit | `CONFIGURATOR` | Edit button not visible |
| View wage code card | `CONFIGURATOR` | View-only access |
| Cannot edit | `PAYROLL_OFFICER` | Edit button not visible |
| View wage code card | `PAYROLL_OFFICER` | View-only access |
| Edit as dev | `dev` (dev1/dev1) | Can edit description of wage code |

**UI Elements:**
- `[data-testid="company-search-input"]` — search for company by ESS reference
- `[data-testid="submit-update-deviate-button"]` — enable edit mode
- `role=cell[name="Onkostenvergoed. - ernst.norm."] >> [placeholder="description_NL"]` — description text input
- `[data-testid="submit-save-button"]` — save changes
- `[data-testid="confirmation-dialog-confirm-button"]` — confirm dialog after save
- Column headers: "Definitie", "Code", "Omschrijvingen"

---

### 2.3 Loonbegrip (Wage Concepts) (`wageconcepts.robot`)

**Purpose:** Displays and allows editing of wage concept configurations per joint committee and company.

**URL navigation:** Clicks `role=link[name="Loonbegrip"]`

**Search interface:**
- `[data-testid="wage-concept-name-search-input"]` — dropdown to select wage concept name
- `[data-testid="joint-committee-search-input"]` — dropdown to select joint committee (PC)
- `[data-testid="company-search-input"]` — optional company filter
- `[data-testid="search-submit-button"]` — trigger search
- `[data-testid="wage-concept-search-results-header"]` — results area
- `[data-testid="wage-concept-search-results-accordion-header"]` — accordion rows

**Role behavior for Transportvergoeding:**

| Role | Can Edit (Afwijken) | Notes |
|------|---------------------|-------|
| `OPERATOR` | Yes | Can adjust `transport-allowance-amount-per-km-input` to 0.25; confirmation dialog appears |
| `CONFIGURATOR` | Yes | Same capability |
| `PAYROLL_OFFICER` | No | `wage-concept-edit-deviate-button` not visible |

**Afwijken (Deviate) button:** `[data-testid="wage-concept-edit-deviate-button"]`
**Submit deviation:** `[data-testid="wage-concept-edit-submit-button"]`
**Confirmation text:** `"Aanpassing loonbegrip"`

---

### 2.4 Wage Concept — Basisloon (Basic Wage) (`wageconceptbasisloon.robot`)

**Purpose:** Tests that the Afwijken (Deviate) button is disabled for Basisloon (basic wage) — it should not be customizable.

**Test:** Logs in as `dev`, searches for `Basisloon` with PC 200 and a company, verifies `wage-concept-edit-deviate-button` is in `disabled` state.

---

### 2.5 Wage Concept — Ecocheque (`wageconceptecocheque.robot`)

**Purpose:** Tests that Afwijken is disabled for Ecocheque. Configuration uses Angular Material dropdown (`id=mat-select-value-0` and `id=mat-select-value-1`).

---

### 2.6 Wage Concept — Eindejaarspremie (Year-End Premium) (`wageconcepteindejaarspremie.robot`)

**Purpose:** Tests validation rules for the year-end premium wage concept deviation.

| Test | Validation Rule |
|------|----------------|
| Negative anciënniteit (min seniority months) | Save disabled when `mat-input-5` has value `-1` |
| Zero anciënniteit | Save disabled when `mat-input-5` has value `0` |
| Negative anciënniteit reden uit dienst (departure seniority) | Save disabled when `mat-input-8` has value `-1` |
| Zero anciënniteit reden uit dienst | Save disabled when `mat-input-9` has value `0` |

All validate by checking the `role=button[name="Opslaan"]` is in `disabled` state.

---

### 2.7 Wage Concept — Maaltijdcheque (Meal Voucher) (`wageconceptmaaltijdcheque.robot`)

**Purpose:** Tests toggling the "Automatisch bereken" (automatically calculate) property.

**UI path:** Loonbegrip → Maaltijdcheque → PC 200 + company → Afwijken → expand period → click calculate-automatically checkbox.

**Selector:** `xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]`

---

### 2.8 Wage Concept — Onkosten (Expenses) (`wageconceptonkosten.robot`)

**Purpose:** Tests that invalid period dates (start > end) prevent saving.

**Test:** Enters `startdatum=2026-01-01` and `einddatum=2025-12-31` → Save button must be disabled.

---

### 2.9 Wage Concept — Sectorale Premie (Sectoral Bonus) (`wageconceptsectoralepremie.robot`)

**Purpose:** Tests validation for sectoral bonus configuration and performance element visibility.

| Test | Rule |
|------|------|
| Negative anciënniteit | `mat-input-6` = `-1` → Save disabled |
| Negative minimumanciënniteit | `mat-input-9` = `-1` → Save disabled |
| Zero minimumanciënniteit | `mat-input-10` = `0` → Save disabled |
| LEAVE_COMPELLING_REASONS visible | PC 313 → expand accordion → `sectoral-bonus-not-assimilated-work-time-elements` → `li[text=" LEAVE_COMPELLING_REASONS "]` should be visible |

---

### 2.10 Wage Concept — Transportvergoeding (Transport Allowance) (`wageconcepttransportvergoeding.robot`)

| Test | Validation |
|------|-----------|
| Negative minimum km | `id=minimumDistanceInKm` = `-1` → Save disabled |
| Negative maximum daily distance | `id=maxDailyDistanceInKm` = `-1` → Save disabled |

---

### 2.11 Wage Concept — Vakantiegeld (Holiday Pay) (`wageconceptvakantiegeld.robot`)

| Test | Validation |
|------|-----------|
| Invalid berekeningsmaand | `id=calculationMonthVacationPay` = `13` → Save disabled |
| Forfaitair percentage > 100 | `id=singleVacationPayPreviousYearFlatRatePercentageVacationPay` = `101` → Save disabled |

---

### 2.12 Referentietabellen (Reference Tables) (`referentietabel.robot`)

**Purpose:** Views reference data tables (BENEFIT_IN_KIND, etc.).

**URL navigation:** Clicks `role=link[name="Referentietabellen"]`

| Test | Role | Expected |
|------|------|----------|
| View BENEFIT_IN_KIND | `OPERATOR` | Can navigate and view table |
| View BENEFIT_IN_KIND | `CONFIGURATOR` | Can navigate and view table |
| View BENEFIT_IN_KIND | `PAYROLL_OFFICER` | Can navigate and view table |

**UI Elements:**
- `[data-testid="reference-tables-datatype-dropdown"]` — dropdown to select data type
- Column headers: "Startdatum", "Maandelijks bedrag", "Eenheidsbedrag"

---

### 2.13 Business Analyst Access Test (`business_analyst.robot`)

**Purpose:** Verifies that the `BUSINESS_ANALYST` role cannot access wage concepts.

**Test:** Logs in as BUSINESS_ANALYST → checks that `[data-testid="not-authorized-title"]` is visible (authorization denied page).

---

### 2.14 EcoCheque Configuration (`ecocheque.robot`)

**Purpose:** Tests direct EcoCheque company-level configuration using Angular Material selects.

- Selects `Ecocheque` from `id=mat-select-value-0`
- Changes company setting to `200` via `id=mat-select-value-1`
- Verifies `text=200` and `text=Ecocheque` are visible

---

### 2.15 Download (`download.robot`)

**Purpose:** Tests downloading wage concept configuration bundles for an agreement.

**Navigation:** `role=link[name="Download"]`

| Test | Role |
|------|------|
| Download Basisloon | `CONFIGURATOR` |
| Download Basisloon | `PAYROLL_OFFICER` |
| Download Basisloon | `OPERATOR` |

**Interaction:**
1. Navigate to download page
2. Select wage element `Basisloon` from dropdown (`div:has-text("Selecteer...") >> nth=5`)
3. Fill agreement ID in `[data-testid="get-wage-concept-configuration-bundle-policies-by-agreement-id-input"]`
4. Click `[data-testid="get-wage-concept-configuration-bundle-policies-search-button"]` and assert download occurs

---

## 3. Supporting Infrastructure Features

### 3.1 Endpoint Coverage Report (`EndpointCoverageListener.py`)

After every API test run, an HTML report is generated at `results/endpoint_coverage_{YYYYMMDD-HHMMSS}.html`. It shows:
- Every API endpoint hit during the run
- Number of times each was called
- Count of PASS/FAIL calls (green/red rows)
- Total endpoints tracked and total calls

### 3.2 Entity Capture & Sidecar JSON (`ExceptionTracebackListener.py`)

Tests can call `Capture Created Data` keyword to record any created entity (as a dict). At test end (if `report_created=1`), a JSON file is written to `results/entity-reports-{YYYYMMDD}/` named after the test. This allows post-mortem inspection of which companies, persons, and agreements were created during a failed test.

### 3.3 TestRail Integration (`ReportToTestRail.py`)

After running tests, `invoke ReportToTestRail` parses the Robot Framework output XML, extracts TestRail case IDs from test tags (format `C_<id>`), creates a new TestRail Test Run, and posts all results with full failure details.

### 3.4 Interactive CLI Terminal (`/terminal/`)

A separate interactive REPL tool (`invoke terminal`) that provides menu-driven access to the Everesst API for manual testing and exploration. Menus cover: company creation, agreement management, employee management, company cars, performances, and wages.

### 3.5 API Client Auto-Generation (`/resources/sync/`)

The `invoke sync` command fetches OpenAPI specifications from the Everesst Swagger UI and regenerates Python service client files in `resources/services/`. Generated clients are auto-detected from `__init__.py` patterns and should not be manually edited.
