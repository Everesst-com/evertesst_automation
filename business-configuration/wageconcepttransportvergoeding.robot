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
Verify Afwijken cannot save negative minimum aantal km for Transportvergoeding
    [Documentation]    Open Business Configuration UI on TST with credentials dev1,
    ...    search Transportvergoeding with Paritair comité 100 and a werkgever, click zoeken,
    ...    open Afwijken and enter a negative value for minimum aantal km then verify save is disabled
    [Tags]    UI  C_6494
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    And I click zoeken
    Then I can press Afwijken
    When I click Afwijken and enter a negative minimum aantal km
    Then I cannot save the changes

Verify Afwijken cannot save negative maximum dagelijkse afstand for Transportvergoeding
    [Documentation]    Open Business Configuration UI on TST with credentials dev1,
    ...    search Transportvergoeding with Paritair comité 100 and a werkgever, click zoeken,
    ...    open Afwijken and enter a negative value for minimum aantal km then verify save is disabled
    [Tags]    UI  C_6495
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    And I click zoeken
    Then I can press Afwijken
    When I click Afwijken and enter a negative maximum dagelijkse afstand
    Then I cannot save the changes   

*** Keywords ***
I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s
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

I click Afwijken and enter a negative minimum aantal km
    Click    ${afwijken_button}
    ${minimum_km_field}=    Get Element    id=minimumDistanceInKm
    Wait For Elements State    ${minimum_km_field}    visible    timeout=10s
    Scroll To Element  ${minimum_km_field}
    Fill Text    ${minimum_km_field}    -1

I click Afwijken and enter a negative maximum dagelijkse afstand
    Click    ${afwijken_button}
    ${maximum_km_field}=    Get Element    id=maxDailyDistanceInKm
    Wait For Elements State    ${maximum_km_field}    visible    timeout=10s
    Scroll To Element  ${maximum_km_field}
    Fill Text    ${maximum_km_field}    -1

I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    Wait For Elements State    ${save_button}    disabled    timeout=5s
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable