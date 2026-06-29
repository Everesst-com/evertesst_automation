*** Settings ***
Documentation     Tests for Career Break scenarios.
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${client}
${report_created}
${result}
${factory}
${wage_period_end_date}

*** Test Cases ***
Verify that the part-time parental leave is handled correctly in wage calculation
    [Documentation]    Verify that the part-time parental leave is handled correctly in wage calculation.
    [Tags]   C_5787  CareerBreak   ParentalLeave   WhiteCollar
    Given I have created a company, an employee and an agreement with part-time parental leave
    When I add the part-time parental leave to the agreement
    Then The calculation results should reflect the part-time parental leave correctly

Verify that the involuntary part-time work with guaranteed income benefits is handled correctly in wage calculation
    [Documentation]    Verify that the involuntary part-time work with guaranteed income benefits is handled correctly in wage calculation.
    [Tags]  C_5788   CareerBreak   InvoluntaryPartTime   WhiteCollar
    Given I have created a company, an employee and an agreement with involuntary part-time work
    When I add the involuntary part-time work to the agreement
    Then The calculation results should reflect the involuntary part-time work correctly

Verify that the progressive work resumption with medical absence is handled correctly in wage calculation
    [Documentation]    Verify that the progressive work resumption with medical absence is handled correctly in wage calculation.
    [Tags]  C_5789   CareerBreak   ProgressiveWorkResumption   WhiteCollar
    Given I have created a company, an employee and an agreement with progressive work resumption
    When I add the progressive work resumption to the agreement
    Then The calculation results should reflect the progressive work resumption correctly

Verify that the part-time credit leave is handled correctly in wage calculation
    [Documentation]    Verify that the part-time leave is handled correctly in wage calculation.
    [Tags]  C_10077   CareerBreak   PartTime   WhiteCollar
    Given I have created a company, an employee and an agreement with part-time parental leave
    When I add the part-time credit leave to the agreement
    Then I recalculate the wage

*** Keywords ***
I have created a company, an employee and an agreement with part-time parental leave
    ${wage_period_end_date}=    Get Date   month=3   day=31
    ${c}=  Create Base Setup   client=${client}   prefix=evt   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.

I add the part-time parental leave to the agreement
    ${r}=  Add Career Break   factory=${factory}   agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]

The calculation results should reflect the part-time parental leave correctly
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]
    Should Not Be Empty   ${r}[0]
    Should Not Be Empty   ${r}[1][details][0]

I have created a company, an employee and an agreement with involuntary part-time work
    ${wage_period_end_date}=    Get Date   month=3   day=31
    ${c}=  Create Base Setup   client=${client}   prefix=ievt   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Log Dictionary  ${c}[1][wage_validation]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.

I add the involuntary part-time work to the agreement
    ${r}=  Add Involuntary Part Times   factory=${factory}
    ...    person_ess_reference=${result}[person][person_ess_reference]
    ...    agreement_ess_ref=${result}[agreement][agreement_id]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]

The calculation results should reflect the involuntary part-time work correctly
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]
    Should Not Be Empty   ${r}[0]
    Should Not Be Empty   ${r}[1][details][0]

I have created a company, an employee and an agreement with progressive work resumption
    ${wage_period_end_date}=    Get Date   month=3   day=31
    ${c}=  Create Base Setup   client=${client}   prefix=pevt   wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]   msg=The wage validation results should not be empty.

I add the progressive work resumption to the agreement
    ${r}=  Add Progressive Work Resumption   factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]

The calculation results should reflect the progressive work resumption correctly
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]
    Should Not Be Empty   ${r}[0]
    Should Not Be Empty   ${r}[1][details][0]

I add the part-time credit leave to the agreement
    ${start_day}=  Get Date  day=1  month=3
    ${end_day}=  Get Date  day=31  month=5
    ${career_break}=  Create Dictionary  type  FULL_TIME_TIME_CREDIT  hours  8
    ${day1}=  Create Day  day_number=1  employmentHour=8
    ${day2}=  Create Day  day_number=2  employmentHour=8
    ${day3}=  Create Day  day_number=3  employmentHour=8  careerBreaks=${career_break}
    ${day4}=  Create Day  day_number=4  employmentHour=8
    ${day5}=  Create Day  day_number=5  employmentHour=8
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_1}=  Create Working Time  start_date=${start_day}  end_date=${end_day}   days=${days}  denominator=40.0
    ${start_day}=  Get Date  day=1  month=6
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

I recalculate the wage 
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]