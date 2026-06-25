*** Settings ***
Documentation    Testing for the ZIMA001 are triggered correctly in ASR.
Library    resources/test_helpers_asr.py
Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    utils/json_helpers.py
Library    Collections

*** Variables ***
${client}
${report_created} 
${factory}
${result}
${wage_period_end_date}
${wage_results}
${start_of_illness}

*** Test Cases ***
Verify that the ZIMA001 is triggered correctly for a illness
    [Tags]  C_6262  ASR   ZIMA001   WhiteCollar  Regression
    Given I have a company, a contract and an agreement in place
    And I add a performance with code 0050
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 001

Verify that the ZIMA001 is triggered correctly for a maternity leave
    [Tags]  C_6263  ASR   ZIMA001   WhiteCollar  Regression
    Given I have a company, a contract and an agreement in place
    And I add a performance with code 0359
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 002

*** Keywords ***
I have a company, a contract and an agreement in place
    ${start_date}=  Get Date   months=-5   day=1
    ${initial_wage_period_end_date}=  Get Date    months=2   day=31
    ${c}=  Create Asr Base Setup   client=${client}  start_date=${start_date}  end_date=${EMPTY}
    ...    initial_wage_period_end_date=${initial_wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]

I add a performance with code ${code}
    ${dates}=  Get Performance Period
    ${start_date}=  Set Variable  ${dates}[0]
    ${end_date}=    Set Variable  ${dates}[1]
    ${r}=  Add Performance For Agreement   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  
    ...    code=${code}  start_date=${start_date}  end_date=${end_date}   hours=8
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}
    Set Suite Variable  ${start_of_illness}  ${start_date}

I recalculate the wage
    ${wage_period_end_date}=  Get End Of Month  ${start_of_illness}
    Log Dictionary  ${result}[wage_validation][results][0]
    ${r}=  Recalculate Wage   factory=${factory}
    ...    triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    Set Test Variable  ${wage_results}  ${r}[0]

I finalize the wages for the employee
    ${start_date}=  Get Date   months=-5   day=1
    ${wage_period_end_date}=  Get End Of Month  ${start_of_illness}
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}

The Social risk declaration should contain the ZIMA001 with the risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${ZIMA001}=  Find In Dictionary  dictionary=${event}   searchString=ZIMA001
    ${length}=  Get Length  ${ZIMA001}
    Should Be True  ${length} > 0   msg='ZIMA001 not found'
    ${sub}=   Find In Dictionary  dictionary=${event}  searchString=${sub_risk}
    ${length}=  Get Length  ${sub}
    Should Be True  ${length} > 0   msg=Sub risk ${sub_risk} not found in ZIMA001 event