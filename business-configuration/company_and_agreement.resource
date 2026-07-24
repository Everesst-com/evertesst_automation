*** Settings ***
Documentation    Resource for creating a base company, person and agreement setup for tests.
Library    Browser
Library    resources/test_helpers.py
Library    Collections

*** Variables ***
${result}
${client}
${report_created}
${ui_tests}

*** Keywords ***
I create a company and an agreement
    Log  message=The value of the variable: ${report_created}
    Log  message=The value of the variable: ${ui_tests}
    ${wage_validation_end_date}=    Get Date    month=1    day=31
    ${c}=    Create Base Setup    client=${client}    prefix=tst    wage_validation_end_date=${wage_validation_end_date}
    Set Suite Variable    ${result}    ${c}[1]
    Log Dictionary    ${result}[company]
    Log Dictionary    ${result}[person]
    Log Dictionary    ${result}[agreement]
    Should Not Be Empty    ${result}[person][person_id]
    Should Not Be Empty    ${result}[company][company_id]
    Should Not Be Empty    ${result}[agreement][agreement_id]
    Should Not Be Empty    ${result}[wage_validation][results]    msg=The wage validation results should not be empty