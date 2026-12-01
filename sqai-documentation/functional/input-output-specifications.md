# Input/Output Specifications

This document specifies what data the Everesst automation system accepts as inputs, what it generates as outputs, and how data flows between components.

---

## 1. Environment Configuration Inputs

### 1.1 `.env` File Variables

The system reads from a `.env` file at the project root (gitignored). All values are substituted into `config/config.yaml` via `${VAR_NAME}` placeholders.

| Variable | Type | Required | Description |
|----------|------|----------|-------------|
| `OAUTH_CLIENT_ID` | string | Yes | OAuth2 client ID for machine-to-machine auth |
| `OAUTH_CLIENT_SECRET` | string | Yes | OAuth2 client secret |
| `OAUTH_USERNAME` | string | Yes | OAuth2 resource owner username (password grant) |
| `OAUTH_PASSWORD` | string | Yes | OAuth2 resource owner password |
| `OAUTH_SCOPE` | string | No | OAuth2 scope (default: `openid profile email`) |
| `TOKEN_URL` | URL | Yes | Keycloak token endpoint |
| `TESTRAIL_URL` | URL | No | TestRail base URL |
| `TESTRAIL_USER` | string | No | TestRail username (email) |
| `TESTRAIL_API_TOKEN` | string | No | TestRail API token |

The API base URL normally follows `https://<environment>.svevrsclsd001.everesst.kubeport.cegeka.com`
and the SFTP username follows `everesst-<environment>`; neither requires a separate
`.env` variable. The SFTP password is configured as `everesst`.

### 1.2 `config/config.yaml` Structure

```yaml
default: test4

common:
  base_url: "https://{{env}}.svevrsclsd001.everesst.kubeport.cegeka.com"
  token_url: "${TOKEN_URL}"
  testrail_url: "${TESTRAIL_URL}"
  testrail_user: "${TESTRAIL_USER}"
  testrail_api: "${TESTRAIL_API_TOKEN}"
  sftp:
    username: "everesst-{{env}}"
    password: "everesst"

environments:
  test: {}
  test2: {}
  # test3 and test4 follow the same structure
```

Environment entries inherit values from `common` and may override them when needed.

`config/static.py` exports `event_versions: int = 3` used for Pulsar event version filtering.

---

## 2. CLI / Task Runner Inputs

### 2.1 `invoke api` Parameters

| Parameter | Flag | Type | Default | Description |
|-----------|------|------|---------|-------------|
| `tag_name` | `--tag-name` / `-t` | string | `None` | Robot Framework `-i` tag filter |
| `env_name` | `--env-name` / `-e` | string | `"test"` | Environment to run against |

**Robot command generated:**
```sh
robot -P ./libraries -P ./resources -P ./ -P ./tests \
  [-i <tag_name>] \
  -d results -x junit-report.xml -T \
  -v ENV:<env_name> -v report_created:1 \
  --listener EndpointCoverageListener \
  ./tests
```

### 2.2 `invoke ui` Parameters

Same as `invoke api` but targets `./business-configuration` directory and outputs to `ui-results/`.

### 2.3 `invoke sync` Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `env_name` | string | `"test"` | Environment to fetch OpenAPI specs from |

Spec files written to: `resources/services/specs/`  
Client files written to: `resources/services/`

---

## 3. Robot Framework Variable Inputs

### 3.1 Global Variables (`tests/__init__.robot`)

| Variable | Type | Default | Source |
|----------|------|---------|--------|
| `${ENV}` | string | `"test"` | CLI `-v ENV:<value>` |
| `${report_created}` | int-as-string | `"0"` | CLI `-v report_created:1` |
| `${client}` | AsyncClient | None | Set by `Setup Client` keyword |
| `${correlation_id}` | UUID string | Generated | Set by `Setup Client` keyword |

### 3.2 Business Configuration UI Variables (`business-configuration/__init__.robot`)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `${ENV}` | string | `"test"` | Environment |
| `${BROWSER}` | string | `"chromium"` | Playwright browser type |
| `${report_created}` | int-as-string | `"0"` | Enable entity report writing |
| `${ui_tests}` | bool | `${True}` | Switches output dir to `ui-results/` |
| `${client}` | AsyncClient | None | API client for setup |
| `${correlation_id}` | UUID string | Generated | Per-session correlation UUID |

---

## 4. API Request/Response Specifications

### 4.1 Authentication — `resources/api/auth.py`

**Input:**
- `token_url`: Keycloak token endpoint URL
- `username`, `password`: Resource owner credentials
- `client_id`, `client_secret`: OAuth2 application credentials

**Output:**
```json
{
  "access_token": "eyJ...",
  "token_type": "Bearer",
  "expires_in": 300
}
```

Token is cached until expiry. All subsequent requests carry `Authorization: Bearer <token>` header.

---

### 4.2 AsyncClient — `resources/api/client.py`

**Request tracking:** Every request method logs to the global `endpoint_hits` dict:
```python
endpoint_hits = defaultdict(lambda: {"count": 0, "status": []})
```

URL normalization replaces path-embedded UUIDs/ESS references with `{reference}` before tracking.

**Response: `ResponseWrapper`**  
```python
class ResponseWrapper:
    status: int       # HTTP status code
    headers: dict     # Response headers
    body: dict|str    # Parsed JSON body or raw string
    raw: Response     # Original httpx response
    
    # Computed properties
    is_empty: bool    # True if body is None/empty
    ok: bool          # True if status < 400
    text: str         # Raw response text
```

**Retry logic:** Up to 3 retries with exponential backoff (`base_delay` × 2^attempt). Retries on:
- HTTP 429 (rate limit) — waits for `Retry-After` header value
- HTTP 503 (service unavailable) — exponential backoff
- HTTP 409 (conflict) — exponential backoff

---

### 4.3 Employer-Employee Service — Key Endpoints

All auto-generated from OpenAPI. Base path: `/employer-employee-service`

**Company creation flow:**

| Step | Method | Endpoint | Key Body Fields |
|------|--------|----------|----------------|
| Create onboarding | POST | `/v1/onboardings` | `companyEssReference`, `startDate` |
| Create company | PUT | `/v1/onboardings/{id}/company` | Company name, address, VAT, NSSO ref |
| Create SS employer | POST | `/v1/onboardings/{id}/social-security-employer` | |
| Finish onboarding | PUT | `/v1/onboardings/{id}/finish` | |
| Approve onboarding | PUT | `/v1/onboardings/{id}/approve` | |
| Create contract | POST | `/v1/contracts` | `companyId`, `startDate`, `endDate` |

**Agreement creation flow:**

| Step | Method | Endpoint | Key Body Fields |
|------|--------|----------|----------------|
| Create employee agreement | POST | `/v1/structural-employee-agreements` | Full agreement template (see below) |
| Add basic wages | POST | `/v1/structural-employee-agreements/{id}/basic-wages` | `impactedPeriod`, `basicWages[]` |
| Add imposed wage elements | PUT | `/v1/structural-employee-agreements/{id}/imposed-gross-wage-elements` | `period`, `imposedGrossWageElements[]` |

**Employee Agreement Body Template:**
```json
{
  "structuralEmployeeAgreementEssReference": "ESS-REF",
  "essAgreement": "ESS-AGMT",
  "structuralEmploymentPeriod": {"startDate": "2024-01-01", "endDate": "2025-12-31"},
  "payFrequency": "MONTH",
  "establishmentUnits": [{
    "period": {"startDate": "2024-01-01"},
    "establishmentUnitNumber": "2194823651",
    "region": "FLANDERS"
  }],
  "paymentInformation": {
    "paymentType": "BANK_TRANSFER",
    "companyBankAccount": {"iban": "BE...", "bic": "..."},
    "personBankAccount": {"iban": "BE...", "bic": "..."}
  },
  "finalizationGroup": "FG_3",
  "skipGuaranteedWageConditions": false,
  "workingTimes": [{
    "period": {"startDate": "2024-01-01", "endDate": "9999-12-31"},
    "referenceDate": "1990-01-01",
    "denominator": 40.0,
    "days": [
      {"dayNumber": 1, "employmentHours": 8.0},
      {"dayNumber": 2, "employmentHours": 8.0},
      {"dayNumber": 3, "employmentHours": 8.0},
      {"dayNumber": 4, "employmentHours": 8.0},
      {"dayNumber": 5, "employmentHours": 8.0},
      {"dayNumber": 6},
      {"dayNumber": 7}
    ]
  }],
  "employmentInformation": {
    "natureOfWork": "WHITE_COLLAR",
    "nssoWorkerCode": "495",
    "nssoEmployerClassCode": "010",
    "jointCommittee": "200",
    "retired": false,
    "salesRepresentative": false
  }
}
```

---

### 4.4 Wage Determination / Calculation Service

**Wage results query:**  
```
GET /wage-determination-testsupport-component/test_support/events/wagecalculatedevents
    ?page=<n>&size=<n>
```

**Response structure:**
```json
{
  "results": [
    {
      "wageCalculationId": "...",
      "agreementEssReference": "...",
      "creationTime": "2024-01-31T...",
      "status": "VALID"
    }
  ]
}
```

**Wage calculation details:**  
```
GET /wage-determination-testsupport-component/test_support/events/wagecalculatedevents/{id}
```

**Response includes:**
```json
{
  "companyContributionsForPerson": {...},
  "companySocialSecurityContributionsAndDeductionsForGovernment": {...},
  "grossTotal": {...},
  "netCalculatedAmount": {...},
  "taxableAmount": {...},
  "wageResultElements": [
    {"wageResultElementId": "...", "wageCode": "0100", ...}
  ]
}
```

---

### 4.5 Wage Finalization Component

**Finalization proposal:**  
```
POST /wage-finalization-component/v1/finalizations
Body: {
  "agreementEssReference": "...",
  "finalizationGroupCode": "FG_3",
  "wageType": "EMPLOYEE",
  "periodEndDate": "2024-01-31"
}
```

**Response:**
```json
{"finalizationId": "...", "status": "PROPOSED"}
```

**Submit finalization:**  
```
PUT /wage-finalization-component/v1/finalizations/{id}/submit
```

---

### 4.6 Social Risk Declaration Service

**Query ASR declarations:**
- Called via `test_helpers_asr.get_declaration_result()`
- Searches `/social-risk-declaration-service` endpoints for person SSIN + company ESS reference

**Response structure:**
```json
[
  {
    "scenario": "WECH002",
    "subRisks": ["SUB_RISK_004"],
    "period": {"startDate": "...", "endDate": "..."}
  },
  {
    "scenario": "WECH005",
    "subRisks": ["SUB_RISK_004"]
  }
]
```

---

### 4.7 Performance Component

**Add performance:**
```
POST /employer-employee-service/v1/structural-employee-agreements/{id}/performances
Body: {
  "code": "0471",
  "period": {"startDate": "2024-09-01", "endDate": "2024-09-07"},
  "hours": 8
}
```

---

### 4.8 Pulsar Event Schema

Events are consumed from Apache Pulsar at `pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443`.

**Authentication:** TLS client certificate (`my-role.cert.pem` + `my-role.key-pk8.pem`) against `ca.cert.pem`.

**Message structure (after deserialization):**
```json
{
  "topic": "wage-calculation-v7",
  "metadata": {
    "event-version": "7",
    "event.name": "WageCalculationCalculatedPublicEvent",
    "company-ess-reference": "ESS-COMP-001",
    "person-ess-reference": "ESS-PER-001"
  },
  "payload": {
    "companyEssReference": "ESS-COMP-001",
    "calculationTimestamp": "2024-01-31T...",
    "agreementType": "STRUCTURAL_EMPLOYEE_AGREEMENT",
    ...
  }
}
```

**Event-to-topic mapping** (from `resources/api/pulsar/pulsar_events.py`):

| Event Name | Pulsar Topic |
|-----------|-------------|
| `WageCalculationCalculatedPublicEvent` | `wage-calculation-v7` |
| `WageCalculationFinalizedPublicEvent` | `wage-calculation-v7` |
| `PayslipCreatedPublicEvent` | `payslip-v2` |
| `RemunerationSlipCreatedPublicEvent` | `remuneration-slip-v2` |
| `CompanyOnboardingApprovedPublicEvent` | *(from YAML)* |
| `ContractValidatedPublicEvent` | *(from YAML)* |
| `PersonValidatedPublicEvent` | *(from YAML)* |
| `StructuralEmployeeAgreementValidatedPublicEvent` | *(from YAML)* |
| `BasicWagesValidatedPublicEvent` | *(from YAML)* |
| `EmployerSocialSecurityCalculationFinalizedPublicEvent` | *(from YAML)* |
| `CalendarPrioritizedPublicEvent` | *(from YAML)* |
| `FinprofDeclarationIdentifiedPublicEvent` | *(from YAML)* |

95+ events are tracked. Full mapping is maintained in `resources/api/pulsar/pulsar_events.py` and auto-updated from YAML specs via `resources/pulsar_yaml_files/ReadPulsarYAMLFiles.py`.

---

## 5. Generated Outputs

### 5.1 Robot Framework Report Files

| File | Location | Description |
|------|----------|-------------|
| `output-{YYYYMMDD-HHMMSS}.xml` | `results/` | Raw Robot output XML (parsed by TestRail reporter) |
| `report.html` | `results/` | Human-readable HTML test report |
| `log.html` | `results/` | Detailed keyword-level log |
| `junit-report.xml` | `results/` | JUnit-compatible XML for CI systems |

For UI tests, output is written to `ui-results/` with the same file structure.

### 5.2 Endpoint Coverage Report

| File | Location | Description |
|------|----------|-------------|
| `endpoint_coverage_{YYYYMMDD-HHMMSS}.html` | `results/` | API coverage HTML report |

**Columns:** Endpoint, Times Hit, Pass (count), Fail (count)
**Color coding:** Green rows = no failures, Red rows = at least one failure

### 5.3 Entity Sidecar JSON Files

| File | Location | Description |
|------|----------|-------------|
| `{TestName}.json` | `results/entity-reports-{YYYYMMDD}/` | Per-test created entity dump |

**Structure:**
```json
[
  {
    "label": "company",
    "entity": {"company_id": "...", "company_ess_reference": "...", ...}
  },
  {
    "label": "person",
    "entity": {"person_id": "...", "ssin": "...", ...}
  }
]
```

Written only when `report_created=1` (set by `invoke api` / `invoke ui`).

### 5.4 TestRail Test Run

After `invoke ReportToTestRail`:
- New TestRail Test Run created in project 1
- Suite ID `31` for API tests, `37` for UI tests
- Run name: `Automated Test Run_{YYYYMMDD}`
- Each test result includes:
  - Status: PASS (1), FAIL (5), or other (4 = retest)
  - Comment: Test message and keyword error details
  - Entity sidecar JSON attached as a file when present; UI screenshots are also attached when available

---

## 6. Data Generation — Faker / NumbersAtHand

The `resources/helpers.py` module provides Belgian-compliant test data generation:

### 6.1 Generated Values

| Generator | Output Format | Rules |
|-----------|---------------|-------|
| `ssin(year, month, day)` | `YY.MM.DD-NNN.CC` | NSSO checksum: `97 - (base % 97)`, year≥2000 adds 2_000_000_000 |
| `company_number()` | `BBBB.BBB.BCC` | MOD97 check: `97 - base % 97` |
| `nsso_number()` | `BBBBBBB-CC` | MOD97 check: `96 - (100*base) % 97` |
| `iban_number()` | `BECC BBBA AAAA AANN` | Belgian IBAN: bankcode (3d) + 7d account + national check |
| `bic_code()` | `XXXXYYYY` | Random from 95+ Belgian BIC list |
| `establishment_unit_number()` | `B.BBB.BBB.BCC` | MOD97 checksum |

### 6.2 Agreement-Level Data Defaults

| Field | Default Logic |
|-------|---------------|
| `full_time_basic_wage` | WC: random 2000–5000 (monthly); BC: random 15–20 (hourly) |
| `wage_type` | WC: `MONTHLY_WAGE`; BC/flexi: `HOURLY_WAGE` |
| `joint_committee` | `200` (unless overridden) |
| `finalization_group` | `FG_{random 1-9}` |
| `nature_of_work` | Random: `WHITE_COLLAR` or `BLUE_COLLAR` (if not specified) |
| `employment_hours` | 8.0 hours/day |
| `working_times_denominator` | 40.0 (hours/week) |
| `establishment_unit_number` | Static: `2194823651` |
| `region` | `FLANDERS` |

---

## 7. State Flow — Wage Calculation Status

```
[Created] → [CALCULATING] → [VALID] → [FINALIZED]
                          ↓
                       [INVALID]
```

- Polling interval: 2 seconds (default)
- Timeout: 60 seconds (default)
- `wait_for_new_calculation()` checks if any calculation was created AFTER `triggered_at` timestamp
- `_results_are_stable()` waits for two consecutive identical result sets before declaring stable

---

## 8. Work Bonus Calculation — Mathematical Specification

Source: `resources/utils/workbonus_calculator.py`

The work bonus (Belgian social policy instrument) is calculated as:

**Part A (if basic wage ≤ threshold_a):**
```
part_a = coefficient_a × basic_wage
```

**Part B (if basic wage ≤ threshold_b):**
```
part_b = max(0, maximum_b - coefficient_b × (basic_wage - threshold_b))
```

**Total:** `part_a + part_b`

Quarter-specific thresholds are hardcoded for quarters `20261`, `20262`, `20263`, with a default fallback.

Type of employment: affects which threshold table is used.

The `calculate_work_bonus_and_compare()` function verifies the automated system's output matches this calculation — used in `workbonus.robot`.
