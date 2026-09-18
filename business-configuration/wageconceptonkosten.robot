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
Verify Afwijken cannot save invalid loonbegrip period
    [Documentation]    Open Business Configuration UI on TST with credentials dev1,
    ...    search Basisloon with Paritair comité 200 and a werkgever, then verify Afwijken cannot be pressed
    [Tags]    UI  C_6493
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Onkosten
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter an invalid period
    Then I cannot save the changes

*** Keywords ***
I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I click zoeken
    ${search_button}=    Get Element By Role    button    name=Zoeken
    Wait For Elements State    ${search_button}    visible    timeout=10s
    Click    ${search_button}

I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}

I click Afwijken and enter an invalid period
    Click    ${afwijken_button}
    ${start_date_field}=    Get Element By Role    textbox    name=Startdatum
    Wait For Elements State    ${start_date_field}    visible    timeout=10s
    Fill Text    ${start_date_field}    2026-01-01
    ${end_date_field}=    Get Element By Role    textbox    name=Einddatum
    Wait For Elements State    ${end_date_field}    visible    timeout=10s
    Fill Text    ${end_date_field}    2025-12-31

I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    Wait For Elements State    ${save_button}    disabled    timeout=5s
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable