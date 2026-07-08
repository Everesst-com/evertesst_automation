*** Settings ***
Documentation     Tests around wages with advances

Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    resources/utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR


*** Variables ***
${result}
${report_created} 
${wage_result}
${factory}
${start_date}
${wage_period_end_date}
${wageCalculationId}
${events}
${wage_advance_settlement_id}

*** Test Cases ***
Verify that when I don't have a advance for a person the correct public event is generated
    [Documentation]  This test verifies that when I don't have a advance for a person the correct public event is generated.
    [Tags]  C_10476   wage_advance  pulsar
    Given I create a company, an employee with a structural agreement
    And I finalize the wages for the employee
    When I create the wage advance settlement for the employee
    Then The pulsar InvalidWageAdvanceSettlementCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The invalid event contains the validation error information NO_WAGE_ADVANCE

Verify that when I advance the wages for a person the correct public events are generated
    [Documentation]  This test verifies that when I advance the wages for a person the correct public events are generated.
    [Tags]  C_10477   wage_advance  pulsar
    Given I create a company, an employee with a structural agreement
    And I finalize the wages for the employee
    When I advance the wages for the employee
    And The pulsar ImposedWageAdvancesValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And I recalculate the wage
    Then I create the wage advance settlement for the employee
    And The pulsar WageAdvanceSettlementCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The event contains the advance information
    And The pulsar WageAdvancesSettlementResultCreatedPublicEvent events should contain data for the wage advance settlement with reference ${wage_advance_settlement_id}

*** Keywords ***
I create a company, an employee with a structural agreement
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}  prefix=adtst   wage_validation_end_date=${wage_period_end_date}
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
    Set Test Variable  ${wageCalculationId}  ${result}[wage_validation][results][0][wageCalculationId]

I advance the wages for the employee
    ${wage_result}=  Impose Advances  client=${client}  setup=${result}
    ...    amount=500  start_date=${start_date}
    Should Be Equal As Integers  ${wage_result.status}  204

I create the wage advance settlement for the employee
    ${list_of_calculations}=  Create List  ${wageCalculationId}
    ${settlement_result}=  Create Wage Advances Settlements   client=${client}   start_date=${start_date}   wageCalculationIds=${list_of_calculations}
    Should Be Equal As Integers  ${settlement_result.status}  201

I finalize the wages for the employee
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}  end_date=${wage_period_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}
    Set Suite Variable  ${wage_result}  ${r}
    Set Test Variable  ${wageCalculationId}  ${r}[periods_processed][0][wageCalculationId]

I recalculate the wage
    Log Dictionary  ${result}[wage_validation][results][0]
    ${r}=  Recalculate Wage   factory=${factory}  triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    Set Test Variable  ${wageCalculationId}  ${r}[0][0][wageCalculationId]

The event contains the advance information
    Log Dictionary  ${events}[0][payload]
    ${amount}=  Find Object By Key  obj=${events}[0][payload]   target_key=amount
    Should Be Equal As Integers  ${amount}  500
    ${wage_advance_settlement_id}=  Find Object By Key  obj=${events}[0][payload]   target_key=wageAdvancesSettlementId
    Set Test Variable  ${wage_advance_settlement_id}  ${wage_advance_settlement_id}

The invalid event contains the validation error information ${error_to_check}
    Log Dictionary  ${events}[0][payload]
    ${reason}=  Find Object By Key  obj=${events}[0][payload]   target_key=reason
    Should Be Equal  ${reason}   ${error_to_check}   msg="The validation error ${reason} is not as expected ${error_to_check}"

The pulsar ${pulsar_event} events should contain data for the wage advance settlement with reference ${reference}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${pulsar_event}  
    ...    ess_reference=${reference}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${pulsar_event} found for company: ${reference}"
    Log List  ${events}