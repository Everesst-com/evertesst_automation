*** Settings ***
Documentation     Tests for financial allocation of wages.
Library        resources/test_helpers.py
Library        libraries/financial-allocation-service.py
Library        utils/json_helpers.py
Library        Collections

*** Variables ***
${result}
${client}
${factory}
${start_date}
${end_date}
${wage_result}
${event_result}

*** Test Cases ***
Verify that the financial allocation is happening for a managing director with stock options and 1 cost center
    Skip
    [Documentation]  Checking that the financial allocation for a managing director
    [Tags]  C_5871  FAS  StockOptions  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add stock options to the contract
    When I add a cost allocation for the contract and 1 cost center
    And I finalize the wages for the employee
    Then The financial allocation event should contain data
    And The event should contain the stock options

Verify that the financial allocation is happening for a managing director with stock options and 2 cost centers
    Skip
    [Documentation]  Checking that the financial allocation for a managing director with 2 cost centers
    [Tags]  C_5872  FAS  StockOptions  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add stock options to the contract
    When I add a cost allocation for the contract and 2 cost centers
    And I finalize the wages for the employee
    Then The financial allocation event should contain data

Verify that the financial allocation is happening for a managing director with a reimbursement and 1 cost center
    Skip
    [Documentation]  Checking that the financial allocation for a managing director with a reimbursement and 1 cost center
    [Tags]  C_5873  FAS  Reimbursement  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add a reimbursement to the contract
    When I add a cost allocation for the contract and 1 cost center
    And I finalize the wages for the employee
    Then The financial allocation event should contain data

Verify that the financial allocation is happening for a managing director with a reimbursement and 2 cost centers
    Skip
    [Documentation]  Checking that the financial allocation for a managing director with a reimbursement and 2 cost centers
    [Tags]  C_5874  FAS  Reimbursement  ManagingDirector
    Given I create a company, an employee and an Managing Director contract for that employee
    And I add a reimbursement to the contract
    When I add a cost allocation for the contract and 2 cost centers
    And I finalize the wages for the employee
    Then The financial allocation event should contain data

*** Keywords ***
I create a company, an employee and an Managing Director contract for that employee
    ${c}=    Create Base Setup  client=${client}  prefix=fso   agreement_type=managing_director
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]

I add stock options to the contract
    ${stock_date}=  Get Date  month=1  day=1
    ${r}=  Set Stock Options  client=${client}  setup=${result}   calculationDate=${stock_date}   value=1000  taxWithholdingAtSource=55  valuatedPercentage=100
    Should Be Equal As Integers  ${r.status}   204

I add a reimbursement to the contract
    ${r}=  Create Student Reimbursement  client=${client}   employee_agreement=${result}[agreement][agreement_ess_reference]  reimbursement_code=510   amount=500  start_date=${start_date}
    Should Be Equal As Integers  ${r.status}   204

I add a cost allocation for the contract and 1 cost center
    ${cost_center}=  Create Allocation   allocation_key=BlueColor   cost_center=A   fraction=1
    ${r}=   Set Cost Allocation  client=${client}  setup=${result}   allocation=${cost_center}
    Should Be Equal As Integers  ${r.status}   204

I add a cost allocation for the contract and 2 cost centers
    ${cost_center}=  Create Multiple Allocation   allocation_key=BlueColor   cost_center=A   fraction=0.5  cost_centers1=B   fraction1=0.5
    ${cost_centers}=  Create List  ${cost_center}
    ${r}=   Set Cost Allocation  client=${client}  setup=${result}   allocation=${cost_center}
    Should Be Equal As Integers  ${r.status}   204

I finalize the wages for the employee
    ${wage_period_end_date}=  Get Date  day=31   month=1
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}

The financial allocation event should contain data
    ${fas_event}=  Get Financial Allocation Event   client=${client}   filer=${result}[company][company_ess_reference]  topic_name=finalized-wage-calculation-allocation-delta-v2
    Log List   ${fas_event}
    Should Not Be Empty   ${fas_event}
    Set Suite Variable    ${event_result}   ${fas_event}[0]

The event should contain the stock options
    ${event_payload}=  Convert Payload To Dict  payload=${event_result}[payload]
    Log Dictionary  ${event_payload}
    Should Contain Any  ${event_result}[payload]  -55.00