*** Settings ***
Documentation    Testing for the WECH009 and WECH010 are triggered correctly in ASR.
Library    resources/test_helpers_asr.py
Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    utils/json_helpers.py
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
Verify that the WECH009 and WECH010 are triggered correctly when a young person has vacation days left
    [Tags]  C_5777  ASR   WECH009   WECH010   WhiteCollar  Youth  Regression
    Given I have a company, a contract and an agreement in place for a youth person
    And I add a performance with code 0462
    When I recalculate the wage
    And The wage calculation should have the correct wage code for the vacation days
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH009 and WECH010 with the sub risk SUB_RISK_001

Verify that the WECH009 and WECH010 are triggered correctly when a senior person has vacation days left
    [Tags]  C_5778   ASR   WECH009   WECH010   WhiteCollar  Senior
    Given I have a company, a contract and an agreement in place for a senior person
    And I add a performance with code 0462
    When I recalculate the wage
    And The wage calculation should have the correct wage code for the vacation days
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH009 and WECH010 with the sub risk SUB_RISK_002


*** Keywords ***
I have a company, a contract and an agreement in place for a ${age_category} person
    ${start_date}=   Get Date    months=-6   day=1
    ${wage_period_end_date}=  Get Date    months=-5   day=31
    ${c}=  Create Asr Setup   client=${client}
    ...    prefix=wech910    start_date=${start_date}
    ...    wage_period_end_date=${wage_period_end_date}
    ...    age_category=${age_category}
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

I add a performance with code ${code}
    ${start_date}=  Get Date    months=-5   day=1
    ${end_date}=  Get Date  months=-5  day=7
    ${r}=  Add Performance For Agreement   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    code=${code}  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}

I recalculate the wage
    Log Dictionary  ${result}[wage_validation][results][0]
    ${r}=  Recalculate Wage   factory=${factory}  triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    Set Test Variable  ${wage_results}  ${r}[0]

The wage calculation should have the correct wage code for the vacation days
    ${start_date}=   Get Date    months=-5   day=1
    ${end_date}=  Get Date  months=-4  day=1
    ${work_info}=   Get Workdays In Period  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${work_info}
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        ${wage_element}=  Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=0100
        Log Dictionary  ${wage_element}
        ${wage_element_details}=  Get Wage Element Details   factory=${factory}   calculation_id=${result}[wageCalculationId]   element_id=${wage_element}[wageResultElementId]
        Log Dictionary  ${wage_element_details}
        ${employmentFraction}=  Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=worktimeFraction
        Log Dictionary  ${employmentFraction}
        Should Contain  ${employment_fraction}[value]  ${work_info}[worked_hours]/${work_info}[work_hours]   
        ...    msg=The employment fraction should be ${work_info}[worked_hours]/${work_info}[work_hours]
        ${excluded_performance}=  Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=YOUTH_OR_SENIOR_VACATION
        Log Dictionary  ${excluded_performance}
        Should Contain  ${excluded_performance}[value]  40/${work_info}[work_hours]  
        ...    msg=The excluded performance fraction should be 40/${work_info}[work_hours]
    END

I finalize the wages for the employee
    ${start_date}=  Get Date    months=-6   day=1
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}

The Social risk declaration should contain both WECH009 and WECH010 with the sub risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${WECH009}=  Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH009
    Should Contain  ${WECH009}[subRisks][0]  ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH009 event
    ${WECH010}=  Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH010
    Should Contain  ${WECH010}[subRisks][0]  ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH010 event