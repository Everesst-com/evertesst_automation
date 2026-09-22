*** Settings ***
Documentation  This suite tests the meal voucher configuration in the business configuration application.
Suite Setup      I create a company and an agreement
Resource         login.resource
Resource         company_and_agreement.resource
Resource         CommonAction.robot
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${result}
${ENV}
${client}
${wage_result}
${afwijken_button}
*** Test Cases ***
Verify I can toggle Automatisch bereken for Maaltijdcheque
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1), search Maaltijdcheque with Paritair comité 200 and a werkgever, 
    ...    then verify if I can select the automatic calculate property
    [Tags]    UI  C_10503
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Maaltijdcheque
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    And I click on first period available
    And I can change the automatic calculate property

*** Keywords ***
I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s

I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}
    
I can change the automatic calculate property
    Wait For Elements State    xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]    visible    timeout=10s
    ${checkbox}=    Get Element    xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]
    Click    ${checkbox}
    Scroll To Element  xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="calculate-automatically-value"]