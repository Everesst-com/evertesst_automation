*** Settings ***
Documentation    Testing for the ZIMA002 and ZIMA006 are triggered correctly in ASR.
Resource       resources/wages.resource
Library        resources/test_helpers_asr.py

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
    [Documentation]  This test will test if when a person has a part-time work agreement and is on illness the ZIMA002 and ZIMA006 is triggered with the risk 001
    [Tags]  C_6287  ASR   ZIMA002   ZIMA006   WhiteCollar   ProgressiveWorkResumption   Regression
    Given I have a company, a contract and an agreement
    When I add the progressive work resumption to the agreement
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA002 and the ZIMA006 with the risk 001

Verify that the ZIMA002 and ZIMA006 is triggered correctly for a person with a sales representative flag set to true
    [Documentation]  This test will test if when a person has the sales representative flag set to true the ZIMA002 and ZIMA006 is triggered with the risk 001
    [Tags]  C_14852  ASR   ZIMA002   ZIMA006   WhiteCollar   ProgressiveWorkResumption   Regression   salesRepresentative
    Given I have created a company, an employee and an agreement and sales representative flag set to true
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
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}  ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]

I have created a company, an employee and an agreement and sales representative flag set to true
    ${start_date}=  test_helpers.Get Date   months=-5   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ztst
    ...    sales_representative=True
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    wage_validation_end_date=${initial_wage_period_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}  ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I add the progressive work resumption to the agreement
    ${start_date}=  test_helpers.Get Date    months=-3   day=1
    ${r}=  Add Progressive Work Resumption   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Capture Created Data    performance   ${r}
    Set Test Variable  ${start_of_illness}  ${start_date}
    ${wage_period_end_date}=  Get End Of Month  ${start_of_illness}
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

The Social risk declaration should contain the ZIMA002 and the ZIMA006 with the risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    Capture Created Data    ASR_Result   ${event}
    ${ZIMA002}=  json_helpers.Find Object By Key Value  obj=${event}  target_key=scenario   target_value=ZIMA002
    Should Not Be Empty  ${ZIMA002}   msg='ZIMA002 not found'
    Should Contain  ${ZIMA002}[subRisks][0]   ${sub_risk}  msg=Sub risk ${sub_risk} not found in ZIMA002 event
    ${ZIMA006}=  json_helpers.Find Object By Key Value  obj=${event}  target_key=scenario   target_value=ZIMA006
    Should Not Be Empty  ${ZIMA006}   msg='ZIMA006 not found'
    Should Contain  ${ZIMA006}[subRisks][0]   ${sub_risk}  msg=Sub risk ${sub_risk} not found in ZIMA006 event