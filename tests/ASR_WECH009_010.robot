*** Settings ***
Documentation    Testing for the WECH009 and WECH010 are triggered correctly in ASR.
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
${start_date}
${result}
${wage_period_end_date}
${wage_results}

*** Test Cases ***
Verify that the WECH009 and WECH010 are triggered correctly when a young person has vacation days left
    [Documentation]   This test will check if the WECH002 and WECH10 will be triggered correctly
    [Tags]  C_5777  ASR   WECH009   WECH010   WhiteCollar  Youth  Regression
    Given I have a company, a contract and an agreement in place for a youth person
    And I add a performance with code 0462
    When I recalculate the wage
    And The wage calculation should have the correct wage code for the vacation days
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH009 and WECH010 with the sub risk SUB_RISK_001

Verify that the WECH009 and WECH010 are triggered correctly when a senior person has vacation days left
    [Documentation]   This test will check if the WECH002 and WECH10 will be triggered correctly
    [Tags]  C_5778   ASR   WECH009   WECH010   WhiteCollar  Senior
    Given I have a company, a contract and an agreement in place for a senior person
    And I add a performance with code 0462
    When I recalculate the wage
    And The wage calculation should have the correct wage code for the vacation days
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH009 and WECH010 with the sub risk SUB_RISK_002

Verify that the WECH009 is not triggered when a previous WECH009 exists
    [Documentation]   This test will check that if there is a previous WECH009 existing a new WECH009 will not be created
    [Tags]  ASR  PYP-1142  C_12200
    Given I have a company, a contract and an agreement in place for a youth person starting in April
    And I register the previous WECH009 date
    And I transfer the previous social risk record
    And I transfer the previous wage and performance info
    When I add a performance with code 0462 in May
    And I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should not contain the risk

*** Keywords ***
I have a company, a contract and an agreement in place for a ${age_category} person
    ${start_date}=   test_helpers.Get Date    months=-6   day=1
    ${wage_period_end_date}=  test_helpers.Get Date    months=-5   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=wech910
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    age_category=${age_category}
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable   ${triggered_at}  ${c}[2]
    Set Test Variable     ${start_date}  ${start_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}

I have a company, a contract and an agreement in place for a ${age_category} person starting in April
    ${agreement_start_date}=  test_helpers.Get Date  year=2026  month=1  day=1
    ${start_date}=   test_helpers.Get Date    month=4  day=1
    ${wage_period_end_date}=  test_helpers.Get Date    month=5   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=wech910
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    age_category=${age_category}
    ...    agreement_start_date=${agreement_start_date}
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable   ${triggered_at}  ${c}[2]
    Set Test Variable     ${start_date}  ${start_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}

I register the previous WECH009 date
    ${wech009_prev_date}=  test_helpers.Get Date  year=2026  month=1  day=1
    ${result}=  Set Previous Social Risk Dates  client=${client}  setup=${result}   wech009_start_date=${wech009_prev_date}
    Should Be Equal As Integers  ${result.status}  201  msg="Failed updating pervious WECH009 date"

I transfer the previous social risk record
    ${start_date}=  test_helpers.Get Date  year=2026  month=1  day=1
    ${end_date}=  test_helpers.Get Date  year=2026  month=3   day=31
    ${result}=  Register Transferred Social Risk Wr  client=${client}  setup=${result}  start_date=${start_date}  end_date=${end_date}
    Should Be Equal As Integers  ${result.status}  201  msg="Failed updating social risk record"

I add a performance with code ${code}
    ${start_date}=  test_helpers.Get Date    months=-5   day=1
    ${end_date}=  test_helpers.Get Date  months=-5  day=7
    ${r}=  Add Performance For Agreement   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    code=${code}  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}

I add a performance with code ${code} in May
    ${start_date}=  test_helpers.Get Date    month=5   day=1
    ${end_date}=  test_helpers.Get Date  month=5  day=7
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
    ${start_date}=   test_helpers.Get Date    months=-5   day=1
    ${end_date}=  test_helpers.Get Date  months=-4  day=1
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

The Social risk declaration should not contain the risk
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Log Dictionary  ${event}
    ${WECH009}=  Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH009
    ${length}=  Get Length  ${WECH009}
    Should Be True  ${length}==0   msg="The ASR still contains the WECH009"

I transfer the previous wage and performance info
    ${start_date}=  test_helpers.Get Date  year=2026  month=1  day=1
    ${end_date}=  test_helpers.Get Date  year=2026  month=3   day=31
    ${result}=  Register Transferred Wages  client=${client}  setup=${result}  basic_wage=2500  start_date=${start_date}  end_date=${end_date}
    Should Be Equal As Integers  ${result.status}  201  msg="Failed updating performances and wages"