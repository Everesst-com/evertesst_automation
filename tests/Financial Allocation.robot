*** Settings ***
Documentation     Tests for financial allocation of wages.
Resource   tests/resources/pulsar.resource
Resource   tests/resources/career_breaks.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library        resources/test_helpers_wages.py
Library        libraries/financial-allocation-service.py
Library        ExceptionTracebackListener.py   ${report_created}   ERROR
Library        JSONLibrary

*** Variables ***
${result}
${report_created}
${factory}
${start_date}
${end_date}
${wage_result}
${wage_period_end_date}
${event_result}
${allocation_result}

*** Test Cases ***
Verify that the financial allocation is happening for a managing director with stock options and 1 cost centre
    [Documentation]  Checking that the financial allocation for a managing director
    [Tags]  C_5871  FAS  StockOptions  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add stock options to the contract for the amount of 1000
    When I add a cost allocation for the contract with 1 cost centre
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company  
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a managing director with stock options and 2 cost centres
    [Documentation]  Checking that the financial allocation for a managing director with 2 cost centres
    [Tags]  C_5872  FAS  StockOptions  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add stock options to the contract for the amount of 1000
    When I add a cost allocation for the contract and 2 cost centres
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a managing director with a reimbursement and 1 cost centre
    [Documentation]  Checking that the financial allocation for a managing director with a reimbursement and 1 cost centre
    [Tags]  C_5873  FAS  Reimbursement  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add a reimbursement to the contract for the amount of 500
    When I add a cost allocation for the contract with 1 cost centre
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a managing director with a reimbursement and 2 cost centres
    [Documentation]  Checking that the financial allocation for a managing director with a reimbursement and 2 cost centres
    [Tags]  C_5874  FAS  Reimbursement  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add a reimbursement to the contract for the amount of 500
    When I add a cost allocation for the contract and 2 cost centres
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation calculation is correct for a managing director with stock options, a reimbursement and 2 cost centres
    [Documentation]  Checking that the financial allocation calculation is correct for a managing director with stock options, a reimbursement and 2 cost centres
    [Tags]  C_6487  FAS  StockOptions  Reimbursement  ManagingDirector  Regression
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add stock options to the contract for the amount of 1000
    And I add a reimbursement to the contract for the amount of 500
    When I add a cost allocation for the contract and 2 cost centres
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a managing director with a company car and 1 cost centre
    [Documentation]  Checking that the financial allocation for a managing director with a company car and 1 cost centre
    [Tags]  C_6379  FAS  CompanyCar  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee and I add a company car to the contract
    When I add a cost allocation for the contract with 1 cost centre
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation data is correct when I change the stock options and the reimbursement after finalization and finalize again
    [Documentation]  Checking that the calculation results in the financial allocation event are correct after changing the stock options and reimbursement and finalizing again
    [Tags]  C_6486  FAS  Correction  ManagingDirector  Regression
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add stock options to the contract for the amount of 1000
    And I add a reimbursement to the contract for the amount of 500
    And I add a cost allocation for the contract with 1 cost centre
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation
    When I add stock options to the contract for the amount of 500
    And I add a reimbursement to the contract for the amount of 1000
    And I finalize the wage calculation again
    And The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a structural agreement with 1 cost centre
    [Documentation]  Checking that the financial allocation for a structural agreement with 1 cost centre
    [Tags]  C_9178  FAS  WhiteCollar
    Given I create a company, an employee with a structural agreement
    When I add a cost allocation for the contract with 1 cost centre
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a structural agreement with 2 cost centres
    [Documentation]  Checking that the financial allocation for a structural agreement with 2 cost centres
    [Tags]  C_9179  FAS  WhiteCollar  Regression
    Given I create a company, an employee with a structural agreement
    When I add a cost allocation for the contract and 2 cost centres
    And I add stock options to the contract for the amount of 1000
    And I add a reimbursement to the contract for the amount of 500
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a structural agreement with change in work-times
    [Tags]  FAS  WhiteCollar  WorktimeChange
    Given I create a company, an employee with a structural agreement
    When I add a cost allocation for the contract and 2 cost centres
    And I add the Full-time credit leave to the agreement
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

Verify that the financial allocation is happening for a structural agreement with a company car, stock options, reimbursement and 2 cost centres
    [Documentation]  Checking that the financial allocation for a structural agreement with a company car, stock options, reimbursement and 2 cost centres
    [Tags]  C_10456  FAS  WhiteCollar  Regression  CompanyCar
    Given I create a company, an employee with a structural agreement and a company car
    When I add a cost allocation for the contract and 2 cost centres
    And I add stock options to the contract for the amount of 1000
    And I add a reimbursement to the contract for the amount of 500
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation
    And The pulsar Co2ContributionsAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The CO2 Contributions Allocation event contains the correct allocation
    And The pulsar EmployerSocialSecurityAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The Employer Social Security Allocation event contains the correct allocation

Verify that the financial allocation for a structural agreement is correct when I change the stock options and the reimbursement after finalization and finalize again
    [Documentation]  Checking that the calculation results in the financial allocation event are correct after changing the stock options and reimbursement and finalizing again
    [Tags]  C_12201  FAS  Correction  WhiteCollar  Regression
    Given I create a company, an employee with a structural agreement
    And I add a cost allocation for the contract and 2 cost centres
    And I add stock options to the contract for the amount of 1000
    And I add a reimbursement to the contract for the amount of 500
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation
    When I add stock options to the contract for the amount of 500
    And I add a reimbursement to the contract for the amount of 1000
    And I finalize the wage calculation again
    And The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation
Verify that when I enable the IPA for a company with 1 cost centre the correct events are emitted
    [Documentation]  Checking that when I enable the IPA for a company the correct events are emitted
    [Tags]  C_7214  FAS  IPA  WhiteCollar  Regression
    Given I create a company, an employee with a structural agreement
    And I enable the IPA for the company
    And I add a cost allocation for the contract with 1 cost centre
    When I finalize the wages for the employee
    Then The pulsar AgreementExemptionAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The Exemption Allocation event contains the correct allocation

Verify that when I enable the IPA for a company with 2 cost centre the correct events are emitted
    [Documentation]  Checking that when I enable the IPA for a company the correct events are emitted
    [Tags]  C_7215  FAS  IPA  WhiteCollar  Regression
    Given I create a company, an employee with a structural agreement
    And I enable the IPA for the company
    And I add a cost allocation for the contract and 2 cost centres
    When I finalize the wages for the employee
    Then The pulsar AgreementExemptionAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The Exemption Allocation event contains the correct allocation

Verify that the financial allocation is happening for a Flexi agreement with 2 cost centres
    [Documentation]  Checking that the financial allocation for a flexi agreement with 2 cost centres
    [Tags]  C_9180  FAS  Flexi
    Given I have created a company, an employee and a flexi agreement
    When I add a cost allocation for the contract and 2 cost centres
    And I finalize the wages for the employee
    Then The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation
    And The pulsar EmployerSocialSecurityAllocationDeltaCalculatedPublicEvent events should contain data for the company
    And The event should contain the correct allocation

*** Keywords ***
I create a company, an employee and an Managing Director contract for that employee
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}  prefix=fatst   agreement_type=managing_director  wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Log Dictionary  ${result}[wage_validation]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Suite Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee and an Managing Director contract for that employee and I add a company car to the contract
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${random_car_reference}=  Random Car Reference
    ${c}=    Create Base Setup  client=${client}  prefix=fctst   agreement_type=managing_director
    ...    with_company_car=True  company_car_ess_reference=${random_car_reference}
    ...    fuel_type=ELECTRIC   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Log Dictionary  ${result}[wage_validation]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Suite Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee with a structural agreement
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}  prefix=fctst   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Log Dictionary  ${result}[wage_validation]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Suite Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee with a structural agreement and a company car
    ${random_car_reference}=    Random Car Reference
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}  prefix=fctst   wage_validation_end_date=${wage_period_end_date}
    ...    with_company_car=True  company_car_ess_reference=${random_car_reference}   fuel_type=ELECTRIC
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Log Dictionary  ${result}[wage_validation]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Suite Variable  ${wage_period_end_date}  ${wage_period_end_date}

I have created a company, an employee and a flexi agreement
    ${start_date}  Get Date  month=1  day=1
    ${wage_period_end_date}    Get Date  month=3  day=31
    ${c}=   Create Base Setup  client=${client}  prefix=flxtst  
    ...    start_date=${start_date}  end_date=${wage_period_end_date}
    ...    wage_validation_end_date=${wage_period_end_date}  company_end_date=${EMPTY}  is_flexi=True
    Set Suite Variable    ${result}       ${c}[1]
    Set Suite Variable    ${factory}      ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable  ${wage_period_end_date}  ${wage_period_end_date}

I add stock options to the contract for the amount of ${value}
    ${stock_date}=  Get Date  month=1  day=1
    ${r}=  Set Stock Options  client=${client}  setup=${result}   calculationDate=${stock_date}   value=${value}  taxWithholdingAtSource=55  valuatedPercentage=9
    Should Be Equal As Integers  ${r.status}   204

I add a reimbursement to the contract for the amount of ${value}
    ${r}=  Create Reimbursement for agreement
    ...    client=${client}
    ...    setup=${result}
    ...    reimbursement_code=510   amount=${value}  start_date=${start_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}   msg='Failed to create reimbursement'

I add a cost allocation for the contract with 1 cost centre
    ${cost_centre}=  Create Allocation   allocation_key=BlueColor   cost_center=A   fraction=1
    ${r}=   Set Cost Allocation  client=${client}  setup=${result}   allocation=${cost_centre}
    Set Suite Variable    ${allocation_result}   ${cost_centre}
    Should Be Equal As Integers  ${r.status}   204

I add a cost allocation for the contract and 2 cost centres
    ${cost_centre}=  Create Multiple Allocation   allocation_key=BlueColor   cost_center=A   fraction=0.8  cost_center1=B   fraction1=0.2
    ${r}=   Set Cost Allocation  client=${client}  setup=${result}   allocation=${cost_centre}
    Set Suite Variable    ${allocation_result}   ${cost_centre}
    Should Be Equal As Integers  ${r.status}   204

I finalize the wages for the employee
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}   end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty   ${r}   msg='Wage finalization failed'
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}
    ${r1}=  Get Wage Calculation Details   factory=${factory}   calculation_id=${event_result}[periods_processed][0][wageCalculationId]
    Log Dictionary  ${r1}
    ${wages}=  Convert JSON To String  ${r1}
    Log  ${wages}
    Set Suite Variable  ${wage_result}  ${r1}

I finalize the wage calculation again
    ${r}=  Complete Wage Calculation   factory=${factory}
    ...    setup=${result}  end_date=${wage_period_end_date}   start_date=${start_date}  finalization_type=CORRECTIONS_ONLY
    Should Not Be Empty   ${r}   msg='Wage finalization failed'
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}
    ${r1}=  Get Wage Calculation Details  factory=${factory}   calculation_id=${event_result}[periods_processed][0][wageCalculationId]
    Log Dictionary  ${r1}
    Set Suite Variable  ${wage_result}  ${r1}

The wage Calculation should have data
    ${r1}=  Get Wage Calculation Details   factory=${factory}   calculation_id=${event_result}[periods_processed][0][wageCalculationId]
    Log Dictionary  ${r1}
    Set Suite Variable  ${wage_result}  ${r1}

The pulsar ${event} events should contain data for the company
    [Arguments]  ${timeout_milliseconds}=800   ${timeout_seconds}=2  ${break_on_first_occurrence}=${False}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event}  
    ...    ess_reference=${result}[company][company_ess_reference]
    ...    timeout_milliseconds=${timeout_milliseconds}
    ...    timeout_seconds=${timeout_seconds}   
    ...     break_on_first_occurrence=${break_on_first_occurrence}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for company: ${result}[company][company_ess_reference]"
    Log List  ${events}
    IF  ${length} == 1
        Set Suite Variable    ${event_result}  ${events}[0]
    ELSE
        Set Suite Variable    ${event_result}  ${events}[1]
    END

The event should contain the correct allocation
    Sleep  2s
    Log Dictionary  ${event_result}[payload]
    Should Be Equal   ${event_result}[payload][personEssReference]   ${result}[person][person_ess_reference]   msg='The event does not contain the correct person reference'
    Log List  ${event_result}[payload][wageElementAllocationDeltas]
    FOR    ${delta}    IN    @{event_result}[payload][wageElementAllocationDeltas]
        Log Dictionary  ${delta}
        Log List  ${delta}[allocationResult]
        ${check}=  Check Allocation Event Contains Correct Allocation  event=${delta}  input=${wage_result}  cost_allocation=${allocation_result}
        Should Be True  ${check}   msg=f'Allocation event does not contain the correct values or calculation results.'
    END
    ${fiscal_allocation}=   Convert JSON To String  ${event_result}[payload][fiscalDueAllocationDelta]
    Log  ${fiscal_allocation}
    Log Dictionary  ${event_result}[payload][fiscalDueAllocationDelta]
    Log Dictionary  ${event_result}[payload][netDeductionsAllocationDelta]

I enable the IPA for the company
    ${r}=  Enable IPA For Company  client=${client}  setup=${result}  start_date=${start_date}
    Log  ${r}
    Should Be Equal As Integers  ${r.status}   204

The Exemption Allocation event contains the correct allocation
    Log Dictionary  ${event_result}[payload]
    FOR  ${delta}  IN   @{event_result}[payload][agreementExemptionElementAllocationDeltas]
        Log Dictionary  ${delta}
    END

The CO2 Contributions Allocation event contains the correct allocation
    Log Dictionary  ${event_result}[payload]
    FOR  ${delta}  IN   @{event_result}[payload][co2ContributionsAllocationDeltas]
        Log Dictionary  ${delta}
    END

The Employer Social Security Allocation event contains the correct allocation
    Log Dictionary  ${event_result}[payload]
    FOR  ${delta}  IN   @{event_result}[payload][workerRecordAllocationDeltas]
        Log Dictionary  ${delta}
    END