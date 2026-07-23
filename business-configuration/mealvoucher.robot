*** Settings ***
Documentation  This suite tests the meal voucher configuration in the business configuration application.
Suite Setup   I create a company and an agreement

Library       Browser
Library       Collections

Resource      company_and_agreement.resource
Resource      login.resource
Resource      CommonAction.robot

*** Variables ***
${result}
${ENV}
${client}
${wage_result}

*** Test Cases ***
Verify I can toggle Automatisch bereken for Maaltijdcheque
    [Tags]  UI
    [Documentation]    Verify toggling the "Automatisch bereken" option for the wage element Maaltijdcheque
    Given Login As Role    ${ENV}    CONFIGURATOR
    When Search Wage Concept By Name Joint Committee And Company  
    ...    name=Maaltijdcheque
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And I can press Afwijken
    And I click on first period available
    Then I can change the automatic calculate property

*** Keywords ***
I select the wage element meal voucher
    ${element}=  Get Element  id=mat-select-value-0
    Click  ${element}
    ${element}  Get Element  xpath=//span[contains(text(),'Maaltijdcheque')]
    Click  ${element}

I fill in the details of the company
    ${element}=  Get Element  id=mat-select-value-1
    Click  ${element}
    ${element}  Get Element  xpath=//span[contains(text(),'200')]
    Click  ${element}

I can change the automatic calculate property
    Wait For Elements State    xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]    visible    timeout=10s
    ${checkbox}=    Get Element    xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]
    Click    ${checkbox}

I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}