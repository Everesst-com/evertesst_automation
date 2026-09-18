# Glossary

This glossary defines domain-specific and system-specific terms used throughout the Everesst automation suite documentation.

---

## A

**Activation Allowance (Activeringsmaatregel)**  
A Belgian government subsidy given to employers who hire unemployed workers. Types include `ACTIVA_BRUSSELS`, `ACTIVA_BRUSSELS_PLUS`, and `ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY`. Triggers WECH008 in ASR declarations.

**Agreement**  
An employment contract between a person and a company in Everesst. Can be structural (long-term), occasional/flexi (short-term), or managing director. Stored in the employer-employee service.

**Agreement ESS Reference (`agreement_ess_reference`)**  
A unique business identifier for an agreement in the ESS (Employer-Employee Service) system. Format: `{ess_agreement}-{sequence}` (e.g., `PER-001-0`).

**Anciënniteit**  
Dutch for "seniority." In Belgian payroll, seniority determines eligibility for year-end premiums and sectoral bonuses.

**Ancienniteitsdatum**  
Seniority date — the date from which seniority is calculated for an employee.

**ASR (Automatic Social Risk)**  
The Belgian government system for automatic social risk declarations (WECH, ZIMA scenarios). When certain employment conditions are met (e.g., unemployment, illness), Everesst automatically generates ASR declarations.

**AsyncClient**  
The primary HTTP client class in `resources/api/client.py`. Uses `httpx` for async requests, handles OAuth2 token management, retry logic, and endpoint tracking.

---

## B

**BC (Business Configuration)**  
Can refer to either:  
1. The `/business-configuration/` test suite (UI tests), or  
2. The Business Configuration domain covering wage concepts, reference tables, etc.

**Basic Wage (`Basisloon`)**  
The contractual base salary for an employee. For white collar: monthly (EUR/month). For blue collar/flexi: hourly (EUR/hour).

**Belcotax**  
Belgian annual fiscal declaration to the tax authorities regarding employee withholding tax.

**Benefit in Kind (BIK)**  
Taxable non-cash benefit given to an employee, most commonly a company car. The minimum BIK value for company cars is a reference table in the gross component.

**BIC (Bank Identifier Code)**  
International bank identifier used together with IBAN for wire transfers.

**Blue Collar (`BLUE_COLLAR`)**  
A `nature_of_work` value. Blue collar employees are typically hourly-paid workers. NSSO worker code: `015` (standard), `841` (student), `050` (flexi).

**BuilderFactory**  
The central factory class in `libraries/factory.py` that coordinates creation of companies, persons, agreements, company cars, performances, and working times. Entry point for all test data setup.

---

## C

**Career Break**  
A period where an employee reduces or suspends work activity (e.g., time credit, parental leave, illness). Types include `FULL_TIME_TIME_CREDIT`, illness-related breaks, etc.

**Clock Component**  
A test-only service that allows artificially advancing or rewinding the system clock. Used for testing time-sensitive business logic. Available for 9 different service domains.

**Company Car**  
A car provided by the employer to an employee. Generates a Benefit in Kind. Fuel types: `ELECTRIC`, `DIESEL`, `PETROL`, etc.

**Company ESS Reference (`company_ess_reference`)**  
A unique business identifier for a company. Format: typically `<prefix>-<uuid>`.

**Configurator**  
UI role with access to deviate wage concepts and view wage code cards, reference tables, and download configurations. Cannot edit wage code descriptions.

**Correlation ID**  
A UUID generated per test session, passed as `ess_correlation_id` in API requests. Used for distributed tracing across microservices.

**`Create Base Setup`**  
The primary helper function in `resources/test_helpers.py` that creates a complete company + person + agreement entity hierarchy and validates the initial wage calculation.

---

## D

**DMFA (DMultiFunctionele Aangifte)**  
Belgian quarterly social security declaration to the NSSO (National Social Security Office). Everesst generates this automatically after wage finalization.

**Denominator**  
The reference work hours per week in a working time schedule. Standard full-time = `40.0`.

---

## E

**Eco Voucher (`Ecocheque`)**  
A non-cash employee benefit redeemable for ecological purchases. Imposed wage element code `0691`, unit amount `6.91` EUR.

**Eindejaarspremie**  
Year-end (Christmas) premium — an annual bonus paid to employees based on seniority and joint committee rules.

**Employment Hours**  
Hours worked per day in the working time schedule. Standard: `8.0` hours/day.

**ESS Reference**  
Generic term for any unique business identifier in the ESS (Employer-Employee Service) system. See also: Company ESS Reference, Person ESS Reference, Agreement ESS Reference.

**Establishment Unit**  
A physical location of a company. In the test suite, always uses `2194823651` with region `FLANDERS`.

**EventsWorkflow**  
Python class in `resources/actions/events.py` that provides methods for querying wage calculation events, employer social security events, wage document events, and TODO items.

---

## F

**Factory**  
See `BuilderFactory`.

**FAS**  
Financial Allocation Service — handles cost allocation across cost centers and accounting profiles.

**Finalization Group**  
A logical grouping of agreements for batch wage finalization. Format: `FG_{1-9}`. All agreements in the same finalization group can be finalized together.

**Finprof**  
Annual fiscal declaration to the Belgian tax authority (SPF Finances/FOD Financiën).

**Flexi Worker**  
An occasional (short-term) employee under a flexi contract. Always requires an end date. NSSO codes: `450` (WC), `050` (BC).

**Force Majeure Unemployment**  
A type of unemployment where the employee cannot work due to circumstances beyond control. Performance code: `0471`. Triggers WECH002+WECH005 with `SUB_RISK_004`.

---

## G

**Guaranteed Wage Income**  
A minimum wage guarantee applicable in certain unemployment or reduced-work situations. Adding a guaranteed income is part of the WECH003/006 test setup.

**Gross Total**  
The sum of all gross wage components before deductions. Key validation field in wage calculation assertions.

---

## H

**IBAN (International Bank Account Number)**  
Belgian IBAN format: `BE{check}{bankcode}{7-digit-account}{national-check}`.

**IPT (Involuntary Part-Time)**  
`Onvrijwillige deeltijds` — when an employee works part-time involuntarily (no full-time work available). Triggers WECH003/006 in ASR.

---

## J

**Joint Committee (Paritair Comité / PC)**  
A Belgian sectoral body that establishes collective labor agreements for a specific industry. Key PC numbers in the suite: 100, 200 (most common), 306, 307, 310, 313, 336, 341.

**Joint Committee 200**  
The general white collar joint committee — the default used in most test cases (`joint_committee="200"`).

---

## K

**Keycloak**  
The OAuth2/SSO provider used by Everesst. Hosts the token endpoint (`TOKEN_URL`) and the Business Configuration UI login page.

---

## L

**Listener (Robot Framework)**  
A Python class implementing the Robot Framework Listener API. The suite uses two listeners:
- `EndpointCoverageListener` — tracks API endpoint hits
- `ExceptionTracebackListener` — logs tracebacks and writes entity sidecar JSON

**Looncodekaart**  
Dutch for "Wage Code Card." A UI screen showing company-specific wage code definitions and descriptions.

**Loonbegrip**  
Dutch for "Wage Concept." The UI area where sector- and company-level configurations for wage elements are managed.

---

## M

**Managing Director**  
`managingDirectorAgreement` — a special agreement type for company directors who are self-employed. Uses different imposed wage elements and generates remuneration slips instead of payslips.

**Meal Voucher (Maaltijdcheque)**  
A taxable/non-taxable benefit. Imposed wage element code `0591`, unit amount `1.09` EUR employer contribution.

**MockAsyncClient**  
A test double for the real API client. Not used in production tests; available for unit testing individual library components.

---

## N

**Nature of Work**  
The employee classification: `WHITE_COLLAR` or `BLUE_COLLAR`. Determines NSSO codes, wage type defaults, and calculation rules.

**Net Calculated Amount**  
The employee's take-home pay after all deductions (social security, tax withholding, net deductions).

**NSSO (National Social Security Office)**  
Belgian government body managing social security contributions. Also called RSZ (Rijksdienst voor Sociale Zekerheid).

**NSSO Employee Class Code**  
A code identifying the category of worker for NSSO contribution purposes. Example: `010` (standard white collar).

**NSSO Worker Code**  
A code identifying the type of worker. Examples: `495` (WC employee), `015` (BC employee), `840` (WC student), `841` (BC student).

---

## O

**Onboarding**  
The multi-step process of registering a new company in Everesst. Steps: create → add company data → add social security employer → finish → approve → create contract.

**Onkostenvergoed**  
Dutch for "expense reimbursement." A wage code for reimbursing employee expenses.

**OPERATOR**  
The highest-privilege UI role. Can view and edit wage code descriptions, deviate wage concepts, view reference tables, and download configurations.

---

## P

**Paritair Comité**  
See *Joint Committee*.

**Payroll Officer**  
UI role (`PAYROLL_OFFICER`) with read-only access to wage code cards, wage concepts, reference tables, and download functionality. Cannot make any changes.

**Performance**  
An employee's work activity record. A performance entry has a code (e.g., `0471` for force majeure), period, and hours. Performance changes trigger new wage calculations.

**Person ESS Reference (`person_ess_reference`)**  
A unique business identifier for a person. Format: typically `<prefix>-<uuid>`.

**Progressive Work Resumption**  
When an employee who is on sick leave gradually resumes work under medical supervision.

**Pulsar**  
Apache Pulsar — the event streaming platform used by Everesst for inter-service communication and public event publishing.

**PyInvoke**  
Task automation library (`invoke`) used to define CLI commands in `tasks.py`. Cross-platform replacement for Makefile.

---

## R

**Referentietabellen**  
Dutch for "Reference Tables." A UI screen showing system-wide reference data like benefit-in-kind values.

**Region**  
Belgian administrative region: `FLANDERS`, `WALLONIA`, or `BRUSSELS_CAPITAL_REGION`. Affects activation allowance eligibility and social risk calculations.

**Reimbursement**  
An employer payment to cover employee costs. Different wage codes for different types (social fund, union fees, clothing, hospital insurance, etc.).

**Robot Framework**  
The keyword-driven test automation framework used throughout the suite. Version 7.4.1+.

**Robot Toml (`robot.toml`)**  
A configuration file for Robot Framework settings at the test suite level. Located at `tests/robot.toml`.

---

## S

**Sectorale Premie**  
Sectoral bonus — an annual bonus determined by the joint committee's collective labor agreement.

**Service Group**  
A logical grouping within a company used for contract management. Format: `SG-{company_ess_reference}`.

**Settlement**  
The process of recovering debts or adjustments from future wages. The settlement service manages amounts to recover per person and debt.

**Sidecar JSON**  
Entity report files written by `ExceptionTracebackListener` after each test. Contains all entities created during the test for debugging purposes.

**Signaling**  
The process of notifying the system about employment state changes (new hire, termination, absence, etc.). Generates TODO items and validation events.

**Skip If Exists**  
A `BuilderFactory` option (`skip_if_exists=True`) that checks whether a resource already exists before creating it. Enables idempotent test setup.

**Social Risk Declaration**  
Belgian mandatory report to the NSSO about social risks affecting employees (unemployment, illness, work accidents, etc.). See also: ASR, WECH, ZIMA.

**SSIN (Social Security Identification Number)**  
Belgian national registry number. Format: `YY.MM.DD-NNN.CC`. Generated by `NumbersAtHand.ssin()`.

**Student**  
An employee under a student contract (`is_student=True`). NSSO codes: `840` (WC) or `841` (BC). Different social security rates apply.

**Sub-Risk**  
A specific category within an ASR scenario. Examples: `SUB_RISK_001` (economic unemployment BC), `SUB_RISK_004` (force majeure), `SUB_RISK_011` (economic unemployment WC), `SUB_RISK_020`/`021` (activation allowance types).

---

## T

**Taxable Amount**  
The gross wage amount subject to income tax withholding. Key validation field.

**TestRail**  
Third-party test management platform. Results are reported via `ReportToTestRail.py`. Case IDs are tagged as `C_<id>` in Robot test tags.

**Time Credit**  
A Belgian career break where an employee reduces working time (full or partial). Type `FULL_TIME_TIME_CREDIT` is used in WECH002 idempotency tests.

**TODO**  
A validation item created when the system detects incorrect or incomplete data. Visible in the `todo-service`. Payroll officers must resolve TODOs before finalization.

**Transfer (Social Risk / Wage)**  
When a new employer takes over responsibility for an employee's social risk or wage history from a previous employer. Used in WECH002/003 idempotency tests (`register_transferred_social_risk_wr`, `register_transferred_wages`).

---

## V

**Validate Responses**  
`BuilderFactory` parameter controlling whether API responses are automatically asserted. Set to `False` for negative test scenarios.

**Vakantiegeld**  
Holiday pay — Belgian mandatory annual holiday compensation. Subject to specific calculation rules including forfaitaire percentage.

**Validate Wages**  
The step in `create_full_setup()` that polls for wage calculation results after agreement creation. Controlled by `validate_wages=True/False`.

---

## W

**Wage Advance**  
Pre-payment of wages before the regular payment period. The `wage_advance_component` and `settlement_service` handle these.

**Wage Calculation**  
The engine that computes all pay elements (gross, net, deductions, contributions) for a given period. Triggered automatically by agreement changes.

**Wage Code**  
A Belgian payroll code identifying a wage element. Examples:
- `0100` — basic wage
- `0591` — meal voucher (employer)
- `0691` — eco voucher
- `9400` — activation allowance benefit

**Wage Concept**  
The rule-based configuration for a wage element (e.g., "Maaltijdcheque" — meal vouchers). Configured per joint committee with possible company-level deviations.

**Wage Type**  
`MONTHLY_WAGE` or `HOURLY_WAGE`. Determines how `full_time_basic_wage` is interpreted.

**WageProcessWorkflow**  
Python class in `resources/actions/wages.py` that orchestrates the full wage lifecycle: calculation, validation, finalization, correction.

**WECH**  
Belgian social risk declaration scenarios for unemployment situations:
- `WECH002` — opening unemployment declaration
- `WECH003` — involuntary part-time opening
- `WECH005` — closing unemployment declaration
- `WECH006` — involuntary part-time closing
- `WECH008` — activation allowance
- `WECH009` — youth/senior reduction opening
- `WECH010` — youth/senior reduction closing

**White Collar (`WHITE_COLLAR`)**  
A `nature_of_work` value. White collar employees are typically salaried (monthly pay). NSSO worker code: `495` (standard), `840` (student), `450` (flexi).

**Working Time**  
The schedule defining when and how many hours an employee works per day. Includes denominator (reference hours/week), days array, and period.

**Working Time Schedule**  
A sequence of working time periods, each with its own day schedule. Allows modeling schedule changes over time.

---

## Z

**ZIMA**  
Belgian social risk declaration for illness-related scenarios:
- `ZIMA001` — illness / private accident / professional illness / professional accident
- `ZIMA002` — illness + progressive work resumption
