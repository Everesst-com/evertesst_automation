*** Settings ***
Documentation    Testing for the WECH003 and WECH006 are triggered correctly in ASR.
Resource       resources/wages.resource
Library        resources/test_helpers_asr.py
Library        ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${client}
${report_created}
${factory}
${result}
${wage_period_end_date}
${wage_results}

*** Test Cases ***
Verify that the WECH003 and WECH006 are triggered correctly
    [Tags]  C_5773   ASR   WECH003   WECH006   WhiteCollar  ForceMajeure
    Given I have a company, a contract and an agreement in place
    And I gave the person a guaranteed income
    When I recalculate the wage
    And The wage calculation should have a change in working hours
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH003 and WECH006 with the sub risk SUB_RISK_001

Verify that the WECH003 is not triggered when there is a previous IPT period existing
    [Documentation]  This test will test if when there is a previous IPT period available no new WECH003 will be triggered
    [Tags]  ASR   PYP-1142  C_12199
    Given I have a company, a contract and an agreement in place with a previous contract start date
    When I gave the person a guaranteed income starting in the past
    And I change the fraction for the employee
    And I transfer the previous social risk record
    And I transfer the previous wage and performance info
    Then I finalize the wages for the employee
    And The Social risk declaration should not contain the WECH003

Verify that the WECH006 and 006 are triggered correctly for a person with a sales representative flag set to true
    [Documentation]  This test will test if when a person has the sales representative flag set to true the WECH003 and WECH006 is triggered with the sub risk SUB_RISK_001
    [Tags]  C_14853  ASR   WECH003   WECH006   WhiteCollar   ProgressiveWorkResumption   Regression   salesRepresentative
    Given I have created a company, an employee and an agreement and sales representative flag set to true
    When I gave the person a guaranteed income
    And I recalculate the wage
    And The wage calculation should have a change in working hours
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH003 and WECH006 with the sub risk SUB_RISK_001

*** Keywords ***
I have a company, a contract and an agreement in place
    ${start_date}=  test_helpers.Get Date    months=-6   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${wage_period_end_date}=  test_helpers.Get Date    months=-5   day=31
    ${c}=   Create Base Setup
    ...    client=${client}
    ...    prefix=atst
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    wage_validation_end_date=${initial_wage_period_end_date}
    ...    age_category=youth
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}

I have created a company, an employee and an agreement and sales representative flag set to true
    ${start_date}=  test_helpers.Get Date    months=-6   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${wage_period_end_date}=  test_helpers.Get Date    months=-5   day=31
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
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}

I have a company, a contract and an agreement in place with a previous contract start date
    ${start_date}=  test_helpers.Get Date    month=1  day=1
    ${agreement_start_date}=  test_helpers.Get Date  day=1  month=9  year=2025
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${wage_period_end_date}=  test_helpers.Get Date    month=1   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=atst
    ...    start_date=${start_date}
    ...    end_date=${EMPTY}
    ...    age_category=youth
    ...    agreement_start_date=${agreement_start_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}

I gave the person a guaranteed income
    ${r}=  Update Working Time Add Guaranteed Income   factory=${factory}  
    ...    person_ess_ref=${result}[person][person_ess_reference] 
    ...    agreement_id=${result}[agreement][agreement_id]
    ${length}=  Get Length  ${r}
    Should Be True  ${length}>0  msg="Unable to add working time"
    Log Dictionary  ${r}

I gave the person a guaranteed income starting in the past
    ${start_date_IPT}=  test_helpers.Get Date  day=1  month=11  year=2025
    ${result}=  Add Guaranteed Income With Period  factory=${factory}  person_ess_ref=${result}[person][person_ess_reference]
    ...  start_date=${start_date_IPT}
    Log Dictionary  ${result}

I change the fraction for the employee
    ${start_agreement}=  test_helpers.Get Date  day=1  month=9  year=2025
    ${start_faction}=  test_helpers.Get Date  day=15  month=1
    ${end_fraction}=   test_helpers.Get Date  day=31  month=1
    ${result}=  Create Working Time Without Career Break  factory=${factory}  agreement_id=${result}[agreement][agreement_id]
    ...  start_agreement=${start_agreement}   fraction_change_start=${start_faction}  fraction_change_stop=${end_fraction}
    Log Dictionary  ${result}

The wage calculation should have a change in working hours
    ${start_date}=   test_helpers.Get Date    months=-5   day=1
    ${end_date}=  test_helpers.Get Date  months=-5  day=31
    ${excluded_days}=  Create List  Mon  Fri
    ${work_info}=   Get Weekdays In Period  start_date=${start_date}  end_date=${end_date}  excluded_days=@{excluded_days}  hours_per_day=8
    Log Dictionary  ${work_info}
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        ${wage_element}=  json_helpers.Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=0100
        Log Dictionary  ${wage_element}
        ${wage_element_details}=  Get Wage Element Details   factory=${factory}  calculation_id=${result}[wageCalculationId]   element_id=${wage_element}[wageResultElementId]
        Log Dictionary  ${wage_element_details}
        ${employmentFraction}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}  target_key=identifier  target_value=employmentFraction
        Log Dictionary  ${employmentFraction}
        Should Contain  ${employmentFraction}[value]  24/40  msg=The employment fraction should be 24/40
        ${worktimeFraction}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}  target_key=identifier  target_value=worktimeFraction
        Log Dictionary  ${worktimeFraction}
        Should Contain  ${worktimeFraction}[value]  ${work_info}[work_hours]/${work_info}[work_hours]   
        ...    msg=The worktime fraction should be ${work_info}[work_hours]/${work_info}[work_hours]
    END

I finalize the wages for the employee
    ${start_date}=  test_helpers.Get Date    months=-6   day=1
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}

The Social risk declaration should contain both WECH003 and WECH006 with the sub risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${WECH003}=  json_helpers.Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH003
    Should Not Be Empty  ${WECH003}
    Should Contain  ${WECH003}[subRisks][0]  ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH003 event
    ${WECH006}=  json_helpers.Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH006
    Should Not Be Empty  ${WECH006}
    Should Contain  ${WECH006}[subRisks][0]  ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH006 event

I transfer the previous wage and performance info
    ${start_date}=  test_helpers.Get Date  day=1  month=09  year=2025
    ${end_date}=  test_helpers.Get Date   day=31  month=12  year=2025
    ${result}=  Register Transferred Wages  client=${client}  setup=${result}  basic_wage=2500  start_date=${start_date}  end_date=${end_date}
    Should Be Equal As Integers  ${result.status}  201  msg="Failed updating performances and wages"

The Social risk declaration should not contain the WECH003
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${WECH003}=  json_helpers.Find Object By Key Value  obj=${event}   target_key=scenario   target_value=WECH003
    ${length}=  Get Length  ${WECH003}
    Should Be True  ${length}==0   msg="The ASR still contains the WECH003"

I transfer the previous social risk record
    ${start_date}=  test_helpers.Get Date  day=1  month=10  year=2025
    ${end_date}=  test_helpers.Get Date   day=31  month=12  year=2025
    ${result}=  Register Transferred Social Risk Wr  client=${client}  setup=${result}  start_date=${start_date}  end_date=${end_date}