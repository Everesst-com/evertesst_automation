*** Settings ***
Library          Browser
Resource         login.resource
Resource         company_and_agreement.resource
Suite Setup      I create a company and an agreement

*** Variables ***
${ENV}

*** Test Cases ***
Verify that OPERATOR can view Wage concept "basisloon"
    [Tags]  UI
    Given Login As Role    ${ENV}    OPERATOR
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Wage concept search results should be visible

Verify that OPERATOR can change Wage concepts on Joint Committee level
    [Tags]  UI
    Given Login As Role    ${ENV}    OPERATOR
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And Wage concept search results should be visible
    Then I adjust the bicycle allowance

Verify that CONFIGURATOR can view Wage concept "basisloon"
    [Tags]  UI
    Given Login As Role    ${ENV}    CONFIGURATOR
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Wage concept search results should be visible

Verify that CONFIGURATOR can change Wage concepts on Joint Committee level
    [Tags]  UI
    Given Login As Role    ${ENV}    CONFIGURATOR
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And Wage concept search results should be visible
    Then I adjust the bicycle allowance

Verify that PAYROLL_OFFICER can view Wage concept "basisloon"
    [Tags]  UI
    Given Login As Role    ${ENV}    PAYROLL_OFFICER
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Wage concept search results should be visible

Verify that PAYROLL_OFFICER cannot change Wage concepts on Joint Committee level
    [Tags]  UI
    Given Login As Role    ${ENV}    PAYROLL_OFFICER
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And Wage concept search results should be visible
    Then The edit button is not visible

*** Keywords ***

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

I navigate to the wage concept overview
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s

Wage concept search results should be visible
    Wait For Elements State    [data-testid="wage-concept-search-results-header"]    visible

I adjust the bicycle allowance
    Click    [data-testid="wage-concept-edit-deviate-button"]
    Click    [data-testid="transport-allowance-amount-per-km-input"]
    Fill Text    [data-testid="transport-allowance-amount-per-km-input"]    0.25
    Click    [data-testid="wage-concept-edit-submit-button"]
    Wait For Elements State    text=Aanpassing loonbegrip    visible

The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="wage-concept-edit-deviate-button"]    visible    timeout=5s
    Should Be Equal    ${visible}    ${FALSE}