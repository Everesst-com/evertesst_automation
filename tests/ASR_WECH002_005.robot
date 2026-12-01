*** Settings ***
Documentation    Testing for the WECH002 and WECH005 are triggered correctly in ASR.
Resource    resources/wages.resource
Library     resources/test_helpers_asr.py

*** Variables ***
${client}
${report_created}
${start_date}
${factory}
${result}
${wage_period_end_date}
${wage_results}
${declaration_id}

*** Test Cases ***
Verify that the WECH002 and WECH005 are triggered correctly for a force majeure
    [Tags]  C_5770   ASR   WECH002   WECH005   WhiteCollar  ForceMajeure  Regression
    Given I have a company, a contract and an agreement in place
    And I add a performance with code UNEMPLOYMENT_FORCE_MAJEURE in month -4
    When I recalculate the wage
    And The wage calculation should have an UNEMPLOYMENT_FORCE_MAJEURE entry
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH002 and WECH005 with the risk SUB_RISK_004
    And The details of the declarations should contain the correct information

Verify that the WECH002 and WECH005 are triggered correctly for economic unemployment
    [Tags]   C_5771   ASR   WECH002   WECH005   WhiteCollar  EconomicUnemployment
    Given I have a company, a contract and an agreement in place
    And I add a performance with code UNEMPLOYMENT_ECONOMIC_REASONS in month -4
    When I recalculate the wage
    And The wage calculation should have an UNEMPLOYMENT_ECONOMIC entry for WhiteCollar
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH002 and WECH005 with the risk SUB_RISK_011
    And The details of the declarations should contain the correct information
    
Verify that the WECH002 and WECH005 are triggered correctly for economic unemployment with a blue-collar employee
    [Tags]  C_5772   ASR   WECH002   WECH005   BlueCollar  EconomicUnemployment   Regression
    Given I have a company, a contract and an agreement in place with a blue collar employee
    And I add a performance with code UNEMPLOYMENT_ECONOMIC_REASONS in month -4
    When I recalculate the wage
    And The wage calculation should have an UNEMPLOYMENT_ECONOMIC entry for BlueCollar
    Then I finalize the wages for the employee
    And The Social risk declaration should contain both WECH002 and WECH005 with the risk SUB_RISK_001
    And The details of the declarations should contain the correct information

Verify that the WECH002 is not triggered when a previous WECH002 exists
    [Tags]  ASR  PYP-1142  C_12197
    Given I have a company, a contract and an agreement in place starting the 1 of January
    And I register the previous WECH002 date
    And I transfer the previous social risk record
    And I transfer the previous wage and performance info
    When I add a performance with code UNEMPLOYMENT_FORCE_MAJEURE and period is March
    And I finalize the wages for the employee
    Then The Social risk declaration should not contain any risk

Verify that the WECH002 is triggered when a previous WECH002 exists
    [Tags]  ASR  PYP-1142  C_12198
    Given I have a company, a contract and an agreement in place starting the 1 of January
    And I add the Full-time credit leave to the agreement
    And I register the previous WECH002 date
    And I transfer the previous social risk record
    And I transfer the previous wage and performance info
    When I add a performance with code UNEMPLOYMENT_FORCE_MAJEURE and period is February
    And I finalize the wages for the employee
    Then The Social risk declaration should contain both WECH002 and WECH005 with the risk SUB_RISK_004

Verify that the WECH005 is triggered when there is a PWR in the previous month
    [Tags]  ASR  PYP-2471  C_16622
    Given I have a company, a contract and an agreement in place starting month -1
    And I add PWR in the previous month
    And I add a performance with code UNEMPLOYMENT_FORCE_MAJEURE in month -1
    And I finalize the wages for the employee
    Then The Social risk declaration should contain both WECH002 and WECH005 with the risk SUB_RISK_004
    And The details of the declarations should contain the correct information

*** Keywords ***
I have a company, a contract and an agreement in place
    ${start_date}=  test_helpers.Get Date    months=-6   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${wage_period_end_date}=  test_helpers.Get Date    months=-4   day=31
    ${c}=   test_helpers.Create Base Setup  client=${client}  prefix=atst  start_date=${start_date}  
    ...    end_date=${EMPTY}   wage_validation_end_date=${initial_wage_period_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable     ${start_date}  ${start_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I have a company, a contract and an agreement in place starting month ${month}
    ${start_date}=  test_helpers.Get Date    months=${month}   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${wage_period_end_date}=  test_helpers.Get Date    months=${month}   day=31
    ${c}=   test_helpers.Create Base Setup  client=${client}  prefix=atst  start_date=${start_date}  
    ...    end_date=${EMPTY}   wage_validation_end_date=${initial_wage_period_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable     ${start_date}  ${start_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I have a company, a contract and an agreement in place starting the 1 of January
    ${agreement_start_date}=  test_helpers.Get Date  day=1  month=10  year=2025
    ${start_date}=  test_helpers.Get Date    day=1  month=1
    ${wage_period_end_date}=  test_helpers.Get Date    months=-4   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=wech25 
    ...    start_date=${start_date}
    ...    agreement_start_date=${agreement_start_date}
    ...    wage_validation_end_date=${wage_period_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable     ${start_date}  ${start_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I have a company, a contract and an agreement in place with a blue collar employee
    ${start_date}=  test_helpers.Get Date    months=-6   day=1
    ${initial_wage_period_end_date}=  test_helpers.Get Date    months=2   day=31
    ${wage_period_end_date}=  test_helpers.Get Date    months=-4   day=31
    ${c}=   test_helpers.Create Base Setup  client=${client}  
    ...    prefix=atst  start_date=${start_date}  
    ...    end_date=${EMPTY}   wage_validation_end_date=${initial_wage_period_end_date}  nature_of_work=BLUE_COLLAR
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable     ${start_date}  ${start_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Set Test Variable   ${wage_period_end_date}   ${wage_period_end_date}

I register the previous WECH002 date
    ${wech002_prev_date}=  test_helpers.Get Date  day=1  month=10  year=2025
    ${result}=  Set Previous Social Risk Dates  client=${client}  setup=${result}   wech002_start_date=${wech002_prev_date}
    Should Be Equal As Integers  ${result.status}  201  msg="Failed updating updating of transferred social risk not"

I transfer the previous social risk record
    ${start_date}=  test_helpers.Get Date  day=1  month=10  year=2025
    ${end_date}=  test_helpers.Get Date   day=31  month=12  year=2025
    ${result}=  Register Transferred Social Risk Wr  client=${client}  setup=${result}  start_date=${start_date}  end_date=${end_date}

I transfer the previous wage and performance info
    ${start_date}=  test_helpers.Get Date  day=1  month=10  year=2025
    ${end_date}=  test_helpers.Get Date   day=31  month=12  year=2025
    ${result}=  Register Transferred Wages  client=${client}  setup=${result}  basic_wage=2500  start_date=${start_date}  end_date=${end_date}
    Should Be Equal As Integers  ${result.status}  201  msg="Failed updating performances and wages"

I add a performance with code ${code} in month ${month}
    IF  ${month} < 0
        ${start_date}=  test_helpers.Get Date    months=${month}   day=1
        ${end_date}=  test_helpers.Get Date  months=${month}  day=7
        ${r}=  Add Performance For Agreement   factory=${factory}
        ...    agreement_id=${result}[agreement][agreement_id]
        ...    hours=8
        ...    code=${code}
        ...    start_date=${start_date}
        ...    end_date=${end_date}
        Log Dictionary  ${r}
    ELSE
        ${start_date}=  test_helpers.Get Date    month=${month}   day=1
        ${end_date}=  test_helpers.Get Date  month=${month}  day=7
        ${r}=  Add Performance For Agreement   factory=${factory}
        ...    agreement_id=${result}[agreement][agreement_id]
        ...    hours=8
        ...    code=${code}
        ...    start_date=${start_date}
        ...    end_date=${end_date}
        Log Dictionary  ${r}
    END
    Capture Created Data    performance   ${r}
    Should Not Be Empty  ${r}

I add PWR in the previous month
    ${start_date}=  test_helpers.Get Date    months=-1   day=15
    ${end_date}=  test_helpers.Get Date  months=-1  day=15
    ${start_pwr_date}=  test_helpers.Get Date    months=-1   day=5
    ${end_pwr_date}=  test_helpers.Get Date  months=-1  day=21
    ${r}=  test_helpers.Add Progressive Work Resumption
    ...    factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    ...    start_ill_date=${start_date}
    ...    end_ill_date=${end_date}
    ...    start_pwr_date=${start_pwr_date}
    ...    end_pwr_date=${end_pwr_date}
    ...    add_initial_period=${True}
    ...    start_agreement_date=${result}[agreement][start_date]
    Log Dictionary  ${r}
    Capture Created Data    progressive_work_resumption   ${r}
    Should Not Be Empty  ${r}

I add a performance with code ${code} and period is March
    ${start_date}=  test_helpers.Get Date    month=3   day=1
    ${end_date}=  test_helpers.Get Date  month=3  day=7
    ${r}=  Add Performance For Agreement   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  hours=8
    ...    code=${code}  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}

I add a performance with code ${code} and period is February
    ${start_date}=  test_helpers.Get Date    month=2   day=1
    ${end_date}=  test_helpers.Get Date  month=2  day=7
    ${r}=  Add Performance For Agreement   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  hours=8
    ...    code=${code}  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}

The wage calculation should have an UNEMPLOYMENT_FORCE_MAJEURE entry
    ${start_date}=   test_helpers.Get Date    months=-4   day=1
    ${end_date}=  test_helpers.Get Date  months=-3  day=1
    ${work_info}=   test_helpers.Get Workdays In Period  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${work_info}
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        Log Dictionary  ${wage_details}
        ${wage_element}=  json_helpers.Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=0100
        Log Dictionary  ${wage_element}
        ${length}=  Get Length  ${wage_element}
        Should Be True  ${length} > 0   msg=No wage element with code 0100 found in the wage calculation results
        ${wage_element_details}=  Get Wage Element Details   factory=${factory}  calculation_id=${result}[wageCalculationId]   
        ...    element_id=${wage_element}[wageResultElementId]
        Log Dictionary  ${wage_element_details}
        ${employment_fraction}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=worktimeFraction
        Log Dictionary  ${employment_fraction}
        Should Contain  ${employment_fraction}[value]  ${work_info}[worked_hours]/${work_info}[work_hours]
        ${excluded_performances}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=UNEMPLOYMENT_FORCE_MAJEURE
        Log Dictionary  ${excluded_performances}
        Should Contain  ${excluded_performances}[value]    40/${work_info}[work_hours]
    END

The wage calculation should have an UNEMPLOYMENT_ECONOMIC entry for ${employee_type}
    ${start_date}=   test_helpers.Get Date    months=-4   day=1
    ${end_date}=  test_helpers.Get Date  months=-3  day=1
    ${work_info}=   test_helpers.Get Workdays In Period  start_date=${start_date}  end_date=${end_date}
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        Capture Created Data    wage_result   ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}   calculation_id=${result}[wageCalculationId]
        ${wage_element}=  json_helpers.Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=0100
        Log Dictionary  ${wage_element}
        ${wage_element_details}=  Get Wage Element Details  factory=${factory}  calculation_id=${result}[wageCalculationId]   element_id=${wage_element}[wageResultElementId]
        Log Dictionary  ${wage_element_details}
        IF  """${employee_type}""" == "BlueCollar"
            ${worked_hours}=   Convert To String  ${work_info}[worked_hours]
            ${work_regime}=  Convert to String  40
            ${employment_fraction}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=performanceUnits
            Log Dictionary  ${employment_fraction}
            Should Contain  ${employment_fraction}[value]  ${worked_hours}
            ${excluded_performances}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=UNEMPLOYMENT_ECONOMIC_REASONS
            Log Dictionary  ${excluded_performances}
            Should Contain  ${excluded_performances}[value]    ${work_regime}
        ELSE
            ${employment_fraction}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=worktimeFraction
            Log Dictionary  ${employment_fraction}
            Should Contain  ${employment_fraction}[value]  ${work_info}[worked_hours]/${work_info}[work_hours]
            ${excluded_performances}=  json_helpers.Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=UNEMPLOYMENT_ECONOMIC_REASONS
            Log Dictionary  ${excluded_performances}
            Should Contain  ${excluded_performances}[value]    40/${work_info}[work_hours]
        END
    END

I finalize the wages for the employee
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}
    Capture Created Data    finalized_wage_result   ${result}

The Social risk declaration should contain both WECH002 and WECH005 with the risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Capture Created Data    ASR_Result   ${event}
    Log List  ${event}
    ${WECH002}=  json_helpers.Find Object By Key Value  obj=${event}  target_key=scenario   target_value=WECH002
    Should Not Be Empty  ${WECH002}
    Should Contain  ${WECH002}[subRisks][0]   ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH002 event
    ${WECH005}=  json_helpers.Find Object By Key Value  obj=${event}  target_key=scenario   target_value=WECH005
    Should Not Be Empty  ${WECH005}
    Should Contain  ${WECH005}[subRisks][0]   ${sub_risk}  msg=Sub risk ${sub_risk} not found in WECH005 event
    ${declaration_id}=  Get Declaration Id By Scenario  declarations=${event}  scenario=WECH005
    Set Test Variable  ${declaration_id}  ${declaration_id}

The Social risk declaration should not contain any risk
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Capture Created Data    ASR_Result   ${event}
    Log List  ${event}
    ${WECH002}=  json_helpers.Find Object By Key Value  obj=${event}  target_key=scenario   target_value=WECH002
    ${length}=  Get Length  ${WECH002}
    Should Be True  ${length}==0   msg="The ASR still contains the WECH002"

I add the Full-time credit leave to the agreement
    ${start_day}=  test_helpers.Get Date  day=1  month=1
    ${end_day}=  test_helpers.Get Date  day=31  month=1
    ${career_break}=  Create Dictionary  type  FULL_TIME_TIME_CREDIT  hours  8
    ${day1}=  Create Day  day_number=1  employmentHour=8  careerBreaks=${career_break}
    ${day2}=  Create Day  day_number=2  employmentHour=8  careerBreaks=${career_break}
    ${day3}=  Create Day  day_number=3  employmentHour=8  careerBreaks=${career_break}
    ${day4}=  Create Day  day_number=4  employmentHour=8  careerBreaks=${career_break}
    ${day5}=  Create Day  day_number=5  employmentHour=8  careerBreaks=${career_break}
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_1}=  Create Working Time  start_date=${start_day}  end_date=${end_day}   days=${days}  denominator=40.0
    ${start_day}=  test_helpers.Get Date  day=1  month=2
    ${day1}=  Create Day  day_number=1  employmentHour=8
    ${day2}=  Create Day  day_number=2  employmentHour=8
    ${day3}=  Create Day  day_number=3  employmentHour=8
    ${day4}=  Create Day  day_number=4  employmentHour=8
    ${day5}=  Create Day  day_number=5  employmentHour=8
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_2}=  Create Working Time  start_date=${start_day}  end_date=${None}   days=${days}  denominator=40.0
    ${schedule}=  Create List  ${working_time_1}  ${working_time_2}
    ${r}=   Add Working Times With Schedule  factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  working_schedule=${schedule}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}[working_times]

The details of the declarations should contain the correct information
    ${r}=  Wech Details  client=${client}  scenario=WECH005  asr_id=${declaration_id}
    Log Dictionary  ${r}[declarationDetail]
