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
Verify Afwijken cannot save invalid berekeningsmaand for Vakantiegeld
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Vakantiegeld with Paritair comité 313
    ...    and a werkgever, then verify Afwijken cannot save with invalid berekeningsmaand
    [Tags]    UI  C_6496
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Vakantiegeld
    ...    joint_committee=313
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter an invalid berekeningsmaand
    Then I cannot save the changes

Verify Afwijken cannot save invalid Forfaitair percentage verrekening for Vakantiegeld
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Vakantiegeld with Paritair comité 313
    ...    and a werkgever, then verify Afwijken cannot save with invalid percentage
    [Tags]    UI  C_10504
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Vakantiegeld
    ...    joint_committee=313
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter an invalid Forfaitair percentage verrekening
    Then I cannot save the changes

*** Keywords ***
I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}

I click Afwijken and enter an invalid berekeningsmaand
    Click    ${afwijken_button}
    ${berekeningsmaand_field}=    Get element  id=calculationMonthVacationPay
    Wait For Elements State    ${berekeningsmaand_field}    visible    timeout=10s
    Scroll To Element  ${berekeningsmaand_field}
    Fill Text    ${berekeningsmaand_field}    13

I click Afwijken and enter an invalid Forfaitair percentage verrekening
    Click    ${afwijken_button}
    ${forfaitair_percentage_field}=    Get element  id=singleVacationPayPreviousYearFlatRatePercentageVacationPay
    Wait For Elements State    ${forfaitair_percentage_field}    visible    timeout=10s
    Scroll To Element  ${forfaitair_percentage_field}
    Fill Text    ${forfaitair_percentage_field}    101

I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    Wait For Elements State    ${save_button}    disabled    timeout=5s
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable