*** Settings ***
Documentation  This suite tests the meal voucher configuration in the business configuration application.
Library   Browser
Library   resources/test_helpers.py
Library   Collections

*** Variables ***
${result}
${client}
${wage_result}

*** Test Cases ***
Verify Meal Voucher Configuration
    [Documentation]  This test verifies that the meal voucher configuration can be accessed and displays the correct information.
    Given I select the wage element meal voucher

Verify meal voucher config for company
    [Documentation]  This test verifies that the meal voucher config can be changed for a company
    Given I create a company and an agreement
    When I select the wage element meal voucher
    And I fill in the details of the company
    
*** Keywords ***
I select the wage element meal voucher
    ${element}=  Get Element  id=mat-select-value-0
    Click  ${element}
    ${element}  Get Element  xpath=//span[contains(text(),'Maaltijdcheque')]
    Click  ${element}

I create a company and an agreement
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${c}=    Create Base Setup  client=${client}  prefix=tst  wage_validation_end_date=${wage_validation_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I fill in the details of the company
    ${element}=  Get Element  id=