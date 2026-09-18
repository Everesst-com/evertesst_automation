# Test Utilities

This document covers all shared helpers, fixtures, factories, custom assertions, and Robot Framework keywords available in the Everesst test automation suite.

---

## 1. BuilderFactory (`libraries/factory.py`)

The central factory for creating all test data. See also [api-tests.md](./api-tests.md) for usage patterns.

### 1.1 Initialization

```python
factory = BuilderFactory(
    client=client,                        # AsyncClient instance
    global_start_date="2024-01-01",       # Applied to all created resources
    global_end_date="2026-12-31",         # Applied to all created resources
    generate_end_date=True,               # Auto-generate end_date if not provided
    finalization_group="FG_3",            # Shared finalization group
    skip_if_exists=False,                 # Don't skip if resource exists
    validate_responses=True,              # Assert on API errors
)
```

### 1.2 High-Level Methods

| Method | Description |
|--------|-------------|
| `create_full_setup(...)` | Creates company + person + agreement + optional car + validates wages |
| `build_and_track_company(ess_ref, **kwargs)` | Creates and tracks company |
| `build_and_track_person(company_id, ess_ref, **kwargs)` | Creates and tracks person |
| `build_and_track_agreement(person_id, company_id, sg_id, **kwargs)` | Creates and tracks agreement |
| `build_and_track_company_car(company_id, ess_ref, agreement_id, **kwargs)` | Creates and tracks company car |
| `build_and_track_performances(agreement_ess_ref, **kwargs)` | Creates and tracks performances |
| `build_and_track_working_times(agreement_ess_ref, **kwargs)` | Creates and tracks working times |
| `validate_wage_results(agreement_ess_ref, **kwargs)` | Polls for wage validation |
| `get_wage_workflow(**kwargs)` | Returns `WageProcessWorkflow` for the last agreement |
| `get_events_workflow()` | Returns `EventsWorkflow` instance |

### 1.3 Resource Tracking

```python
# Retrieve last created resource of any type
factory.get_last_created("companies")    # -> Dict or None
factory.get_last_created("persons")
factory.get_last_created("agreements")
factory.get_last_created("company_cars")

# Retrieve all created resources of a type
factory.get_all_created("agreements")   # -> List[Dict]

# Clear all tracking
factory.clear_tracking()
```

### 1.4 Fine-Grained Control

For error testing, use `validate_responses=False`:
```python
factory = BuilderFactory(client, validate_responses=False)
company = factory.create_company("ESS-REF")
company.with_overrides("create_company", {"name": ""})  # Set invalid name
result = await company.build()
# Inspect result.status for error validation
```

---

## 2. WageProcessWorkflow (`resources/actions/wages.py`)

### 2.1 Overview

`WageProcessWorkflow` is the orchestrator for all wage lifecycle operations. It is created from `BuilderFactory.get_wage_workflow()` or directly:

```python
workflow = WageProcessWorkflow(
    client=client,
    company_ess_reference="ESS-COMP-001",
    ess_agreement="ESS-AGT-001",
    finalization_group_code="FG_3",
)
```

### 2.2 Key Methods

| Method | Signature | Description |
|--------|-----------|-------------|
| `get_company_id()` | `async -> str` | Resolves company ID from ESS reference |
| `get_finalization_group_id()` | `async -> str` | Resolves finalization group ID |
| `get_wage_period_dates()` | `async -> (str, str)` | Gets start/end dates for the wage period |
| `get_wage_results(wage_period_end_date, created_after)` | `async -> List[Dict]` | Fetches current calculation results |
| `wait_for_new_calculation(wage_period_end_date, triggered_at, timeout_seconds, ...)` | `async -> Optional[List[Dict]]` | Polls until new calculation appears |
| `get_wage_calculation_details(wage_calculation_id)` | `async -> Dict` | Full calculation breakdown |
| `get_wage_calculation_element_details(wage_calculation_id, element_id)` | `async -> Dict` | Individual element detail |
| `get_finalization_status(wage_period_end_date)` | `async -> Optional[str]` | Current finalization status |
| `validate_wage_results(wage_period_end_date, timeout_seconds, ...)` | `async -> Dict` | Wait and return validated results |
| `finalize_employee_wages(wage_period_end_date, finalization_type, start_date, cancel)` | `async -> Dict` | Full individual finalization |
| `finalize_group_wages(wage_period_end_date, finalization_type, start_date, ...)` | `async -> Dict` | Full group finalization |
| `finalize_managing_director_wages(wage_period_end_date, ...)` | `async -> Dict` | MD finalization |

### 2.3 `wait_for_new_calculation` Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `wage_period_end_date` | str | required | End date of the wage period |
| `triggered_at` | str | required | ISO timestamp before calculation was expected |
| `timeout_seconds` | int | 60 | Maximum wait time |
| `poll_interval_seconds` | int | 2 | Seconds between polls |

---

## 3. EventsWorkflow (`resources/actions/events.py`)

### 3.1 Key Methods

| Method | Description |
|--------|-------------|
| `get_wage_calculation_public_events(wage_calculation_id, event_type, max_results)` | Fetch wage calc events |
| `get_employer_social_security_public_events(event_type, max_results)` | ESS public events |
| `get_employer_social_security_integration_events(event_type, max_results)` | ESS integration events |
| `get_wage_document_public_events(topic_name, max_results)` | Wage document events |
| `get_todo_public_events(max_results)` | TODO service events |
| `get_all_todo_events(company_id)` | Fetch all wage and fiscal todos |
| `get_fiscal_declaration_public_events()` | Fiscal events |
| `get_financial_allocation_services_events(topic_name)` | Financial allocation events |
| `get_input_validation_public_events(topic, max_results)` | Input validation events |
| `get_settlement_public_events(max_results)` | Settlement events |
| `get_wage_determination_events(company_ess_reference)` | Wage determination events |

---

## 4. Python Test Helpers (`resources/test_helpers.py`)

### 4.1 Setup Functions

```python
# Standard setup — returns (factory, result, start_date)
async def create_base_setup(
    client, prefix, start_date=None, end_date=None, 
    company_end_date=None, wage_validation_end_date=None,
    with_company_car=False, company_car_ess_reference=None,
    fuel_type=None, nature_of_work=None, agreement_type="employee",
    is_flexi=False, is_student=False, age_category=None,
    postal_code=None, joint_committee=None, with_partner=False,
    nsso_worker_code=None, nsso_employer_class_code=None,
    agreement_start_date=None,
    transferred_employer_target_group_deductions=None,
) -> tuple[BuilderFactory, dict, str]

# Create secondary employee at existing company
async def create_secondary_person_and_agreement(
    factory, company_ess_reference,
    nature_of_work="WHITE_COLLAR", is_flexi=False
) -> dict
```

### 4.2 Entity Manipulation Functions

```python
# Career break
async def add_career_break(factory, agreement_id, start_date, end_date) -> dict

# Involuntary part-time
async def add_involuntary_part_times(factory, person_ess_reference, agreement_id) -> dict

# Progressive work resumption
async def add_progressive_work_resumption(factory, agreement_id, person_ess_ref) -> dict

# Commutes
async def add_commute_to_agreement(
    client, setup, start_date, commute_type, distance, 
    rate_type, calculation_method, ...
) -> dict

async def add_bicycle_allowances(client, setup, start_date, distance, end_date=None) -> dict

# Vacation
async def create_taken_vacation(...) -> TakenVacation

async def add_vacation_certificate(client, setup, start_date, end_date, ...) -> dict

# Wage advances
async def impose_advances(client, setup, amount, start_date, end_date) -> dict

async def create_all_possible_wage_advances_settlements(client, start_date, wageCalculationIds) -> dict

async def create_all_wage_advances_settlements(client, start_date, wageCalculationIds) -> dict

# Debt
async def create_debt_for_person(
    client, person_ess_reference, debt_ess_reference, ...
) -> dict

# Stock options
async def set_stock_options(
    client, setup, calculationDate, value, taxWithholdingAtSource, valuatedPercentage
) -> dict

# Cost allocation
async def set_cost_allocation(client, setup, allocation) -> dict

async def set_accounting_division(
    client, setup, accountingOrganization, accountingProfile, cost_centers
) -> dict

# IPA
async def enable_IPA_for_company(client, setup, start_date, end_date) -> dict

# Agreement lifecycle
async def terminate_agreement(
    client, setup, start_date, termination_date, termination_reason, 
    public_holiday_after_termination=None
) -> dict

async def start_new_agreement(factory, agreement_ess_ref, start_date) -> dict
```

### 4.3 Data Generation Functions

```python
def random_car_reference() -> str          # Generates "car-{uuid}"
def random_reference(prefix) -> str        # Generates "{prefix}-{uuid}"

def create_allocation(...) -> dict         # Single cost center allocation
def create_multiple_allocation(...) -> dict # Multi cost center allocation
def create_costCenter(name, percentage) -> dict # Cost center object
```

### 4.4 API Manipulation Functions

```python
# Generic PUT/POST for company and agreement sub-resources
def get_company_endpoint(endpoint_path) -> str
async def put_company_data(client, setup, endpoint_path, data) -> ResponseWrapper
async def get_agreement_endpoint(setup, endpoint_path) -> str
async def put_agreement_data(client, setup, endpoint_path, data) -> ResponseWrapper
async def post_agreement_data(client, setup, endpoint_path, data) -> ResponseWrapper
```

---

## 5. Assertions Utility (`resources/utils/assertions.py`)

### 5.1 `assert_response()`

```python
def assert_response(
    resp,                    # ResponseWrapper or dict
    expected_status=200,     # Expected HTTP status code
    empty=False,             # True if response body should be empty
    raise_on_fail=True       # Raise ExecutionException or return False
) -> bool
```

**Behavior:**
- Compares `resp.status` against `expected_status`
- If `empty=True`, additionally asserts `resp.is_empty`
- If `raise_on_fail=True` (default), raises `ExecutionException` on failure
- If `raise_on_fail=False`, returns `False` (used for soft assertions)

---

## 6. Date Helpers (`resources/utils/date_helpers.py`)

### 6.1 Core Date Functions

```python
# Get a date (relative or absolute)
def get_date(year=None, month=None, day=None, years=0, months=0, days=0) -> str
# Returns: "YYYY-MM-DD"

# Get current UTC datetime
def get_now() -> datetime

# Count working days (Mon-Fri)
def get_workdays(start_date: str, end_date: str) -> int

# Count working days including the last day
def get_workdays_including_last_day(start_date: str, end_date: str) -> int

# Count occurrences of a specific weekday
def get_weekdays(start_date: str, end_date: str, day: int) -> int
# day: 0=Monday, 6=Sunday

# Convert epoch-like date string to datetime
def convert_to_datetime(date_str: str) -> datetime

# Convert YYYY-MM-DD to ISO 8601 with time
def convert_to_iso_format(date_str: str) -> str

# Get last day of month for a date
def get_end_of_month(date_str: str) -> str

# Subtract days from a date
def subtract_days(date_str: str, days: int) -> str

# Get the most recent complete calendar month
def get_performance_period() -> tuple[str, str]

# Get work info for a period
def get_workdays_in_period(start_date: str, end_date: str, hours_per_day: float = 8.0) -> dict
# Returns: {work_days, work_hours, worked_hours}

# Get weekday counts for a period
def get_weekdays_in_period(
    start_date: str, end_date: str, hours_per_day: float = 8.0, excluded_days: list = None
) -> dict
# Returns: {work_days, work_hours}
```

---

## 7. JSON Helpers (`resources/utils/json_helpers.py`)

### 7.1 `find_object_by_key_value()`

Recursively searches nested dicts/lists for a specific key-value pair:

```python
def find_object_by_key_value(obj, target_key: str, target_value: str) -> dict
```

**Usage:**
```python
# Find wage element with code 0100
wage_element = find_object_by_key_value(
    obj=wage_details_response,
    target_key="wageCode",
    target_value="0100"
)
# Returns: {"wageCode": "0100", "wageResultElementId": "...", ...}

# Find ASR scenario
wech002 = find_object_by_key_value(
    obj=declaration_list,
    target_key="scenario",
    target_value="WECH002"
)
# Returns: {"scenario": "WECH002", "subRisks": [...], ...}
```

If not found, returns an empty dict `{}`.

### 7.2 `find_in_dictionary()`

```python
def find_in_dictionary(dictionary: dict, searchString: str) -> List
# Finds all keys containing searchString (case-insensitive substring match)
```

### 7.3 `find_object_by_key()`

```python
def find_object_by_key(obj, target_key: str) -> Any
# Returns the first value found for target_key anywhere in the nested structure
```

### 7.4 `convert_payload_to_dict()`

```python
def convert_payload_to_dict(payload) -> dict
# Handles: bytes → decode → JSON parse
# Handles: str → JSON parse (including double-encoded JSON)
# Handles: dict → return as-is
```

---

## 8. Work Bonus Calculator (`resources/utils/workbonus_calculator.py`)

### 8.1 Class: `WorkBonusCalculator`

```python
class WorkBonusCalculator:
    def __init__(self, basic_wage: float, calculation_date: str, type_of_employment: str):
        """
        basic_wage: EUR amount (monthly for WC, hourly for BC)
        calculation_date: "YYYY-MM-DD"
        type_of_employment: "WHITE_COLLAR" or "BLUE_COLLAR"
        """
    
    def calculate(self) -> float:
        """Returns the calculated work bonus amount in EUR"""
```

### 8.2 Helper Function

```python
def calculate_work_bonus_and_compare(
    basic_wage: float,
    calculation_date: str,
    type_of_employment: str,
    wageElements: list,     # From wage calculation response
) -> bool:
    """
    Calculates expected work bonus and compares to actual value in wageElements.
    Returns True if they match within floating-point tolerance.
    """
```

### 8.3 Standalone Helper

```python
def give_basic_wage(quarter: str, type_of_employment: str, type_of_calculation: str) -> float:
"""Returns a representative basic wage for the given quarter and employment type"""
```

---

## 9. Faker / Number Generator (`resources/helpers.py`)

### 9.1 The `NumbersAtHand` Faker Provider

```python
class NumbersAtHand(BaseProvider):
    def nsso_number(self, punctuation=True) -> str
    def company_number(self, punctuation=True) -> str
    def ssin(self, year, month, day, punctuation=True) -> str
    def iban_number(self, punctuation=True) -> str
    def bic_code(self) -> str
    def random_bankcode(self) -> str
    def establishment_unit_number(self, punctuation=True) -> str
```

**Global instance:**
```python
fake = Faker("nl_BE")
numbers = NumbersAtHand(fake, punctuation=False)
fake.add_provider(numbers)
```

Used in `libraries/agreement.py`, `libraries/person.py`, etc. for generating test data.

---

## 10. Pulsar Test Helpers (`resources/test_helper_pulsar.py`)

### 10.1 Robot-Accessible Functions

```python
def epoch_ms_to_utc(epoch_ms: int) -> str
# Converts Pulsar message timestamp to ISO UTC string

def matching_keys(dictionary: dict, search_string: str) -> list
# Recursively finds matching keys

async def open_pulsar_client(allow_log: bool = True) -> PulsarClient
# Creates and opens a Pulsar client

async def close_pulsar_client(pulsar_client: PulsarClient) -> None
# Closes the Pulsar client

async def pulsar_event_reader(
    pulsar_client, env, event, amount_of_messages
) -> list
# Reads fixed number of messages from a topic

async def pulsar_event_reader_for_ess_ref(
    pulsar_client, env, event_name, ess_reference,
    timeout_milliseconds=700, timeout_seconds=2,
    break_on_first_occurrence=False
) -> list
# Reads messages matching an ESS reference

async def pulsar_event_reader_for_ess_ref_with_retry(
    pulsar_client, env, event_name, ess_reference,
    timeout_milliseconds=700, timeout_seconds=2,
    max_retries=3, retry_delay=1
) -> list
# Same but with retry logic
```

---

## 11. ASR Test Helpers (`resources/test_helpers_asr.py`)

### 11.1 Key Setup Functions

```python
async def add_performance_for_agreement(
    factory, agreement_id, code, start_date, end_date, hours=8
) -> dict

async def get_declaration_result(
    client, person_ssin, company_ess_ref, scenario_subrisks=None
) -> list

async def update_agreement_activation_allowance(
    factory, type_code, agreement_ess_ref, start_date=None
) -> dict

async def set_region_for_employee(
    factory, person_id, region, start_date
) -> ResponseWrapper

async def set_previous_social_risk_dates(
    client, setup, wech002_start_date=None, wech009_start_date=None
) -> ResponseWrapper

async def register_transferred_social_risk_wr(
    client, setup, start_date, end_date
) -> dict

async def register_transferred_wages(
    client, setup, basic_wage, start_date, end_date
) -> ResponseWrapper

async def update_working_time_add_guaranteed_income(
    factory, person_ess_ref, agreement_id
) -> dict

async def add_guaranteed_income_with_period(
    factory, person_ess_ref, start_date, end_date=None
) -> dict

async def create_working_time_without_career_break(
    factory, agreement_id, start_agreement,
    fraction_change_start, fraction_change_stop
) -> dict
```

---

## 12. TODO Test Helpers (`resources/test_helpers_todos.py`)

### 12.1 Base Setup

```python
async def create_basic_company(client) -> dict
async def create_basic_person(client) -> dict
async def create_basic_agreement_setup(
    client, agreement_type="employee", is_flexi=False
) -> dict
```

### 12.2 Error Injection Functions (40+)

All follow the pattern `set_incorrect_*_for_*(client, setup, ...)`:

```python
# Person-level errors
async def set_incorrect_address_for_employee(client, person_id) -> None
async def set_incorrect_civil_state_for_employee(client, person_id) -> None
async def set_incorrect_involuntary_part_time_for_employee(client, person_id) -> None
async def set_incorrect_fiscal_volunteerism_amount_for_employee(client, person_id) -> None
async def set_incorrect_region_for_employee(client, person_id) -> None
async def set_multiple_errors_for_employee(client, person_id) -> None

# Company-level errors
async def set_incorrect_company_number(client, company_id) -> None
async def set_incorrect_country_code_for_company(client, company_id) -> None
async def set_incorrect_company_name(client, company_id) -> None
async def set_incorrect_language_for_company(client, company_id) -> None

# Company car errors
async def set_incorrect_company_car(client, company_car_id) -> None
async def set_incorrect_car_usage(client, setup, car_reference) -> None
async def set_incorrect_car_usage_for_managing_director(client, setup, car_reference) -> None
async def assign_company_car_to_flexi_worker(client, setup, car_reference) -> None

# Agreement-level errors (20+ functions)
async def set_incorrect_basic_wage_for_agreement(client, setup, basic_wage) -> None
async def set_incorrect_working_times_for_agreement(client, setup) -> None
async def set_incorrect_payment_information_for_agreement(client, setup) -> None
async def set_incorrect_reimbursement_definition_for_agreement(client, setup) -> None
async def set_incorrect_paid_expenses_for_agreement(client, setup) -> None
async def set_incorrect_imposed_wage_element_for_agreement(client, setup) -> None
async def set_incorrect_stock_options_for_agreement(client, setup) -> None
async def set_incorrect_stock_value_for_agreement(client, setup) -> None
async def set_incorrect_imposed_wage_amount_for_agreement(client, setup) -> None
async def set_incorrect_reimbursement_amount_for_agreement(client, setup) -> None
async def set_incorrect_paid_expenses_amount_for_agreement(client, setup) -> None
async def set_incorrect_payment_type_for_agreement(client, setup) -> None
async def set_incorrect_imposed_net_amount_for_agreement(client, setup) -> None
async def set_incorrect_tax_withholding_for_agreement(client, setup) -> None
async def set_incorrect_extended_wage_calculation_end_for_agreement(client, setup) -> None
async def set_incorrect_seniority_date_for_agreement(client, setup) -> None
async def set_incorrect_termination_reason_for_agreement(client, setup) -> None
async def set_incorrect_allowance_type_for_agreement(client, setup) -> None
async def set_incorrect_wage_and_performance_configuration_for_agreement(client, setup) -> None
async def set_incorrect_joint_committee_for_agreement(client, setup, jointCommittee) -> None
async def set_incorrect_imposed_gross_wage_for_agreement(client, setup) -> None
async def set_incorrect_distance_configuration_for_agreement(client, setup) -> None
async def set_incorrect_bicycle_allowance_configuration_for_agreement(client, setup) -> None
async def set_incorrect_fiscal_exemption_configuration_for_agreement(client, setup) -> None
async def set_incorrect_work_time_element_configuration_for_agreement(client, setup) -> None
async def set_incorrect_target_group_deduction_for_agreement(client, setup) -> None
async def set_incorrect_termination_reason_for_occasional_agreement(client, setup) -> None
async def set_non_recurrent_definition_for_agreement(client, setup) -> None
```

### 12.3 Generic Helper Functions

```python
async def get_agreement_endpoint(setup, endpoint_path) -> str
async def put_agreement_data(client, setup, endpoint_path, data) -> ResponseWrapper
async def post_agreement_data(client, setup, endpoint_path, data) -> ResponseWrapper
```

---

## 13. Event Test Helpers (`resources/test_helpers_events.py`)

```python
async def find_in_todo_event(todo_events, ess_ref, validation_err) -> dict
async def filter_in_pulsar_event(pulsar_event, ess_ref, filtered_event_type) -> list
async def find_event_in_payloads(event_payloads, event_type, entity_id, id_field) -> dict
async def get_wage_calculation_event(client, wage_calculation_id, event_type, event_name, max_results) -> list
async def get_wage_document_public_events(client, topic_name, max_results) -> list
async def get_fiscal_declaration_events(client) -> list
async def get_settlement_events(client) -> list
async def get_todo_event_for_company(client, company_id) -> list
async def find_todo_event_for_company(todo_events, company_ess_reference) -> dict
async def find_todo_event(todo_events, event_type, entity_id, id_field) -> dict
async def verify_todo_event(client, event_type, entity_id, expected_field) -> None
async def get_settlement_events_for_person(client, person_ess_ref, max_results) -> list
async def check_event_contains_flag(settlement_events, flag_value) -> bool
async def check_wages_calculation_event_for_agreement_type(events, agreement_type) -> None
async def get_public_events_for_company(client, company_ess_reference, agreement_ess_reference) -> dict
```

---

## 14. CommonAction Robot Keywords (`business-configuration/CommonAction.robot`)

Shared UI keywords used across all Business Configuration test files:

```robot
# Wait for element to be stable
Verify Element    ${element}

# Wait with configurable timeout
Verify Element with Timeout    ${element}    ${timeout}

# Assert element is not visible
Verify Element not Available    ${element}

# Assert element is disabled
Verify Element disabled    ${element}

# Assert element with specific text content
Verify Element has text    ${element}    ${text}

# Assert elements with specific text (iteration)
Verify Elements has text    ${elements}    ${text}

# Assert element with specific value attribute
Verify Element has value    ${element}    ${value}

# Assert elements with specific value attribute (iteration)
Verify Elements has value    ${elements}    ${value}

# Full wage concept search flow
Search Wage Concept By Name Joint Committee And Company
    [Arguments]    ${name}    ${joint_committee}    ${company}=${None}

# Click first period accordion
I click on first period available
```

---

## 15. Career Breaks Resource (`tests/resources/career_breaks.resource`)

Shared keywords for working time and career break setup:

```robot
# Create a single day entry
Create Day    day_number    employmentHour=0    careerBreaks=${None}    workSuspensions=${None}
# Returns: dict with dayNumber, employmentHours, careerBreaks (if provided)

# Create a working time period
Create Working Time    start_date    days    denominator    end_date=${None}
# Returns: dict for the working time schedule entry

# Post working time schedule to agreement
Add Working Times With Schedule    factory    agreement_id    working_schedule
# Returns: API response dict
```

---

## 16. Pulsar Resource (`tests/resources/pulsar.resource`)

```robot
# Drain all Pulsar topics and open client
Pulsar cleanup

# Close Pulsar connection
Close Pulsar Client    ${pulsar_client}

# Read events matching ESS reference
Pulsar Event Reader For Ess Ref
    [Arguments]    pulsar_client    env    event_name    ess_reference    ...

# Read events with retry
Pulsar Event Reader For Ess Ref With Retry
    [Arguments]    pulsar_client    env    event_name    ess_reference    ...
```

---

## 17. ExceptionTracebackListener Keywords

The `ExceptionTracebackListener` is both a Robot listener and a Robot library. When added to a test suite, it exposes one custom keyword:

```robot
# In any .robot file where ExceptionTracebackListener is loaded as Library:
Capture Created Data    label    entity

# Example:
Capture Created Data    company    ${result}[company]
Capture Created Data    person     ${result}[person]
Capture Created Data    agreement  ${result}[agreement]
```

**Effect:** Stores `(label, entity_dict)` pairs for the current test. At test end (if `report_created=1`), writes them to a JSON sidecar file for debugging.

---

## 18. Wage Codes Reference (`resources/wage_codes.py`)

```python
class Reimbursements(Enum):
    CONTRIBUTION_SOCIAL_FUND_REIMBURSEMENT = 510
    TRADE_UNION_MEMBERSHIP_FEES_REIMBURSEMENT = 511
    WITHHOLDING_PERSONNEL_UNION_REIMBURSEMENT = 516
    BAIL_REIMBURSEMENT = 519
    GUARANTEE_REIMBURSEMENT = 520
    DEDUCTION_WORK_CLOTHES_REIMBURSEMENT = 523
    PERSONAL_CONTRIBUTION_FOR_SUPPLEMENTARY_PENSION_REIMBURSEMENT = 567
    DEBT_REIMBURSEMENT = 595
    PERSONAL_CONTRIBUTION_HOSPITAL_INSURANCE_FAMILY_REIMBURSEMENT = 5099
```

Used in `Reimbursements.robot` to iterate through all reimbursement types.

---

## 19. Robot Framework Listeners

### 19.1 EndpointCoverageListener

```
--listener EndpointCoverageListener
```

After all tests complete (`close()`), generates HTML report at `results/endpoint_coverage_{YYYYMMDD-HHMMSS}.html`. No configuration needed.

### 19.2 ExceptionTracebackListener

```
--listener "ExceptionTracebackListener;ERROR"
```

Arguments (semicolon-separated):
1. `report_created` — int string: `"0"` (no JSON) or `"1"` (write JSON)
2. `exception_details_log_level` — `DEBUG` | `INFO` | `WARN` | `ERROR`

Or via Robot `Library` keyword:
```robot
Library  ExceptionTracebackListener.py   ${report_created}   ERROR
Library  ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}
```

Third argument `${ui_tests}` (bool) switches output directory to `ui-results/`.
