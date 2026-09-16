*** Settings ***
Suite Setup      I create a company and an agreement
Resource         login.resource
Resource         company_and_agreement.resource
Resource         CommonAction.robot
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}
${afwijken_button}

*** Test Cases ***
Search Ecocheque in Loonbegrip as dev1 on TST and verify Afwijken is available
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, 
    ...    search Ecocheque with Paritair comité 200 and a werkgever, then verify Afwijken can be pressed
    [Tags]    UI  C_6492
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Ecocheque
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I press Afwijken

Verify that when I cannot save the changes when the Refereperiod is longer then 12 months
    [Tags]    UI  PYP-6630   C_13122
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Ecocheque
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    When I press Afwijken
    And I click Afwijken and I change the RefetePeriode to 13
    Then I cannot save the changes

*** Keywords ***

I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I click Afwijken and I change the RefetePeriode to 13
    Click    ${afwijken_button}
    ${element}=  Get Element  data-testid=reference-period-end-thumb-edit-enabled
    Click  ${element}
    Keyboard Key  press  ArrowRight
    Keyboard Key  press  ArrowRight
    Keyboard Key  press  ArrowRight

I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable when ancienniteit is negative