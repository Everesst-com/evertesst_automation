# UI Tests — In-Depth

This document covers the Browser-based Business Configuration UI test suites in detail.

---

## 1. UI Test Architecture

### 1.1 Framework

The UI tests use `robotframework-browser` (version ≥20.0.0), which is built on top of Microsoft Playwright. This provides:
- Cross-browser support (Chromium, Firefox, WebKit)
- Built-in waiting mechanisms (`Wait For Elements State`)
- Download support (`acceptDownloads=true`)
- Role-based element selection (`Get Element By Role`)
- CSS and XPath selectors

### 1.2 Browser Configuration

```robot
# business-configuration/__init__.robot
${BROWSER}  chromium
headless=false  # Non-headless by default
acceptDownloads=true  # Enables file download capture
```

All UI tests run in **non-headless** mode. This is important for CI/CD — a display must be available or Xvfb configured.

### 1.3 Suite-Level Setup

`business-configuration/__init__.robot` runs `Open Browser and logon` once per suite:

```robot
Open Browser and logon
    ${uuid}=    Evaluate    uuid.uuid4()    modules=uuid
    Set Global Variable  ${correlation_id}  ${uuid}
    ${client} =   Init Client    env=${ENV}    use_mock=False   ess_correlation_id=${correlation_id}
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Global Variable    ${report_created}
    Set Global Variable    ${ui_tests}
    Set Suite Metadata   name=Environment   value=${ENV}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}
```

Note: This setup does NOT open a browser — individual test files handle browser opening via `Login as Role` or `Login as dev` in their test cases.

### 1.4 API Client Integration

The UI test suite initializes an API client (`AsyncClient`) alongside the browser tests. This allows test suites to:
- Create test data via API (company, person, agreement) using `Create Base Setup`
- Then validate behavior in the UI for that specific data

Example from `wagecodecard.robot`:
```robot
Suite Setup      I create a company and an agreement

I create a company and an agreement
    ${c}=    Create Base Setup    client=${client}    prefix=tst    ...
    Set Suite Variable    ${result}    ${c}[1]
    # Now test cases can reference ${result}[company][company_ess_reference]
    # in UI search fields
```

### 1.5 ExceptionTracebackListener for UI Tests

UI tests use a different output directory:

```robot
Library  ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}
```

The third argument `${ui_tests}=${True}` makes the listener write sidecar JSON to `ui-results/entity-reports-{date}/` instead of `results/entity-reports-{date}/`.

---

## 2. Authentication in UI Tests

### 2.1 Login Resource (`login.resource`)

All UI tests import `login.resource`. Two login keywords are provided:

**`Login as Role`** — For standard roles:
```robot
Login as Role
    [Arguments]    ${env}   ${role}
    New Browser  ${BROWSER}  headless=false
    New Context  acceptDownloads=true
    Set Browser Timeout  10s
    New Page  url=https://${env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui
    ${username_field}=    Get Element By Role    textbox    name=username
    Wait For Elements State    ${username_field}    state=visible    timeout=1s
    Fill Text    ${username_field}    ${${role}}[username]
    ${password_field}=    Get Element By Role    textbox    name=password
    Fill Text    ${password_field}    ${${role}}[password]
    ${submit}=    Get Element    id=kc-login
    Click    ${submit}
```

**`Login as dev`** — For dev1 credentials (hardcoded):
```robot
Login as dev
    New Browser  ${BROWSER}  headless=false
    New Context  acceptDownloads=true
    Set Browser Timeout  10s
    New Page  url=https://${env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui
    # Fills username=dev1, password=dev1
```

### 2.2 Credentials Source

Role credentials are defined in `business-configuration/credentials.yaml`:

```yaml
PAYROLL_OFFICER:
  username: payroll_officer
  password: payroll_officer

OPERATOR:
  username: operator
  password: operator

BUSINESS_ANALYST:
  username: business_analyst
  password: operator

CONFIGURATOR:
  username: configurator
  password: operator
```

Accessed in Robot via `${${role}}[username]` — dynamic variable reference where `${role}` is the role name string.

### 2.3 Keycloak Login Page

The login page is hosted by Keycloak. Key selectors:
- `role=textbox[name="username"]` — username input (ARIA role)
- `role=textbox[name="password"]` — password input (ARIA role)
- `id=kc-login` — submit button (Keycloak-generated ID)

The 1-second timeout for field visibility ensures the Keycloak page loads before interaction.

---

## 3. UI Element Selector Patterns

### 3.1 ARIA Role Selectors (Playwright)

Playwright's `role` selectors find elements by ARIA role and accessible name:

```robot
# Links in navigation
role=link[name="Looncodekaart"]
role=link[name="Loonbegrip"]
role=link[name="Referentietabellen"]
role=link[name="Download"]

# Buttons
role=button[name="Afwijken"]
role=button[name="Opslaan"]
role=button[name="Zoeken"]

# Table headers
role=columnheader[name="Definitie"]
role=columnheader[name="Code"]
role=columnheader[name="Omschrijvingen"]
role=columnheader[name="Startdatum"]

# Table cells
role=cell[name="PC"] >> nth=0
role=cell[name="Onkostenvergoed. - ernst.norm."] >> [placeholder="description_NL"] >> nth=0

# Dropdown options
role=option[name="Basisloon"]
role=option[name="200"]
role=option[name="BENEFIT_IN_KIND"]
```

### 3.2 `data-testid` Selectors

Test IDs are used for stable element identification:

```robot
[data-testid="company-search-input"]
[data-testid="wage-concept-name-search-input"]
[data-testid="joint-committee-search-input"]
[data-testid="search-submit-button"]
[data-testid="wage-concept-search-results-header"]
[data-testid="wage-concept-search-results-accordion-header"]
[data-testid="wage-concept-edit-deviate-button"]
[data-testid="wage-concept-edit-submit-button"]
[data-testid="submit-update-deviate-button"]
[data-testid="submit-save-button"]
[data-testid="confirmation-dialog-confirm-button"]
[data-testid="not-authorized-title"]
[data-testid="reference-tables-datatype-dropdown"]
[data-testid="get-active-configurations-button"]
[data-testid="get-wage-concept-configuration-bundle-policies-by-agreement-id-input"]
[data-testid="get-wage-concept-configuration-bundle-policies-search-button"]
[data-testid="transport-allowance-amount-per-km-input"]
[data-testid="calculate-automatically-value"]
[data-testid="sectoral-bonus-not-assimilated-work-time-elements"]
```

### 3.3 Angular Material IDs (Fragile)

Some tests rely on Angular Material auto-generated IDs:

```robot
id=mat-select-value-0     # First select dropdown
id=mat-select-value-1     # Second select dropdown
id=mat-input-5            # Nth form input (order-dependent!)
id=mat-input-8
id=mat-input-9
id=mat-input-10
id=kc-login               # Keycloak submit button
id=minimumDistanceInKm    # Named input for transport distance
id=maxDailyDistanceInKm
id=calculationMonthVacationPay
id=singleVacationPayPreviousYearFlatRatePercentageVacationPay
id=mat-expansion-panel-header-0   # First accordion panel
```

**Warning:** `mat-input-N` selectors are fragile — they break if form fields are added/removed.

### 3.4 CSS Selectors

```robot
css=[data-testid="wage-concept-search-results-accordion-header"] >> nth=0
css=[data-testid="reference-tables-datatype-dropdown"] svg
```

### 3.5 XPath Selectors

Used for complex nested selections:

```robot
xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]
xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="sectoral-bonus-not-assimilated-work-time-elements"]//..//li[text()=" LEAVE_COMPELLING_REASONS "]
```

### 3.6 Combo Selectors

```robot
div:has-text("Selecteer...") >> nth=5    # 6th "Selecteer..." dropdown
text=Basisloon
text=200
text=${company_ess_reference}
```

---

## 4. Wait Strategy

### 4.1 Standard Wait

```robot
Wait For Elements State    [data-testid="company-search-input"]    visible    timeout=10s
```

States: `visible`, `hidden`, `stable`, `enabled`, `disabled`, `editable`, `checked`, `unchecked`

### 4.2 `CommonAction.robot` Wait Keywords

Shared wait helpers in `business-configuration/CommonAction.robot`:

| Keyword | State | Description |
|---------|-------|-------------|
| `Verify Element` | `stable` | Waits until element stops moving |
| `Verify Element with Timeout` | `stable` | Configurable timeout |
| `Verify Element not Available` | `hidden` | Element not visible |
| `Verify Element disabled` | `disabled` | Element cannot be interacted with |
| `Verify Element has text` | `stable` | Element with matching text content |
| `Verify Element has value` | `stable` | Element with matching value attribute |

### 4.3 Conditional Wait (Used for Negative Tests)

```robot
${visible}=    Run Keyword And Return Status
...    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=3s
Should Be Equal    ${visible}    ${FALSE}
```

This pattern:
1. Attempts to wait for an element with a short timeout (3–5s)
2. Returns `${TRUE}` if found, `${FALSE}` if timed out
3. Asserts the result matches expectation

Used to verify elements are NOT present without failing the test immediately.

---

## 5. Test Data in UI Tests

### 5.1 Suite-Level Test Data Creation

Most UI test suites create one set of API data at suite level:

```robot
# company_and_agreement.resource
I create a company and an agreement
    ${wage_validation_end_date}=    Get Date    month=1    day=31
    ${c}=    Create Base Setup    client=${client}    prefix=tst
    ...    wage_validation_end_date=${wage_validation_end_date}
    Set Suite Variable    ${result}    ${c}[1]
```

The suite variable `${result}` is then accessible in all test cases:
- `${result}[company][company_ess_reference]` — for UI company search
- `${result}[agreement][agreement_id]` — for download form
- `${result}[person][person_id]` — for person reference

### 5.2 Test Data Pattern: Company ESS Reference in UI

A common workflow pattern in wage code card and wage concept tests:

```robot
I search for company ${company_ess_reference}
    Click    [data-testid="company-search-input"]
    Fill Text    [data-testid="company-search-input"]    ${company_ess_reference}
    Wait For Elements State    text=${company_ess_reference}    visible    timeout=5s
    Click    text=${company_ess_reference}
```

The UI performs a live search as the user types, showing matching companies in a dropdown.

---

## 6. Download Testing

The `download.robot` suite tests file download capability:

```robot
I can download the active configurations
    ${download}=    Download    [data-testid="get-wage-concept-configuration-bundle-policies-search-button"]
    Should Not Be Empty    ${download}
```

The `Download` keyword from `robotframework-browser` clicks the element and captures the downloaded file metadata. `Should Not Be Empty` verifies a file was actually downloaded.

Key setup: `New Context  acceptDownloads=true` is required for `Download` to work.

---

## 7. Captured Entity Tracking in UI Tests

UI tests call `Capture Created Data` to record API-created entities:

```robot
I navigate to the wage code card
    Click    role=link[name="Looncodekaart"]
    Wait For Elements State    [data-testid="company-search-input"]    visible    timeout=10s
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
```

`Capture Created Data` is a keyword provided by `ExceptionTracebackListener` (which is also a Robot library). When called with `report_created=1`, it stores the entity for later JSON export to `ui-results/entity-reports-{date}/`.

---

## 8. Role Test Assertions

### 8.1 Button Visibility (OPERATOR vs. Others)

**OPERATOR can edit:**
```robot
I edit the description of a wage code to test
    Click    [data-testid="submit-update-deviate-button"]
    ${input}=    Get Element    role=cell[name="..."] >> [placeholder="description_NL"] >> nth=0
    Click    ${input}
    Fill Text    ${input}    test
    Click    [data-testid="submit-save-button"]
```

**Others cannot (edit button absent):**
```robot
The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=3s
    Should Be Equal    ${visible}    ${FALSE}
```

### 8.2 Deviate Button State (PAYROLL_OFFICER)

```robot
The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="wage-concept-edit-deviate-button"]    visible    timeout=5s
    Should Be Equal    ${visible}    ${FALSE}
```

### 8.3 Access Denied (BUSINESS_ANALYST)

```robot
Acces to wage concepts should be denied
    Wait For Elements State    [data-testid="not-authorized-title"]    visible
```

No timeout specified — uses the global 10s browser timeout.

---

## 9. Validation Test Patterns

### 9.1 Input → Disabled Save Button Pattern

Used extensively in `wageconcepteindejaarspremie.robot`, `wageconceptsectoralepremie.robot`, `wageconcepttransportvergoeding.robot`, and `wageconceptvakantiegeld.robot`:

```robot
When I click Afwijken and enter a negative anciënniteit
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    id=mat-input-5
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Fill Text    ${seniority_field}    -1

Then I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable when ancienniteit is negative
```

### 9.2 Period Validation (Onkosten)

```robot
When I click Afwijken and enter an invalid period
    Click    ${afwijken_button}
    ${start_date_field}=    Get Element By Role    textbox    name=Startdatum
    Wait For Elements State    ${start_date_field}    visible    timeout=10s
    Fill Text    ${start_date_field}    2026-01-01
    ${end_date_field}=    Get Element By Role    textbox    name=Einddatum
    Wait For Elements State    ${end_date_field}    visible    timeout=10s
    Fill Text    ${end_date_field}    2025-12-31

Then I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    Wait For Elements State    ${save_button}    disabled    timeout=5s
```

### 9.3 Save Confirmation (Wage Concepts)

For tests that DO save successfully (OPERATOR changing Transportvergoeding):
```robot
I adjust the bicycle allowance
    Click    [data-testid="wage-concept-edit-deviate-button"]
    Click    [data-testid="transport-allowance-amount-per-km-input"]
    Fill Text    [data-testid="transport-allowance-amount-per-km-input"]    0.25
    Click    [data-testid="wage-concept-edit-submit-button"]
    Wait For Elements State    text=Aanpassing loonbegrip    visible
```

### 9.4 Wage Code Card Save Confirmation Dialog

```robot
The changes are confirmed successfully
    Wait For Elements State    [data-testid="confirmation-dialog-confirm-button"]    visible    timeout=10s
    Sleep    300ms    # Wait for animation
    Click    [data-testid="confirmation-dialog-confirm-button"]
```

Note: `Sleep 300ms` is used to wait for the modal animation before clicking confirm.

---

## 10. Common UI Test Setup Keyword

The `Search Wage Concept By Name Joint Committee And Company` keyword in `CommonAction.robot` is the shared search workflow used by 9 different test files:

```robot
Search Wage Concept By Name Joint Committee And Company
    [Arguments]    ${name}    ${joint_committee}    ${company}=${None}
    Click    [data-testid="wage-concept-name-search-input"] svg
    Click    role=option[name="${name}"]
    Click    [data-testid="joint-committee-search-input"] svg
    Click    role=option[name="${joint_committee}"]
    IF   ${{$company is not None}}
        Log  message=Will use the company: ${company}
        Click    [data-testid="company-search-input"]
        Fill Text    [data-testid="company-search-input"]     ${company}
        Click    [data-testid="company-search-dropdown-option"] >> nth=0 
    END
    Click    [data-testid="search-submit-button"]
```

Usage example:
```robot
Search Wage Concept By Name Joint Committee And Company
...    name=Eindejaarspremie
...    joint_committee=200
...    company=${result}[company][company_ess_reference]
```

---

## 11. UI Test Tagging

All UI tests use the `UI` tag plus a `C_XXXX` TestRail case ID:

```robot
[Tags]  UI  C_7791
```

No environment-specific tags — environment is passed via CLI. No `Regression` tag exists for UI tests (as of 2026-08-28).
