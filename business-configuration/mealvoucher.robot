*** Settings ***
Documentation  This suite tests the meal voucher configuration in the business configuration application.
Library   Browser
Library   resources/test_helpers.py
Library   Collections

Resource   login.resource

*** Variables ***
${result}
${ENV}
${client}
${wage_result}

*** Test Cases ***
Verify that I can change the config of Meal voucher when I'm logged in as configurator
    [Tags]  UI
    Given Login As Role  ${ENV}   CONFIGURATOR
    And I create a company and an agreement
    When I select the wage element meal voucher
    And I fill in the details of the company

Verify I can toggle Automatisch bereken for Maaltijdcheque
    [Tags]  UI
    [Documentation]    Verify toggling the "Automatisch bereken" option for the wage element Maaltijdcheque
    Given Login As Role    ${ENV}    CONFIGURATOR
    And I create a company and an agreement
    When I select the wage element meal voucher
    Then I can change the automatic calculate property 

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
    ${element}=  Get Element  id=mat-select-value-1
    Click  ${element}
    ${element}  Get Element  xpath=//span[contains(text(),'200')]
    Click  ${element}

I can change the automatic calculate property
    Wait For Elements State    xpath=//mat-checkbox[.//span[contains(.,'Automatisch bereken')]]    visible    timeout=10s
    ${checkbox}=    Get Element    xpath=//mat-checkbox[.//span[contains(.,'Automatisch bereken')]]
    Click    ${checkbox}