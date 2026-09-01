*** Settings ***
Documentation     This test suite is for testing the onboarding process with a person
Library    resources/test_helpers.py
library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${result}
${report_created} 
${client}
${wage_result}

*** Test Cases ***
Verify that the Onboarding process with a Person is working correctly
    [Documentation]    This test case verifies the onboarding process with a person
    [Tags]    onboarding    C_12232   Regression
    Given I have created a company, an employee and an agreement using the person onboarding
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

*** Keywords ***
I have created a company, an employee and an agreement using the person onboarding
    ${start_date}=  Get Date  day=1  month=1
    ${c}=  Create Base Setup Onbarding  client=${client}  
    ...    prefix=otst  start_date=${start_date}
    Set Suite Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty

The calculation is done
    Should Not Be Empty   ${result}[wage_validation]
    ${result}=  Check Wage Calculation Is Valid  ${result}[wage_validation][details][0]
    Should Be True  ${result}  msg=The wage calculation should be valid

The calculation results should contain values
    Log Dictionary  ${result}[wage_validation][details][0]
    Set Suite Variable   ${wage_result}   ${result}[wage_validation][details][0]
    Should Not Be Empty   ${result}[wage_validation][results]

The result should contain the correct elements
    Should Not Be Empty  ${wage_result}[companyContributionsForPerson]
    Should Not Be Empty  ${wage_result}[companySocialSecurityContributionsAndDeductionsForGovernment]
    Should Not Be Empty  ${wage_result}[grossTotal]
    Should Not Be Empty  ${wage_result}[netCalculatedAmount]
    Should Not Be Empty  ${wage_result}[taxableAmount]