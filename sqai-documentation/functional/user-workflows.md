# User Workflows

This document provides step-by-step walkthroughs of the primary journeys in the Everesst automation suite — both the API test flows and the Business Configuration UI flows.

---

## 1. API Test Workflows

### 1.1 Standard Wage Calculation Workflow

This is the most common journey in the system. It creates a full entity hierarchy and validates the wage calculation.

```
Entry point: Create Base Setup (resources/test_helpers.py)
```

**Steps:**

1. **Generate ESS References**  
   `random_reference(prefix)` creates a unique ESS reference like `tst-<uuid>`.

2. **Create Company** (`CompanyV2.build()`)  
   - `create_onboarding()` → POST `/employer-employee-service/v1/onboardings`
   - `create_company()` → PUT company data onto onboarding
   - `create_social_security_employer()` → POST SS employer record
   - `create_employer_target_group_deductions()` → set up deduction rights
   - `finish()` → finalize onboarding
   - `approve()` → approve onboarding
   - `create_contract()` → POST contract
   - `create_employer_target_group_deduction_rights()` → rights assignment
   - **Returns:** `{company_id, company_ess_reference, contract_id, service_group_id, ...}`

3. **Create Person** (`PersonV2.build()`)  
   - Generates a valid SSIN (`NumbersAtHand.ssin()`) based on date of birth
   - Generates valid IBAN + BIC
   - POST to `/employer-employee-service/v1/persons` with company context
   - **Returns:** `{person_id, person_ess_reference, ssin, ...}`

4. **Create Agreement** (`AgreementV2.build()`)  
   - Determines agreement type (employee / managing director / flexi)
   - Assigns `nature_of_work` (WHITE_COLLAR / BLUE_COLLAR)
   - Sets NSSO worker code based on type:
     - WC employee: `495`
     - BC employee: `015`
     - WC student: `840`
     - BC student: `841`
     - WC flexi: `450`
     - BC flexi: `050`
   - Sets joint committee and employer class code
   - Generates working time schedule (5 days × 8 hours, denominator 40)
   - Generates IBAN/BIC for bank payment
   - POST to `/employer-employee-service/v1/structural-employee-agreements`
   - Adds basic wages (POST `/basic-wages`)
   - Adds imposed gross wage elements (meal vouchers 0591 @ 1.09, eco vouchers 0691 @ 6.91)
   - **Returns:** `{agreement_id, agreement_ess_reference, finalization_group, ...}`

5. **Optional: Create Company Car** (`CompanyCarV2.build()`)  
   - POST to company car endpoint
   - Assigns car to agreement
   - Sets fuel type (ELECTRIC, DIESEL, etc.)

6. **Validate Wage Results** (`WageProcessWorkflow.validate_wage_results()`)  
   - Polls `/wage-cycle-testsupport-component/test_support/events/wagecalculatedevents`  
   - Waits up to 60s (2s intervals) for calculation to appear with `VALID` status
   - **Returns:** `{results: [...], details: [...]}`

7. **Assertions in test**  
   - `Should Not Be Empty` on `wage_validation.results`
   - Access `wage_validation.details[0]` for calculation breakdown
   - Assert `companyContributionsForPerson`, `grossTotal`, `netCalculatedAmount`, `taxableAmount` are not empty

---

### 1.2 Wage Finalization Workflow

Called after a valid calculation exists.

**Steps (`WageProcessWorkflow.finalize_employee_wages()`):**

1. **Determine periods to process**  
   `_determine_periods_to_process(wage_period_end_date, finalization_type, start_date)`  
   Generates monthly period end dates from `start_date` through `wage_period_end_date`.

2. **For each period:**
   a. Check if period should be skipped (`_should_skip_period`)  
   b. Create or retrieve finalization proposal (`_create_or_retrieve_finalization`)  
      - POST `/wage-finalization-component/v1/finalizations`
   c. Execute finalization action (`_execute_finalization_action`)  
      - PUT to submit finalization
   d. Wait for finalization completion

3. **Returns:** Dict with finalization results per period

**Group finalization** (`finalize_group_wages()`):  
Same flow but operates on all agreements in a finalization group, with optional exclusion list.

---

### 1.3 ASR Social Risk Declaration Workflow

Used by `ASR_WECH002_005.robot`, `ASR_WECH003_006.robot`, etc.

**Steps:**

1. **Create base setup** (6 months back, open-ended agreement)  
   `Create Base Setup client=${client} prefix=atst start_date=<6 months ago> end_date=${EMPTY}`

2. **Add performance** with social risk code  
   `Add Performance For Agreement factory=${factory} agreement_id=... code=0471 start_date=... end_date=... hours=8`  
   - POST to performances endpoint for the agreement

3. **Recalculate wage**  
   `Recalculate Wage factory=${factory} triggered_at=... wage_period_end_date=...`  
   - Uses `WageProcessWorkflow.wait_for_new_calculation()` — polls until a new calculation is created after `triggered_at`

4. **Assert wage calculation details**  
   - `Get Wage Calculation Details factory=${factory} calculation_id=...`
   - `Find Object By Key Value obj=... target_key=wageCode target_value=0100`
   - `Get Wage Element Details factory=${factory} calculation_id=... element_id=...`
   - Assert `worktimeFraction`, `UNEMPLOYMENT_FORCE_MAJEURE` values

5. **Finalize wages**  
   `Finalize Employee Wages factory=${factory} wage_period_end_date=... start_date=...`

6. **Get ASR declaration result**  
   `Get Declaration Result client=${client} person_ssin=... company_ess_ref=...`  
   - Calls incoming social security messages or social risk declaration service

7. **Assert scenario and sub-risks**  
   - `Find Object By Key Value obj=${event} target_key=scenario target_value=WECH002`
   - `Should Contain ${WECH002}[subRisks][0] SUB_RISK_004`

---

### 1.4 Pulsar Event Verification Workflow

Used by `E2E.robot` and `public_events_pulsar.robot`.

**Setup:** `Test Setup: Pulsar cleanup` — drains all pending messages from all known Pulsar topics before the test begins.

**Steps:**

1. **Create test data** (company, person, agreement, optional car)
2. **Read Pulsar events for company ESS reference**  
   `Pulsar Event Reader For Ess Ref pulsar_client=${pulsar_client} env=${ENV} event_name=${event} ess_reference=... timeout_milliseconds=700 timeout_seconds=2`  
   - Connects to `pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443`
   - Searches topic matching the event name (from `pulsar_events.supported_events` map)
   - Returns list of matching messages

3. **Assert event count**  
   `Should Be True ${length}>0`

4. **Finalize wages**

5. **Read post-finalization events** (payslip, finalized events)  
   `Pulsar Event Reader For Ess Ref ... event_name=WageCalculationFinalizedPublicEvent ...`

6. **Teardown:** `Close Pulsar Client ${pulsar_client}`

---

### 1.5 TestRail Reporting Workflow

Performed after test execution via `invoke ReportToTestRail`.

**Steps:**

1. User runs `invoke ReportToTestRail`
2. Script prompts: "Enter the amount of days to go back" (default 0 = today)
3. Scans `results/output-{YYYYMMDD}-*.xml` and `ui-results/output-{YYYYMMDD}-*.xml`
4. Parses Robot Framework output XML using `ExecutionResult` + `MyResultVisitor`
5. For each test:
   - Collects ERROR keyword messages from failing keywords (recursive)
   - Extracts TestRail case ID from tags (format `C_<id>`)
6. Creates TestRail test run:
   - API suite: `31` (API results) or `37` (UI results)
   - Name: `Automated Test Run_{YYYYMMDD}`
7. Posts each result with its status and failure details
8. Attaches the entity sidecar JSON from `entity-reports-{YYYYMMDD}/{TestName}.json` when present; UI results also include matching screenshots

---

## 2. Business Configuration UI Workflows

### 2.1 Login Workflow

**Entry:** `Login as Role ${ENV} CONFIGURATOR`

**Steps:**
1. Opens new Chromium browser (non-headless)
2. Creates new browser context with `acceptDownloads=true`
3. Sets browser timeout to 10 seconds
4. Navigates to `https://{env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui`
5. Waits for Keycloak login page to load (username textbox visible within 1s)
6. Fills username field using role lookup from `credentials.yaml`
7. Fills password field
8. Clicks `id=kc-login` submit button
9. **Result:** User lands on the Business Configuration dashboard

---

### 2.2 Wage Code Card — View and Edit Workflow

**Entry:** User logged in → navigate to Looncodekaart

**View workflow (all roles):**
1. Click `role=link[name="Looncodekaart"]`
2. Wait for `[data-testid="company-search-input"]` to be visible
3. Click search input, type company ESS reference
4. Wait for and click matching result
5. View table with columns: "Definitie", "Code", "Omschrijvingen"

**Edit workflow (OPERATOR only):**
1. Complete view steps above
2. Click `[data-testid="submit-update-deviate-button"]` to enter edit mode
3. Click on description cell `role=cell[name="Onkostenvergoed. - ernst.norm."] >> [placeholder="description_NL"]`
4. Fill new description text
5. Click `[data-testid="submit-save-button"]`
6. Wait for `[data-testid="confirmation-dialog-confirm-button"]`
7. Click confirm
8. **Result:** Description updated successfully

**Negative scenario (CONFIGURATOR/PAYROLL_OFFICER):**
- After navigating to Looncodekaart: `[data-testid="submit-update-deviate-button"]` is NOT visible
- Test asserts `visible` status returns `${FALSE}`

---

### 2.3 Wage Concept (Loonbegrip) — Search and Deviate Workflow

**Entry:** User logged in → navigate to Loonbegrip

**Search flow:**
1. Click `role=link[name="Loonbegrip"]`
2. Wait for `[data-testid="wage-concept-name-search-input"]` to appear
3. Click name dropdown SVG icon → select wage concept name (e.g., "Transportvergoeding")
4. Click joint committee dropdown SVG → select PC number (e.g., "200")
5. Optionally: type company ESS reference in company search
6. Click `[data-testid="search-submit-button"]`
7. Wait for `[data-testid="wage-concept-search-results-header"]`

**Deviate (Afwijken) flow (OPERATOR/CONFIGURATOR):**
1. Complete search
2. Click `[data-testid="wage-concept-edit-deviate-button"]`
3. Modify the relevant field (e.g., `[data-testid="transport-allowance-amount-per-km-input"]` → `0.25`)
4. Click `[data-testid="wage-concept-edit-submit-button"]`
5. Wait for confirmation text "Aanpassing loonbegrip"

**Blocked deviate flow (PAYROLL_OFFICER):**
- `wage-concept-edit-deviate-button` is NOT visible
- Test asserts status `${FALSE}`

**Validation block flow (invalid input):**
1. Click Afwijken
2. Fill invalid value in relevant field
3. Assert `role=button[name="Opslaan"]` is in `disabled` state

---

### 2.4 Download Wage Concept Config Workflow

**Entry:** User logged in → navigate to Download

**Steps:**
1. Click `role=link[name="Download"]`
2. Wait for `[data-testid="get-active-configurations-button"]` to be visible
3. Select wage element from the 6th "Selecteer..." dropdown: `div:has-text("Selecteer...") >> nth=5`
4. Wait for and click "Basisloon" option
5. Click `[data-testid="get-wage-concept-configuration-bundle-policies-by-agreement-id-input"]`
6. Fill in agreement ID
7. Click search/download button `[data-testid="get-wage-concept-configuration-bundle-policies-search-button"]`
8. Robot `Download` keyword captures the file
9. Assert download is not empty

---

### 2.5 Reference Table View Workflow

**Entry:** User logged in → navigate to Referentietabellen

**Steps:**
1. Click `role=link[name="Referentietabellen"]`
2. Click dropdown SVG: `[data-testid="reference-tables-datatype-dropdown"] svg`
3. Select data type (e.g., `role=option[name="BENEFIT_IN_KIND"]`)
4. Wait for table to load: `role=cell[name="PC"] >> nth=0` visible within 5s
5. Assert column headers: "Startdatum", "Maandelijks bedrag", "Eenheidsbedrag"

---

### 2.6 Business Analyst Access Denied Workflow

**Entry:** Login as BUSINESS_ANALYST → navigate to Looncodekaart equivalent

**Steps:**
1. Login as `business_analyst`
2. Click `role=link[name="Looncodekaart"]`
3. Wait for `[data-testid="not-authorized-title"]` to be visible
4. **Result:** User sees "not authorized" page — cannot view wage concepts

---

## 3. Data Setup Patterns

### 3.1 `Create Base Setup` Pattern

The most frequently used helper in `resources/test_helpers.py`. It orchestrates the full entity creation using `BuilderFactory`:

```python
async def create_base_setup(
    client,
    prefix: str,
    start_date: str = None,          # default: 1 year ago
    end_date: str = None,             # default: generated
    company_end_date: str = None,
    wage_validation_end_date: str = None,
    with_company_car: bool = False,
    company_car_ess_reference: str = None,
    fuel_type: str = None,
    nature_of_work: str = None,       # WHITE_COLLAR or BLUE_COLLAR
    agreement_type: str = "employee", # or "managing_director"
    is_flexi: bool = False,
    is_student: bool = False,
    age_category: str = None,         # "youth" or "senior"
    postal_code: str = None,
    joint_committee: str = None,
    with_partner: bool = False,
    nsso_worker_code: str = None,
    nsso_employer_class_code: str = None,
    agreement_start_date: str = None,
    transferred_employer_target_group_deductions: dict = None,
) -> tuple[BuilderFactory, dict, str]
```

Returns `(factory, result_dict, start_date)` where `result_dict` has keys:
- `company` — full company data
- `person` — full person data
- `agreement` — full agreement data
- `wage_validation` — validation results with `results` and `details` lists
- `company_car` (optional) — car data if `with_company_car=True`

### 3.2 Secondary Person Pattern

For tests needing multiple employees at the same company:

```python
create_secondary_person_and_agreement(
    factory, company_ess_reference, 
    nature_of_work="WHITE_COLLAR", 
    is_flexi=False
)
```

### 3.3 Builder Pattern for Fine-Grained Control

For tests needing precise control over individual steps:

```python
factory = BuilderFactory(client, global_start_date=start_date, validate_responses=False)
company = await factory.build_and_track_company("ESS-REF-001")
person  = await factory.build_and_track_person(company["company_id"], "PES-REF-001")
agreement = await factory.build_and_track_agreement(
    person["person_id"], company["company_id"], service_group_id,
    nature_of_work="BLUE_COLLAR", joint_committee="307"
)
```

Setting `validate_responses=False` is used for negative testing (error cases).
