*** Settings ***
Library          Browser
Resource         login.resource
Resource         company_and_agreement.resource
Suite Setup      I create a company and an agreement

*** Variables ***
${ENV}
${afwijken_button}

*** Test Cases ***
Verify Afwijken cannot save negative minimum aantal km for Transportvergoeding
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Transportvergoeding with Paritair comité 100 and a werkgever, click zoeken, open Afwijken and enter a negative value for minimum aantal km then verify save is disabled
    [Tags]    UI
    Given Login in as dev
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
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Transportvergoeding with Paritair comité 100 and a werkgever, click zoeken, open Afwijken and enter a negative value for minimum aantal km then verify save is disabled
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    And I click zoeken
    Then I can press Afwijken
    When I click Afwijken and enter a negative minimum aantal km
    Then I cannot save the changes   

*** Keywords ***

I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s

Search Wage Concept By Name Joint Committee And Company
    [Arguments]    ${name}    ${joint_committee}    ${company}
    Click    [data-testid="wage-concept-name-search-input"] svg
    Click    role=option[name="${name}"]
    Click    [data-testid="joint-committee-search-input"] svg
    Click    role=option[name="${joint_committee}"]
    Click    [data-testid="company-search-input"]
    Fill Text    [data-testid="company-search-input"]    ${company}
    Click    [data-testid="company-search-dropdown-option"]
    Click    [data-testid="search-submit-button"]

And I click zoeken
    ${search_button}=    Get Element By Role    button    name=Zoeken
    Wait For Elements State    ${search_button}    visible    timeout=10s
    Click    ${search_button}

Then I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}

When I click Afwijken and enter a negative minimum aantal km
    Click    ${afwijken_button}
    ${minimum_km_field}=    Get Element    id=minimumDistanceInKm
    Wait For Elements State    ${minimum_km_field}    visible    timeout=10s
    Fill Text    ${minimum_km_field}    -1

When I click Afwijken and enter a negative maximum dagelijkse afstand
    Click    ${afwijken_button}
    ${maximum_km_field}=    Get Element    id=maxDailyDistanceInKm
    Wait For Elements State    ${maximum_km_field}    visible    timeout=10s
    Fill Text    ${maximum_km_field}    -1

Then I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    Wait For Elements State    ${save_button}    disabled    timeout=5s
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable
