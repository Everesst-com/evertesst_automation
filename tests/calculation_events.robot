*** Settings ***
Documentation     Tests for Wage Calculation Events.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    resources/utils/json_helpers.py

*** Variables ***
${client}
${report_created}
${result}
${factory}
${agreement}
${company}
${event_result}
${start_date}
${end_date}

*** test cases ***
Verify that the wage calculation event is generated with company car data
    [Documentation]    Verify that the wage calculation event is generated with company car data is present.
    [Tags]  C_5784   CalculationEvents   CompanyCar   WhiteCollar  Pulsar
    Given I have created a company, an employee and an agreement with company car
    When I check the wage calculation events
    Then The wage calculation event should contain company car data
    And The pulsar event events should contain data for the company with reference company_ess_reference

Verify that the WageCalculationFinalizedPublicEvent is generated after finalization.
    [Documentation]   Verify that the WageCalculationFinalizedPublicEvent is generated after finalization.
    [Tags]  C_5785  CalculationEvents   Finalization   WhiteCollar  Pulsar
    Given I have created a company, an employee and an agreement with an end date
    When I finalize the wage calculation
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    #Then The wage calculation event should contain finalization data

Verify that the invalid wage calculation is triggered when there is an invalid wage element
    [Documentation]   Verify that the invalid wage calculation is triggered when there is an invalid wage element.
    [Tags]  C_5786   CalculationEvents   InvalidWageCalculation   WhiteCollar  Regression
    Given I will create a company, an employee and an agreement with an invalid wage element
    When I check the wage calculation results
    Then The wage calculation results should contain an invalid wage calculation entry
    And The pulsar InvalidWageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]

Verify that when I change a finalized wage, a new wage calculation event is triggered and after finalization, the event contains finalization data
    [Documentation]  Verify that when I change a finalized wage, a new wage calculation event is triggered.
    [Tags]  C_6485   CalculationEvents   Correction   WhiteCollar  Regression  Pulsar
    Given I have created a company, an employee and an agreement with an end date
    And I finalize the wage calculation
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    When I change the basic wage of the agreement
    And A new wage calculation event should be triggered
    Then I finalize the wage calculation again
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]

*** Keywords ***
I have created a company, an employee and an agreement with company car
    ${random_car_reference}=    Random Car Reference
    ${c}=  Create Base Setup   client=${client}   prefix=evt   with_company_car=True
    ...    company_car_ess_reference=${random_car_reference}   fuel_type=ELECTRIC
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I check the wage calculation events
    Should Not Be Empty   ${result}[wage_validation]
    Log Dictionary   ${result}[wage_validation][results][0]
    ${r}=   Get Wage Calculation Event   client=${client}  wage_calculation_id=${result}[wage_validation][results][0][wageCalculationId]
    ...    event_type=WageCalculationCalculatedPublicEvent  event_name=wage-calculation-v3
    Set Suite Variable   ${event_result}   ${r}

The wage calculation event should contain company car data
    #Log Dictionary   ${event_result}
    #Should Not Be Empty   ${event_result}[payload][wageCalculationProfile][agreements][0][agreementCompanyCars][0][agreementCompanyCars][0][essReference]
    Should Contain Any  @{events}   values=agreementCompanyCars


I have created a company, an employee and an agreement with an end date
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${c}=  Create Base Setup   client=${client}  prefix=evt  wage_validation_end_date=${wage_period_end_date}   
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I finalize the wage calculation
    ${r}=  test_helpers_wages.Complete Wage Calculation   factory=${factory}  setup=${result}   end_date=${end_date}   start_date=${start_date}
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}

The wage calculation event should contain finalization data
    Log Dictionary   ${event_result}
    Should Not Be Empty   ${event_result}[periods_processed]
    Should Contain Any  ${event_result}[periods_processed][0][finalized_status]    FINALIZED
    ${r}=   Get Wage Calculation Event   client=${client}   wage_calculation_id=${result}[wage_validation][results][0][wageCalculationId]
    ...    event_type=WageCalculationFinalizedPublicEvent   event_name=finalized-wage-calculation-v3
    Log Dictionary   ${r}
    Should Not Be Empty   ${r}  msg=The WageCalculationFinalizedPublicEvent should be generated after finalization

I will create a company, an employee and an agreement with an invalid wage element
    ${start_date}=  Get Date   month=1   day=1
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${random_company_reference}=    Random Reference    prefix=evt
    ${random_person_reference}=    Random Reference    prefix=wevt
    ${c}=  Create Invalid Setup   client=${client}  start_date=${start_date}
    ...    company_ess_ref=${random_company_reference}  person_ess_ref=${random_person_reference}
    Log Dictionary  ${c}[1]
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    
I check the wage calculation results
    ${calculation_result}=   Validate Wage Results  factory=${factory}
    ...    agreement_ess_reference=${result}[agreement][agreement_ess_reference]
    ...    company_ess_reference=${result}[company][company_ess_reference]
    ...    wage_validation_end_date=${end_date}
    Should Not Be Empty   ${calculation_result}
    Log Dictionary   ${calculation_result}
    Set Suite Variable  ${event_result}   ${calculation_result}
    
The wage calculation results should contain an invalid wage calculation entry
    ${r}=   Get Wage Calculation Event   client=${client}
    ...    wage_calculation_id=${event_result}[results][0][wageCalculationId]
    ...    event_type=InvalidWageCalculationCalculatedPublicEvent
    Should Not Be Empty   ${r}   msg=The InvalidWageCalculationCalculatedPublicEvent should be generated when there is an invalid wage element
    Log List   ${r}
    
I change the basic wage of the agreement
    ${r}=   Change Basic Wage For Agreement   factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]   new_wage=1000
    Should Not Be Empty   ${r}

A new wage calculation event should be triggered
    ${r}=  test_helpers_wages.Recalculate Wage   factory=${factory}   
    ...    triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    ${r1}=  Get Wage Calculation Event   client=${client}  wage_calculation_id=${r}[0][0][wageCalculationId]
    ${result}=   Convert Payload To Dict   ${r1}[0][payload]
    Log Dictionary   ${result}

I finalize the wage calculation again
    ${r}=  test_helpers_wages.Complete Wage Calculation   factory=${factory}
    ...    setup=${result}   end_date=${end_date}   start_date=${start_date}  finalization_type=CORRECTIONS_ONLY
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}