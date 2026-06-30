*** Settings ***
Documentation    This suite tests the edit capability of the "Looncodekaart" for different roles.
Library          Browser
Resource         login.resource    
Resource         company_and_agreement.resource

*** Variables ***
${ENV}

*** Test Cases ***

Verify that OPERATOR can edit wage code description
    Given Login As Role    ${ENV}    OPERATOR
    And I create a company and an agreement
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    And I edit the description of a wage code to test
    Then The changes are confirmed successfully

Verify that CONFIGURATOR cannot edit wage code
    Given Login As Role    ${ENV}    CONFIGURATOR
    And I create a company and an agreement
    When I navigate to the wage code card
    Then The edit button is not visible

Verify that PAYROLL_OFFICER cannot edit wage code
    Given Login As Role    ${ENV}    PAYROLL_OFFICER
    And I create a company and an agreement
    When I navigate to the wage code card
    Then The edit button is not visible

*** Keywords ***
I navigate to the wage code card
    Click    role=link[name="Looncodekaart"]
    Wait For Elements State    [data-testid="company-search-input"]    visible    timeout=10s

I search for company ${company_ess_reference}
    Click    [data-testid="company-search-input"]
    Fill Text    [data-testid="company-search-input"]    ${company_ess_reference}
    Wait For Elements State    text=${company_ess_reference}    visible    timeout=5s
    Click    text=${company_ess_reference}

The changes are confirmed successfully
    Wait For Elements State    [data-testid="confirmation-dialog-confirm-button"]    visible    timeout=10s
    Sleep    300ms
    Click    [data-testid="confirmation-dialog-confirm-button"]

The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=3s
    Should Be Equal    ${visible}    ${FALSE}

I edit the description of a wage code to test
    Click    [data-testid="submit-update-deviate-button"]
    ${input}=    Get Element    role=cell[name="Onkostenvergoed. - ernst.norm."] >> [placeholder="description_NL"] >> nth=0
    Click    ${input}
    Fill Text    ${input}    test
    Click    [data-testid="submit-save-button"]

