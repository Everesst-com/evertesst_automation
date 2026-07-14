*** Settings ***
Library          Browser
Resource         login.resource
Resource         company_and_agreement.resource
Suite Setup      I create a company and an agreement

*** Variables ***
${ENV}
${afwijken_button}

*** Test Cases ***
Verify Afwijken cannot save invalid berekeningsmaand for Vakantiegeld
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Vakantiegeld with Paritair comité 313 and a werkgever, then verify Afwijken cannot save with invalid berekeningsmaand
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Vakantiegeld
    ...    joint_committee=313
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter an invalid berekeningsmaand
    Then I cannot save the changes

Verify Afwijken cannot save invalid Forfaitair percentage verrekening for Vakantiegeld
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Vakantiegeld with Paritair comité 313 and a werkgever, then verify Afwijken cannot save with invalid berekeningsmaand
    [Tags]    UI
    Given Login in as dev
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

Then I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}

When I click Afwijken and enter an invalid berekeningsmaand
    Click    ${afwijken_button}
    ${berekeningsmaand_field}=    Get element  id=calculationMonthVacationPay
    Wait For Elements State    ${berekeningsmaand_field}    visible    timeout=10s
    Fill Text    ${berekeningsmaand_field}    13

When I click Afwijken and enter an invalid Forfaitair percentage verrekening
    Click    ${afwijken_button}
    ${forfaitair_percentage_field}=    Get element  id=singleVacationPayPreviousYearFlatRatePercentageVacationPay
    Wait For Elements State    ${forfaitair_percentage_field}    visible    timeout=10s
    Fill Text    ${forfaitair_percentage_field}    101

Then I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    Wait For Elements State    ${save_button}    disabled    timeout=5s
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable