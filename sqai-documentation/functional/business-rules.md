# Business Rules

This document describes the business rules enforced by the Everesst system, as validated by the automation test suite. Rules are organized by domain area.

---

## 1. Employee Agreement Rules

### 1.1 Nature of Work and NSSO Codes

The `nature_of_work` field determines the NSSO worker code. The following rules are implemented in `libraries/agreement.py` (`_AgreementBuilder.__init__`):

| Nature of Work | Agreement Type | NSSO Worker Code |
|---------------|----------------|-----------------|
| `WHITE_COLLAR` | Standard employee | `495` |
| `BLUE_COLLAR` | Standard employee | `015` |
| `WHITE_COLLAR` | Student | `840` |
| `BLUE_COLLAR` | Student | `841` |
| `WHITE_COLLAR` | Flexi | `450` |
| `BLUE_COLLAR` | Flexi | `050` |

These codes can be overridden via `nsso_worker_code` parameter but the above are the system defaults.

### 1.2 Employer Class Code by Joint Committee

The `nsso_employer_class_code` is automatically determined from the joint committee:

| Joint Committee (PC) | Employer Class Code |
|---------------------|---------------------|
| `107` | `031` |
| `109` | `038` |
| `110` | `049` |
| `120` | `000` |
| `227` | `423` |
| `306` | `130` |
| `307` | `530` |
| `310` | `030` |
| `313` | Random from `["135", "235", "335"]` |
| `336` | `035` |
| `341` | `007` |
| Default (WC, non-flexi) | `010` |
| Default (BC or flexi) | `100` |

### 1.3 Wage Type Rules

- If `wage_category_name` is set, `full_time_basic_wage` must be `None` (mutually exclusive)
- If `wage_category_name` is set, `wage_type` defaults to `MONTHLY_WAGE`
- WHITE_COLLAR employees default to `MONTHLY_WAGE` with random basic wage 2000–5000 EUR/month
- BLUE_COLLAR / flexi employees default to `HOURLY_WAGE` with random basic wage 15–20 EUR/hour
- Managing directors default to `full_time_basic_wage = 2500`

### 1.4 Flexi Agreement Requirements

- **Rule:** Flexi agreements MUST have an `end_date` specified
- **Enforcement:** `BuilderFactory.create_agreement()` raises `ValueError: "Flexi agreements require an end_date to be specified"` if `end_date` is empty/None and `is_flexi=True`
- **Also enforced in:** `BuilderFactory.create_full_setup()` and `build_and_track_agreement()`

### 1.5 Working Time Defaults

Standard working time schedule:
- Days 1–5: `employmentHours = 8.0`
- Days 6–7: No employment hours (weekend)
- Denominator: `40.0` (full-time 40h/week)
- Reference date: `1990-01-01`

### 1.6 Imposed Wage Elements (Employee)

Default imposed gross wage elements for standard employees:
- Code `0591`: Meal vouchers — `unitAmount = 1.09` EUR
- Code `0691`: Eco vouchers — `unitAmount = 6.91` EUR

Default imposed gross wage elements for managing directors:
- `0205`: Base amount = 0
- `0282`, `0283`: No amount
- `3971`, `3972`: Base amount = 20
- `0591`: 15 units × 1.09 EUR (meal vouchers)
- `0691`: 15 units × 6.91 EUR (eco vouchers)

### 1.7 Establishment Unit

All agreements use a static establishment unit number: `2194823651` with region `FLANDERS`.

---

## 2. Wage Calculation Rules

### 2.1 Calculation Trigger

A wage calculation is automatically triggered when an agreement is created and validated. A new calculation is triggered when:
- A performance is added or modified
- Working time changes
- Basic wage changes
- Imposed wage elements change

### 2.2 Calculation Validity

A calculation is `VALID` when all required components are present and calculated without errors. The `check_wage_calculation_is_valid()` helper verifies this status.

### 2.3 Required Wage Elements (Standard Employee)

A valid wage calculation must contain:
- `companyContributionsForPerson` — employer social security contributions
- `companySocialSecurityContributionsAndDeductionsForGovernment` — government SS contributions
- `grossTotal` — total gross wage
- `netCalculatedAmount` — calculated net wage
- `taxableAmount` — taxable gross base

### 2.4 Flexi Contract Calculation Differences

For flexi contracts, `companyContributionsForPerson` may be empty (no employer contribution for flexi workers under Belgian law). The test assertions use a different set:
- `companySocialSecurityContributionsAndDeductionsForGovernment`
- `grossTotal`
- `netCalculatedAmount`
- `taxableAmount`

### 2.5 Calculation Polling / Stability

The `wait_for_new_calculation()` method uses a stability check:
- Results are considered stable when two consecutive poll results are identical (`_results_are_stable()`)
- Default timeout: 60 seconds with 2-second polling interval
- Only calculations created AFTER `triggered_at` timestamp are considered new

---

## 3. Wage Finalization Rules

### 3.1 Period Generation

`_determine_periods_to_process()` generates monthly period end dates from `start_date` through `wage_period_end_date`. Each monthly period is processed sequentially.

### 3.2 Skip Conditions

`_should_skip_period()` checks whether a period should be skipped based on finalization type. This prevents double-finalizing already-finalized periods.

### 3.3 Finalization Types

- Individual employee finalization (`finalize_employee_wages`)
- Group finalization (`finalize_group_wages`) — operates on all agreements in a finalization group
- Group finalization with exclusions — excludes specified ESS agreement references
- Managing director finalization (`finalize_managing_director_wages`) — separate flow

### 3.4 Cancellation

Tests in `wage_workflow.robot` cover cancellation of a finalization proposal before it is submitted.

---

## 4. Social Risk Declaration (ASR) Rules

### 4.1 WECH002/005 — Unemployment Declaration Rules

**Force Majeure (code 0471):**
- Triggers `UNEMPLOYMENT_FORCE_MAJEURE` wage entry
- `worktimeFraction` must equal `worked_hours / work_hours` of the period
- `UNEMPLOYMENT_FORCE_MAJEURE` value must equal `40 / work_hours` (40 hours excluded)
- Results in WECH002 (open declaration) + WECH005 (close declaration) with `SUB_RISK_004`

**Economic Unemployment (code 0371):**
- White collar: triggers `UNEMPLOYMENT_ECONOMIC_REASONS` with `worktimeFraction`
- Blue collar: uses `performanceUnits` count; `UNEMPLOYMENT_ECONOMIC_REASONS` = 40 hours regime
- WC result: `SUB_RISK_011`; BC result: `SUB_RISK_001`

**Idempotency rule (PYP-1142):**
- If a previous WECH002 exists for the same employee (registered via `set_previous_social_risk_dates()`), a new WECH002 is NOT triggered for subsequent force majeure periods UNLESS there is an intervening career break (`FULL_TIME_TIME_CREDIT`)
- When a full-time credit leave exists between the previous WECH002 date and the new performance period, a new WECH002+WECH005 IS triggered

### 4.2 WECH003/006 — Involuntary Part-Time Rules

- Triggered when employee has guaranteed income (`update_working_time_add_guaranteed_income`) AND a change in working hours
- Employment fraction must reflect the reduced schedule (e.g., `24/40`)
- Results in WECH003 + WECH006 with `SUB_RISK_001`

**Idempotency rule (PYP-1142):**
- If a previous IPT (Involuntary Part-Time) period exists (transferred via `register_transferred_social_risk_wr()`), a new WECH003 is NOT triggered for a subsequent fraction change within the same IPT period

### 4.3 WECH008 — Activation Allowance Rules

**Pre-conditions:**
- Employee must have `region = BRUSSELS_CAPITAL_REGION`
- Agreement must have an activation allowance of type:
  - `ACTIVA_BRUSSELS` → wage code `9400` → `SUB_RISK_020`
  - `ACTIVA_BRUSSELS_PLUS` → wage code `9400` → `SUB_RISK_020`
  - `ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY` → wage code `9400` → `SUB_RISK_021`

**Result:** WECH008 in the social risk declaration.

### 4.4 WECH009/010 — Age-Based Reduction Rules

- Youth employees (≤25): specific sub-risks for WECH009/010
- Senior employees (≥50): specific sub-risks for WECH009/010
- Applied in conjunction with a specific calendar code (0462)

---

## 5. Business Configuration UI Rules

### 5.1 Role-Based Access Control

| Feature | PAYROLL_OFFICER | OPERATOR | CONFIGURATOR | BUSINESS_ANALYST |
|---------|-----------------|----------|-------------|-----------------|
| View Wage Code Card | ✓ | ✓ | ✓ | ✗ |
| Edit Wage Code Description | ✗ | ✓ | ✗ | ✗ |
| View Wage Concepts (Loonbegrip) | ✓ | ✓ | ✓ | ✗ |
| Deviate Wage Concepts | ✗ | ✓ | ✓ | ✗ |
| View Reference Tables | ✓ | ✓ | ✓ | ✗ |
| Download Configurations | ✓ | ✓ | ✓ | ✗ |

The `BUSINESS_ANALYST` role shows `[data-testid="not-authorized-title"]` when accessing restricted features.

### 5.2 Wage Concept Deviation Restrictions

**Basisloon (Basic Wage):** The "Afwijken" button is always disabled — basic wage cannot be deviated at the concept level.

**Ecocheque:** The "Afwijken" button is disabled — eco voucher amount is fixed.

### 5.3 Eindejaarspremie (Year-End Premium) Validation Rules

| Field | Invalid Values | Error |
|-------|---------------|-------|
| `Anciënniteitsvoorwaarde in dienst` (min seniority months, `mat-input-5`) | ≤ 0 | Save button disabled |
| `Anciënniteitsvoorwaarde reden uit dienst` (`mat-input-8`, `mat-input-9`) | ≤ 0 | Save button disabled |

### 5.4 Sectorale Premie (Sectoral Bonus) Validation Rules

| Field | Invalid Values | Error |
|-------|---------------|-------|
| Anciënniteit (`mat-input-6`) | < 0 | Save button disabled |
| Minimum anciënniteit (`mat-input-9`, `mat-input-10`) | ≤ 0 | Save button disabled |

### 5.5 Transportvergoeding (Transport Allowance) Validation Rules

| Field | Invalid Values | Error |
|-------|---------------|-------|
| `minimumDistanceInKm` | < 0 | Save button disabled |
| `maxDailyDistanceInKm` | < 0 | Save button disabled |

### 5.6 Vakantiegeld (Holiday Pay) Validation Rules

| Field | Invalid Values | Error |
|-------|---------------|-------|
| `calculationMonthVacationPay` | > 12 | Save button disabled |
| Forfaitair percentage (`singleVacationPayPreviousYearFlatRatePercentageVacationPay`) | > 100 | Save button disabled |

### 5.7 Period Validity Rule

For Onkosten (expenses) and other concept configurations with date ranges:
- **Rule:** End date must be ≥ start date
- **Example:** `startDate = 2026-01-01` with `endDate = 2025-12-31` → Save disabled

---

## 6. API Validation Rules (Error Tests)

These rules are exercised by the `*_errors.robot` test suites. When incorrect data is provided, the API returns an error response and the system creates a TODO item for the payroll officer.

### 6.1 Company Validation Rules

| Validation | API Behavior |
|-----------|-------------|
| Invalid company number (MOD97 fails) | Error response; TODO created |
| Invalid country code | Error response; TODO created |
| Company name too long / invalid chars | Error response; TODO created |
| Unsupported language code | Error response; TODO created |

### 6.2 Person Validation Rules

| Validation | API Behavior |
|-----------|-------------|
| Invalid address (postal code not in Belgium) | TODO: `ADDRESS` error |
| Invalid civil state | TODO: civil state validation error |
| Invalid involuntary part-time configuration | TODO: IPT error |
| Invalid fiscal volunteerism amount | TODO: fiscal error |
| Invalid region (not matching postal code) | TODO: region error |
| Multiple errors at once | Multiple TODOs created |

### 6.3 Agreement Validation Rules

| Validation | Rule |
|-----------|------|
| Incorrect basic wage | Negative or zero wages rejected |
| Incorrect working times | Denominator must be positive; hours must be within work week |
| Incorrect payment information | Invalid IBAN format |
| Incorrect reimbursement definition | Amount out of allowed range |
| Incorrect reimbursement amount | Negative amount |
| Incorrect paid expenses | Excessive expense amounts |
| Incorrect imposed wage element | Invalid code or amount |
| Incorrect stock options | Calculation date required |
| Incorrect stock value | Value must be positive |
| Incorrect imposed wage amount | Amount out of range |
| Incorrect imposed net amount | Negative values |
| Incorrect tax withholding | Invalid configuration |
| Incorrect extended wage calculation end | Must be after period start |
| Incorrect seniority date | Cannot be in future |
| Incorrect allowance type | Invalid type code |
| Incorrect paid expenses amount | Negative or zero |
| Incorrect payment type | Invalid payment type code |

### 6.4 Company Car Validation Rules

| Validation | Rule |
|-----------|------|
| Incorrect car usage | Invalid usage type for agreement type |
| Managing director car usage | Different rules apply than employee |
| Flexi worker + company car | Not allowed — validation error |

### 6.5 Occasional (Flexi) Agreement Validation Rules

| Validation | Rule |
|-----------|------|
| Incorrect termination reason | Must be from allowed list |
| Incorrect joint committee | Must be valid Belgian PC number |
| Invalid period dates | End must be ≥ start |

---

## 7. Regression Coverage Status

From `regression_scenarios.md` (as of 2026-08-28):

### Completed (✓)
- Signaling: white collar, WC student, blue collar, BC student, management director, WC flexi, working times, company car, involuntary part time, progressive work resumption, career break, wage basic, wage PC200 scale, meal vouchers, periodic remuneration, illness calendar
- Wage Calculation: initial, new trigger (performances + working times), cancel validation, individual finalization, group finalization, group finalization with exclusions
- ASR: ZIMA001, WECH002/005 (automatic), WECH003/006 (automatic), WECH009/010 (automatic)
- WDOC: payslip, remuneration slip
- DMFA: declaration
- Events: wage calculation, invalid wage calculation, wage calculation finalized

### Not Yet Covered (✗)
- Signaling: blue collar flexi, bicycle allowances, commutes, fictitious seniority, European vacation, termination reasons, joint committees
- ASR: ZIMA002, WECH002/005/003/006/008 manual/modifying/cancelling variants
- WDOC: individual account, fiscal slip, vacation certificates (current/previous year), employment cert
- DMFA: groups insurance
- Finprof: declaration, Belcotax
- BC: legal changes, meal vouchers, eco vouchers, other vouchers, vakantiegeld, transport allowance, year-end premium, sectoral premium, expenses
- Employer Social Security: Mu Global
