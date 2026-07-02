*** Settings ***
Documentation     Tests for Career Break scenarios.

Resource    tests/career_breaks.resource

Library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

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

The calculation results should reflect the progressive work resumption correctly
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]
    Should Not Be Empty   ${r}[0]
    Should Not Be Empty   ${r}[1][details][0]

I recalculate the wage 
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]