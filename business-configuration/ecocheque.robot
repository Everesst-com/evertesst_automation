*** Settings ***
Documentation    This suite tests the EcoCheque configuration in the business configuration application.
Library          Browser
Library          Collections
Resource         login.resource
Resource         company_and_agreement.resource
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}
${result}

*** Test Cases ***
Verify that I can change the config of Ecocheque when I'm logged in as configurator
    [Tags]  UI  C_7799
    Given Login as Role    ${ENV}    CONFIGURATOR
    And I create a company and an agreement
    When I select the wage element ecocheque
    And I change the ecocheque company settings
    Then The ecocheque settings are visible

*** Keywords ***
I select the wage element ecocheque
    ${element}=    Get Element    id=mat-select-value-0
    Click          ${element}
    ${element}=    Get Element    xpath=//span[contains(text(),"Ecocheque")]
    Click          ${element}
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I change the ecocheque company settings
    ${element}=    Get Element    id=mat-select-value-1
    Click          ${element}
    ${element}=    Get Element    xpath=//span[contains(text(),"200")]
    Click          ${element}
    Wait For Elements State    text=200    visible    timeout=5s

The ecocheque settings are visible
    Wait For Elements State    text=Ecocheque    visible    timeout=5s
    Wait For Elements State    text=200    visible    timeout=5s
    Scroll To Element  xpath=//span[contains(text(),"200")]