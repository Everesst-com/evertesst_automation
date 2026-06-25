*** Settings ***
Documentation     Tests for wage workflow.
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${client}
${report_created}
${result}
${factory}
${agreement}
${agreement2}
${wage_period_end_date}
${wage_calculation_id}
${start_date}
${finalization_result}

*** Test Cases ***
Verify that the wage workflow with performance additions is handled correctly
    [Documentation]    Verify that the wage workflow with performance additions is handled correctly.
    [Tags]  C_5864  WageWorkflow   PerformanceAddition   WhiteCollar
    Given I have created a company, an employee and an agreement with performance additions
    When I add the performance additions to the agreement
    Then The calculation results should reflect the performance additions correctly

Verify that the wage workflow with working times is handled correctly
    [Documentation]    Verify that the wage workflow with working times (full-time to part-time) is handled correctly.
    [Tags]  C_5865  WageWorkflow   WorkingTimes   WhiteCollar  Regression
    Given I have created a company, an employee and an agreement with working times
    When I add working times to the agreement
    Then The calculation results should reflect the working times correctly
    And The employment fraction should be correct

Verify that when I cancel the wage calculation, the status is updated correctly
    [Documentation]    Verify that when I cancel the wage calculation, the status is updated correctly.
    [Tags]  C_5866  WageWorkflow   CancelWageCalculation   WhiteCollar  Regression
    Given I have created a company, an employee and an agreement
    When I cancel the wage calculation
    Then The wage calculation status should be NOT_VALIDATED

Verify that when I finalize multiple employees
    [Documentation]    Verify that when I finalize multiple employees, the status is updated correctly.
    [Tags]    C_5867  WageWorkflow   FinalizeMultipleEmployees   WhiteCollar
    Given I have created a company, multiple employees and multiple agreements
    When I finalize the wage calculation
    Then Both employees wage calculation status should be FINALIZED

Verify that when I finalize multiple employees with specific exclusions
    [Documentation]    Verify that when I finalize multiple employees with specific exclusions, the status is updated correctly.
    [Tags]    C_5868  WageWorkflow   FinalizeMultipleEmployeesWithExclusions   WhiteCollar
    Given I have created a company, multiple employees and multiple agreements
    When I finalize the wage calculation with exclusions
    Then The employee that is excluded from the wage calculation status should not be FINALIZED


*** Keywords ***
I have created a company, an employee and an agreement with performance additions
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${c}=  Create Base Setup   client=${client}   prefix=wtst   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.

I add the performance additions to the agreement
    ${r}=  Add Performance  factory=${factory}    agreement_ess_ref=${result}[agreement][agreement_id]
    Log Dictionary  ${r}
    Should Not Be Empty   ${r}   msg=Performance addition result should not be empty.

The calculation results should reflect the performance additions correctly
    ${wage_period_end_date}=    test_helpers.Get Date   month=4   day=30
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Should Not Be Empty   ${r}[0] msg=The wage calculation results should not be empty.
    Should Not Be Empty   ${r}[1][details][0]
    Log List   ${r}[0]

I have created a company, an employee and an agreement with working times
    ${start_date}=  test_helpers.Get Date   day=1  month=1   years=-1
    ${wage_period_end_date}=    test_helpers.Get Date   months=2   day=31
    ${c}=  Create Base Setup   client=${client}   start_date=${start_date}   prefix=wtst   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.

I add working times to the agreement
    ${r}=  Add Working Times   factory=${factory}    agreement_ess_ref=${result}[agreement][agreement_id]
    Log Dictionary  ${r}
    Should Not Be Empty   ${r}   msg=Performance addition result should not be empty.

The calculation results should reflect the working times correctly
    ${wage_period_end_date}=    test_helpers.Get Date   month=8   day=31  years=-1
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Should Not Be Empty   ${r}[0] msg=The wage calculation results should not be empty.
    Should Not Be Empty   ${r}[1][details]   msg=The wage calculation details List should not be empty.
    Should Not Be Empty   ${r}[1][details][0]   msg=The wage calculation details should not be empty.
    Log List   ${r}[0]
    Set Suite Variable  ${wage_calculation_id}  ${r}[0][0][wageCalculationId]

The employment fraction should be correct
    ${wage_element}=  Get Wage Calculation details   factory=${factory}   calculation_id=${wage_calculation_id}
    Should Not Be Empty   ${wage_element}   msg=The wage calculation details should not be empty.
    ${wage_element_id}=  json_helpers.Find Object By Key Value   obj=${wage_element}   target_key=wageCode  target_value=0100
    Should Not Be Empty   ${wage_element_id}   msg=The wage element with wage code 0100 should be present.
    Log Dictionary   ${wage_element_id}
    ${details} =  Get Wage Calculation Element Details   factory=${factory}
    ...    wage_calculation_id=${wage_calculation_id}
    ...    wage_element_id=${wage_element_id}[wageResultElementId]
    Should Not Be Empty   ${details}   msg=The wage calculation element details should not be empty.
    ${employment_fraction}=   json_helpers.Find Object By Key Value   obj=${details}   target_key=identifier   target_value=employmentFraction
    Should Not Be Empty   ${employment_fraction}   msg=The employment fraction detail should be present.
    Log Dictionary   ${employment_fraction}
    Should Contain Any   ${employment_fraction}[value]   16/40

I have created a company, an employee and an agreement
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${c}=  Create Base Setup   client=${client}   prefix=wtst   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.

I cancel the wage calculation
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}
    ...    start_date=${start_date}   end_date=${wage_period_end_date}   cancel=True
    Log Dictionary   ${r}
    Set Suite Variable  ${finalization_result}  ${r}

The wage calculation status should be ${expected_status}
    FOR    ${period}    IN    @{finalization_result}[periods_processed]
        Should Contain  ${period}[initial_status]   NOT_VALIDATED
        Should Contain  ${period}[validated_status]   VALIDATED
        Should Contain  ${period}[finalized_status]   ${expected_status}
    END

I have created a company, multiple employees and multiple agreements
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${c}=   Create Base Setup  client=${client}   prefix=wtst   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.
    ${c2}=  Create Secondary Person And Agreement  factory=${factory}
    ...    company_ess_reference=${result}[company][company_ess_reference]
    ...    wage_validation_end_date=${wage_period_end_date}
    ...    person_ess_reference=${result}[person][person_ess_reference]a
    Log Dictionary  ${c2}[person]
    Log Dictionary  ${c2}[agreement]
    Log Dictionary  ${c2}[wage_validation]
    Set Suite Variable    ${agreement}   ${c2}[agreement]
    Should Not Be Empty   ${c2}[wage_validation][results]   msg=The wage validation results should not be empty.

I finalize the wage calculation
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${r}=  Finalize Wage Calculation Group   factory=${factory}   company_ess_reference=${result}[company][company_ess_reference]
    ...    wage_period_end_date=${wage_period_end_date}   start_date=${start_date}  excluded_ess_contract=${None}
    Log Dictionary   ${r}

Both employees wage calculation status should be ${expected_status}
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${r1}=   Validate Wage Results   factory=${factory}   agreement_ess_reference=${result}[agreement][agreement_ess_reference]
    ...    company_ess_reference=${result}[company][company_ess_reference]    wage_validation_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r1}   msg=The wage calculation results for the first employee should not be empty.
    Log Dictionary   ${r1}
    Should Contain  ${r1}[results][0].completeWageFinalizationStatus  ${expected_status}
    ${r2}=   Validate Wage Results   factory=${factory}   agreement_ess_reference=${agreement}[agreement_ess_reference]
    ...    company_ess_reference=${result}[company][company_ess_reference]    wage_validation_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r2}   msg=The wage calculation results for the second employee should not be empty.
    Log Dictionary   ${r2}
    Should Contain  ${r2}[results][0].completeWageFinalizationStatus  ${expected_status}

I finalize the wage calculation with exclusions
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${c3}=  Create Secondary Person And Agreement  factory=${factory}   company_ess_reference=${result}[company][company_ess_reference]
    ...    wage_validation_end_date=${wage_period_end_date}   person_ess_reference=${result}[person][person_ess_reference]b
    Log Dictionary  ${c3}[person]
    Log Dictionary  ${c3}[agreement]
    Log Dictionary  ${c3}[wage_validation]
    Should Not Be Empty   ${c3}[wage_validation][results]   msg=The wage validation results should not be empty.
    Set Suite Variable    ${agreement2}   ${c3}[agreement]
    ${r}=  Finalize Wage Calculation Group   factory=${factory}   company_ess_reference=${result}[company][company_ess_reference]
    ...    wage_period_end_date=${wage_period_end_date}   start_date=${start_date}  excluded_ess_contract=${c3}[agreement][ess_agreement]
    Log Dictionary   ${r}

The employee that is excluded from the wage calculation status should not be ${expected_status}
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${r1}=   Validate Wage Results   factory=${factory}   agreement_ess_reference=${result}[agreement][agreement_ess_reference]
    ...    company_ess_reference=${result}[company][company_ess_reference]    wage_validation_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r1}   msg=The wage calculation results for the first employee should not be empty.
    Log Dictionary   ${r1}
    Should Contain  ${r1}[results][0].completeWageFinalizationStatus  ${expected_status}
    ${r2}=   Validate Wage Results   factory=${factory}   agreement_ess_reference=${agreement}[agreement_ess_reference]
    ...    company_ess_reference=${result}[company][company_ess_reference]    wage_validation_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r2}   msg=The wage calculation results for the second employee should not be empty.
    Log Dictionary   ${r2}
    Should Contain  ${r2}[results][0].completeWageFinalizationStatus  ${expected_status}
    ${r3}=   Validate Wage Results   factory=${factory}   agreement_ess_reference=${agreement2}[agreement_ess_reference]
    ...    company_ess_reference=${result}[company][company_ess_reference]    wage_validation_end_date=${wage_period_end_date}
    Log Dictionary  ${r3}
    Should Not Contain Any  ${r3}[results]  ${expected_status}
    ...    msg=The wage calculation results for the excluded employee should not have the finalization status ${expected_status}.