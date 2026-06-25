*** Settings ***
Documentation     Test for using the V2 end point in EmployerEmployeeService

Library    resources/test_helper.py
Library    resources/utils/date_helpers.py
Library    resources/test_helpers_events.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${client}
${report_created} 
${company_data}
${company_id}
${company_car_data}
${employee_data}

*** test cases ***
Create a company using CompanyV2 endpoints
    [Documentation]    Create a company using CompanyV2 endpoints and verify its creation.
    [Tags]  C_5812  EEServiceV2    CreateCompanyV2
    Given I create a company with a unique ESS reference
    Then The company should be created successfully with valid IDs

Check if I can update the company buy creating a company car for the company
    [Documentation]    Check if I can update the company by creating a company car for the company.
    [Tags]  C_5813   EEServiceV2    CreateCompanyCarV2
    Given I create a company with a unique ESS reference
    When I create a company car for the company
    Then The company car should be created successfully with valid data

Check if I can update the company name
    [Documentation]    Check if I can update the company name.
    [Tags]  C_5814    EEServiceV2    UpdateCompanyNameV2
    Given I create a company with a unique ESS reference
    When I update the company name
    Then The company name should be updated successfully

Check if I can create an employee for the company
    [Documentation]    Check if I can create an employee for the company.
    [Tags]  C_5815   EEServiceV2   CreateEmployeeV2  Regression
    Given I create a company with a unique ESS reference
    When I create an employee for the company
    Then The employee should be created successfully with valid data

Check if I create a Full time employee for the company
    [Documentation]    Check if I can create a full time employee for the company.
    [Tags]  C_5816   EEServiceV2   CreateEmployeeV2  Regression  Pulsar
    Given I create a company, an employee and an contract for that employee
    Then I can see that the employee and contract are created successfully with valid data
    And The wage calculation events are generated correctly
    And The public events contain data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT

Check if I create a Full time employee for the company with a company car
    [Documentation]    Check if I can create a full time employee for the company with a company car.
    [Tags]   C_5817  EEServiceV2   CreateEmployeeV2   CompanyCar  Regression  Pulsar
    Given I create a company, an employee and an contract for that employee with a company car
    Then I can see that the employee and contract are created successfully with valid data
    And The wage calculation events are generated correctly
    And The public events contain data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT

Check if I can create a FLEXI employee for the company
    [Documentation]    Check if I can create a flexi employee for the company.
    [Tags]   C_5818  EEServiceV2    CreateEmployeeV2  Regression  Pulsar
    Given I create a company, an employee and a Flexi contract for that employee
    Then I can see that the employee and contract are created successfully with valid data
    And The wage calculation events are generated correctly
    And The public events contain data for the agreement type OCCASIONAL_EMPLOYEE_AGREEMENT

Check if I can create a company, employee and contract for a Managing Director
    [Documentation]    Check if I can create a company, employee and contract for a Managing Director.
    [Tags]  C_5819   EEServiceV2    CreateEmployeeV2  Regression  Pulsar
    Given I create a company, an employee and a Managing Director contract for that employee    
    Then I can see that the employee and contract are created successfully with valid data
    And The wage calculation events are generated correctly
    And The public events contain data for the agreement type MANAGING_DIRECTOR_AGREEMENT

*** Keywords ***
I create a company with a unique ESS reference
    ${company_data}=    Create Company   client=${client}   prefix=ctst  generate_end_date=False
    Set Suite Variable   ${company_data}   ${company_data}
    Set Suite Variable   ${company_id}   ${company_data}[company_id]
    Log Dictionary   ${company_data}
    Capture Created Data    company   ${company_data}

The company should be created successfully with valid IDs
    Should Not Be Empty   ${company_data}[company_id]
    Should Not Be Empty   ${company_data}[contract_data][contractId]

I create a company car for the company
    ${r}=  Create Company Car For Company   client=${client}   company_id=${company_id}   car_ref=TST
    Should Not Be Empty   ${r}
    Set Suite Variable   ${company_car_data}   ${r}

The company car should be created successfully with valid data
    Should Not Be Empty  ${company_car_data}[company_car_id]

I create an employee for the company
    ${r}=  Create Person For Company   client=${client}   company_id=${company_id}   prefix=tst
    Should Not Be Empty   ${r}
    Set Suite Variable   ${employee_data}   ${r}

The employee should be created successfully with valid data
    Should Not Be Empty  ${employee_data}[person_id]
    Should Be Equal   ${employee_data}[company_id]   ${company_id}
    Should Not Be Empty   ${employee_data}[ssin]

I update the company name
    ${r}=  Update Company Name   client=${client}   company_id=${company_id}   ess_ref=${company_data}[company_ess_reference]   new_name=TestUpdated
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Set Suite Variable  ${company_data}   ${r}

The company name should be updated successfully
    Should Contain   ${company_data}[name]   TestUpdated


I create a company, an employee and an contract for that employee
    ${r}=  Create Test Data   client=${client}   prefix=tst  generate_end_date=False
    Should Not Be Empty   ${r}
    Set Suite Variable   ${company_data}   ${r}

I create a company, an employee and an contract for that employee with a company car
    ${r}=  Create Test Data   client=${client}   prefix=tst  generate_end_date=False   with_company_car=True  fuel_type=ELECTRIC
    Should Not Be Empty   ${r}
    Set Suite Variable   ${company_data}   ${r}

I create a company, an employee and a Flexi contract for that employee
    ${start_date}=  Get Date  month=7  day=1
    ${end_date}=  Get Date  month=7  day=31
    ${r}=  Create Test Data   client=${client}   prefix=fltst  start_date=${start_date}  end_date=${end_date}  generate_end_date=False  is_flexi=True  company_end_date=${None}
    Should Not Be Empty   ${r}
    Set Suite Variable   ${company_data}   ${r}

I create a company, an employee and a Managing Director contract for that employee  
    ${r}=  Create Test Data   client=${client}   prefix=mdtst  generate_end_date=False  agreement_type=managing_director
    Should Not Be Empty   ${r}
    Set Suite Variable   ${company_data}   ${r}

I can see that the employee and contract are created successfully with valid data
    Should Not Be Empty   ${company_data}[person]
    Should Not Be Empty  ${company_data}[company]
    Should Not Be Empty  ${company_data}[agreement]
    Log Dictionary   ${company_data}[person]
    Log Dictionary   ${company_data}[company]
    Log Dictionary   ${company_data}[agreement]

The wage calculation events are generated correctly
    Should Not Be Empty   ${company_data}[wage_calculation_events]
    Log Dictionary   ${company_data}[wage_calculation_events]

The public events contain data for the agreement type ${agreement_type}
    ${events}=  Get Public Events For Company   client=${client}   company_ess_reference=${company_data}[company][company_ess_reference]
    Should Not Be Empty   ${events}
    Log List   ${events}
    ${result}=  Check Wages Calculation Event For Agreement Type   events=${events}   agreement_type=${agreement_type}
    Should Be True   ${result}  msg="No wage calculation event found with agreement type ${agreement_type}"