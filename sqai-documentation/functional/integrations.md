# Integrations

This document covers all external services and internal systems the Everesst automation suite integrates with, including API contracts and event catalogs.

---

## 1. Everesst REST API (Primary Integration)

### 1.1 Connection

- **Base URL:** Generated from the selected environment in `config/config.yaml` as `https://<environment>.svevrsclsd001.everesst.kubeport.cegeka.com` by default; environment-specific overrides are supported.
- **Auth:** OAuth2 Bearer token (ROPC grant via Keycloak)
- **HTTP Client:** `httpx` (async) with connection pooling
- **Accept-Language:** `EN` (set globally on the client)
- **Retry:** Up to 3 retries with backoff for 429/503/409 errors

### 1.2 Auto-Generated Service Clients

All service clients in `resources/services/` are auto-generated from OpenAPI specifications. They are regenerated via `invoke sync`. Do not edit these files manually.

| Service File | Base Path | Purpose |
|-------------|-----------|---------|
| `employer_employee_service.py` | `/employer-employee-service` | Companies, persons, agreements (largest file: 579,856 bytes) |
| `contributions_deductions_component.py` | (multiple) | Social security contributions and deductions |
| `wage_finalization_component.py` | `/wage-finalization-component` | Wage period finalization |
| `wage_document_component.py` | `/wage-document-component` | Document generation (payslips, remuneration slips) |
| `wage_calculation_component.py` | `/wage-calculation-component` | Direct calculation queries |
| `social_risk_declaration_service.py` | `/social-risk-declaration-service` | ASR (WECH, ZIMA) declarations |
| `dmfa_declaration_component.py` | `/dmfa-declaration-component` | DMFA social security declarations |
| `gross_component.py` | `/gross-component` | Wage reference tables and transport tables |
| `settlement_service.py` | `/settlement-service` | Settlement and recovery amounts |
| `todo_service.py` | `/todo-service` | Validation TODO items |
| `financial_allocation_service.py` | `/financial-allocation-service` | Cost allocation and pre-invoicing |
| `fiscal_declaration_service.py` | `/fiscal-declaration-service` | Fiscal declarations (Finprof, Belcotax) |
| `payment_file_service.py` | `/payment-file-service` | Payment file generation and SFTP |
| `incoming_social_security_messages_service.py` | `/incoming-social-security-messages-service` | Incoming NSSO messages |
| `pre_invoicing_service.py` | `/pre-invoicing-service` | Pre-invoicing lifecycle |
| `business_configuration_service_r02.py` | (multiple) | Business configuration |
| `performances_component.py` | `/performances-component` | Performance entry management |
| `debt_component.py` | `/debt-component` | Debt withholding |
| `employee_social_security_component.py` | `/employee-social-security-component` | Employee SS calculations |
| `employee_tax_withholding_component.py` | `/employee-tax-withholding-component` | Tax withholding calculations |
| `vouchers_component.py` | `/vouchers-component` | Voucher management |
| `wage_cycle_testsupport_component.py` | `/wage-cycle-testsupport-component` | Wage cycle test support |
| `wage_determination_testsupport_component.py` | `/wage-determination-testsupport-component` | Wage determination events |
| `wage_cycle_clock_component.py` | `/wage-cycle-clock-component` | Time control (test only) |
| `wage_determination_clock_component.py` | `/wage-determination-clock-component` | Time control |
| `employer_employee_clock_component.py` | `/employer-employee-clock-component` | Time control |
| `employer_social_security_clock_component.py` | `/employer-social-security-clock-component` | Time control |
| `financial_allocation_clock_component.py` | `/financial-allocation-clock-component` | Time control |
| `fiscal_declaration_clock_component.py` | `/fiscal-declaration-clock-component` | Time control |
| `payment_file_clock_component.py` | `/payment-file-clock-component` | Time control |
| `pre_invoicing_clock_component.py` | `/pre-invoicing-clock-component` | Time control |
| `settlement_clock_component.py` | `/settlement-clock-component` | Time control |
| `fas_pulsar_integration_event_consumer_component.py` | `/fas-pulsar-integration-event-consumer-component` | Blocked message stream management |

### 1.3 Clock Components (Test Infrastructure)

All clock components share the same endpoint pattern. They allow artificially advancing or rewinding the system time for test purposes:

```
POST /wage-cycle-clock-component/clock/months/add    ?monthsInTheFuture=<n>
POST /wage-cycle-clock-component/clock/months/subtract ?monthsInThePast=<n>
POST /wage-cycle-clock-component/clock/days/add      ?daysInTheFuture=<n>
POST /wage-cycle-clock-component/clock/days/subtract  ?daysInThePast=<n>
POST /wage-cycle-clock-component/clock/years/add     ?yearsInTheFuture=<n>
POST /wage-cycle-clock-component/clock/years/subtract ?yearsInThePast=<n>
POST /wage-cycle-clock-component/clock/reset
GET  /wage-cycle-clock-component/clock
```

Available for: `wage-cycle`, `wage-determination`, `employer-employee`, `employer-social-security`, `financial-allocation`, `fiscal-declaration`, `payment-file`, `pre-invoicing`, `settlement`.

### 1.4 Gross Component Reference Tables

The `gross_component.py` service exposes read-only reference tables used during wage calculation:

| Endpoint Pattern | Data |
|-----------------|------|
| `test_support.referencetables.wagescale.youth.by_ess_reference` | Youth wage scale |
| `test_support.referencetables.wagescale.student.by_ess_reference` | Student wage scale |
| `test_support.referencetables.wagescale.standard.by_ess_reference` | Standard (PC200) wage scale |
| `test_support.referencetables.wagescale.agmmi.by_ess_reference` | AGMMI wage scale |
| `test_support.referencetables.minimum_benefit_in_kind_company_car` | BIK minimum values |
| `test_support.referencetables.meal_voucher_limit` | Meal voucher max |
| `test_support.referencetables.maximum_bicycle_allowance` | Bicycle allowance cap |
| `test_support.referencetables.educational_leave_wage_limit` | Educational leave limit |
| `test_support.referencetables.ecovoucherscale.by_ess_reference` | Eco voucher scale |
| `test_support.referencetables.costs_reasonable_standards` | Reasonable cost norms |
| `test_support.referencetables.carbon_dioxide_emissions` | CO₂ emissions table (company car) |
| `test_support.referencetables.benefit_in_kind` | Benefit in kind table |

---

## 2. Apache Pulsar (Event Streaming)

### 2.1 Connection Details

| Property | Value |
|---------|-------|
| URL | `pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443` |
| Protocol | Pulsar over TLS (SNI routing) |
| Auth method | Mutual TLS (client cert + key) |
| CA cert | `resources/api/pulsar/ca.cert.pem` |
| Client cert | `resources/api/pulsar/my-role.cert.pem` |
| Client key | `resources/api/pulsar/my-role.key-pk8.pem` |
| Client library | `pulsar-client` ≥3.11.0 |

### 2.2 Topic Naming Pattern

Topics follow the naming convention: `{event-name-kebab-case}-v{N}`

Examples:
- `wage-calculation-v7`
- `payslip-v2`
- `remuneration-slip-v2`
- `individual-account-v2`
- `vacation-certificate-current-service-year-v1`

### 2.3 Full Event-to-Topic Map

The `pulsar_events.supported_events` dict in `resources/api/pulsar/pulsar_events.py` maps 95+ event names to their topics. Key mappings:

| Event Name | Topic |
|-----------|-------|
| `WageCalculationCalculatedPublicEvent` | `wage-calculation-v7` |
| `WageCalculationFinalizedPublicEvent` | `wage-calculation-v7` |
| `WageCalculationInvalidatedPublicEvent` | `wage-calculation-v7` |
| `PayslipCreatedPublicEvent` | `payslip-v2` |
| `PayslipCreatedPublicEventV1` | `payslip-v1` |
| `RemunerationSlipCreatedPublicEvent` | `remuneration-slip-v2` |
| `IndividualAccountCreatedPublicEvent` | `individual-account-v2` |
| `VacationCertificateCurrentServiceYearCreatedPublicEvent` | `vacation-certificate-current-service-year-v1` |
| `VacationCertificatePreviousServiceYearCreatedPublicEvent` | `vacation-certificate-previous-service-year-v1` |
| `CompanyOnboardingApprovedPublicEvent` | *(from YAML)* |
| `CompanyOnboardingCompletedWithoutTodosPublicEvent` | *(from YAML)* |
| `ContractValidatedPublicEvent` | *(from YAML)* |
| `PersonValidatedPublicEvent` | *(from YAML)* |
| `StructuralEmployeeAgreementValidatedPublicEvent` | *(from YAML)* |
| `BasicWagesValidatedPublicEvent` | *(from YAML)* |
| `ImposedGrossWageElementsValidatedPublicEvent` | *(from YAML)* |
| `EmployerSocialSecurityCalculationFinalizedPublicEvent` | *(from YAML)* |
| `FinprofDeclarationIdentifiedPublicEvent` | *(from YAML)* |
| `WageFinalizationInvoiceabilityCreatedPublicEvent` | *(from YAML)* |
| `CalendarPrioritizedPublicEvent` | *(from YAML)* |
| `EmployerSocialSecurityCalculatedPublicEvent` | *(from YAML)* |

### 2.4 Event Reading

`pulsar_collect.py` provides:
- `collect_event()` — reads events from a single topic matching an ESS reference
- `collect_all_events()` — reads all topics in parallel (async, 95+ topics)

`test_helper_pulsar.py` provides Robot-accessible wrappers:
- `pulsar_event_reader_for_ess_ref(pulsar_client, env, event_name, ess_reference, timeout_milliseconds, timeout_seconds, break_on_first_occurrence)` — returns list of matching events
- `pulsar_event_reader_for_ess_ref_with_retry()` — adds retry logic

### 2.5 Event Cleanup

Before tests that check Pulsar events, `pulsar_cleanup.py` drains all pending messages:
- `cleanup(env, pulsar_client)` — runs 10 parallel workers, 7s timeout per topic
- Called via `Test Setup: Pulsar cleanup` in `E2E.robot`

### 2.6 Topic Catalog File (YAML-driven)

Topic definitions live in YAML files in `resources/pulsar_yaml_files/`. The script `ReadPulsarYAMLFiles.py` reads these and regenerates the `supported_events` dict in `pulsar_events.py`:

```sh
python -m resources.pulsar_yaml_files.ReadPulsarYAMLFiles
```

This ensures the Pulsar client always has the latest topic registry.

---

## 3. TestRail (Test Result Reporting)

### 3.1 Connection

| Property | Value |
|---------|-------|
| Auth | HTTP Basic Auth (username + API token) |
| Client | `httpx` (sync) |
| Source | `resources/api/testrailAPI.py` |

### 3.2 API Endpoints Used

| Operation | HTTP Method | Endpoint |
|-----------|-------------|---------|
| Get test cases | GET | `/index.php?/api/v2/get_cases/{project_id}&suite_id={suite_id}` |
| Create test case | POST | `/index.php?/api/v2/add_case/{section_id}` |
| Create test run | POST | `/index.php?/api/v2/add_run/{project_id}` |
| Add one result | POST | `/index.php?/api/v2/add_result_for_case/{run_id}/{case_id}` |
| Attach a file to a result | POST | `/index.php?/api/v2/add_attachment_to_result/{result_id}` |

### 3.3 Run Configuration

| Parameter | Value |
|-----------|-------|
| Project ID | `1` (hardcoded) |
| API suite ID | `31` (for `results/`) |
| UI suite ID | `37` (for `ui-results/`) |
| Run name format | `Automated Test Run_{YYYYMMDD}` |

### 3.4 Status Mapping

| Robot Status | TestRail Status ID |
|-------------|-------------------|
| `PASS` | `1` (Passed) |
| `FAIL` | `5` (Failed) |
| Other | `4` (Retest) |

### 3.5 Case ID Tag Convention

Tests are linked to TestRail cases via Robot tags in the format `C_<case_id>`:

```robot
[Tags]  C_5332   WhiteCollar   Regression  CompanyCar
```

`C_5332` → TestRail case ID `5332`. The `ReportToTestRail.py` script strips the `C_` prefix and uses the numeric value.

---

## 4. OpenAPI Spec Fetcher (Sync)

### 4.1 How `invoke sync` Works

The `resources/sync/fetch_and_generate.py` module:

1. **Fetches** the Swagger UI listing page from the configured environment's `base_url`
2. **Extracts** all Swagger UI links from the listing page (BeautifulSoup HTML parsing)
3. **For each service:**
   - Derives the OpenAPI spec URL (JSON/YAML)
   - Downloads and merges multi-spec services
4. **Generates** Python client code from each spec using `resources/sync/generate.py`

### 4.2 Client Code Generation

`generate.py` produces async Python classes from OpenAPI paths:

```python
class service:
    BASE_PATH = '/wage-finalization-component'
    
    class v1:
        class finalizations:
            @staticmethod
            async def post(client, data=None):
                url = service.BASE_PATH + '/v1/finalizations'
                return await client.request('POST', url, json=data)
            
            class by_finalization_id:
                @staticmethod
                async def get(client, finalization_id):
                    url = service.BASE_PATH + f'/v1/finalizations/{finalization_id}'
                    return await client.request('GET', url)
```

Path parameters become positional arguments. Query parameters become keyword arguments with default `None`.

---

## 5. Keycloak SSO

### 5.1 Token Endpoint

```
POST {TOKEN_URL}
Content-Type: application/x-www-form-urlencoded

grant_type=password
&client_id={client_id}
&client_secret={client_secret}
&username={username}
&password={password}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJSUzI1NiJ9...",
  "expires_in": 300,
  "token_type": "Bearer",
  "refresh_token": "..."
}
```

The `AuthManager` tracks `token_expiry = now + expires_in - 30` (30s buffer) and automatically refreshes before expiry.

### 5.2 Keycloak Browser Login (UI Tests)

The UI test `login.resource` navigates to the Keycloak-hosted login page directly. The HTML elements used:
- `role=textbox[name="username"]` — username input
- `role=textbox[name="password"]` — password input
- `id=kc-login` — submit button

Browser timeout is set to 10 seconds per operation.

---

## 6. SFTP (Payment File Service)

The `payment_file_service.py` exposes SFTP-related test support endpoints:

```
GET  /payment-file-service/test_support/sftp/get-file-names?directory=<dir>
GET  /payment-file-service/test_support/sftp/{filename}?directory=<dir>
DELETE /payment-file-service/test_support/sftp/{filename}?directory=<dir>
```

These are used to verify payment files generated after wage finalization are correctly placed on the SFTP server. Not yet covered by dedicated regression tests (marked as out-of-scope in `regression_scenarios.md`).

---

## 7. FAS Pulsar Integration Event Consumer

For managing blocked/dead-letter messages:

```
GET  /fas-pulsar-integration-event-consumer-component/blockedmessagestream
GET  /fas-pulsar-integration-event-consumer-component/blockedmessagestream/{topic}/{message_key}/messages
POST /fas-pulsar-integration-event-consumer-component/blockedmessagestream/{topic}/{message_key}/resume
```

Used to resume stuck messages in the event processing pipeline.

---

## 8. Event Catalog — Wage Document Topics

Documents are published to the following Pulsar topics (from `resources/actions/event_catalog.py`):

```python
[
    "individual-account-v1",
    "employment-certificate-v1",
    "individual-account-v2",
    "payslip-v1",
    "payslip-v2",
    "remuneration-slip-v1",
    "remuneration-slip-v2",
    "vacation-certificate-current-service-year-v1",
    "vacation-certificate-previous-service-year-v1",
]
```

The `get_unique_events()` function searches events by `person-ess-reference` in metadata or payload, returning unique `(topic, event_name, event_version)` tuples.
