*** Settings ***
Library          Browser
Resource         login.resource
Resource         company_and_agreement.resource
Suite Setup      I create a company and an agreement

*** Variables ***
${ENV}
${afwijken_button}
${seniority_field}

*** Test Cases ***
Verify Afwijken cannot save negative anciënniteit for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1), search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken cannot save when anciënniteit (Anciënniteitsvoorwaarde in dienst) is negative
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter a negative anciënniteit
    Then I cannot save the changes

Verify Afwijken cannot save zero anciënniteit for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1), search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken cannot save when anciënniteit (Anciënniteitsvoorwaarde in dienst) is zero
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter a zero anciënniteit
    Then I cannot save the changes

Verify Afwijken cannot save negative anciënniteitsvoorwaarde reden uit for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1), search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken cannot save when anciënniteit (minimumanciënniteit (in maanden)) is negative
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter a negative anciënniteit reden uit dienst
    Then I cannot save the changes

Verify Afwijken cannot save zero anciënniteitsvoorwaarde reden uit dienst for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1), search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken cannot save when anciënniteit (Anciënniteitsvoorwaarde in dienst) is zero
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter a zero anciënniteit reden uit dienst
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

When I click Afwijken and enter a negative anciënniteit
    Click    ${afwijken_button}
    # The seniority field id is expected to map to the minimum seniority months configuration.
    ${seniority_field}=    Get element    id=mat-input-5
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Fill Text    ${seniority_field}    -1

When I click Afwijken and enter a zero anciënniteit
    Click    ${afwijken_button}
    # The seniority field id is expected to map to the minimum seniority months configuration.
    ${seniority_field}=    Get element    id=mat-input-5
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Fill Text    ${seniority_field}    0

When I click Afwijken and enter a negative anciënniteit reden uit dienst
    Click    ${afwijken_button}
    # The seniority field id is expected to map to the minimum seniority months reason for leaving configuration.
    ${seniority_field}=    Get element    id=mat-input-8
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Fill Text    ${seniority_field}    -1

When I click Afwijken and enter a zero anciënniteit reden uit dienst
    Click    ${afwijken_button}
    # The seniority field id is expected to map to the minimum seniority months reason for leaving configuration.
    ${seniority_field}=    Get element    id=mat-input-9
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Fill Text    ${seniority_field}    0

Then I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable when ancienniteit is negative

