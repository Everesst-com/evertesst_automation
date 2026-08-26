*** Settings ***
Documentation    Testing for the ZIMA002 and ZIMA006 are triggered correctly in ASR.
Library    resources/test_helpers_asr.py
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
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
Verify that the ZIMA002 and ZIMA006 is triggered correctly for an illness with a part-time work agreement
    [Tags]  C_6287  ASR   ZIMA002   ZIMA006   WhiteCollar   ProgressiveWorkResumption   Regression
    Given I have a company, a contract and an agreement
    When I add the progressive work resumption to the agreement
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA002 and the ZIMA006 with the risk 001

*** Keywords ***
I have a company, a contract and an agreement
    ${start_date}=  test_helpers.Get Date   months=-5   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ztst
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    wage_validation_end_date=${initial_wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]

I add the progressive work resumption to the agreement
    ${start_date}=  test_helpers.Get Date    months=-3   day=1
    ${r}=  Add Progressive Work Resumption   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Set Suite Variable  ${start_of_illness}  ${start_date}

I finalize the wages for the employee
    ${start_date}=  test_helpers.Get Date   months=-5   day=1
    ${wage_period_end_date}=  Get End Of Month  ${start_of_illness}
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}

The Social risk declaration should contain the ZIMA002 and the ZIMA006 with the risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${ZIMA002}=  Find Object By Key Value  obj=${event}  target_key=scenario   target_value=ZIMA002
    Should Not Be Empty  ${ZIMA002}   msg='ZIMA002 not found'
    Should Contain  ${ZIMA002}[subRisks][0]   ${sub_risk}  msg=Sub risk ${sub_risk} not found in ZIMA002 event
    ${ZIMA006}=  Find Object By Key Value  obj=${event}  target_key=scenario   target_value=ZIMA006
    Should Not Be Empty  ${ZIMA006}   msg='ZIMA006 not found'
    Should Contain  ${ZIMA006}[subRisks][0]   ${sub_risk}  msg=Sub risk ${sub_risk} not found in ZIMA006 event