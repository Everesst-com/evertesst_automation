*** Settings ***
Documentation    Testing for the WECH008 is triggered correctly in ASR.
Library    resources/test_helpers_asr.py
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${client}
${report_created}
${factory}
${triggered_at}
${result}
${wage_period_end_date}
${wage_results}

*** Test Cases ***
Verify that the WECH008 is triggered correctly when there is an activation allowance ACTIVA_BRUSSELS
    [Tags]  C_5774   ASR   WECH008   WhiteCollar  ACTIVA_Brussels  Regression
    Given I have a company, a contract and an agreement in place
    And I add the region BRUSSELS_CAPITAL_REGION to the person
    And I gave the person an activation allowance ACTIVA_BRUSSELS
    When I recalculate the wage
    And The wage calculation should have the correct wage code
    Then I finalize the wages for the employee
    And The Social risk declaration should contain WECH008 with the sub risk SUB_RISK_020

Verify that the WECH008 is triggered correctly when there is an activation allowance ACTIVA_BRUSSELS_PLUS
    [Tags]   C_5775  ASR   WECH008   WhiteCollar  ACTIVA_Brussels_Plus
    Given I have a company, a contract and an agreement in place
    And I add the region BRUSSELS_CAPITAL_REGION to the person
    And I gave the person an activation allowance ACTIVA_BRUSSELS_PLUS
    When I recalculate the wage
    And The wage calculation should have the correct wage code
    Then I finalize the wages for the employee
    And The Social risk declaration should contain WECH008 with the sub risk SUB_RISK_020

Verify that the WECH008 is triggered correctly when there is an activation allowance ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY
    [Tags]  C_5776   ASR   WECH008   WhiteCollar  ACTIVA_Brussels_Reduced_Work_Ability
    Given I have a company, a contract and an agreement in place
    And I add the region BRUSSELS_CAPITAL_REGION to the person
    And I gave the person an activation allowance ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY
    When I recalculate the wage
    And The wage calculation should have the correct wage code
    Then I finalize the wages for the employee
    And The Social risk declaration should contain WECH008 with the sub risk SUB_RISK_021

*** Keywords ***
I have a company, a contract and an agreement in place
    ${start_date}=   test_helpers.Get Date    months=-6   day=1
    ${wage_period_end_date}=  test_helpers.Get Date    months=-5   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=wech8
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    postal_code=1000
    ...    wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable   ${triggered_at}  ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}

I add the region ${region} to the person
    ${start_date}=   test_helpers.Get Date    months=-6   day=1
    ${r}=  Set Region For Employee  factory=${factory}  person_id=${result}[person][person_id]  region=${region}  start_date=${start_date}
    Should Be Equal As Integers  ${r.status}   204
    
I gave the person an activation allowance ${allowance}
    ${r}=  Update Agreement Activation Allowance  factory=${factory}  type_code=${allowance}  agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    Should Not Be Empty  ${r}
    Log Dictionary  ${r}

I recalculate the wage
    Log Dictionary  ${result}[wage_validation][results][0]
    ${r}=  Recalculate Wage   factory=${factory}   triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    Set Test Variable  ${wage_results}  ${r}[0]

The wage calculation should have the correct wage code
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        ${wage_element}=  Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=9400
        Should Not Be Empty  ${wage_element}  msg=Wage element with code 9400 not found in wage details
    END

I finalize the wages for the employee
    ${start_date}=  test_helpers.Get Date    months=-6   day=1
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}

The Social risk declaration should contain WECH008 with the sub risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${WECH008}=  Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH008
    Should Not Be Empty  ${WECH008}
    Should Contain  ${WECH008}[subRisks][0]  ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH008 event