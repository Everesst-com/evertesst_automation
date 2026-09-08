# API Tests — In-Depth

This document covers the API test suites in detail: how they are structured, how test data is set up, what is asserted, and how mocking and external dependencies are handled.

---

## 1. Test Architecture

### 1.1 Library Resolution Order

When Robot Framework runs `robot -P ./libraries -P ./resources -P ./ -P ./tests ./tests`, it resolves libraries in this order:
1. `./libraries/` — primary Python library classes (`BuilderFactory`, `CompanyV2`, `AgreementV2`, etc.)
2. `./resources/` — resource modules (`test_helpers.py`, `test_helpers_wages.py`, etc.)
3. `./` — root-level listeners (`EndpointCoverageListener`, `ExceptionTracebackListener`)
4. `./tests/` — test-level resources (`tests/resources/career_breaks.resource`)

### 1.2 Async Execution

All API calls use `httpx` async I/O. Robot Framework 7+ natively supports `asyncio` keywords. The `AsyncClient` uses `httpx.AsyncClient` for connection pooling across all requests in a test session.

### 1.3 Suite-Level Setup

`tests/__init__.robot` runs `Setup Client` once for the entire test run:

```robot
Setup Client
    ${uuid}=    Evaluate    uuid.uuid4()    modules=uuid
    Set Global Variable  ${correlation_id}  ${uuid}
    ${client} =   Init Client    env=${ENV}    use_mock=False   ess_correlation_id=${correlation_id}
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Global Variable    ${report_created}
    Set Suite Metadata   name=Environment   value=${ENV}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}
```

The `${client}` object is then available as a global variable for all tests in all suites.

---

## 2. Test Data Setup — BuilderFactory Pattern

### 2.1 Core Pattern: `create_full_setup()`

The standard entry point for creating test data. Called internally by `create_base_setup()`:

```python
# In resources/test_helpers.py
async def create_base_setup(client, prefix, ...):
    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        generate_end_date=True,
    )
    result = await factory.create_full_setup(
        company_ess_reference=f"{prefix}-{uuid4()}",
        person_ess_reference=f"{prefix}-{uuid4()}",
        with_partner=with_partner,
        age_category=age_category,
        ...
        validate_wages=True,
        wage_validation_end_date=wage_validation_end_date,
    )
    return factory, result, start_date
```

### 2.2 BuilderFactory Tracking

The factory maintains `_created_resources` dict:
```python
{
    "companies": [company_result_dict, ...],
    "persons": [person_result_dict, ...],
    "agreements": [agreement_result_dict, ...],
    "company_cars": [car_result_dict, ...],
    "performances": [...],
    "working_times": [...],
}
```

This allows the factory to automatically derive `company_ess_reference` and `agreement_ess_reference` for `WageProcessWorkflow` without requiring them to be passed explicitly.

### 2.3 CompanyV2 Build Steps

Source: `libraries/companyV2.py` (extends `libraries/company.py`)

```
create_onboarding()
    → POST /employer-employee-service/v1/onboardings
    → body: {companyEssReference, startDate, ...}
    → stores: onboarding_id

create_company()
    → PUT /employer-employee-service/v1/onboardings/{id}/company
    → body: {name, address, vatNumber, nssoNumber, ...}

create_social_security_employer()
    → POST /employer-employee-service/v1/onboardings/{id}/social-security-employer

create_employer_target_group_deductions()
    → sets up target group deduction configuration

finish()
    → PUT /employer-employee-service/v1/onboardings/{id}/finish

approve()
    → PUT /employer-employee-service/v1/onboardings/{id}/approve

create_contract()
    → POST /employer-employee-service/v1/contracts
    → body: {companyId, serviceGroupId, startDate, endDate, ...}

create_employer_target_group_deduction_rights()
    → POST rights records
```

**Returns:**
```python
{
    "onboarding_id": "...",
    "company_id": "...",
    "contract_id": "...",
    "company_ess_reference": "tst-{uuid}",
    "contract_ess_reference": "CONT-tst-{uuid}",
    "start_date": "2024-01-01",
    "end_date": "2026-12-31",
    "employer_target_group_deduction_rights": {...},
    "contract_data": {
        "serviceGroupIds": {"SG-tst-{uuid}": "sg-internal-id"}
    }
}
```

### 2.4 AgreementV2 Build Steps

Source: `libraries/agreementV2.py` (extends `libraries/agreement.py`)

```
create_agreement()
    → POST /employer-employee-service/v1/structural-employee-agreements
    → body: {essReference, employment period, payment info, working times, employment info}
    → stores: agreement_id, agreement_ess_reference

add_basic_wages()
    → POST /employer-employee-service/v1/structural-employee-agreements/{id}/basic-wages
    → body: {impactedPeriod, basicWages: [{fullTimeBasicWage, wageType, ...}]}

add_imposed_gross_wage_elements()
    → PUT /employer-employee-service/v1/structural-employee-agreements/{id}/imposed-gross-wage-elements
    → body: {period, imposedGrossWageElements: [{code:0591, unitAmount:1.09}, {code:0691, unitAmount:6.91}]}
```

---

## 3. Assertion Patterns

### 3.1 Non-Empty Assertions

The most common pattern — verifies the API returned something meaningful:

```robot
Should Not Be Empty  ${result}[wage_validation][results]
Should Not Be Empty  ${wage_result}[companyContributionsForPerson]
Should Not Be Empty  ${wage_result}[grossTotal]
Should Not Be Empty  ${wage_result}[netCalculatedAmount]
Should Not Be Empty  ${wage_result}[taxableAmount]
```

### 3.2 Status Code Assertions

For explicit status checking:
```robot
Should Be Equal As Integers  ${result.status}  201  msg="Failed updating..."
Should Be Equal As Integers  ${r.status}  204
```

### 3.3 Wage Element Assertions

Using `find_object_by_key_value()` (recursive dict search):

```robot
${wage_element}=  Find Object By Key Value
...    obj=${wage_details}  target_key=wageCode  target_value=0100
Should Not Be Empty  ${wage_element}  msg=No wage element with code 0100 found

${length}=  Get Length  ${wage_element}
Should Be True  ${length} > 0  msg=No wage element found
```

### 3.4 Fraction Assertions

For verifying wage fractions (worktimeFraction, employmentFraction):

```robot
${employment_fraction}=  Find Object By Key Value
...    obj=${wage_element_details}  target_key=identifier  target_value=worktimeFraction
Should Contain  ${employment_fraction}[value]  ${work_info}[worked_hours]/${work_info}[work_hours]
```

### 3.5 ASR Declaration Assertions

```robot
${event}=  Get Declaration Result  client=${client}
...    person_ssin=${result}[person][ssin]
...    company_ess_ref=${result}[company][company_ess_reference]
Should Not Be Empty  ${event}

${WECH002}=  Find Object By Key Value
...    obj=${event}  target_key=scenario  target_value=WECH002
Should Not Be Empty  ${WECH002}
Should Contain  ${WECH002}[subRisks][0]  SUB_RISK_004
```

### 3.6 Absence Assertions

Verifying something is NOT present:

```robot
${WECH002}=  Find Object By Key Value
...    obj=${event}  target_key=scenario  target_value=WECH002
${length}=  Get Length  ${WECH002}
Should Be True  ${length}==0  msg="The ASR still contains the WECH002"
```

---

## 4. Mocking Strategy

### 4.1 No Mocking in Production Tests

All tests in the `tests/` directory use `use_mock=False`. The system interacts with real Everesst test environment APIs.

### 4.2 MockAsyncClient (Development Only)

`resources/api/mock_client.py` provides a `MockAsyncClient` for development/unit testing:

```python
mock = MockAsyncClient()
mock.add_response(
    method="POST",
    url_pattern="/employer-employee-service/v1/onboardings",
    status=201,
    body={"id": "mock-onboarding-123"},
    headers={}
)
```

Supports:
- Wildcard patterns (`*`) in URL patterns
- Response queue (FIFO) per method+pattern
- Call tracking (`get_calls()`, `call_count()`)

This is NOT used in CI runs — it exists for library development and rapid feedback cycles.

### 4.3 Simulated Clock (Test Support Services)

Instead of mocking time in the application, the suite uses real clock manipulation via the clock component APIs:

```python
await clock_component.clock.months.subtract.post(client, months_in_the_past=6)
# ... run test ...
await clock_component.clock.reset.post(client)
```

---

## 5. API Test Data Dependencies

### 5.1 Belgian Business Number Data

`resources/helpers.py` generates valid Belgian identifiers:

- **SSIN:** `NumbersAtHand.ssin(year, month, day)` — generates with valid MOD97 checksum
- **Company number:** `NumbersAtHand.company_number()` — generates with `97 - base % 97` check digit
- **NSSO number:** `NumbersAtHand.nsso_number()` — generates with `96 - (100*base) % 97`
- **IBAN:** `NumbersAtHand.iban_number()` — generates valid Belgian IBAN with BIC

All data is generated with `Faker("nl_BE")` as the locale, with custom Belgian providers.

### 5.2 BIC and Bank Code Data

- `resources/bics.py` — 95+ Belgian BIC codes (hardcoded list)
- `resources/bankcodes.py` — 400+ Belgian bank codes `"000"` through `"579"`

BIC is selected randomly from the list. Bank code is selected randomly and used in IBAN construction.

### 5.3 Date Helpers

`resources/utils/date_helpers.py` provides:

```python
get_date(year=None, month=None, day=None, years=0, months=0, days=0) -> str
```

- All parameters are optional
- Relative: `get_date(months=-6, day=1)` = first day of month 6 months ago
- Absolute: `get_date(year=2025, month=10, day=1)` = 2025-10-01
- End-of-month: `get_date(months=-4, day=31)` = last day of month 4 months ago (handles Feb correctly via pandas)

Additional helpers:
- `get_performance_period()` — returns the most recent complete calendar month as `(start_date, end_date)`
- `get_workdays_in_period(start_date, end_date)` — returns `{work_days, work_hours, worked_hours}` using numpy business day count
- `get_weekdays_in_period(start_date, end_date, hours_per_day, excluded_days)` — counts specific weekdays

---

## 6. Retry and Resilience Patterns

### 6.1 HTTP Retry Logic (`resources/api/client.py`)

```python
async def request(self, method, url, **kwargs):
    for attempt in range(3):
        try:
            response = await self.client.request(method, url, **kwargs)
            if response.status_code == 429:
                await asyncio.sleep(int(response.headers.get("Retry-After", 5)))
                continue
            if response.status_code in (503, 409):
                await asyncio.sleep(self.base_delay * (2 ** attempt))
                continue
            break
        except httpx.RequestError:
            if attempt < 2:
                continue
            raise
```

### 6.2 Wage Calculation Polling

`WageProcessWorkflow.wait_for_new_calculation()` uses polling with stability detection:

```python
async def wait_for_new_calculation(self, wage_period_end_date, triggered_at, timeout_seconds=60):
    deadline = time.time() + timeout_seconds
    previous_results = None
    
    while time.time() < deadline:
        results = await self.get_wage_results(wage_period_end_date)
        new_results = [r for r in results if self._is_created_after(r, triggered_at)]
        
        if new_results and self._results_are_stable(previous_results, new_results):
            return new_results
        
        previous_results = new_results
        await asyncio.sleep(2)
    
    return None  # Timeout
```

### 6.3 ASR Declaration Polling

`get_declaration_result()` in `test_helpers_asr.py` may also use polling/retry to wait for ASR processing after finalization.

---

## 7. Key Library Files and Their Test Roles

### 7.1 `resources/test_helpers.py` (33,753 bytes)

The primary test helper. Key functions used across almost all test suites:

| Function | Used By |
|----------|---------|
| `create_base_setup()` | All test suites (standard setup) |
| `create_secondary_person_and_agreement()` | Multi-employee tests |
| `find_object_by_key_value()` | Wage element assertions |
| `get_date()` | All date calculations |
| `get_workdays_in_period()` | Fraction assertions (WECH002/005) |
| `add_career_break()` | career_break.robot |
| `add_involuntary_part_times()` | WECH003 tests |
| `add_progressive_work_resumption()` | Career break tests |
| `add_commute_to_agreement()` | commutes.robot |
| `add_bicycle_allowances()` | commutes.robot |
| `create_taken_vacation()` | vacation_certificates.robot |
| `add_vacation_certificate()` | vacation_certificates.robot |
| `impose_advances()` | wage_advances.robot |
| `create_debt_for_person()` | debts.robot |
| `random_car_reference()` | basic.robot, E2E.robot |
| `terminate_agreement()` | Various error tests |

### 7.2 `resources/test_helpers_wages.py` (9,569 bytes)

Wage-specific helpers:

| Function | Description |
|----------|-------------|
| `check_wage_calculation_is_valid()` | Validates a calculation has `VALID` status |
| `recalculate_wage()` | Polls for new calculation after trigger |
| `get_wage_calculation_details()` | Fetches calculation result details |
| `get_wage_element_details()` | Fetches individual wage element breakdown |
| `finalize_employee_wages()` | Runs full finalization workflow for employee |
| `finalize_wages()` | Core finalization with options |
| `finalize_md_wages()` | Managing director finalization |
| `complete_wage_calculation()` | Setup + calculation + finalization pipeline |
| `finalize_wage_calculation_group()` | Group-level finalization |
| `validate_wage_results()` | Polls for valid calculation results |
| `trigger_individual_account()` | Triggers individual account document |

### 7.3 `resources/test_helpers_asr.py` (13,149 bytes)

ASR-specific helpers:

| Function | Description |
|----------|-------------|
| `add_performance_for_agreement()` | Adds unemployment performance code |
| `get_declaration_result()` | Retrieves ASR declaration for person+company |
| `update_agreement_activation_allowance()` | Sets activation allowance type |
| `set_region_for_employee()` | Sets employee's administrative region |
| `set_previous_social_risk_dates()` | Registers previous WECH dates for idempotency tests |
| `register_transferred_social_risk_wr()` | Registers transferred social risk record |
| `register_transferred_wages()` | Registers transferred wage history |
| `add_guaranteed_income_with_period()` | Adds guaranteed income (WECH003 setup) |
| `create_working_time_without_career_break()` | Creates working time with fraction change |
| `update_working_time_add_guaranteed_income()` | Adds guaranteed income via working time update |

### 7.4 `resources/test_helpers_todos.py` (27,775 bytes)

Validation TODO test helpers. Contains 40+ functions for setting up incorrect data:

| Function | Description |
|----------|-------------|
| `set_incorrect_address_for_employee()` | Sets invalid postal code |
| `set_incorrect_civil_state_for_employee()` | Sets invalid civil state |
| `set_incorrect_company_number()` | Sets invalid company number |
| `set_incorrect_basic_wage_for_agreement()` | Sets invalid wage amount |
| `set_incorrect_working_times_for_agreement()` | Sets invalid working schedule |
| `set_incorrect_payment_information_for_agreement()` | Sets invalid IBAN |
| `set_multiple_errors_for_employee()` | Sets multiple concurrent errors |
| (35+ more) | ... |

---

## 8. Event Testing — Pulsar Integration

### 8.1 Event Consumer Architecture

The suite uses the `pulsar-client` library directly to subscribe to Pulsar topics:

```python
# resources/api/pulsar/pulsar_client.py
class PulsarClient:
    PULSAR_URL = "pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443"
    
    def open(self):
        self.client = pulsar.Client(
            self.PULSAR_URL,
            tls_certificate_file="resources/api/pulsar/my-role.cert.pem",
            tls_private_key_file="resources/api/pulsar/my-role.key-pk8.pem",
            tls_trust_certs_file="resources/api/pulsar/ca.cert.pem",
        )
    
    def subscribe(self, topic, subscription_name, **kwargs):
        return self.client.subscribe(topic, subscription_name, **kwargs)
```

### 8.2 Event Matching Logic

`collect_event()` in `pulsar_collect.py` searches Pulsar messages for a matching ESS reference:

```python
async def collect_event(pulsar_client, env, pulsar_event, search_ref, acknowledge=True):
    topic = pulsar_events().get_event_version(pulsar_event)
    consumer = pulsar_client.subscribe(
        f"persistent://public/default/{topic}", 
        subscription_name=f"test-sub-{uuid4()}"
    )
    events = []
    while True:
        msg = consumer.receive(timeout_millis=700)
        payload = json.loads(msg.data())
        if search_ref in str(payload):  # broad ESS reference search
            events.append(payload)
        if acknowledge:
            consumer.acknowledge(msg)
    return events
```

### 8.3 `pulsar_event_reader_for_ess_ref` Timing Behavior

The `timeout_milliseconds=700` and `timeout_seconds=2` parameters work together:
- `timeout_milliseconds`: Per-message receive timeout (700ms)
- `timeout_seconds`: Total time the reader runs

This means the reader waits up to 700ms for each message attempt, making up to ~3 attempts within 2 seconds. For `WageCalculationCalculatedPublicEvent` where the calculation may arrive quickly, `break_on_first_occurrence=True` stops after finding the first matching event.

---

## 9. Work Bonus Mathematical Verification

The `workbonus.robot` suite is unique in that it independently verifies a calculation amount:

### 9.1 Calculation Formula

From `resources/utils/workbonus_calculator.py`:

```python
class WorkBonusCalculator:
    def _calculatePartA(self):
        if self.basic_wage <= threshold_a:
            return coefficient_a * self.basic_wage
        return 0
    
    def _calculatePartB(self):
        if self.basic_wage <= threshold_b:
            return max(0, maximum_b - coefficient_b * (self.basic_wage - threshold_b))
        return 0
    
    def calculate(self):
        return self._calculatePartA() + self._calculatePartB()
```

### 9.2 Comparison Function

```python
def calculate_work_bonus_and_compare(basic_wage, calculation_date, type_of_employment, wageElements):
    calculator = WorkBonusCalculator(basic_wage, calculation_date, type_of_employment)
    expected = calculator.calculate()
    
    # Find the work bonus wage element in the response
    work_bonus_element = next(
        (e for e in wageElements if e.get("wageCode") == "WORK_BONUS_CODE"), 
        None
    )
    
    if work_bonus_element is None:
        return False
    
    actual = work_bonus_element.get("amount", 0)
    return abs(actual - expected) < 0.01  # tolerance for floating point
```

### 9.3 Quarter Data

The calculator contains hardcoded thresholds for quarters `20261`, `20262`, `20263`:

```python
def _get_wage_thresholds(self, quarter):
    match quarter:
        case "20261":
            return {
                "part_a": {...},
                "part_b": {...}
            }
        case "20262": ...
        case "20263": ...
        case _:
            return default_thresholds
```

When the legal rates change (annually), this data must be updated.
